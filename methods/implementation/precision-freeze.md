# precision/freeze.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `a6749ed5e500ca0b5f28f9a3a665b0672dbb77a55ed701d038d7a8438eea51ba`。

## design · 原文件第 47–50 行

```python
def design(F,bias,A,S,eq,iv,r):
    # U is a correction to F in the shrunken branches. No S is accessible in zero.
    return np.stack([F,F+bias,A,S if S is not None else np.zeros_like(F),eq,iv,
                     F+r*(eq-F),F+r*(iv-F)],axis=-1)
```

## features · 原文件第 51–92 行

```python
def features(train_path,b):
    with np.load(train_path,allow_pickle=False) as z:
        require(all('test' not in k.lower() for k in z.files),'unexpected test field')
        atom=list(map(str,z['atoms']));target=str(z['target'])
        hidden=1<<atom.index(target)
        seen=[j for j in (1,2,4) if b=='full' or j!=hidden]
        genes=z['genes'];batches=z['batches']
        require(len(set(genes))==len(genes)==2000 and len(set(batches))==len(batches),'axes')
        n=z['n_train'].astype(float);nv=z['n_val']
        allowed=[0,*seen,3,5,6,7]
        require(np.all(n[:,allowed]>0) and np.all(nv[:,[0,*seen]]>0),'empty condition')
        if b=='zero':
            require(np.all(n[:,hidden]==0) and np.all(nv[:,hidden]==0),'visible hidden single')
        # Read only observed train and validation conditions.
        x=z['mu_train'][:,allowed,:].astype(float)
        var=z['var_train'][:,allowed,:].astype(float)
        val=z['mu_val'][:,seen,:].astype(float)-x[:,0:1,:]
    require(x.shape==(len(batches),len(allowed),2000) and x.shape==var.shape,'tensor')
    require(np.isfinite(x).all() and np.isfinite(var).all() and np.isfinite(val).all() and var.min()>=0,'observations')
    count=n[:,allowed,None]
    dof=(count-1.).sum(1)
    require(dof.min()>0,'pooled variance')
    pooled=np.maximum((count*var).sum(1)/dof,1e-8)
    se2=(count*var+10.*pooled[:,None,:])/(count-1.+10.)/count
    mu={j:x[:,i]-x[:,0] for i,j in enumerate(allowed)}
    v={j:se2[:,i] for i,j in enumerate(allowed)}
    A=np.mean([mu[j] for j in allowed if j!=0],axis=0)
    def evidence(j):
        comparisons=[(j|k,k) for k in seen if j!=k]+[(7,7^j)]
        dif=np.stack([mu[a]-mu[c] for a,c in comparisons],axis=0)
        vs=np.stack([v[a]+v[c] for a,c in comparisons],axis=0)
        require(np.isfinite(vs).all() and vs.min()>0,'variance')
        iv=1./vs;w=iv/iv.sum(axis=0)
        eq=dif.mean(0);pre=(w*dif).sum(0)
        veq=vs.sum(axis=0)/len(comparisons)**2
        viv=(vs*w**2).sum(axis=0)
        require(np.all(viv<=veq+1e-12) and np.allclose(w.sum(0),1.,atol=1e-13,rtol=0),'precision identity')
        r=(.01*pooled)/(.01*pooled+veq)
        require(0.<r.min() and r.max()<=1.,'shrinkage')
        return eq,pre,r,w,veq,viv,comparisons
    features={j:evidence(j) for j in sorted(set(seen+[hidden]))}
    return atom,target,hidden,seen,genes,batches,mu,val,A,features
```
