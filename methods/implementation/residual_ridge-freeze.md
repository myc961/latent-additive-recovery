# residual_ridge/freeze.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `9296bee04ccfe0ad71f3c06a83293d48efb55eabf3f9c0695b7a7f3c6157c773`。

## weight · 原文件第 75–82 行

```python
def weight(n,var,ids):
    v=ids+[0]
    pool=(var[:,v]*n[:,v,None]).sum(1,keepdims=True)/((n[:,v]-1).sum(1)[:,None,None])
    m=n[:,ids,None]
    s2=(var[:,ids]*m+10*pool)/(m+9)
    q=m/np.maximum(s2,1.e-8)
    q=np.minimum(q,10*np.median(q,axis=1,keepdims=True))
    return (q/q.mean(1,keepdims=True)).transpose(0,2,1) # batch, gene, condition
```

## fit_all · 原文件第 83–101 行

```python
def fit_all(n,var,mu,F,ids,j):
    # Each seed has its own RHS. No cross-seed mean or shared fitted parameter.
    r=(mu[None,:,ids,:]-F[:,:,ids,:]).transpose(1,3,2,0)  # batch, gene, condition, seed
    prec=weight(n,var,ids)
    assert r.shape[:3]==prec.shape
    fits={}
    for mode,grid in MODES.items():
        w=prec if mode not in ('Intercept','Ridge') else np.ones_like(prec)
        if mode in ('Intercept','WeightedIntercept'):
            fits[mode,0.]=((r*w[...,None]).sum(-2)/w.sum(-1)[...,None]).transpose(2,0,1)
            continue
        start=int(mode=='ZeroIntercept')
        X=DESIGN[ids,start:];z=DESIGN[j,start:];D0=np.diag([0.,1.,1.,1.][start:])
        gram=(X.T*w[...,None,:])@X
        rhs=(X.T*w[...,None,:])@r
        for lam in grid:
            coef=np.linalg.solve(gram+lam*D0,rhs)
            fits[mode,lam]=np.einsum('i,bgis->sbg',z,coef)
    return fits
```
