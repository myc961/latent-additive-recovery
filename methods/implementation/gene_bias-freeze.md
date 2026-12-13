# gene_bias/freeze.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `aedd30cc52f491eeaa0997ca1d835dbd5c1bf09db30cd4c4e548fc386a99ff27`。

## fit · 原文件第 40–126 行

```python
def fit():
    assert not any((P/k).exists() for k in ('frozen.json','inputs.csv','receipts.csv','calibrations.npz'))
    sources={}
    def track(path,expected=None):
        fn=path.relative_to(ROOT).as_posix()
        if fn not in sources:sources[fn]=sha(path)
        if expected:assert sources[fn]==expected,path
        return sources[fn]
    for p,digest in pins.items():track(p,digest)
    manifest=read(R/'training_manifest.json')['inputs']
    checks={(int(x['seed']),x['backbone'],x['budget'],x['fold']):x for x in table(R/'followup'/'head_checks.csv') if x['mode']=='INR'}
    assert len(manifest)==48 and len(checks)==288
    stock={};records=[]
    for unit,ref in sorted(manifest.items()):
        budget,f=unit.split('__',1)
        panel,det=f.split('__')
        dataset,target=det.split('_',1)
        train=DA[budget]/'data'/f/'train.npz'
        track(train,ref['train'])
        with np.load(train,allow_pickle=False) as t:
            assert str(t['target'])==target
            genes,batches=t['genes'],t['batches']
            atoms=list(map(str,t['atoms'])); hid=1<<atoms.index(target)
            seen=[n for n in (1,2,4) if n!=hid or budget=='full']
            B=len(batches);N=B*len(seen)
            for s in ('train','val'):
                counts=t['n_'+s]
                assert int(counts[:,hid].sum())==ref['n'+s+'_target']
                assert (counts[:,hid].sum()==0)==(budget=='zero')
                assert (counts[:,seen]>0).all() and (counts[:,0]>0).all()
            assert len(set(map(str,genes)))==2000
            u=t['mu_train'][:,0:1].astype(float)
            obs=t['mu_train'][:,seen].astype(float)-u
            val=t['mu_val'][:,seen].astype(float)-u
        assert np.isfinite(obs).all() and np.isfinite(val).all()
        for seed in SEEDS:
            for name in MODELS:
                item=checks[seed,name,budget,f]
                aux,run,head=locations(seed,name,budget,f)
                assert item['method']==name+'_INR' and item['origin']=='reused' and float(item['replay_max_abs'])<1e-10
                track(aux,item['aux_sha'])
                track(head/'receipt.json',item['receipt'])
                psha=track(run/'receipt.json')
                rc=read(run/'receipt.json'); ir=read(head/'receipt.json')
                assert ir['weight_sha']==rc['files']['best.pt']==item['parent_weight']
                assert ir['seen']==seen and ir['aux_sha']==item['aux_sha'] and ir['hid']==hid
                for path,meta,meth in [(run,rc,name),(head,ir,name+'_INR')]:
                    assert (meta['method'],meta['budget'],meta['fold'],meta['seed'])==(meth,budget,f,seed)
                    assert meta['train_sha']==ref['train']==item['train_sha'] and meta['cells_sha']==ref['cells']
                    for k in ('best.pt','prediction.npz'):track(path/k,meta['files'][k])
                with np.load(aux,allow_pickle=False) as a,np.load(run/'prediction.npz',allow_pickle=False) as z:
                    for source in (a,z):
                        assert np.array_equal(source['genes'],genes) and np.array_equal(source['batches'],batches)
                    cache=a['base'].astype(float)
                    raw=z['pred'].astype(float)
                    assert cache.shape==(B,8,2000) and raw.shape==(B,2000)
                    anchor=float(np.max(np.abs(raw-cache[:,hid])))
                    assert anchor<5e-6
                tr=obs-cache[:,seen]
                vr=val-cache[:,seen]
                d=tr.mean((0,1))
                den=float(N*(d@d))
                num=float(np.sum(vr*d))
                a=float(np.clip(num/den,0.,1.)) if den else 0.
                mse=[float(np.mean((vr-k*d)**2)) for k in (0,1,a)]
                assert mse[-1]<=min(mse[:2])+1e-12
                key=unit+'__'+str(seed)+'__'+name
                for suffix,arr in [('d',d),('Bias',raw+d),('ScaledBias',raw+a*d)]:
                    assert np.isfinite(arr).all()
                    stock[key+'__'+suffix]=arr
                stock[unit+'__genes']=genes
                stock[unit+'__batches']=batches
                records.append(dict(key=key,seed=seed,backbone=name,dataset=dataset,budget=budget,fold=f,panel=int(panel[5:]),
                    target=target,atoms='+'.join(atoms),visible='+'.join(atoms[n] for n in range(3) if (1<<n) in seen),
                    target_train=ref['ntrain_target'],target_val=ref['nval_target'],nb=B,groups=N,
                    numerator=num,denominator=den,a=a,d_rms=float(np.mean(d*d)**.5),
                    val_backbone=mse[0],val_bias=mse[1],val_scaled=mse[2],anchor_max_abs=anchor,
                    train_sha=ref['train'],aux_sha=item['aux_sha'],backbone_rc=psha,INR_rc=item['receipt'],
                    **{k+'_sha':hashlib.sha256(stock[key+'__'+k].tobytes()).hexdigest() for k in ('d','Bias','ScaledBias')}))
    assert len(records)==len({r['key'] for r in records})==288 and len(stock)==960
    with (P/'calibrations.npz').open('xb') as h:np.savez_compressed(h,**stock)
    write(P/'receipts.csv',records)
    write(P/'inputs.csv',[dict(file=k,sha256=v) for k,v in sorted(sources.items())])
    lock=dict(time=stamp(),count=len(records),new_predictions=576,sources=len(sources),numpy=np.__version__,threads=1,
              hashes={fn:sha(P/fn) for fn in ('PLAN.md','freeze.py','inputs.csv','receipts.csv','calibrations.npz')})
    write_json(P/'frozen.json',lock)
    print('FROZEN',lock)
```
