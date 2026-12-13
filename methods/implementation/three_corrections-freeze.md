# three_corrections/freeze.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `e1264248f5a4d7655e3423bef6083b761d6b60f59aacb0a0ef7628685782b549`。

## main · 原文件第 94–195 行

```python
def main(verify):
    if not verify:
        assert P.drive.upper()=='E:' and P.name=='three_corrections'
        assert not any((P/n).exists() for n in ('units.csv','vectors.npz','frozen.json','directions.csv','STOP'))
        assert not (R/'STOP').exists()
    pins=get_pins()
    units=[];store={}
    keys=idx(x for x in rows(R/'more_seeds/ext_targets.csv') if x['method']=='Base')
    proof=idx(x for x in rows(R/'more_seeds/ext_proof.csv') if x['method']=='Base')
    dat=idx(rows(R/'decoder_adapter/sources.csv'))
    aux=idx(rows(R/'paired_anchor/units.csv'))
    sub=idx(rows(R/'subspace/inputs.csv'))
    du=idx(rows(R/'dual_branch/frozen.csv'),lambda r:(r['seed'],*r['unit'].split('__',1)))
    meta={}
    for tag,d in BRANCH.items():
        records=rows(R/d/'directions.csv')
        for m in ('Base',MOD[tag]):meta[tag,m]=idx(x for x in records if x['mode']==m)
    assert all(t.keys()==keys.keys() for t in [proof,dat,aux,sub,du,*meta.values()])
    count=Counter((x['dataset'],x['budget'],x['panel'],x['seed']) for x in keys.values())
    assert count==Counter({(d,b,str(j),s):3 for d,b in SETS for j in range(1,5) for s in SEEDS})
    ordkeys=sorted(keys,key=lambda q:(SETS.index((keys[q]['dataset'],q[1])),q[2],SEEDS.index(q[0])))
    with ExitStack() as ctx:
        def load(p):return ctx.enter_context(np.load(R/p,allow_pickle=False))
        base=load('more_seeds/ext_vectors.npz'); axis=load('gene_index.npz')
        src={tag:load(d+'/vectors.npz') for tag,d in BRANCH.items()}
        for key in ordkeys:
            s,b,f=key; x=keys[key]
            unit=b+'__'+f;stem=unit+'__';prefix=stem+s+'__'
            tag={z:x[z] for z in META}
            assert f=='panel'+x['panel']+'__'+x['dataset']+'_'+x['target']
            assert x['target'] in x['atoms'].split('+') and len(set(x['atoms'].split('+')))==3
            assert all(all(t[key][z]==x[z] for z in META) for t in meta.values())
            assert (int(x['target_train'])==int(x['target_val'])==0)==(b=='zero')
            if b=='full':assert min(int(x['target_train']),int(x['target_val']))>0
            assert int(x['target_test'])>0
            a,t,dc,pr=aux[key],sub[key],dat[key],proof[key]
            folder=R/'dual_branch/runs'/s/unit
            assert sha(folder/'receipt.json')==du[key]['receipt']
            rec=read(folder/'receipt.json')
            assert rec['unit']==unit and str(rec['seed'])==s and rec['active']==8
            c=rec['cal_source'];assert k(c)==key
            assert dc['train_sha']==a['train_sha']==t['train_sha']==c['training']==pr['train']==rec['data']
            assert dc['weight_sha']==a['weight_sha']==t['weight_sha']==c['base_weight']==pr['weight']
            assert dc['aux_sha']==t['aux_sha']==c['auxiliary']
            assert dc['base_sha']==a['base_sha'] and dc['archive_sha']==a['archive_sha']
            assert dc['target']==a['target']==t['target']==c['target']==x['target']
            assert dc['atoms']==a['atoms']==t['atoms']==x['atoms']
            assert c['observed']=='+'.join(j for j in x['atoms'].split('+') if b=='full' or j!=x['target'])
            if stem+'truth' not in store:
                for z in AXES:
                    u=stem+z
                    store[u]=axis[u]
                    for branch in 'AB':assert np.array_equal(store[u],src[branch][u]),(branch,u)
                h=stem+'truth'
                store[h]=base[h]
                assert store[h].shape==(2000,) and np.isfinite(store[h]).all()
                for branch in 'ABC':assert np.array_equal(src[branch][h],store[h]),(branch,h)
            g,ba,co=[store[stem+z] for z in AXES]
            assert len(g)==2000 and len(ba)==len(co) and co.min()>=0 and co.sum()==int(x['target_test'])
            assert vec(g)==dc['genes_sha']==a['genes_sha'] and vec(ba)==dc['batches_sha']==a['batches_sha']
            F=base[prefix+'Base']
            store[prefix+'Base']=F
            diffs={}
            for branch,m in MOD.items():
                z=src[branch]
                assert np.array_equal(F,z[prefix+'Base']),(prefix,branch)
                for mode in ('Base',m):
                    r=meta[branch,mode][key]
                    q=prefix+mode
                    y=z[q];assert y.shape==(2000,) and np.isfinite(y).all()
                    if branch in 'AB':
                        assert r['vector']==q and vec(y)==r['prediction_sha256' if branch=='A' else 'sha256']
                    if branch=='A':assert vec(store[stem+'truth'])==r['truth_sha256']
                pred=z[prefix+m];store[prefix+m]=pred
                diffs[branch]=pred-F
            assert sha(folder/'query.npz')==rec['files']['query.npz']
            with np.load(folder/'query.npz',allow_pickle=False) as query:
                assert np.array_equal(np.average(query['pred'][7],axis=0,weights=co),store[prefix+'Dual111'])
            for subset in SUB:
                r=np.stack([diffs[w] for w in subset])
                store[prefix+'Mean'+subset]=F+r.mean(axis=0)
                store[prefix+'Sum'+subset]=F+r.sum(axis=0)
            assert all(np.isfinite(store[prefix+m]).all() for m in ALL)
            units.append(dict(**tag,train_sha256=dc['train_sha'],weight_sha256=dc['weight_sha'],dual_receipt_sha256=du[key]['receipt'],
                              **{z+'_sha256':vec(store[stem+z]) for z in (*AXES,'truth')},
                              **{m+'_sha256':vec(store[prefix+m]) for m in ALL}))
    assert len(store)==48*4+288*12 and len(units)==288
    if not verify:
        with (P/'vectors.npz').open('xb') as fh:np.savez_compressed(fh,**store)
    with np.load(P/'vectors.npz',allow_pickle=False) as z:
        assert set(z.files)==set(store)
        for n,v in store.items():assert np.array_equal(z[n],v),n
    emit('units.csv',blobs(units),verify)
    proof=dict(script=sha(Path(__file__)),sources=pins,modes=list(ALL),combinations=8,units=288,truth_vectors=48,
               files={n:sha(P/n) for n in ('units.csv','vectors.npz')},dual_independent_replay='PASS 288 units 2304 arms')
    if verify:
        old=read(P/'frozen.json')
        for key,val in proof.items():assert old[key]==val,key
    else:
        proof.update(time=time(),numpy=np.__version__,python=sys.version.split()[0])
        emit('frozen.json',json.dumps(proof,indent=2).encode(),False)
    print('PASS',len(units),'units, 3456 predictions',sha(P/'frozen.json'))
```
