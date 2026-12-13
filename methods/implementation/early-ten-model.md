# 十模块消融/model.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `d3497fccebebb35019f542d841920fbd31a64d9201bbb12c5eac7d41095a588e`。

## base · 原文件第 31–34 行

```python
def base(nb):
    return LatentAdditive(n_genes=2000,n_perts=3,transform=None,context={'batch_count':nb},evaluation=None,
        n_layers=2,encoder_width=128,decoder_width=128,latent_dim=32,softplus_output=False,
        inject_covariates_encoder=True,inject_covariates_decoder=True,dropout=.1)
```

## Variant · 原文件第 35–52 行

```python
class Variant(nn.Module):
    def __init__(self,nb,method):
        super().__init__()
        assert method in METHODS
        self.net=base(nb)
        self.gain=nn.Parameter(torch.ones(2000)) if method in ('Scale','DeepScale') else None
        self.res=nn.Sequential(nn.Linear(32,64),nn.GELU(),nn.Linear(64,32)) if method in ('Deep','DeepScale') else None
        if self.res is not None:
            nn.init.zeros_(self.res[2].weight);nn.init.zeros_(self.res[2].bias)
        self.register_buffer('sets',((torch.arange(8)[:,None]&torch.tensor([[1,2,4]]))>0).float())
    def forward(self,x,dose,bc,which):
        if self.gain is not None:x=x*self.gain
        z=self.net.gene_encoder(torch.cat([x,bc],1))+self.net.pert_encoder(dose)
        if self.res is not None:z=z+self.res(z)
        return self.net.decoder(torch.cat([z,bc],1),library_size=None)
    def denoise(self,x,bc,hide):
        z=self.net.gene_encoder(torch.cat([x.masked_fill(hide,0.),bc],1))
        return self.net.decoder(torch.cat([z,bc],1),library_size=None)
```
