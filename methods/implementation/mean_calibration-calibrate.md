# mean_calibration/calibrate.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `ecf06bb63540fe21babd7284b3e3708803b76ea78d5d411023ee5b5521c16dc5`。

## calibrate · 原文件第 84–164 行

```python
def calibrate(verify):
    # Same reference model columns and constrained least-squares implementation as no_backbone.
    sys.path.insert(0,str(NB))
    import freeze as ref
    for key in ('TMP','TEMP','TMPDIR'):os.environ[key]=str(P)
    assert Path(ref.__file__)==NB/'freeze.py' and ref.SEEDS==SEEDS and ref.DATA==DATA
    units=read(R/'training_manifest.json')['inputs']
    stamps={(r['unit'],int(r['seed'])):r['receipt'] for r in rows(SRC/'frozen.csv')}
    assert len(units)==48 and len(stamps)==288
    old={(t['budget'],t['fold'],int(t['seed']),t['method']):t for t in rows(NB/'weights.csv')}
    assert len(old)==864
    frozen={};fitted=[];meta=[]
    with np.load(NB/'locked.npz',allow_pickle=False) as legacy,np.load(NB/'empirical.npz',allow_pickle=False) as emp:
        for i,(u,rec) in enumerate(sorted(units.items()),1):
            shard=ref.load_visible(u,rec)
            b,f,genes,bs,atoms,target,hid,seen,train,val=shard
            X,Q=ref.empirical(shard)
            assert np.array_equal(Q,emp[u+'__terms'])
            obs=np.stack([train[j] for j in seen],axis=1)
            for s in SEEDS:
                guard(not verify)
                prefix=u+'__'+str(s)+'__'
                core=dict(seed=s,budget=b,fold=f,target=target)
                path=SRC/'runs'/str(s)/u
                receipt=stamps.pop((u,s))
                assert sha(path/'receipt.json')==receipt
                rc=read(path/'receipt.json');m=rc['meta']
                assert rc['unit']==u and rc['seed']==s and rc['lock']==sha(SRC/'lock.json')
                assert m['target']==target and m['atoms']=='+'.join(atoms) and m['batch_count']==len(bs)
                assert m['target_train']==rec['ntrain_target'] and m['target_val']==rec['nval_target']
                assert sha(path/'query.npz')==rc['files']['query.npz']
                with np.load(path/'query.npz',allow_pickle=False) as src:
                    assert np.array_equal(src['genes'],genes) and np.array_equal(src['batches'],bs)
                    F=src['F'];initial=src['initial'];pred=src['pred']
                assert F.shape==initial.shape==(len(bs),8,2000) and pred.shape==(4,*F.shape)
                assert np.array_equal(F[:,hid],legacy[prefix+'F']) and np.max(abs(initial-F))<5e-6
                for bits,model in BACK.items():
                    step=rc['best_step'][bits]
                    delta=pred[int(bits,2)]-initial
                    base=F+delta
                    if step==0:assert np.array_equal(base,F)
                    meta.append(dict(**core,xy=bits,model=model,n_batches=len(bs),atoms='+'.join(atoms),
                           target_train=m['target_train'],target_val=m['target_val'],step=step,receipt_sha=receipt,
                           query_sha=rc['files']['query.npz'],train_sha=rec['train'],cells_sha=rec['cells']))
                    bias=(obs-base[:,seen]).mean(axis=(0,1))
                    frozen[prefix+model+'_F']=base[:,hid]
                    frozen[prefix+model+'_bias']=bias
                    prev=float(old[b,f,s,'MPT']['val_mse'])
                    for bit,mode in [('0','FMPT'),('1','FBMPT')]:
                        guard(not verify)
                        method='Tune'+bits+bit
                        parts=ref.branch(mode,b)
                        add=[base[:,seen]];query=[base[:,hid]]
                        if bit=='1':
                            add.append(base[:,seen]+bias);query.append(base[:,hid]+bias)
                        Xm=np.concatenate([np.stack(add,axis=-1),X],axis=-1)
                        Qm=np.concatenate([np.stack(query,axis=-1),Q],axis=-1)
                        if step==0:
                            prior=old[b,f,s,mode]
                            assert prior['branch']==parts and prior['target']==target
                            assert np.array_equal(bias,legacy[prefix+'bias'])
                            w=np.array([float(prior['w_'+a]) for a in parts])
                            loss=float(prior['val_mse']);gap=float(prior['optimality_gap'])
                            y=legacy[prefix+mode]
                            assert np.array_equal(y,Qm@w) and abs(np.square((Xm@w)-val).mean()-loss)<1e-12
                        else:
                            w,loss,gap=ref.least_squares(Xm,val,verify)
                            y=Qm@w
                        assert loss<=prev+1e-10 and np.isfinite(y).all()
                        prev=loss
                        assert w.min()>=0 and abs(sum(w)-1.)<1e-12 and abs(gap)<1e-9
                        frozen[prefix+method]=y
                        desc=ref.result_info(mode,b,w,loss,gap)
                        desc['method']=method
                        status='no_backbone/'+mode if step==0 else 'validation simplex'
                        fitted.append(dict(**core,backbone=model,step=step,origin=status,**desc))
            if i%12==0:print(now(),i,'/ 48',flush=True)
    assert not stamps and len(meta)==1152 and len(fitted)==2304 and len(frozen)==4608
    reused=sum(x['step']==0 for x in fitted)
    return {'inputs.csv':emit('inputs.csv',meta,verify),'weights.csv':emit('weights.csv',fitted,verify),
            'locked.npz':archive('locked.npz',frozen,verify)},reused
```
