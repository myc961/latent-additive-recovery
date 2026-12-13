# factor_gate/inputs.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `9349e0a53bedc979fa0882e8f9192fd28251564cd10942deef987b17d978c416`。

## getdata · 原文件第 38–59 行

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

## data · 原文件第 60–102 行

```python
def data(t,s):
    b,f,seen,n,nb,c,y,v,hid,genes,bs,single,target=t
    a,h=shared.sources(s,f,b)
    z=origin[s,b,f]
    assert sha(a)==z['auxiliary'] and sha(h)==z['receipt'] and z['target']==target
    with np.load(a) as aux:
        assert np.array_equal(aux['genes'],genes) and np.array_equal(aux['batches'],bs)
        base=aux['base'].astype(float)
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
    tr=[];ty=[];va=[];vy=[];rng=np.random.default_rng(s)
    for j in seen:
        if b=='full':
            cuts=[[],[]]
            for i in range(nb):
                q=single[i,j];perm=rng.permutation(len(q))
                halves=np.array_split(perm,2)
                assert not set(halves[0])&set(halves[1])
                for k in (0,1):cuts[k].append(q[halves[k]].mean(0,dtype=float)-c[i])
            for k in (0,1):
                tr.append(feat(j,np.stack(cuts[k])).mean(0))
                ty.append(np.stack(cuts[1-k]).mean(0))
        else:
            tr.append(feat(j).mean(0));ty.append(y[j].mean(0))
        va.append(feat(j,y[j] if b=='full' else None).mean(0))
        vy.append(v[j].mean(0))
    q=feat(hid,y[hid] if b=='full' else None)
    matrices=[torch.tensor(np.stack(p),dtype=torch.float32) for p in [tr,ty,va,vy]]
    assert all(torch.isfinite(x).all() for x in matrices) and np.isfinite(q).all()
    return (*matrices,q)
```
