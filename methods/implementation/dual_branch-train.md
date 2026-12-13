# dual_branch/train.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `19f711ed7e523ed43327545f2ab1b9993acb69420f0557d9b99fcffa1cbf0c82`。

## Net · 原文件第 4–32 行

```python
class Net(nn.Module):
    def __init__(self,s):
        super().__init__()
        gen=torch.Generator().manual_seed(int(s))
        flags=torch.tensor(BITS,dtype=DT).T
        self.register_buffer('use_shared',flags[0].view(8,1,1))
        self.register_buffer('use_tanh',flags[1].view(8,1,1).bool())
        self.register_buffer('center',flags[2].view(8,1,1,1))
        def first():
            return nn.Parameter(((torch.rand(1,128,8,generator=gen,dtype=DT)*2-1)/math.sqrt(128)).repeat(8,1,1))
        self.A0=first()
        self.A=first()
        self.B0=nn.Parameter(torch.zeros(8,8,2000,dtype=DT))
        self.B=nn.Parameter(torch.zeros(8,8,2000,dtype=DT))
    def private(self,x):
        t=torch.matmul(x,self.A)
        return torch.bmm(torch.where(self.use_tanh,t.tanh(),t),self.B)/8.
    def forward(self,pack,query=False):
        ctrl,X,F,y,v,h,f0,idx=pack
        n=len(ctrl)
        a=self.use_shared*torch.bmm(torch.matmul(ctrl,self.A0).tanh(),self.B0)/8.
        p=self.private(X).reshape(8,n,-1,2000)
        center=self.center*p.mean(2,keepdim=True)
        dev=p-center
        estimate=(a[:,:,None]+dev).reshape(8,-1,2000)+F[None]
        if not query:return estimate
        # A training-set center is reused at inference, including for a hidden query.
        q=f0[None]+(a+self.private(h)-center.squeeze(2))
        return estimate,q,dev
```

## corr · 原文件第 33–35 行

```python
def corr(p,y):
    a=p-p.mean(-1,keepdim=True);b=y-y.mean(-1,keepdim=True)
    return torch.nn.functional.cosine_similarity(a,b[None],dim=-1,eps=1.e-8).mean(1)
```
