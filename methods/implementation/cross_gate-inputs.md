# cross_gate/inputs.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `3e60cc583c02ebdd86cf8a193aa4ab9af1c562be06580287f8df61607795e718`。

## getdata · 原文件第 40–61 行

```python
def getdata(unit):
    b,f=unit.split('__',1);m=manifest['inputs'][unit];d=shared.DA[b]/'data'/f
    assert sha(d/'train.npz')==m['train'] and sha(d/'cells.npz')==m['cells']
    with np.load(d/'train.npz') as z:
        atoms=list(map(str,z['atoms']));target=str(z['target']);hid=1<<atoms.index(target)
        seen=[j for j in [1,2,4] if j!=hid or b=='full'];n=z['n_train'];nb=len(n);c=z['mu_train'][:,0].astype(float)
        assert not any('test' in k.lower() for k in z.files)
        assert (n[:,seen+[0,3,5,6,7]]>0).all() and (z['n_val'][:,seen]>0).all()
        assert (n[:,hid].sum()==z['n_val'][:,hid].sum()==0)==(b=='zero')
        y={j:z['mu_train'][:,j].astype(float)-c for j in seen+[3,5,6,7]}
        v={j:z['mu_val'][:,j].astype(float)-c for j in seen}
        genes=z['genes'];bs=z['batches']
        assert n[:,seen].min()>1
    single={}
    if b=='full':
        with np.load(d/'cells.npz') as z:
            x,co,ba=z['X_train'],z['code_train'],z['batch_train']
            for i,j in itertools.product(range(nb),seen):
                q=x[(ba==i)&(co==j)]
                assert len(q)==n[i,j] and abs(q.mean(0,dtype=float)-c[i]-y[j][i]).max()<1e-6
                single[i,j]=q
    return b,f,seen,n,nb,c,y,v,hid,genes,bs,single,target
```

## feat · 原文件第 67–81 行

```python
    def feat(j,direct=None):
        kk=[k for k in seen if k!=j];assert kk
        pool=kk+[3,5,6,7]
        anchor=base[:,j]
        corrected=anchor+np.mean([y[k]-base[:,k] for k in kk],0)
        mean=np.mean([y[k] for k in kk],0)
        pooled=sum(y[k]*n[:,k,None] for k in pool)/n[:,pool].sum(1,keepdims=True)
        pair=np.mean([y[j|k]-y[k] for k in kk],0)
        tri=y[7]-y[7^j]
        fp=np.mean([base[:,j|k]-base[:,k] for k in kk],0)
        ft=base[:,7]-base[:,7^j]
        if b=='zero':
            assert direct is None
            direct=np.zeros_like(mean)
        return np.stack([anchor,corrected,direct,mean,pooled,pair,tri,anchor+pair-fp,anchor+tri-ft],axis=-1)
```

## data · 原文件第 103–110 行

```python
def data(t,s):
    units=[one(t,s,model) for model in PRIMARY]
    # Training and validation labels (including the two half samples) must be identical.
    for i in (1,3):assert all(torch.equal(units[0][i],v[i]) for v in units)
    def pile(i):return torch.stack([u[i] for u in units]).repeat_interleave(4,dim=0)
    q=np.repeat(np.stack([u[-1] for u in units]),4,axis=0)
    assert q.shape==(12,t[4],2000,9)
    return pile(0),units[0][1],pile(2),units[0][3],q
```
