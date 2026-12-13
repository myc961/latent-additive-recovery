# cross_gate/train.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `e71275473b3a609616a1cbc17ec7f006f78388ac33e51670e99538a156085d16`。

## Net · 原文件第 3–26 行

```python
class Net(nn.Module):
    def __init__(self,full,s):
        super().__init__()
        w=torch.tensor([[1,1,int(full),1,1,1,1,1,1] for d,m,n,c in BITS],dtype=torch.float)
        self.register_buffer('mask',w)
        self.register_buffer('nonlin',torch.tensor([n for d,m,n,c in BITS]).float().view(12,1,1))
        self.register_buffer('corr',torch.tensor([c for d,m,n,c in BITS]).float())
        init=torch.zeros_like(w);init[:,0]=(w.sum(1)-1).log()
        self.register_buffer('prior',init)
        gen=torch.Generator().manual_seed(s)
        self.input=nn.Parameter((torch.randn(1,18,12,generator=gen)*.18).repeat(12,1,1))
        self.b1=nn.Parameter(torch.zeros(12,1,12))
        self.output=nn.Parameter(torch.zeros(12,12,9))
        self.logit=nn.Parameter(torch.zeros(12,1,9))
    def forward(self,x,scale):
        # Gate is applied to averages for validation. It is then shared across captures per gene.
        assert x.ndim==4 and len(x)==12
        u=x.reshape(12,-1,9)
        v=torch.cat((u/scale,(u-u[:,:,:1]).abs()/scale),2).clamp(-8,8)
        v=v*self.mask[:,None,:].repeat(1,1,2)
        z=torch.nn.functional.silu(torch.bmm(v,self.input)+self.b1)
        logits=self.prior[:,None,:]+self.logit+self.nonlin*torch.bmm(z,self.output)
        p=logits.masked_fill(self.mask[:,None,:]==0,-torch.inf).softmax(-1)
        return (p*u).sum(-1).reshape(12,-1,2000),p
```

## cost · 原文件第 27–31 行

```python
def cost(net,p,y,scale):
    mse=(p-y).square().mean((1,2))
    a=p-p.mean(2,keepdim=True);b=y-y.mean(1,keepdim=True)
    r=torch.nn.functional.cosine_similarity(a,b[None],dim=2,eps=1.e-8).mean(1)
    return mse, mse/(scale**2)+.2*net.corr*(1-r),r
```
