# cell_modes/evaluate.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `f64b70991e8f4c26669aea9a889a9b976e56a93d569efbeafdeb91b6e202a744`。

## measure · 原文件第 13–24 行

```python
def measure(p,t):
    def one(x,y):
        a=x-x.mean();b=y-y.mean()
        pear=(a@b)/np.sqrt((a@a)*(b@b)) if min(a@a,b@b)>1.e-20 else None
        r2=1-((x-y)@(x-y))/(b@b) if b@b>1.e-20 else None
        return (pear,r2)
    ix=sorted(range(2000),key=lambda i:abs(t[i]))[-20:]
    other=one(p,t)+one(p[ix],t[ix])
    val=pub.score(p,t)
    assert [x is None for x in val]==[x is None for x in other]
    gap=max([abs(x-y) for x,y in zip(val,other) if x is not None]+[0.])
    return dict(zip(K,val)),gap
```
