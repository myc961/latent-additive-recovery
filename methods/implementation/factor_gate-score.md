# factor_gate/score.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `15cc40581a9601634eafd7b516a26c093d15cdbfd0804136b12004771899a3e6`。

## contrast · 原文件第 142–145 行

```python
            def contrast(kind,name,v):
                for j,k in enumerate(MET):
                    y=v[:,j]
                    deltas.append(dict(**context,kind=kind,contrast=name,metric=k,mean=y.mean(),sd=y.std(ddof=1),positive=int(sum(y>0)),negative=int(sum(y<0)),**{'seed_'+str(s):float(y[ix.index(i)]) if i in ix else '' for i,s in enumerate(S)}))
```
