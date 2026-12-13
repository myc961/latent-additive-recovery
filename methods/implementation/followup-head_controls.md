# followup/head_controls.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `ff28fc4576ac929e3656ed9d2906386c1eba1606f5d86957ced33f5df292de2a`。

## features · 原文件第 45–55 行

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

## Coordinate · 原文件第 72–85 行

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
        logits=self.mix(torch.cat([self.coord(x),self.gene(idx%2000)],dim=-1))
        return self.out(torch.nn.functional.silu(logits) if MODE.startswith('SiLU') else torch.sin(logits)).flatten()
```

## build · 原文件第 86–92 行

```python
def build(name):
    assert name in NEURAL
    model=Coordinate()
    if name.endswith('_NoGene'):
        nn.init.zeros_(model.gene.weight);model.gene.weight.requires_grad_(False)
    assert sum(a.numel() for a in model.parameters() if a.requires_grad)==(687 if name.endswith('_NoGene') else 12687)
    return model
```

## forward · 原文件第 93–95 行

```python
def forward(name,net,x,act,idx,scale):
    assert name in NEURAL
    return act[:,0]+scale*net(x,idx),None
```

## neural · 原文件第 96–123 行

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
