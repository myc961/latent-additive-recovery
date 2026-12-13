# bias_six/controls.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `4808cabba2df027b3b174107dfb340ede27e91ee1b3b46a81395c8a7707ab222`。

## offsets · 原文件第 70–177 行

```python
def offsets(check=False):
    # No score or held-out vector files in this phase.
    sources={}
    def track(p,h=None):
        name=p.relative_to(R).as_posix()
        if name not in sources:sources[name]=sha(p)
        if h:assert sources[name]==h,p
        return sources[name]
    for path,h in [(D/'PLAN.md','736a57a8360cb7e48bdb0b29523f029a7b07ec1e5f9ee12f817322f70e69de2c'),
            (P/'training_manifest.json','671a79be27c1e2b015ed4d6e6b295095325b871a51f74585f03ec21efb4c32cf'),
            (P/'evidence.csv','9d94c61c4fdc3cc13db5db5e54e6942c5cc3515a3dab36a7a46c8ae4e6c0dc0a'),
            (S/'evidence.csv','da5935f6d8efcf1b5a8fc10c84821355045e82bfd7fcd9741753332dcc7011d7'),
            (T/'aux.csv','e778f6439044156c3e686d3e701f85d76d8adc467a13e5e0393f9e6dbb78b08b'),
            (N/'seed_lock.json','ad93a776319e60f0c6cd713af9955321da36bf5da7562bc91eca828b02460902'),
            (O/'frozen.json','f103e775327809a6af89d77e8816e6b472243f34da450ba000869c0bb506361b'),
            (O/'verified.json','00b3568a4e6ef55ce9b3b873d493e21e5c70f538c7ffe7a76ad238bcf3b61a8e')]:track(path,h)
    for name,h in read(O/'frozen.json')['hashes'].items():track(O/name,h)
    for name,h in read(N/'seed_lock.json')['hashes'].items():track(N/name,h)
    manifest=read(P/'training_manifest.json')['inputs']
    old={r['key']:r for r in rows(O/'receipts.csv')}
    evidence=keyed(P/'evidence.csv',1152)
    legacy={(x['budget'],x['fold']):x for x in rows(S/'evidence.csv') if x['method']=='Base'}
    caches={(x['budget'],x['fold']):x for x in rows(T/'aux.csv')}
    assert len(legacy)==len(caches)==len(manifest)==48 and len(old)==288
    if not check:
        for name in ('verified_replays.csv','head_replay.csv'):
            p=N/name;track(p)
            for ix,t in keyed(p,576).items():
                assert ix[0] in B and ix not in evidence
                if name=='verified_replays.csv':assert float(t['val_abs_diff'])<=1e-7 and float(t['pred_abs_diff'])<=1e-7
                else:assert float(t['replay_error'])<1e-10 and float(t['anchor_error'])<5e-6
                evidence[ix]=t
    records=[];deltas={};reused=0
    with np.load(O/'calibrations.npz') as arch:
        for unit,ref in sorted(manifest.items()):
            b,f=unit.split('__',1)
            train=DA[b]/'data'/f/'train.npz';track(train,ref['train'])
            with np.load(train) as t:
                g,bs=t['genes'],t['batches']
                atoms=list(map(str,t['atoms']));target=str(t['target']);hid=1<<atoms.index(target)
                seen=[j for j in (1,2,4) if j!=hid or b=='full']
                for s in ('train','val'):
                    c=t['n_'+s]
                    assert (c[:,hid].sum()==0)==(b=='zero') and (c[:,seen]>0).all()
                    assert int(c[:,hid].sum())==ref['n'+s+'_target']
                u=t['mu_train'][:,0:1].astype(float)
                tr=t['mu_train'][:,seen].astype(float)-u
                va=t['mu_val'][:,seen].astype(float)-u
            for sd,m in itertools.product(A if check else A+B,MODELS):
                k=unit+'__'+str(sd)+'__'+m
                aux,run,indir=paths(sd,m,b,f)
                e=evidence[sd,m,b,f];ih=evidence[sd,head(m),b,f]
                track(indir/'receipt.json',ih['receipt'])
                ir=read(indir/'receipt.json')
                assert ident(ir)==(sd,head(m),b,f) and ir['seen']==seen and ir['hid']==hid
                assert ir['train_sha']==ref['train'] and ir['cells_sha']==ref['cells']
                assert ir.get('backbone',m)==m
                track(indir/'prediction.npz',ir['files']['prediction.npz'])
                track(aux,ir['aux_sha'])
                if run is None:
                    leg=legacy[b,f];src=R/leg['folder']
                    a=caches[b,f]
                    assert e['receipt']=='' and e['weight']==leg['best_sha']==ir['weight_sha']==a['weight_sha']
                    assert e['prediction']==leg['prediction_sha']==e['effects_sha']
                    assert ir['aux_sha']==a['aux_sha'] and a['cells_sha']==ref['cells'] and a['train_sha']==ref['train']
                    track(src/'best.pt',leg['best_sha']);track(src/'history.csv',leg['history_sha'])
                    assert read(src/('protocol.json' if b=='zero' else 'receipt.json'))['seed']==sd
                else:
                    track(run/'receipt.json',e['receipt'])
                    rc=read(run/'receipt.json')
                    assert ident(rc)==(sd,m,b,f) and rc['train_sha']==ref['train'] and rc['cells_sha']==ref['cells']
                    track(run/'best.pt',ir['weight_sha'])
                    assert ir['weight_sha']==rc['files']['best.pt']
                    track(run/'prediction.npz',rc['files']['prediction.npz'])
                with np.load(aux) as arr:
                    assert np.array_equal(arr['genes'],g) and np.array_equal(arr['batches'],bs)
                    base=arr['base'].astype(float)
                assert base.shape==(len(bs),8,2000)
                rr=tr-base[:,seen];vr=va-base[:,seen]
                if k in old:
                    z=old[k];reused+=1
                    assert (z['backbone_rc'],z['INR_rc'],z['train_sha'],z['aux_sha'])==(e['receipt'],ih['receipt'],ref['train'],ir['aux_sha'])
                    d=arch[k+'__d'];a=float(z['a'])
                    assert hvec(d)==z['d_sha']
                    with np.load(run/'prediction.npz') as pr:
                        for mode,coef in [('Bias',1.),('ScaledBias',a)]:
                            x=arch[k+'__'+mode]
                            assert hvec(x)==z[mode+'_sha'] and np.array_equal(x,pr['pred']+coef*d)
                else:
                    d=rr.mean((0,1));den=len(bs)*len(seen)*float(d@d)
                    a=float(np.clip(np.sum(d*vr)/den,0,1)) if den else 0.
                # Independent check via first-order conditions at constrained optimum.
                assert np.isfinite(d).all() and np.max(abs((rr-d).mean((0,1))))<1e-11 and 0<=a<=1
                slope=np.sum(d*(vr-a*d))
                assert abs(slope)<1e-8 or (a==0 and slope<=0) or (a==1 and slope>=0)
                deltas[k]=d
                records.append(dict(key=k,seed=sd,backbone=m,budget=b,fold=f,stage='original' if sd in A else 'added',
                    origin='reused' if k in old else 'closed_form',a=a,d_sha=hvec(d),groups=len(bs)*len(seen),
                    visible='+'.join(atoms[int(np.log2(n))] for n in seen),train_sha=ref['train'],aux_sha=ir['aux_sha'],
                    weight_sha=ir['weight_sha'],backbone_rc=e['receipt'],INR_rc=ih['receipt']))
    n=576 if check else 1152
    assert len(records)==len(deltas)==n and reused==288
    if not check:
        write_npz('offsets.npz',deltas)
        write_csv('receipts.csv',records)
        write_csv('inputs.csv',[dict(path=k,sha256=h) for k,h in sorted(sources.items())])
        seal('frozen.json',dict(cases=n,reused=reused,files={p:sha(D/p) for p in ('PLAN.md','controls.py','offsets.npz','receipts.csv','inputs.csv')}))
    print('INPUTS PASS',n,'reused',reused,'scoring data unopened',flush=True)
```
