# 三模块联合消融/model.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `9475ec61f1dc6ae402efba0e48d3a9324130cfe0eec7ce259bb27bb9d5023a57`。

## base · 原文件第 31–34 行

```python
def base(nb):
    return LatentAdditive(n_genes=2000,n_perts=3,transform=None,context={'batch_count':nb},evaluation=None,
        n_layers=2,encoder_width=128,decoder_width=128,latent_dim=32,softplus_output=False,
        inject_covariates_encoder=True,inject_covariates_decoder=True,dropout=.1)
```

## Variant · 原文件第 35–55 行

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
        mask=((torch.arange(8)[:,None] & torch.tensor([[1,2,4]]))>0).float()
        a,b,c=mask.T
        self.register_buffer('sets',mask)
        self.register_buffer('pairs',torch.stack([a*b,a*c,b*c,a*b*c],dim=1))
    def forward(self,x,dose,bc,which):
        # which is one-hot over the 8 possible target subsets, derived from dose ONLY.
        z=self.net.gene_encoder(torch.cat([x,bc],1))
        u=self.net.pert_encoder(dose)
        if self.interact is not None:u=u+self.interact(which @ self.pairs)
        return self.net.decoder(torch.cat([z+u,bc],1),library_size=None)
```
