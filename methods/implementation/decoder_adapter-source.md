# decoder_adapter/source.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `67a2b30fc119ab1318ade4a356e8a36a1ed2cdc7783307aad731488fe76f9dff`。

## _controls · 原文件第 117–132 行

```python
def _controls(c,b,f):
    _,_,_,_,_,genes,bc=c._axes(b,f)
    p=c.DA[b]/'data'/f
    with np.load(p/'train.npz',allow_pickle=False) as z:
        sizes=z['n_train'];mu=z['mu_train'][:,0].astype(float)
    with np.load(p/'cells.npz',allow_pickle=False) as z:
        assert set(z.files)=={k+'_'+s for k in ('X','batch','code') for s in ('train','val')}
        code=z['code_train'].astype(int);ba=z['batch_train'].astype(int)
        assert np.array_equal(np.bincount(8*ba+code,minlength=8*len(bc)).reshape(-1,8),sizes)
        idx=np.flatnonzero(code==0)
    raw=_training_rows(p/'cells.npz',idx,len(code))
    controls=[raw[ba[idx]==i] for i in range(len(bc))]
    assert all(len(x)==sizes[i,0]>0 for i,x in enumerate(controls))
    means=np.stack([x.mean(0,dtype=np.float64) for x in controls])
    err=_max(mu,means);assert err<=1.e-10
    return genes,bc,means,controls,err
```
