# 六组消融/model.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `5446c87baf9a7c6b04aa38b4b02e3a2267989d590bcd918d653f7403f3eddd43`。

## base · 原文件第 31–34 行

```python
def base(nb):
    return LatentAdditive(n_genes=2000,n_perts=3,transform=None,context={'batch_count':nb},evaluation=None,
        n_layers=2,encoder_width=128,decoder_width=128,latent_dim=32,softplus_output=False,
        inject_covariates_encoder=True,inject_covariates_decoder=True,dropout=.1)
```

## GateSet · 原文件第 35–50 行

```python
class GateSet(nn.Module):
    """Self attention on the active set, then sigmoid gated, masked mean. No position."""
    def __init__(self):
        super().__init__()
        self.tokens=nn.Parameter(torch.randn(3,16)*.25)
        self.qkv=nn.Linear(16,48,bias=False)
        self.gate=nn.Linear(16,16)
        self.out=nn.Linear(16,32,bias=False)
        nn.init.normal_(self.out.weight,std=.025)
    def forward(self,mask):
        q,k,v=self.qkv(self.tokens).chunk(3,-1)
        logits=(q @ k.T)*.25
        # Use finite mask for empty sets. Pooling then maps the empty set to 0.
        attn=(logits[None,:,:]+(mask[:,None,:]-1)*1e4).softmax(-1)
        pooled=((attn@v)*self.gate(self.tokens).sigmoid()[None,:,:]*mask[:,:,None]).sum(1)
        return self.out(pooled/mask.sum(1,keepdim=True).clamp_min(1))
```

## Variant · 原文件第 51–80 行

```python
class Variant(nn.Module):
    def __init__(self,nb,method):
        super().__init__()
        r,g,f=METHODS[method]
        self.net=base(nb)
        # Fixed per-module initialization so shared branches start identically.
        with torch.random.fork_rng(devices=[]):
            gen=torch.random.default_generator
            gen.manual_seed(4201)
            self.interact=nn.Linear(4,32,bias=False) if r else None
            if r:nn.init.zeros_(self.interact.weight)
            gen.manual_seed(4202)
            self.gateset=GateSet() if g else None
            gen.manual_seed(4203)
            self.affine=nn.Linear(3,64,bias=False) if f else None
            if f:nn.init.zeros_(self.affine.weight)
        mask=((torch.arange(8)[:,None] & torch.tensor([[1,2,4]]))>0).float()
        a,b,c=mask.T
        self.register_buffer('sets',mask)
        self.register_buffer('pairs',torch.stack([a*b,a*c,b*c,a*b*c],dim=1))
    def forward(self,x,dose,bc,which):
        # which is one-hot over the 8 possible target subsets, derived from dose ONLY.
        z=self.net.gene_encoder(torch.cat([x,bc],1))
        u=self.net.pert_encoder(dose)
        if self.interact is not None:u=u+self.interact(which @ self.pairs)
        if self.gateset is not None:u=u+which @ self.gateset(self.sets)
        if self.affine is not None:
            scale,shift=self.affine(dose).chunk(2,1)
            z=z*(1+scale.tanh())+shift
        return self.net.decoder(torch.cat([z+u,bc],1),library_size=None)
```
