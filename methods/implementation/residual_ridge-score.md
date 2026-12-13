# residual_ridge/score.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `6575a13a8bbf5665211ad8ec9b7271ef7b05fb9da86274b5fac260f0a031d54f`。

## metric · 原文件第 19–23 行

```python
def metric(p,t):
    def pair(i):
        x=p[i];y=t[i];a=x-x.mean();b=y-y.mean()
        return float((a@b)/np.sqrt((a@a)*(b@b))),float(1-((x-y)@(x-y))/(b@b))
    return pair(slice(None))+pair(sorted(range(t.size),key=lambda i:abs(t[i]))[-20:])
```

## metrics · 原文件第 24–24 行

```python
def metrics(z):return {k:float(v) for k,v in zip(M,z)}
```
