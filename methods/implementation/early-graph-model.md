# 图网络与PMAE消融/model.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `14f7db25693cf09faa8013748660331d386960123b7fa74b9449a3292b1bd6c3`。

## base · 原文件第 31–34 行

```python
def base(nb):
    return LatentAdditive(n_genes=2000,n_perts=3,transform=None,context={'batch_count':nb},evaluation=None,
        n_layers=2,encoder_width=128,decoder_width=128,latent_dim=32,softplus_output=False,
        inject_covariates_encoder=True,inject_covariates_decoder=True,dropout=.1)
```

## ChatLayer · 原文件第 55–66 行

```python
class ChatLayer(nn.Module):
    def __init__(self):
        super().__init__()
        self.aj=nn.Linear(W,W,bias=False)
        self.ai=nn.Linear(W,W,bias=False)
        self.fuse_i=nn.Linear(W,W,bias=False)
        self.fuse_j=nn.Linear(W,W,bias=False)
        self.register_buffer("neighbors",NEIGHBORS)
    def forward(self,x):
        neighbor=x[:,self.neighbors]
        weight=torch.tanh(self.aj(x)[:,self.neighbors]+self.ai(x).unsqueeze(2))
        return self.fuse_i(x)+self.fuse_j((weight*neighbor).mean(2))
```

## Chat · 原文件第 67–77 行

```python
class Chat(nn.Module):
    def __init__(self):
        super().__init__()
        self.input=nn.Linear(NF,W)
        self.layers=nn.ModuleList([ChatLayer(),ChatLayer()])
        self.norms=nn.ModuleList([nn.LayerNorm(W),nn.LayerNorm(W)])
        self.head=nn.Linear(W,32,bias=False)
    def forward(self,x):
        x0=x=F.relu(self.input(x))
        for layer,norm in zip(self.layers,self.norms): x=norm(layer(x)+x0)
        return self.head(x)
```

## PolyLocal · 原文件第 79–98 行

```python
class PolyLocal(nn.Module):
    def __init__(self):
        super().__init__()
        self.hidden=nn.Linear(W,W)
        self.gat=nn.Linear(W,W,bias=False)
        self.left=nn.Linear(W,1,bias=False)
        self.right=nn.Linear(W,1,bias=False)
        self.selflin=nn.Linear(W,W)
        self.beta=nn.Parameter(torch.zeros(W))
        self.norm=nn.LayerNorm(W)
        self.register_buffer("neighbors",NEIGHBORS)
    def forward(self,x):
        value=self.gat(x)
        neighbor=value[:,self.neighbors]
        logits=F.leaky_relu(self.left(value)[:,self.neighbors]+self.right(value).unsqueeze(2),.2)
        agg=(logits.softmax(2)*neighbor).sum(2)
        h=self.hidden(x).relu()
        z=(agg+self.selflin(x)).relu()
        beta=self.beta.sigmoid()
        return (1-beta)*self.norm(h*z)+beta*z
```

## Poly · 原文件第 100–123 行

```python
class Poly(nn.Module):
    def __init__(self):
        super().__init__()
        self.input=nn.Linear(NF,W)
        self.layers=nn.ModuleList([PolyLocal(),PolyLocal()])
        self.ln=nn.LayerNorm(W)
        self.h=nn.Linear(W,W)
        self.key=nn.Linear(W,W)
        self.value=nn.Linear(W,W)
        self.beta=nn.Parameter(torch.zeros(W))
        self.gnorm=nn.LayerNorm(W)
        self.glout=nn.Linear(W,W)
        self.head=nn.Linear(W,32,bias=False)
    def forward(self,x):
        x=self.input(x);local=0.
        for layer in self.layers:
            x=layer(x);local=local+x
        x=self.ln(local)
        # Single-head shared-query/key linear attention, batched independent graphs.
        k=self.key(x).sigmoid()
        value=self.value(x)
        att=(k@(k.transpose(1,2)@value))/(k*k.sum(1,keepdim=True)).sum(-1,keepdim=True).clamp_min(1e-8)
        global_feature=self.gnorm(att)*(self.h(x)+self.beta.sigmoid())
        return self.head(self.glout(global_feature).relu())
```

## Mixer · 原文件第 128–136 行

```python
class Mixer(nn.Module):
    def __init__(self,h,count):
        super().__init__()
        self.n1=nn.LayerNorm(h); self.n2=nn.LayerNorm(h)
        self.mix=nn.Sequential(nn.Linear(count,count*2),nn.GELU(),nn.Linear(count*2,count))
        self.channel=nn.Sequential(nn.Linear(h,h*2),nn.GELU(),nn.Linear(h*2,h))
    def forward(self,x):
        x=x+self.mix(self.n1(x).transpose(1,2)).transpose(1,2)
        return x+self.channel(self.n2(x))
```

## ConditionMixer · 原文件第 139–184 行

```python
class ConditionMixer(nn.Module):
    """Query-specific masked summaries. Buffers store training quantities only."""
    def __init__(self,nb):
        super().__init__()
        h=16
        self.register_buffer('profiles',torch.zeros(nb,7,2000))
        self.register_buffer('prob',torch.zeros(nb,7))
        self.register_buffer('visible',torch.zeros(nb,7,dtype=torch.bool))
        self.register_buffer('not_self',~torch.eye(7,dtype=torch.bool))
        self.token=nn.Linear(2000,h)
        self.pos=nn.Parameter(torch.randn(1,7,h)*.05)
        self.cls=nn.Parameter(torch.zeros(1,1,h))
        self.mask=nn.Parameter(torch.zeros(1,1,h))
        self.enc=nn.Sequential(Mixer(h,8),Mixer(h,8))
        self.to_decoder=nn.Linear(h,h)
        self.decoder=Mixer(h,8)
        self.head=nn.Sequential(nn.LayerNorm(h),nn.Linear(h,32,bias=False))
    @torch.no_grad()
    def configure(self,file):
        with np.load(file) as t:
            counts=t['n_train'][:,1:].astype(float)
            obs=counts>0
            eff=t['mu_train'][:,1:]-t['mu_train'][:,0:1]
            eff=np.where(obs[:,:,None],eff,0)
            # Measured coverage, not missing RNA counts, used as a proxy for conditional support.
            p=counts/np.maximum(counts.max(1,keepdims=True),1)
            prob=np.clip(.5+.05*np.log(np.maximum(1-p,1e-8)/np.maximum(p,1e-8)),.05,.8)
            prob=np.where(obs & (p<1),prob,0)
            assert np.isfinite(eff).all() and obs.sum(1).min()>=2
            self.visible.copy_(torch.from_numpy(obs))
            self.profiles.copy_(torch.from_numpy(eff))
            self.prob.copy_(torch.from_numpy(prob))
    def forward(self):
        nb=self.visible.shape[0]
        keep=self.visible[:,None,:] & self.not_self[None,:,:]
        if self.training:
            tmp=keep & (torch.rand_like(keep,dtype=torch.float32)>=self.prob[:,None,:])
            keep=torch.where(tmp.any(-1,keepdim=True),tmp,keep)
        # No query's own profile enters its representation. A separate mask per query.
        v=(self.token(self.profiles)+self.pos)[:,None,:,:]*keep[:,:,:,None]
        z=self.enc(torch.cat([self.cls.expand(nb*7,-1,-1),v.reshape(nb*7,7,-1)],1))
        z=self.to_decoder(z)
        z=torch.cat([z[:,:1],torch.where(keep.reshape(-1,7,1),z[:,1:],self.mask)+self.pos],1)
        h=self.decoder(z)[:,1:].reshape(nb,7,7,16)
        out=self.head(h.diagonal(dim1=1,dim2=2).transpose(1,2))
        return torch.cat([out[:,:1]*0.,out],dim=1)
```

## Variant · 原文件第 185–214 行

```python
class Variant(nn.Module):
    def __init__(self,nb,method):
        super().__init__()
        assert method in METHODS
        self.net=base(nb)
        self.method=method
        mask=((torch.arange(8)[:,None] & torch.tensor([[1,2,4]]))>0).float()
        self.register_buffer('sets',mask)
        self.register_buffer('features',torch.cat([mask,mask.mean(-1,keepdim=True)],1)[None])
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(4201)
            if method=='Base':self.branch=None
            elif method=='PMAE':
                self.branch=ConditionMixer(nb)
                nn.init.zeros_(self.branch.head[-1].weight)
            else:
                self.branch=ARCH[method]()
                head=self.branch.encoder[-1] if method=='TaylorNet' else self.branch.head
                nn.init.zeros_(head.weight)
    def correction(self,bc,which):
        if self.method=='PMAE':
            bank=self.branch()
            return (bc[:,:,None]*which[:,None,:]).flatten(1)@bank.flatten(0,1)
        z=self.branch(self.features)[0]
        return which@(z-z[:1])
    def forward(self,x,dose,bc,which):
        z=self.net.gene_encoder(torch.cat([x,bc],1))
        u=self.net.pert_encoder(dose)
        if self.branch is not None:u=u+self.correction(bc,which)
        return self.net.decoder(torch.cat([z+u,bc],1),library_size=None)
```
