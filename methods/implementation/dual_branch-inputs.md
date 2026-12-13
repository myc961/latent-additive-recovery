# dual_branch/inputs.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `6d844cabf179b61fcd96fc00bf3d33c6a4fc9b8835e2081bb2e5537d33fd946f`。

## getdata · 原文件第 46–62 行

```python
def getdata(unit):
    b,f=unit.split('__',1);m=manifest['inputs'][unit];d=shared.DA[b]/'data'/f
    assert sha(d/'train.npz')==m['train'] and sha(d/'cells.npz')==m['cells']
    with np.load(d/'train.npz',allow_pickle=False) as z:
        assert not any('test' in k.lower() for k in z.files)
        atoms=list(map(str,z['atoms']));target=str(z['target']);hid=1<<atoms.index(target)
        allowed=[j for j in range(1,8) if (b=='full' or j!=hid)]
        nt=z['n_train'];nv=z['n_val'];nb=len(nt)
        assert nt[:,allowed].min()>0 and nt[:,0].min()>0
        assert (nt[:,hid].sum()==nv[:,hid].sum()==0)==(b=='zero')
        control=z['mu_train'][:,0].astype(float)
        train=z['mu_train'][:,allowed].astype(float)-control[:,None,:]
        valid=nv[:,allowed]>0
        val=(z['mu_val'][:,allowed].astype(float)-control[:,None,:])[valid]
        assert valid.any() and np.isfinite(train).all() and np.isfinite(val).all()
        genes=z['genes'];bs=z['batches']
    return b,f,allowed,nb,train,val,valid,genes,bs,target,hid
```

## data · 原文件第 63–71 行

```python
def data(t,s):
    b,f,allowed,nb,y,v,valid,genes,bs,target,hid=t
    H,F=load_features(s,b,f,genes,bs)
    ctrl=H[:,0,:]
    delta=H[:,allowed,:]-ctrl[:,None,:]
    ss=max(float(np.mean(ctrl**2)**.5),1e-8)
    sd=max(float(np.mean(delta**2)**.5),1e-8)
    pack=(ctrl/ss,delta.reshape(-1,128)/sd,F[:,allowed].reshape(-1,2000),y.reshape(-1,2000),v,(H[:,hid]-ctrl)/sd,F[:,hid])
    return tuple(torch.as_tensor(z,dtype=torch.float64,device=DEVICE) for z in pack)+(torch.as_tensor(np.flatnonzero(valid.flatten()),dtype=torch.long,device=DEVICE),)
```
