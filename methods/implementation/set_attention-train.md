# set_attention/train.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `02b7f93b3fc9113dc6159664ce911e790ff2be9b3ebe2bcc60b548dfa6e53b8f`。

## Net · 原文件第 3–27 行

```python
class Net(nn.Module):
    def __init__(self,s):
        super().__init__()
        gen=torch.Generator().manual_seed(int(s))
        self.register_buffer('mask',torch.tensor([[1,1,1,1,p,p,p,u,u] for p,u,a in BITS],dtype=torch.float32)[:,None,None,:])
        self.register_buffer('attention',torch.tensor([a for p,u,a in BITS],dtype=torch.float32)[:,None,None])
        self.enc=nn.Parameter((torch.randn(1,9,12,generator=gen)*.20).repeat(8,1,1))
        self.bias=nn.Parameter(torch.zeros(8,1,12))
        self.query=nn.Parameter((torch.randn(1,2,12,generator=gen)*.20).repeat(8,1,1))
        self.out=nn.Parameter(torch.zeros(8,12,1))
        self.intercept=nn.Parameter(torch.zeros(8,1,1))
    def forward(self,x,scale):
        n,g,k,f=x.shape
        raw=x.reshape(-1,k,9)
        orig=raw[:,0,3]
        h=torch.cat([(raw[:,:,:4]/scale).clamp(-8,8),raw[:,:,4:8],(raw[:,:,8:9]/scale).clamp(0,8)],-1)
        tokens=(self.mask*h[None]).reshape(8,-1,9)
        keys=torch.nn.functional.silu(torch.bmm(tokens,self.enc)+self.bias).reshape(8,-1,k,12)
        seeds=torch.stack((h[:,0,3],torch.ones_like(orig)),1)
        q=torch.bmm(seeds[None].expand(8,-1,-1),self.query)
        logit=(keys*q[:,:,None,:]).sum(-1)*(12**-.5)
        w=torch.softmax(logit*self.attention,-1)
        hidden=(keys*w[:,:,:,None]).sum(2)
        adjustment=(torch.bmm(hidden,self.out)+self.intercept).squeeze(-1)*scale
        return (orig[None]+adjustment).reshape(8,n,g),w,adjustment
```

## cost · 原文件第 28–32 行

```python
def cost(p,y,scale):
    mse=(p-y).square().mean((1,2))
    a=p-p.mean(2,keepdim=True);b=y-y.mean(1,keepdim=True)
    r=torch.nn.functional.cosine_similarity(a,b[None],dim=2,eps=1.e-8).mean(1)
    return mse,mse/(scale**2),r
```
