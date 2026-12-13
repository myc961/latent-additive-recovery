# 图网络与PMAE消融/fit.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `ba34985608d48e12a09b3dc792f6de480e93d0104fed135978202f3b837a3aa8`。

## one · 原文件第 48–57 行

```python
    def one():
        opt.zero_grad(set_to_none=True)
        pred=net(X,DD,BB,WW)
        # Same Gaussian reconstruction loss. Mask only padding in the final minibatch.
        err=net.net.decoder.reconstruction_loss(pred,Y,reduction='none')
        tot=(err*MM).sum()
        loss=tot/MM.sum()
        loss.backward()
        opt.step()
        return tot.detach(),loss.detach()*MM.sum()
```
