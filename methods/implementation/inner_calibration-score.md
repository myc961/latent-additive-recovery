# inner_calibration/score.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `7d985c2e5d551f080c51bba401f338a2dd20d170aa73220850815f3c229955b6`。

## pair · 原文件第 38–40 行

```python
    def pair(a,b):
        u=a-a.mean();v=b-b.mean()
        return (float((u@v)/np.sqrt((u@u)*(v@v))),float(1-(a-b)@(a-b)/(v@v)))
```
