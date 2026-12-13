# decoder_adapter/inputs.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `0adb29c8d99f6ac53830ef26ba17b05cb08704205d27ac8c3a696d20f972a63a`。

## getdata · 原文件第 43–61 行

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
    edges=[(i,j) for i,k in enumerate(allowed) for j,l in enumerate(allowed) if j>i and (k^l) in {1,2,4}]
    assert len(edges)==(7 if b=='zero' else 9)
    return b,f,allowed,nb,train,val,valid,genes,bs,target,hid,edges
```

## data · 原文件第 62–72 行

```python
def data(t,s):
    b,f,allowed,nb,y,v,valid,genes,bs,target,hid,edges=t
    H,F=load_features(s,b,f,genes,bs)
    xx=H[:,allowed,:].reshape(-1,128)
    ff=F[:,allowed,:].reshape(-1,2000)
    jj=[(i+q*len(allowed),j+q*len(allowed)) for q in range(nb) for i,j in edges]
    a=[xx,ff,y.reshape(-1,2000),v,H[:,hid],F[:,hid]]
    m=[torch.as_tensor(z,dtype=torch.float64,device=DEVICE) for z in a]
    D=np.zeros((len(jj),len(ff)),float)
    for k,(i,j) in enumerate(jj):D[k,i]=1;D[k,j]=-1
    return tuple(m+[torch.as_tensor(np.flatnonzero(valid.flatten()),dtype=torch.long,device=DEVICE),torch.as_tensor(D,device=DEVICE)])
```
