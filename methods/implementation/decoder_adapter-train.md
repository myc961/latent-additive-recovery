# decoder_adapter/train.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `6c1fd9f4d5a2782e78f3787232fe7acece74892cf2e69a2cbb81b3da4c79748c`。

## Net · 原文件第 4–18 行

```python
class Net(nn.Module):
    def __init__(self,s):
        super().__init__()
        gen=torch.Generator().manual_seed(int(s))
        ranks=torch.tensor([8 if r else 2 for r,b,c in BITS])
        self.register_buffer('mask',(torch.arange(8)[None,:]<ranks[:,None])[:,None,:].to(DT))
        self.register_buffer('rank',ranks.to(DT).view(8,1,1))
        self.register_buffer('bias',torch.tensor([b for r,b,c in BITS],dtype=DT).view(8,1,1))
        self.register_buffer('contrast',torch.tensor([c for r,b,c in BITS],dtype=DT))
        self.A=nn.Parameter(((torch.rand(1,128,8,generator=gen,dtype=DT)*2-1)/(128**.5)).repeat(8,1,1))
        self.B=nn.Parameter(torch.zeros(8,8,2000,dtype=DT))
        self.offset=nn.Parameter(torch.zeros(8,1,2000,dtype=DT))
    def forward(self,h,f):
        projected=torch.matmul(h,self.A*self.mask)
        return f[None]+torch.bmm(projected,self.B)/self.rank+self.bias*self.offset
```

## corr · 原文件第 19–21 行

```python
def corr(p,y):
    a=p-p.mean(-1,keepdim=True);b=y-y.mean(-1,keepdim=True)
    return torch.nn.functional.cosine_similarity(a,b[None],dim=-1,eps=1.e-8).mean(1)
```

## train_loss · 原文件第 22–26 行

```python
def train_loss(net,p,y,D,scale):
    err=p-y[None]
    supervise=err.square().mean((1,2))
    contrast=torch.matmul(D,err).square().mean((1,2))
    return supervise,(supervise+.25*net.contrast*contrast)/scale
```
