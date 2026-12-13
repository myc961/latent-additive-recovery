# boost/train.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `54dfc18c73cfa0518a0f11678baee805124badce261c76f2b8f68aa857dfed1c`。

## training_inputs · 原文件第 18–38 行

```python
def training_inputs():
    history=[]
    for ix,u in enumerate(UNITS,1):
        guard(True)
        ds=fg.getdata(u)
        b,f,seen,n,nb,c,y,v,hid,genes,batches,single,target=ds
        assert len(genes)==len(set(genes))==2000 and len(batches)==nb
        for s in SEEDS:
            guard(True)
            a,h=fg.shared.sources(s,f,b)
            origin=fg.origin[s,b,f]
            assert origin['training']==fg.manifest['inputs'][u]['train']
            pack0,sign=pack(ds,s)
            history.append(dict(seed=s,unit=u,budget=b,fold=f,target=target,
                   visible_conditions='+'.join(map(str,seen)),n_batches=nb,
                   train=fg.manifest['inputs'][u]['train'],cells=fg.manifest['inputs'][u]['cells'],
                   auxiliary=origin['auxiliary'],receipt=origin['receipt'],
                   base_weight=origin['base_weight'],visible_signature=sign))
        if ix%8==0:log("CHECKED",ix,"/ 48 visible inputs")
    assert len(history)==288
    return history
```
