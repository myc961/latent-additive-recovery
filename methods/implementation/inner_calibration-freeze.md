# inner_calibration/freeze.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `6c6ebe494fc4c2fc107ab537acb676bd95a758b8e82030e56ae137ae0d6144d1`。

## inner · 原文件第 50–58 行

```python
def inner():
    f=read(I/'frozen.json')
    require(f['units']==288 and f['receipt_table']==sha(I/'frozen.csv') and f['lock']==sha(I/'lock.json'),'inner receipt')
    require(set(map(int,f['seeds']))==set(SEEDS),'inner seeds')
    spec=importlib.util.spec_from_file_location('inner_holdout_module',I/'model.py')
    mod=importlib.util.module_from_spec(spec)
    sys.modules[spec.name]=mod
    spec.loader.exec_module(mod)
    return mod.load_base
```

## features · 原文件第 107–114 行

```python
                def features(j,v,excluded):
                    others=[k for k in seen if k!=j];assert len(others)>0
                    use=others if excluded else seen
                    bias=(np.stack([train[k] for k in use],1)-v[:,use]).mean((0,1))
                    pair=np.mean([train[j|k]-train[k] for k in others],axis=0)
                    triple=train[7]-train[7^j]
                    cols=[v[:,j],v[:,j]+bias,pair,triple]+([train[j]] if b=='full' else [])
                    return np.stack(cols,axis=-1)
```
