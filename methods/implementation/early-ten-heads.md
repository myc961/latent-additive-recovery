# 十模块消融/heads.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `3f2cd86cf9923ca1768f31839cd3c24435440acd4be44272613664185b89c3eb`。

## features · 原文件第 40–50 行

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

## Coordinate · 原文件第 65–77 行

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
        return self.out(torch.sin(self.mix(torch.cat([self.coord(x),self.gene(idx%2000)],dim=-1)))).flatten()
```

## build · 原文件第 78–82 行

```python
def build(name):
    if name=='INR':return Coordinate()
    net=nn.Sequential(nn.Linear(10,24),nn.GELU(),nn.Linear(24,4))
    nn.init.zeros_(net[-1].weight);nn.init.zeros_(net[-1].bias)
    return net
```

## forward · 原文件第 83–86 行

```python
def forward(name,net,x,act,idx,scale):
    if name=='INR':return act[:,0]+scale*net(x,idx),None
    probs=net(x).softmax(-1)
    return (probs*act).sum(-1),probs
```

## neural · 原文件第 87–125 行

```python
def neural(name,z):
    torch.manual_seed(SEED);g=torch.Generator().manual_seed(2931)
    net=build(name);opt=torch.optim.Adam(net.parameters(),lr=.003,weight_decay=1.e-6)
    x,a,y,v=[torch.from_numpy(z[k]) for k in ['x','act','y','v']]
    scale=max(float((y-a[:,0]).square().mean().sqrt()),.0001)
    order=torch.arange(len(y))
    history=[];best=major=math.inf;state=None
    for ep in range(1,161):
        net.train()
        obj=0.;pred_error=0.
        # Equal batch order for both gate variants. Action draws use an independent RNG.
        for idx in torch.randperm(len(y)).split(4096):
            act=a[idx];yy=y[idx]
            p,prob=forward(name,net,x[idx],act,idx,scale)
            mse=(p-yy).square().mean()
            if name=='INR': loss=mse/scale**2
            elif name=='Router':
                # Full-information expected squared loss, identical actions to Policy.
                loss=(prob*(act-yy[:,None]).square()).sum(-1).mean()/scale**2
            elif name=='Policy':
                # Single-step contextual bandit, observed scalar reward for a sampled action.
                pick=torch.multinomial(prob.detach(),1,generator=g)
                value=act.gather(1,pick).flatten()
                reward=((act[:,0]-yy).square()-(value-yy).square())/scale**2
                logp=prob.gather(1,pick).flatten().clamp_min(1e-20).log()
                loss=-(reward.detach()*logp).mean()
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
    ck=dict(state=state,scale=scale,epoch=selected,n_params=sum(t.numel() for t in net.parameters()),best=best)
    return ck,history,'validation_plateau' if ep-last>=20 else 'epoch_cap'
```

## retrieval · 原文件第 132–146 行

```python
def retrieval(z,info):
    x,q,y,acts=[z[k] for k in ('x','q','y','act')]
    # Retrieve residuals, dropping exact same feature records in the full-measurement setting.
    tree=cKDTree(x)
    dist,ind=tree.query(q,k=16,workers=1)
    if info['hid'] in info['seen']:
        pos=info['seen'].index(info['hid'])
        same=(ind//len(q)==pos)&(ind%2000==np.arange(len(q))[:,None]%2000)
        dist[same]=np.inf
    sub=np.argsort(dist,axis=1,kind='stable')[:,:8]
    ds=np.take_along_axis(dist,sub,1); idx=np.take_along_axis(ind,sub,1)
    assert np.isfinite(ds).all()
    w=np.exp(-(ds**2-ds[:,:1]**2))
    w=w/w.sum(1,keepdims=True)
    return z['qa'][:,0]+(w*(y-acts[:,0])[idx]).sum(1)
```
