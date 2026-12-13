# cross_calibration/calibrate.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `3ceefc0539c848bc29aaa57575542239efd808c3001b64fb492050ec887b720f`。

## calibrate · 原文件第 74–143 行

```python
def calibrate(verify):
    # Import upstream discovery and math only, never call either upstream writer.
    sys.path[:0]=[str(NB),str(SRC)]
    import source as src
    import freeze as ref
    for key in ('TMP','TEMP','TMPDIR'):os.environ[key]=str(P/'cache')
    assert Path(src.__file__)==SRC/'source.py' and Path(ref.__file__)==NB/'freeze.py'
    assert src.SEEDS==ref.SEEDS==SEEDS and src.DA==ref.DATA==DATA
    assert set(src.MODELS)==set(BACK.values())
    units=read(R/'training_manifest.json')['inputs']
    assert len(units)==48
    old={(t['budget'],t['fold'],int(t['seed']),t['method']):t for t in rows(NB/'weights.csv')}
    assert len(old)==864
    frozen={};fitted=[];meta=[]
    with np.load(NB/'locked.npz',allow_pickle=False) as legacy,np.load(NB/'empirical.npz',allow_pickle=False) as emp:
        for i,(u,rec) in enumerate(sorted(units.items()),1):
            shard=ref.load_visible(u,rec)
            b,f,genes,bs,atoms,target,hid,seen,train,val=shard
            X,Q=ref.empirical(shard)
            assert np.array_equal(Q,emp[u+'__terms'])
            truth=np.stack([train[j] for j in seen],axis=1)
            for s in SEEDS:
                guard(not verify)
                prefix=u+'__'+str(s)+'__'
                core=dict(seed=s,budget=b,fold=f,target=target)
                for bits,model in BACK.items():
                    base=src.load_base(s,b,f,model,genes,bs)
                    item=src._frozen()[str(s),b,f,model]
                    assert item['train_sha']==rec['train'] and item['cells_sha']==rec['cells']
                    assert item['seen']=='+'.join(map(str,seen)) and item['atoms']=='+'.join(atoms)
                    meta.append(dict(ge=bits,**item))
                    bias=(truth-base[:,seen]).mean(axis=(0,1))
                    frozen[prefix+model+'_F']=base[:,hid]
                    frozen[prefix+model+'_bias']=bias
                    if bits=='00':
                        assert np.array_equal(base[:,hid],legacy[prefix+'F'])
                        assert np.array_equal(bias,legacy[prefix+'bias'])
                    prev=float(old[b,f,s,'MPT']['val_mse'])
                    for bit,mode in [('0','FMPT'),('1','FBMPT')]:
                        guard(not verify)
                        method='Cal'+bits+bit
                        parts=ref.branch(mode,b)
                        add=[base[:,seen]];query=[base[:,hid]]
                        if bit=='1':
                            add.append(base[:,seen]+bias);query.append(base[:,hid]+bias)
                        Xm=np.concatenate([np.stack(add,axis=-1),X],axis=-1)
                        Qm=np.concatenate([np.stack(query,axis=-1),Q],axis=-1)
                        if bits=='00':
                            prior=old[b,f,s,mode]
                            assert prior['branch']==parts and prior['target']==target
                            w=np.array([float(prior['w_'+a]) for a in parts])
                            loss=float(prior['val_mse']);gap=float(prior['optimality_gap'])
                            y=legacy[prefix+mode]
                            assert np.array_equal(y,Qm@w) and abs(np.square((Xm@w)-val).mean()-loss)<1e-12
                        else:
                            w,loss,gap=ref.least_squares(Xm,val,verify)
                            y=Qm@w
                        assert loss<=prev+1e-10 and np.isfinite(y).all()
                        prev=loss
                        assert w.min()>=0 and abs(w.sum()-1.)<1e-12 and abs(gap)<1e-9
                        frozen[prefix+method]=y
                        desc=ref.result_info(mode,b,w,loss,gap)
                        desc['method']=method
                        status='no_backbone/'+mode if bits=='00' else 'validation simplex'
                        fitted.append(dict(**core,backbone=model,origin=status,**desc))
            if i%12==0:print(now(),i,'/ 48',flush=True)
    assert len(meta)==1152 and len(fitted)==2304 and len(frozen)==4608
    assert sum(x['origin']=='validation simplex' for x in fitted)==1728
    return {'inputs.csv':emit('inputs.csv',meta,verify),'weights.csv':emit('weights.csv',fitted,verify),
            'locked.npz':archive('locked.npz',frozen,verify)}
```
