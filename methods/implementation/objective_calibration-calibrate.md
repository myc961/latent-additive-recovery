# objective_calibration/calibrate.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `f38136cfd5c08be54f7192dea686ead8437555046cfcf8474abd49f52bd8a260`。

## calibrate · 原文件第 75–178 行

```python
def calibrate(verify):
    sys.path[:0]=[str(NB),str(SRC)]
    import freeze as ref
    import freeze_mix as old
    for key in ('TMP','TEMP','TMPDIR'):os.environ[key]=str(P)
    assert Path(ref.__file__)==NB/'freeze.py' and ref.SEEDS==SEEDS and ref.DATA==DATA
    assert Path(old.__file__)==SRC/'freeze_mix.py' and old.R==R
    units=read(R/'training_manifest.json')['inputs']
    def idx(row):return (int(row['seed']),row['budget'],row['fold'])
    sources={idx(r):r for r in rows(NB/'inputs.csv')}
    prior={(*idx(r),r['method']):r for r in rows(NB/'weights.csv')}
    assert len(units)==48 and len(sources)==288 and len(prior)==864
    frozen={};fitted=[];meta=[];details=[]
    with np.load(NB/'locked.npz',allow_pickle=False) as legacy,np.load(NB/'empirical.npz',allow_pickle=False) as emp:
        for i,(u,rec) in enumerate(sorted(units.items()),1):
            shard=ref.load_visible(u,rec)
            b,f,genes,bs,atoms,target,hid,seen,train,val=shard
            X,Q=ref.empirical(shard)
            assert np.array_equal(Q,emp[u+'__terms'])
            obs=np.stack([train[j] for j in seen],axis=1)
            assert val.shape==obs.shape==(len(bs),len(seen),2000)
            # Variance is always computed on the centered measured validation effect.
            centered=val-val.mean(axis=-1,keepdims=True)
            var=np.square(centered).mean(axis=-1)
            denom=np.maximum(var,FLOOR);inv=1./denom;relative=inv/inv.mean()
            assert relative.min()>0 and abs(relative.mean()-1)<1e-12
            for (ii,batch),(jj,code) in itertools.product(enumerate(bs),enumerate(seen)):
                details.append(dict(budget=b,fold=f,target=target,batch=batch,proxy=atoms[code.bit_length()-1],
                    proxy_code=code,variance=var[ii,jj],floor_hit=int(var[ii,jj]<=FLOOR),denominator=denom[ii,jj],
                    inverse=inv[ii,jj],normalized_weight=relative[ii,jj],sqrt_weight=np.sqrt(relative[ii,jj])))
            for s in SEEDS:
                guard(not verify)
                key=s,b,f
                prefix=u+'__'+str(s)+'__'
                item=sources.pop(key)
                path,receipt=old.sources(s,f,b)
                assert sha(path)==item['auxiliary'] and sha(receipt)==item['receipt']
                rc=read(receipt)
                assert rc['train_sha']==rec['train']==item['training'] and rc['cells_sha']==rec['cells']
                assert rc['seen']==seen and rc['seed']==s and rc['fold']==f and rc['budget']==b
                assert rc['aux_sha']==item['auxiliary'] and rc['weight_sha']==item['base_weight']
                assert item['target']==target and item['atoms']=='+'.join(atoms)
                with np.load(path,allow_pickle=False) as z:
                    assert np.array_equal(genes,z['genes']) and np.array_equal(bs,z['batches'])
                    F=z['base'].astype(float)
                bias=(obs-F[:,seen]).mean(axis=(0,1))
                assert np.array_equal(F[:,hid],legacy[prefix+'F']) and np.array_equal(bias,legacy[prefix+'bias'])
                frozen[prefix+'F']=F[:,hid];frozen[prefix+'bias']=bias
                meta.append(dict(**item,aux_path=path.relative_to(ROOT).as_posix(),receipt_path=receipt.relative_to(ROOT).as_posix(),
                                 target_train=rec['ntrain_target'],target_val=rec['nval_target']))
                prev={}
                for bit,mode in [('0','FMPT'),('1','FBMPT')]:
                    parts=ref.branch(mode,b)
                    add=[F[:,seen]];query=[F[:,hid]]
                    if bit=='1':
                        add.append(F[:,seen]+bias);query.append(F[:,hid]+bias)
                    Xm=np.concatenate([np.stack(add,axis=-1),X],axis=-1)
                    Qm=np.concatenate([np.stack(query,axis=-1),Q],axis=-1)
                    for c,v in itertools.product('01',repeat=2):
                        guard(not verify)
                        method='Obj'+bit+c+v
                        # Only the rows used to solve w are transformed. Qm remains on the original scale.
                        design=Xm-Xm.mean(axis=2,keepdims=True) if c=='1' else Xm
                        response=centered if c=='1' else val
                        if v=='1':
                            scale=np.sqrt(relative)
                            design=design*scale[:,:,None,None]
                            response=response*scale[:,:,None]
                        if c==v=='0':
                            r=prior[s,b,f,mode]
                            assert r['branch']==parts and r['target']==target
                            w=np.array([float(r['w_'+a]) for a in parts])
                            loss=float(r['val_mse']);gap=float(r['optimality_gap'])
                            y=legacy[prefix+mode]
                            assert np.array_equal(y,Qm@w)
                            origin='no_backbone/'+mode
                        else:
                            w,loss,gap=ref.least_squares(design,response,verify)
                            y=Qm@w
                            origin='validation simplex'
                        residual=Xm@w-val
                        transformed=residual-residual.mean(axis=2,keepdims=True) if c=='1' else residual
                        mse=np.square(transformed).mean(axis=2)
                        relative_mse=float(np.mean(mse/denom))
                        clean=float(np.square(residual).mean())
                        assert abs(loss-float((mse*relative if v=='1' else mse).mean()))<1e-11
                        assert abs(loss-float(np.square(design@w-response).mean()))<1e-11
                        if bit=='1':assert loss<=prev[c,v]+1e-10
                        prev[c,v]=loss
                        assert np.isfinite(y).all() and w.min()>=0 and abs(sum(w)-1.)<1e-12 and abs(gap)<1e-9
                        frozen[prefix+method]=y
                        desc=ref.result_info(mode,b,w,loss,gap)
                        desc['method']=method
                        desc['objective']=desc.pop('val_mse')
                        fitted.append(dict(seed=s,budget=b,fold=f,target=target,origin=origin,
                            center=int(c),inverse_variance=int(v),val_mse=clean,
                            unnormalized_relative_error=relative_mse if v=='1' else '',**desc))
            if i%12==0:print(now(),i,'/ 48',flush=True)
    assert not sources and len(meta)==288 and len(fitted)==2304 and len(frozen)==2880
    reused=sum(r['method'] in ('Obj000','Obj100') for r in fitted)
    assert reused==576
    return {'inputs.csv':emit('inputs.csv',meta,verify),'weights.csv':emit('weights.csv',fitted,verify),
            'validation_rows.csv':emit('validation_rows.csv',details,verify),
            'locked.npz':archive('locked.npz',frozen,verify)},reused
```
