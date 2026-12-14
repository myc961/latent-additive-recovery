# P、R、S 的训练实现节选

[设计与实测结果](README.md) · [其他配置的实现](../implementation/README.md)

以下片段按原训练脚本的行号摘录。完整脚本的 SHA-256 为 `36ab482652067e472b1e16b3b59871c119d2f06bcbcfa5b2568fce1c4ed021ee`，与本轮训练输入记录一致。片段依赖原运行环境、已冻结的特征和数据加载函数，不能单独运行。

训练脚本中的 `vis` 是可见单靶，`hid` 是本次还原目标。条件编码 1、2、4 分别代表 A、B、C，3、5、6、7 代表 AB、AC、BC、ABC。K 是种子数，M 是七种独立配置的数量。

## 模块开关与早停设置 · 第 29–32 行

```python
SEEDS=[1905,1906,1907,42,314,2718]
METHODS=['P','R','S','PR','PS','RS','PRS']
M,K=len(METHODS),len(SEEDS)
EPOCHS,PAT,REL=120,20,.001
```

## 可见条件、训练特征与代理监督 · 第 99–141 行

```python
def pack(t):
    vis,hid,genes,bs,n,y,v,var,H,F=t
    # 3 queries in fixed order, including the out-of-sample query for inference only.
    # Features for each query depend solely on training conditions, never its observed singleton.
    singles=[1,2,4]; s=max(np.mean(y[:,[3,5,6,7]]**2)**.5,1.e-6)
    idx=np.array([singles.index(j) for j in vis])
    yy=y[:,vis].transpose(1,0,2); vv=v[:,vis].transpose(1,0,2)
    features=[];rr=[];dx=[];md=[];labels=[]
    for j in singles:
        ks=[k for k in vis if k!=j]+[7^j]
        assert len(ks) in (2,3) and all(not (k&j) and np.all(n[:,k]>0) and np.all(n[:,k|j]>0) for k in ks)
        group=[j|k for k in ks]
        l=y[:,group];r=y[:,ks];dif=l-r
        # For each endpoint compare its correct subtraction with all other plausible subtrahends.
        other=(r.sum(1,keepdims=True)-r)/(len(ks)-1)
        off=l-other
        negsq=np.stack([np.mean([(l[:,i]-r[:,z])**2 for z in range(len(ks)) if z!=i],axis=0) for i in range(len(ks))],axis=1)
        est=F[:,:,j];fr=F[:,:,group]-F[:,:,ks]
        dev=dif[None]-est[:,:,None]
        se=np.sqrt(np.maximum(0,var[:,group]/n[:,group,None]+var[:,ks]/n[:,ks,None]))
        # The zero regime may have singleton counts for some pair/triple means.
        # If sample variance is unavailable use training control variance solely for that uncertainty covariate.
        fallback=np.maximum(var[:,0,None],0)
        se=np.where(np.isfinite(se),se,np.sqrt(fallback*(1/n[:,group,None]+1/n[:,ks,None])))
        typ=np.array([float(k.bit_count()==2) if hasattr(k,'bit_count') else float(k in (3,5,6)) for k in ks])[None,:,None]
        def fstack(*args):return np.stack(np.broadcast_arrays(*args),-1).clip(-7,7)
        xx=fstack(l[None]/s,r[None]/s,dev/s,(dif[None]-fr)/s,(off[None]-est[:,:,None])/s,
                  (negsq-dif**2)[None]/s**2,typ[None],np.log1p(se[None]/s))
        features.append(np.pad(xx,[(0,0),(0,0),(0,3-len(ks)),(0,0),(0,0)]))
        dx.append(np.pad(dev/len(ks),[(0,0),(0,0),(0,3-len(ks)),(0,0)]))
        d=dif.mean(1);sd=dif.std(1)
        nlog=np.log1p(np.min(np.minimum(n[:,group],n[:,ks]),axis=1)[:,None])/5
        rr.append(fstack(np.abs(est)/s,np.abs(d[None])/s,abs(d[None]-est)/s,sd[None]/s,
                         np.sqrt((se**2).sum(1))[None]/len(ks)/s, nlog[None],
                         np.abs((dif-fr).mean(2))/s,(np.sign(dif).mean(1)**2)[None]))
        md.append(d[None]-est)
        if j in vis:labels.append((np.abs(d[None]-y[None,:,j]) < np.abs(est-y[None,:,j])).astype(float))
    ctrl=H[:,:,0]
    h=(H[:,:,singles]-ctrl[:,:,None]).transpose(0,2,1,3)
    h=h/np.maximum(np.mean(h*h,axis=(1,2,3),keepdims=True)**.5,1.e-8)
    x=[np.stack(features,1), np.stack(dx,1),np.stack(rr,1),np.stack(md,1),ctrl/rms(ctrl),h,
       F[:,:,singles].transpose(0,2,1,3),yy,vv,np.stack(labels,1)]
    return tuple(tensor(a) for a in x)+(torch.tensor(idx,device=device),singles.index(hid),float(max(np.mean(yy**2),1.e-9)))
```

## 分支、校正量和损失函数 · 第 143–182 行

```python
# The leading dimensions index independent factorial fits and independent seeds.
class Heads(nn.Module):
    def __init__(self):
        super().__init__()
        self.w=nn.ParameterDict()
        gen=[torch.Generator().manual_seed(seed) for seed in SEEDS]
        def par(k,a,b,zero=False):
            v=torch.stack([(torch.zeros(a,b) if zero else (torch.rand(a,b,generator=g)*2-1)/math.sqrt(a)) for g in gen])
            self.w[k]=nn.Parameter(v[None].repeat(M,1,1,1))
        for k in 'pr':
            par(k+'in',8,6);par(k+'b',1,6,True);par(k+'out',6,1,True);par(k+'c',1,1,True)
        par('rgain',1,1,True)
        for k in ('sc','sd'):
            par(k+'in',128,8);par(k+'out',8,2000,True)
        self.register_buffer('active',torch.tensor([[float(a in m) for a in 'PRS'] for m in METHODS]))
    def forward(self,z):
        xp,dp,xr,dr,ctrl,h,F,y,v,labels,idx,q,scale=z
        def mlp(k,x):
            a=x.reshape(1,K,-1,8)
            u=fn.silu(torch.matmul(a,self.w[k+'in'])+self.w[k+'b'])
            return (torch.matmul(u,self.w[k+'out'])+self.w[k+'c']).reshape(M,*x.shape[:-1])
        def private(k,x):
            a=torch.matmul(x.reshape(1,K,-1,128),self.w[k+'in'])
            return (torch.matmul(torch.tanh(a),self.w[k+'out'])/8).reshape(M,*x.shape[:-1],2000)
        pair=(torch.tanh(mlp('p',xp))*dp[None]).sum(4)
        logit=mlp('r',xr)
        rel=self.w['rgain'].tanh().unsqueeze(-1)*logit.sigmoid()*dr[None]
        a=private('sc',ctrl)
        t=private('sd',h)
        spec=a[:,:,None]+t-t.mean(2,keepdim=True)
        p,r,s=self.active.T[:,:,None,None,None,None]
        return p*pair+r*rel+s*spec,logit
def losses(net,z):
    *_,F,y,v,lab,idx,q,scale=z
    delta,logit=net(z);pred=(F[None]+delta).index_select(2,idx)
    tr=(pred-y).square().mean((2,3,4))
    va=(pred.detach()-v).square().mean((2,3,4))
    bce=fn.binary_cross_entropy_with_logits(logit.index_select(2,idx),lab[None].expand(M,-1,-1,-1,-1),reduction='none').mean((2,3,4))
    obj=tr/scale+.05*net.active[:,1,None]*bce
    return tr,va,obj,delta
```

## 联合优化与独立选点 · 第 185–213 行

```python
def fit(unit,t):
    z=pack(t)
    net=Heads().to(device)
    opt=torch.optim.Adam([dict(params=[p for k,p in net.w.items() if k[0]!='s'],lr=.012),
                          dict(params=[p for k,p in net.w.items() if k[0]=='s'],lr=.002)],foreach=True)
    best=np.full((M,K),np.inf); major=best.copy();ep=np.zeros((M,K),dtype=int);last=ep.copy()
    act=np.ones_like(ep,dtype=bool);end=ep.copy()
    state={k:v.detach().clone() for k,v in net.w.items()}
    rec=[]
    for step in range(EPOCHS+1):
        if step%10==0:stopcheck()
        tr,va,obj,delta=losses(net,z)
        lines=torch.stack([tr.detach(),va,obj.detach()],2).cpu().numpy().copy()
        if step==0:assert not delta.detach().abs().max().item()
        assert np.isfinite(lines).all(),(unit,step)
        rec.append(lines)
        vm=lines[:,:,1];better=act&(vm<best)
        if better.any():
            mask=torch.as_tensor(better,device=device)[:,:,None,None]
            for name,p in net.w.items():state[name]=torch.where(mask,p.detach(),state[name])
            ep[better]=step;best[better]=vm[better]
        improvement=act&(vm<major*(1-REL))
        major[improvement]=vm[improvement];last[improvement]=step
        end[act]=step
        act &= (step-last<PAT)
        if not act.any() or step==EPOCHS:break
        opt.zero_grad(set_to_none=True)
        (obj*torch.as_tensor(act,device=device)).sum().backward()
        opt.step()
```
