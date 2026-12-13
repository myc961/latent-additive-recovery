# paired_anchor/freeze.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `5a610b6a62a6ba20dc4f9c39e8e6de6db8082049f2f3dfc459329e21493a3676`。

## alpha · 原文件第 27–28 行

```python
def alpha(num,den):
    return float(np.clip(num/den,0,1)) if den>1e-20 else 0.
```
