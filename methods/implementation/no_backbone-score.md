# no_backbone/score.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `d0ac0bd3f64a5de987f6fb79307b235e302500fcf3f451a8da3afcb2927d529c`。

## measure · 原文件第 37–105 行

```python
def measure():
    hashes=sources()
    sys.path.insert(0,str(GH))
    import verify_scores as github
    assert github.METRICS==MET
    refs={(int(t['seed']),t['budget'],t['fold']):t for t in rows(BANK/'ext_targets.csv') if t['method']=='Base'}
    prev={(int(t['seed']),t['budget'],t['fold']):t for tag in ['original','added']
        for t in rows(R/'blend'/tag/'directions.csv') if t['mode']==('FBPT' if t['budget']=='zero' else 'FBSPT')}
    weights={(int(t['seed']),t['budget'],t['fold'],t['method']):t for t in rows(P/'weights.csv')}
    assert len(prev)==len(refs)==288 and len(weights)==864
    data=[];bank={};cached={};out0={};anchor_gap=pred_gap=0.
    with ExitStack() as st:
        def load(p):return st.enter_context(np.load(p,allow_pickle=False))
        empirical=load(P/'empirical.npz')
        index=load(R/'gene_index.npz')
        # All MPT averaged predictions are fixed before any learned predictions are opened here.
        for t in rows(P/'empirical.csv'):
            u=t['budget']+'__'+t['fold'];stem=u+'__'
            assert all(np.array_equal(index[stem+k],empirical[stem+k]) for k in ('genes','batches'))
            cnt=index[stem+'counts']
            assert np.all(cnt>=0) and cnt.sum()>0
            out0[u]=np.average(empirical[stem+'MPT'],axis=0,weights=cnt)
        assert len(out0)==48
        locked=load(P/'locked.npz')
        raw=load(BANK/'ext_vectors.npz')
        blends=[load(R/'blend'/tag/'vectors.npz') for tag in ('original','added')]
        for x in rows(P/'inputs.csv'):
            guard()
            s,b,f=int(x['seed']),x['budget'],x['fold']
            u=b+'__'+f;stem=u+'__';prefix=stem+str(s)+'__'
            ref=refs.pop((s,b,f));old=prev.pop((s,b,f))
            mix=old['mode'];z=blends[int(s in GROUPS['added'])]
            cnt=index[stem+'counts']
            assert int(ref['target_test'])==cnt.sum() and len(cnt)==int(x['batches'])
            assert x['target']==ref['target']==old['target'] and x['atoms']==ref['atoms']
            base=raw[prefix+'Base'];truth=raw[stem+'truth']
            assert np.array_equal(base,z[prefix+'F']) and np.array_equal(truth,z[stem+'truth'])
            F=locked[prefix+'F'];bias=locked[prefix+'bias']
            shift=base-np.average(F,axis=0,weights=cnt)
            anchor_gap=max(anchor_gap,float(np.max(abs(shift))))
            assert anchor_gap<5e-6
            preds={'MPT':out0[u],'Base':base,'Mix':z[prefix+mix]}
            empirical_cols=np.average(empirical[stem+'terms'],axis=0,weights=cnt)
            cols={k:empirical_cols[:,j] for j,k in enumerate(branch('MPT',b))}
            cols['F']=base;cols['B']=base+bias
            for method in ARMS:
                r=weights.pop((s,b,f,method))
                vector={a:float(r['w_'+a]) for a in r['branch']}
                assert r['branch']==branch(method,b) and min(vector.values())>=0 and abs(sum(vector.values())-1.)<1e-12
                if method!='MPT':
                    block=locked[prefix+method]
                    preds[method]=np.average(block,axis=0,weights=cnt)+(vector['F']+vector.get('B',0.))*shift
                check=sum(vector[k]*cols[k] for k in vector)
                pred_gap=max(pred_gap,float(np.max(abs(preds[method]-check))))
                assert pred_gap<1e-10
            bank[stem+'truth']=truth
            for method in MODES:
                pred=preds[method]
                score=github.score(pred,truth)
                if method in ('Base','Mix'):github.match(score,ref if method=='Base' else old,prefix+method)
                if method=='MPT':
                    assert score==cached.setdefault(u,score)
                    assert np.array_equal(pred,out0[u])
                fields=('budget','fold','dataset','panel','target','atoms','target_train','target_val','target_test')
                name=branch(method,b) if method in ARMS else (mix if method=='Mix' else 'Base')
                data.append(dict(seed=s,**{k:ref[k] for k in fields},method=method,branch=name,**dict(zip(MET,score))))
                bank[prefix+method]=pred
    assert len(data)==1440 and len(bank)==1488 and not weights and not prev and not refs
    return hashes,data,bank,anchor_gap,pred_gap
```
