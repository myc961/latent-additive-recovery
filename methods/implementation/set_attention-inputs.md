# set_attention/inputs.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `13d870ca6b17310484c22488c948b06ba59473544ab19a494d07806096541903`。

## getdata · 原文件第 42–69 行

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
        std={}
        for k in seen+[3,5,6,7]:
            a=z['var_train'][:,k].astype(float)
            assert np.isfinite(a).all() and a.min()>=-1.e-7
            std[k]=np.sqrt(np.maximum(a,0)/np.maximum(n[:,k,None]-1,1))
            std[k][n[:,k]==1]=0
    single={}
    if b=='full':
        with np.load(d/'cells.npz') as z:
            x,co,ba=z['X_train'],z['code_train'],z['batch_train']
            for i,j in itertools.product(range(nb),seen):
                q=x[(ba==i)&(co==j)]
                assert len(q)==n[i,j] and abs(q.mean(0,dtype=float)-c[i]-y[j][i]).max()<1e-6
                single[i,j]=q
    return b,f,seen,n,nb,c,y,v,hid,genes,bs,single,target,std
```

## data · 原文件第 70–119 行

```python
def data(t,s):
    b,f,seen,n,nb,c,y,v,hid,genes,bs,single,target,std=t
    a,h=shared.sources(s,f,b)
    z=origin[s,b,f]
    assert sha(a)==z['auxiliary'] and sha(h)==z['receipt'] and z['target']==target
    with np.load(a) as aux:
        assert np.array_equal(aux['genes'],genes) and np.array_equal(aux['batches'],bs)
        base=aux['base'].astype(float)
    def features(j,part=None):
        group=([k for k in seen if k!=j] if b=='zero' else seen)+[3,5,6,7]
        blocks=[]
        for k in group:
            if j==k and part is not None:
                obs,err,nc=part
            else:obs,err,nc=y[k],std[k],n[:,k]
            assert nc.shape==(nb,) and err.shape==obs.shape==(nb,2000)
            x=np.empty((2000,9),dtype=np.float32)
            x[:,0]=obs.mean(0);x[:,1]=base[:,k].mean(0);x[:,2]=(obs-base[:,k]).mean(0)
            x[:,3]=base[:,j].mean(0)
            x[:,4]=bin(k).count('1')/3
            x[:,5]=float(bool(k&j));x[:,6]=float(j==k)
            x[:,7]=np.log1p(nc.astype(float)).mean()/10
            x[:,8]=err.mean(0)
            blocks.append(x)
        if b=='zero':assert hid not in group and j not in group
        return np.stack(blocks,1)
    tr=[];ty=[];va=[];vy=[];rng=np.random.default_rng(s)
    for j in seen:
        if b=='full':
            halves=[[],[]]
            for i in range(nb):
                q=single[i,j]
                a0,a1=np.array_split(rng.permutation(len(q)),2)
                assert not np.intersect1d(a0,a1).size
                for side,idx in enumerate([a0,a1]):
                    sub=q[idx]
                    obs=sub.mean(0,dtype=float)-c[i]
                    err=np.zeros(2000) if len(sub)==1 else sub.std(0,ddof=1,dtype=float)/np.sqrt(len(sub))
                    halves[side].append((obs,err,len(sub)))
            splits=[tuple(np.stack(col) for col in zip(*half)) for half in halves]
            for side in (0,1):
                tr.append(features(j,splits[side]));ty.append(splits[1-side][0].mean(0))
        else:
            tr.append(features(j));ty.append(y[j].mean(0))
        va.append(features(j));vy.append(v[j].mean(0))
    q=features(hid)[None]
    matrices=[torch.tensor(np.stack(p),dtype=torch.float32,device=DEVICE) for p in [tr,ty,va,vy]]
    assert all(torch.isfinite(x).all() for x in matrices) and np.isfinite(q).all()
    assert tr[0].shape==(2000,7 if b=='full' else 5,9) and q.shape==(1,2000,7 if b=='full' else 6,9)
    return (*matrices,q,base[:,hid].copy())
```
