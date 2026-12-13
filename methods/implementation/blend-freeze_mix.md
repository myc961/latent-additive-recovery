# blend/freeze_mix.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `5cc7b6572ca3ffb69c4397681137f5262ce0b7416ff7ed0ff06adf97e20cf7b5`。

## choices · 原文件第 20–21 行

```python
def choices(b):
    return ['F','FB','FBP','FBT','FBPT']+(['S','FBS','FBSPT'] if b=='full' else [])
```

## solve · 原文件第 22–37 行

```python
def solve(gram,u,y2,ix):
    opt=float('inf')
    for k in range(1,len(ix)+1):
        for active in itertools.combinations(ix,k):
            a=list(active)
            m=np.block([[gram[np.ix_(a,a)],np.ones((k,1))],[np.ones((1,k)),np.zeros((1,1))]])
            sol=np.linalg.lstsq(m,np.r_[u[a],1.0],rcond=None)[0][:-1]
            if sol.min()<-1e-10:continue
            v=np.zeros(len(u));v[a]=np.maximum(sol,0)
            v/=v.sum()
            obj=y2-2*u@v+v@gram@v
            if obj<opt:opt=obj;best=v
    grad=gram@best-u
    gap=best@grad-grad[ix].min()
    assert best.min()>=0 and abs(best.sum()-1)<1e-12 and -1.e-12<=gap<1.e-9
    return best,opt,gap
```

## feat · 原文件第 74–79 行

```python
            def feat(j):
                k=[k for k in seen if k!=j];assert k
                pairs=np.mean([train[j|other]-train[other] for other in k],axis=0)
                triple=train[7]-train[7^j]
                cols=[base[:,j],base[:,j]+dbar,pairs,triple]+([train[j]] if b=='full' else [])
                return np.stack(cols,axis=-1)
```
