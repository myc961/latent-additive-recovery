# three_corrections/score.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `ab2c2bfae73abfc571c80c3e845633237175539f016469045743dfdafac87273`。

## check_score · 原文件第 34–40 行

```python
def check_score(v,ref):
    global maxerr
    for z,col in zip(v,K):
        assert (z is None)==(ref[col]=='')
        if z is not None:
            error=abs(z-float(ref[col]));assert error<1.e-12,(col,ref['fold'],error)
            maxerr=max(maxerr,error)
```
