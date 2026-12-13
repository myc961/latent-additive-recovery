# gene_id/id_control.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `cf19b55572a25295bb9495fad3aac3424802772984a2b094aef8c9168f8f365a`。

## mapping · 原文件第 22–27 行

```python
def mapping(s):
    perm=np.random.default_rng(s).permutation(2000)
    a=np.empty((3,2000),dtype=np.int64)
    for i in range(3):a[i,perm]=np.roll(perm,-667*i)
    assert np.all(np.sort(a,axis=1)==np.arange(2000)[None]) and np.all(np.diff(np.sort(a,axis=0),axis=0)>0)
    return a
```

## coordinates · 原文件第 30–40 行

```python
def coordinates(info):
    global lookup,offset
    codes=info['seen']+[info['hid']]
    bs=info['nb'];offset=info['n_support']
    assert offset==2000*bs*(len(codes)-1)
    lookup=torch.from_numpy(np.concatenate([np.tile(maps[MODE][{1:0,2:1,4:2}[code]],bs) for code in codes]))
    assert all(torch.equal(lookup[2000*j:2000*(j+1)].sort()[0],torch.arange(2000)) for j in range(len(codes)*bs))
    if MODE=='INR':assert torch.equal(lookup,torch.arange(len(lookup))%2000)
    torch.manual_seed(SEED);st=Coordinate().state_dict()
    torch.manual_seed(SEED);st2=build(info['backbone']+'_'+MODE).state_dict()
    assert all(torch.equal(st[k],st2[k]) for k in st)
```

## features · 原文件第 65–75 行

```python
    def features(j):
        partners=[k for k in seen if k!=j]; assert partners
        pair=np.mean([e[:,j|k]-e[:,k] for k in partners],axis=0)
        tri=e[:,7]-e[:,7^j]
        cond=np.mean(e[:,[3,5,6,7]],axis=1)
        a=base[:,j]
        alt=np.stack([a,.5*(a+pair),.5*(a+tri),.5*(a+cond)],axis=2)
        reliability=np.mean([n[:,j|k] for k in partners],axis=0)
        xx=np.stack([a,pair,tri,cond,u,std_ctrl,base[:,7]-base[:,7^j],
                     e[:,7^j],base[:,0],np.log1p(reliability)[:,None]+np.zeros_like(a)],axis=2)
        return xx.reshape(-1,xx.shape[-1]),alt.reshape(-1,4)
```

## Coordinate · 原文件第 92–105 行

```python
class Coordinate(nn.Module):
    # Gene coordinate and a learned embedding of each conditioning record.
    # This creates the row coordinate inductively, avoiding an untrained ID for a hidden target.
    def __init__(self):
        super().__init__()
        self.gene=nn.Embedding(2000,6)
        nn.init.normal_(self.gene.weight,std=.05)
        self.coord=nn.Linear(10,10)
        self.mix=nn.Linear(16,32)
        self.out=nn.Linear(32,1)
        nn.init.zeros_(self.out.weight);nn.init.zeros_(self.out.bias)
    def forward(self,x,idx):
        logits=self.mix(torch.cat([self.coord(x),self.gene(lookup[idx])],dim=-1))
        return self.out(torch.nn.functional.silu(logits) if MODE.startswith('SiLU') else torch.sin(logits)).flatten()
```

## forward · 原文件第 113–115 行

```python
def forward(name,net,x,act,idx,scale):
    assert name in NEURAL
    return act[:,0]+scale*net(x,idx),None
```

## neural · 原文件第 116–143 行

```python
def neural(name,z):
    torch.manual_seed(SEED)
    net=build(name);opt=torch.optim.Adam(net.parameters(),lr=.003,weight_decay=1.e-6)
    x,a,y,v=[torch.from_numpy(z[k]) for k in ['x','act','y','v']]
    scale=max(float((y-a[:,0]).square().mean().sqrt()),.0001)
    order=torch.arange(len(y))
    history=[];best=major=math.inf;state=None
    for ep in range(1,161):
        net.train()
        obj=0.;pred_error=0.
        for idx in torch.randperm(len(y)).split(4096):
            act=a[idx];yy=y[idx]
            p,prob=forward(name,net,x[idx],act,idx,scale)
            mse=(p-yy).square().mean()
            loss=mse/scale**2
            opt.zero_grad(set_to_none=True);loss.backward();torch.nn.utils.clip_grad_norm_(net.parameters(),1.);opt.step()
            obj+=float(loss.detach())*len(idx)
        net.eval()
        with torch.no_grad():
            pooled=forward(name,net,x,a,order,scale)[0]
            vl=float((pooled-v).square().double().mean()); tr=float((pooled-y).square().double().mean())
        assert math.isfinite(vl+tr+obj)
        history.append([ep,tr,vl,obj/len(y)])
        if vl<best:state=copy.deepcopy(net.state_dict()); best=vl; selected=ep
        if vl<major*.999:last=ep;major=vl
        if ep-last>=20:break
    ck=dict(state=state,scale=scale,epoch=selected,n_params=sum(t.numel() for t in net.parameters() if t.requires_grad),best=best)
    return ck,history,'validation_plateau' if ep-last>=20 else 'epoch_cap'
```
