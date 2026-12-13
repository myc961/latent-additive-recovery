# inner_holdout/fit.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `824a0bffc70ca371eec8754471fa670ec0b2404db495e0cd57d10170e4c42d9d`。

## one · 原文件第 78–87 行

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
