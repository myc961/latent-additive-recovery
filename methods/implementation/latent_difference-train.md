# latent_difference/train.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `ad1690f3c2474c1786a394a4e3d30c248744e6e78c4d94bdad3fb55474e08f6f`。

## examples · 原文件第 11–31 行

```python
def examples(arr,ctx,j,proxy):
    prefix=str(j if proxy else 0)+'_'
    E,F,L,edges=[arr[prefix+k] for k in ('E','F','L','edges')]
    n=ctx['n'].copy()
    if proxy:n[:,j]=0
    K=partners(j,n)
    assert [k for q,k in edges if q==j]==K and len(K)==(2 if proxy else 3)
    idx=[i for i,(q,k) in enumerate(edges) if q==j]
    # Every feature uses the same frozen model as its candidate. Nothing is subtracted
    # across models. Query features do not read the single-target observations.
    x=E[j]-E[0];xn=max(float(np.linalg.norm(x)),1.e-8)
    fj=F[:,j]
    scale=np.maximum(np.sqrt((fj**2).mean(axis=-1,keepdims=True)),1.e-8)
    def row(k):
        d=E[k|j]-E[k]
        return np.stack(np.broadcast_arrays(
            float((d@x)/(max(float(np.linalg.norm(d)),1.e-8)*xn)),float(np.linalg.norm(d-x)/xn),bin(k).count('1')/2.,
            fj/scale,(F[:,k]-F[:,0])/scale,(F[:,j|k]-F[:,k])/scale),axis=-1)
    feat=np.clip(np.stack([row(k) for k in K],axis=1),-8.,8.)
    O=F[:,[j|k for k in K]]-F[:,K]+F[:,0,None]
    return fj,feat,O-fj[:,None],L[:,idx]-fj[:,None]
```

## Gate · 原文件第 50–67 行

```python
class Gate(nn.Module):
    def __init__(self,s):
        super().__init__()
        gen=torch.Generator().manual_seed(int(s))
        x=(torch.rand(1,6,8,generator=gen,dtype=DT)*2.-1.)/math.sqrt(6.)
        self.A=nn.Parameter(x.repeat(4,1,1))
        self.a=nn.Parameter(torch.zeros(4,1,8,dtype=DT))
        self.B=nn.Parameter(torch.zeros(4,8,1,dtype=DT))
        # b is the scalar beta for G=0 and the output bias for G=1.
        self.b=nn.Parameter(torch.zeros(4,1,1,dtype=DT))
        self.register_buffer('learn',torch.tensor([0.,1.,0.,1.],dtype=DT).view(4,1,1))
    def forward(self,x):
        base,feature,o,l=x
        f=feature.reshape(-1,6)
        hidden=torch.nn.functional.silu(torch.matmul(f,self.A)+self.a)
        weights=torch.tanh(self.b+self.learn*torch.bmm(hidden,self.B)).reshape(4,*o.shape)
        updates=(weights*torch.stack([o,o,l,l])).mean(2)
        return base[None]+updates,updates
```

## corr · 原文件第 69–71 行

```python
def corr(p,y):
    a=p-p.mean(-1,keepdim=True);b=y-y.mean(-1,keepdim=True)
    return torch.nn.functional.cosine_similarity(a,b[None],dim=-1,eps=1.e-8).mean(1)
```
