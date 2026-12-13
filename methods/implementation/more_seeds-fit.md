# more_seeds/fit.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `8600d53ef2b54696be512caf2b49686cc16509d0c924688a6d17afdf4586751d`。

## one · 原文件第 46–63 行

```python
    def one():
        opt.zero_grad(set_to_none=True)
        pred=net(X,DD,BB,WW)
        # Same Gaussian reconstruction loss. Mask only padding in the final minibatch.
        err=net.net.decoder.reconstruction_loss(pred,Y,reduction='none')
        tot=(err*MM).sum()
        loss=tot/MM.sum()
        if method in ('CHAT-GNN_Effect','Effect'):
            # Equal weight per non-empty (batch,subset) in a mini-batch.
            # For a common reference the error in means equals the error in mean effects.
            grouping=((BB[:,:,None]*WW[:,None,1:])*MM[:,None,None]).flatten(1)
            cnt=grouping.sum(0)
            err_mu=(grouping.T@(pred-Y))/cnt.clamp_min(1)[:,None]
            penalty=err_mu.square().sum()/(cnt>0).float().sum().clamp_min(1)
            loss=loss+.20*penalty
        loss.backward()
        opt.step()
        return tot.detach(),loss.detach()*MM.sum()
```
