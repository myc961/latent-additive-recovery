# batch_residual/freeze.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `651c01c7593eb7db02cd8501c9dfea2440d00725c49d4efdb9779a2f60b2036d`。

## design · 原文件第 46–49 行

```python
def design(k,inter):
    x=np.array([[(j>>i)&1 for i in range(3)] for j in k],float)
    if inter:x=np.c_[x,x[:,0]*x[:,1],x[:,0]*x[:,2],x[:,1]*x[:,2]]
    return x
```

## compute · 原文件第 92–140 行

```python
def compute(unit,meta):
    b,fold=unit.split('__',1);stem=unit+'__'
    inp=old.DA[b]/'data'/fold/'train.npz'
    require(sha(inp)==meta['train'],'input mismatch')
    with np.load(inp,allow_pickle=False) as z:
        require(not any('test' in k.lower() for k in z.files),'unexpected field')
        atoms=list(map(str,z['atoms']));target=str(z['target']);hid=1<<atoms.index(target)
        seen=[j for j in (1,2,4) if j!=hid or b=='full']
        genes=z['genes'];bs=z['batches']
        n=z['n_train'].astype(float);nv=z['n_val']
        supp=seen+[3,5,6,7];ok=[0]+supp
        require((n[:,ok]>0).all() and (nv[:,seen]>0).all() and len(set(genes))==len(genes)==2000,'shape')
        if b=='zero':require(not np.any(n[:,hid]) and not np.any(nv[:,hid]),'leakage')
        ctrl=z['mu_train'][:,0:1].astype(float)
        mu=np.full((len(bs),8,2000),np.nan);var=np.full_like(mu,np.nan)
        mu[:,ok]=z['mu_train'][:,ok].astype(float)-ctrl
        var[:,ok]=z['var_train'][:,ok].astype(float)
        y=z['mu_val'][:,seen].astype(float)-ctrl
    refs=[];F=[];weights=[];results={stem+'genes':genes,stem+'batches':bs}
    for s in SEEDS:
        p,r=old.sources(s,fold,b);rc=read(r)
        require(rc['aux_sha']==sha(p) and rc['seed']==s and rc['fold']==fold and rc['budget']==b,'archive')
        require(rc['train_sha']==meta['train'] and rc['cells_sha']==meta['cells'] and rc['seen']==seen,'protocol')
        with np.load(p,allow_pickle=False) as z:
            require(np.array_equal(z['genes'],genes) and np.array_equal(z['batches'],bs),'labels')
            F.append(z['base'].astype(float))
        refs.append(dict(seed=s,budget=b,fold=fold,target=target,atoms='+'.join(atoms),training=meta['train'],
                      auxiliary=rc['aux_sha'],base_weight=rc['weight_sha'],receipt=sha(r)))
    F=np.stack(F,axis=-1)
    require(F.shape==(len(bs),8,2000,6) and np.isfinite(F).all(),'base')
    if b=='full':
        val=panel(n,var,mu,F,supp,seen)
        query={m:v[:,:,seen.index(hid)] for m,v in val.items()}
    else:
        proxies=[panel(n,var,mu,F,[a for a in supp if a!=j],[j]) for j in seen]
        val={m:np.concatenate([v[m] for v in proxies],axis=2) for m in BRANCHES}
        query={m:v[:,:,0] for m,v in panel(n,var,mu,F,supp,[hid]).items()}
    errors={m:((v+F[:,seen][None]-y[None,:,:,:,None])**2).mean((1,2,3)) for m,v in val.items()}
    for ix,s in enumerate(SEEDS):
        pref=stem+str(s)+'__';results[pref+'F']=F[:,hid,:,ix]
        for m in BRANCHES:
            loss=errors[m][:,ix];ii=int(np.argmin(loss))
            require(loss.shape==(4,) and np.isfinite(loss).all(),'validation')
            reuse='Batch0'+m[-2:] if len(bs)==1 and m[-3]=='1' else ''
            results[pref+m]=query[m][ii,:,:,ix]
            if reuse:require(np.array_equal(results[pref+m],results[pref+reuse]) and np.array_equal(errors[reuse],errors[m]),'reuse')
            weights.append(dict(seed=s,budget=b,fold=fold,method=m,tau=TAU[ii],val_mse=loss[ii],
                         **dict(zip(['err0','err1','err2','err3'],loss)),reused=reuse))
    return refs,weights,results
```
