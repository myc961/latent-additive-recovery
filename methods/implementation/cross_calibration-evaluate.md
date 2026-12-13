# cross_calibration/evaluate.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `89dd2d0682ff05d9a2639f194c859e0071aa10257cfeb649dcae962ab69db980`。

## measure · 原文件第 41–107 行

```python
def measure():
    hashes=sources()
    sys.path.insert(0,str(GH))
    import verify_scores as github
    assert github.METRICS==MET
    def key(t):return (int(t['seed']),t['budget'],t['fold'],t['method'])
    refs={key(t):t for t in rows(BANK/'ext_targets.csv') if t['method'] in BACK.values()}
    prev={key(t):t for t in rows(NB/'directions.csv') if t['method'] in ['FMPT','FBMPT']}
    weights={key(t):t for t in rows(P/'weights.csv')}
    assert len(prev)==576 and len(refs)==1152 and len(weights)==2304
    data=[];bank={};anchor_gap=pred_gap=0.
    with ExitStack() as st:
        def load(p):return st.enter_context(np.load(p,allow_pickle=False))
        empirical=load(NB/'empirical.npz');index=load(R/'gene_index.npz')
        locked=load(P/'locked.npz');raw=load(BANK/'ext_vectors.npz');earlier=load(NB/'vectors.npz')
        last=None
        for x in rows(P/'inputs.csv'):
            guard()
            s,b,f=int(x['seed']),x['budget'],x['fold']
            ge=x['ge'];model=x['model'];assert BACK[ge]==model
            stem=b+'__'+f+'__';prefix=stem+str(s)+'__'
            ref=refs.pop((s,b,f,model))
            if stem!=last:
                assert all(np.array_equal(index[stem+k],empirical[stem+k]) for k in ('genes','batches'))
                cnt=index[stem+'counts']
                assert np.all(cnt>=0) and cnt.sum()>0
                truth=raw[stem+'truth']
                assert np.array_equal(truth,earlier[stem+'truth'])
                bank[stem+'truth']=truth
                empirical_cols=np.average(empirical[stem+'terms'],axis=0,weights=cnt)
                last=stem
            assert int(ref['target_test'])==cnt.sum() and len(cnt)==int(x['n_batches'])
            assert x['target']==ref['target'] and x['atoms']==ref['atoms']
            assert x['target_train']==ref['target_train'] and x['target_val']==ref['target_val']
            base=raw[prefix+model]
            F=locked[prefix+model+'_F'];bias=locked[prefix+model+'_bias']
            shift=base-np.average(F,axis=0,weights=cnt)
            anchor_gap=max(anchor_gap,float(np.max(abs(shift))))
            assert anchor_gap<5e-6,(prefix,model,anchor_gap)
            preds={model:base}
            names={model:model};matches={model:ref}
            cols={k:empirical_cols[:,j] for j,k in enumerate('MPT'+('S' if b=='full' else ''))}
            cols['F']=base;cols['B']=base+bias
            for bit,arm in [('0','FMPT'),('1','FBMPT')]:
                method='Cal'+ge+bit
                r=weights.pop((s,b,f,method));name=arm+('S' if b=='full' else '')
                vector={a:float(r['w_'+a]) for a in r['branch']}
                assert r['backbone']==model and r['branch']==name and min(vector.values())>=0 and abs(sum(vector.values())-1.)<1e-12
                block=locked[prefix+method]
                y=np.average(block,axis=0,weights=cnt)+(vector['F']+vector.get('B',0.))*shift
                if ge=='00':
                    old=earlier[prefix+arm]
                    assert np.array_equal(y,old)
                    y=old
                    matches[method]=prev.pop((s,b,f,arm))
                check=sum(vector[k]*cols[k] for k in vector)
                pred_gap=max(pred_gap,float(np.max(abs(y-check))))
                assert pred_gap<1e-10
                preds[method]=y;names[method]=name
            fields=('budget','fold','dataset','panel','target','atoms','target_train','target_val','target_test')
            for method,pred in preds.items():
                score=github.score(pred,truth)
                if method in matches:github.match(score,matches[method],prefix+method)
                data.append(dict(seed=s,**{k:ref[k] for k in fields},method=method,branch=names[method],**dict(zip(MET,score))))
                bank[prefix+method]=pred
    assert len(data)==3456 and len(bank)==3504 and not weights and not prev and not refs
    return hashes,data,bank,anchor_gap,pred_gap
```
