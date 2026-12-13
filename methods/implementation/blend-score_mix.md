# blend/score_mix.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `0f8451dfabc41fe996cad6adf1f3b2b753e5f42625f3bf35dfad8e999e9db595`。

## metric · 原文件第 13–16 行

```python
def metric(a,b):
    ix=sorted(range(len(b)),key=lambda i:abs(b[i]))[-20:]
    def pair(x,y):return [np.corrcoef(x,y)[0,1],1-np.mean((x-y)**2)/np.var(y)]
    return np.array(pair(a,b)+pair(a[ix],b[ix]))
```
