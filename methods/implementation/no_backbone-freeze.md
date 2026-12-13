# no_backbone/freeze.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `6b9118049f96fbd78d0e8da1124f60e5f3d9261492f95799669e92f82c634cfc`。

## empirical · 原文件第 82–94 行

```python
def empirical(t):
    """Empirical branch has no model object, weights, seed or access to the batch cache."""
    b,f,genes,batches,atoms,target,hid,seen,train,val=t
    def features(j):
        kk=[v for v in seen if v!=j]
        assert kk and j not in kk
        avg=np.mean([train[k] for k in kk+[3,5,6,7]],axis=0)
        pair=np.mean([train[j|k]-train[k] for k in kk],axis=0)
        triple=train[7]-train[7^j]
        cols=[avg,pair,triple]
        if b=='full':cols.append(train[j])
        return np.stack(cols,axis=-1)
    return np.stack([features(j) for j in seen],axis=1),features(hid)
```

## least_squares · 原文件第 96–123 行

```python
def least_squares(x,y,verify):
    """Solve each active face by eliminating its first coordinate. Validate the whole simplex."""
    guard(not verify)
    p=x.shape[-1];x=x.reshape(-1,p);y=y.ravel()
    assert len(x)==len(y) and 3<=p<=6 and np.isfinite(x).all()
    G=x.T@x/len(x);u=x.T@y/len(x)
    best=math.inf
    for size in range(1,p+1):
        for indices in itertools.combinations(range(p),size):
            r=indices[0]
            w=np.zeros(p)
            if size>1:
                j=np.array(indices[1:])
                g=G[np.ix_(j,j)]-G[j,r,None]-G[r,j][None,:]+G[r,r]
                rhs=u[j]-u[r]-G[j,r]+G[r,r]
                w[j]=np.linalg.lstsq(g,rhs,rcond=None)[0]
            w[r]=1.-w.sum()
            if w.min() < -1e-11:continue
            w=np.maximum(w,0.);w=w/w.sum()
            risk=w@G@w-2*w@u
            if risk<best:best=risk;opt=w.copy()
    residual=x@opt-y
    mse=float(residual@residual/len(x))
    grad=x.T@residual/len(x)
    gap=float(grad@opt-grad.min())
    assert abs(best+y@y/len(x)-mse)<1e-10 and -1e-12<=gap<1e-9
    assert opt.min()>=0 and abs(opt.sum()-1.)<1e-12
    return opt,mse,gap
```

## branch · 原文件第 125–125 行

```python
def branch(mode,b):return mode+('S' if b=='full' else '')
```

## add_models · 原文件第 145–203 行

```python
def add_models(units,verify):
    # The separate MPT calculation and its file hashes must already exist.
    sys.path.insert(0,str(R/'blend'))
    import freeze_mix as old
    assert old.R==R and old.DA==DATA and sha(Path(old.__file__))==REFCODE
    assert tuple(old.S['original']+old.S['added'])==SEEDS
    oldmeta={}
    for tag in ('original','added'):
        d=R/'blend'/tag
        frozen=read(d/'freeze.json')
        assert frozen['fit']==REFCODE and frozen['files']['inputs.csv']==sha(d/'inputs.csv')
        for r in rows(d/'inputs.csv'):oldmeta[int(r['seed']),r['budget'],r['fold']]=r
    assert len(oldmeta)==288
    fixed={(r['budget'],r['fold']):r for r in rows(P/'empirical.csv')}
    fitted=[];meta=[];out={}
    with np.load(P/'empirical.npz',allow_pickle=False) as bank:
        for num,(u,rec) in enumerate(sorted(units.items()),1):
            t=load_visible(u,rec);b,f,genes,bs,atoms,target,hid,seen,train,val=t
            for s in SEEDS:
                guard(not verify)
                # Exact seed-invariance check before opening this seed's model file.
                X,Q=empirical(t)
                w,e,gap=least_squares(X,val,verify)
                inspect=result_info('MPT',b,w,e,gap)
                assert all(fixed[b,f][k]==str(v) for k,v in inspect.items())
                assert np.array_equal(Q,bank[u+'__terms']) and np.array_equal(Q@w,bank[u+'__MPT'])
                core=dict(seed=s,budget=b,fold=f,target=target)
                fitted.append(dict(**core,**inspect))
                aux,h=old.sources(s,f,b);r=oldmeta[s,b,f]
                assert sha(aux)==r['auxiliary'] and sha(h)==r['receipt']
                receipt=read(h)
                assert receipt['train_sha']==rec['train'] and receipt['cells_sha']==rec['cells']
                assert receipt['seen']==seen and receipt['seed']==s and receipt['fold']==f and receipt['budget']==b
                assert receipt['aux_sha']==r['auxiliary'] and receipt['weight_sha']==r['base_weight']
                with np.load(aux,allow_pickle=False) as z:
                    assert np.array_equal(z['genes'],genes) and np.array_equal(z['batches'],bs)
                    base=z['base'].astype(float)
                bias=(np.stack([train[j] for j in seen],axis=1)-base[:,seen]).mean(axis=(0,1))
                prefix=u+'__'+str(s)+'__'
                out[prefix+'F']=base[:,hid];out[prefix+'bias']=bias
                for mode in ARMS[1:]:
                    A=base[:,seen]
                    add=[A] if mode=='FMPT' else [A,A+bias]
                    query=[base[:,hid]] if mode=='FMPT' else [base[:,hid],base[:,hid]+bias]
                    Xm=np.concatenate([np.stack(add,axis=-1),X],axis=-1)
                    Qm=np.concatenate([np.stack(query,axis=-1),Q],axis=-1)
                    w2,loss,gap2=least_squares(Xm,val,verify)
                    assert loss<=e+1e-10
                    e=loss
                    fitted.append(dict(**core,**result_info(mode,b,w2,loss,gap2)))
                    out[prefix+mode]=Qm@w2
                meta.append(dict(**core,atoms='+'.join(atoms),training=rec['train'],auxiliary=r['auxiliary'],
                          receipt=r['receipt'],base_weight=r['base_weight'],batches=len(bs),
                          observed='+'.join(atoms[j.bit_length()-1] for j in seen),
                          validation_pairs_per_target=len(seen)-1,query_pairs=2,no_model_exact=1))
            if num%12==0:print(now(),num,'of 48 folds',flush=True)
    assert len(fitted)==864 and len(meta)==288 and len(out)==1152
    return {'inputs.csv':emit('inputs.csv',meta,verify),'weights.csv':emit('weights.csv',fitted,verify),
            'locked.npz':archive('locked.npz',out,verify)}
```
