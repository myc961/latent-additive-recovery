# cell_modes/calibrate.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `1527ab9649930e4b678e04826f587ed6eba30670aa7a1ab9dd070ee5ea1f731f`。

## residuals · 原文件第 44–59 行

```python
def residuals(unit,t,rec):
    b,f,genes,bs,atoms,target,hid,seen,train,val=t
    path=vis.DATA[b]/'data'/f/'cells.npz'
    assert sha(path)==rec['cells']
    with np.load(path,allow_pickle=False) as d,np.load(path.with_name('train.npz'),allow_pickle=False) as z:
        assert not any('test' in k for k in d.files)
        x=d['X_train'];c=d['code_train'].astype(int);bt=d['batch_train'].astype(int)
        assert np.all(np.isfinite(x)) and x.shape[1]==2000 and (c==hid).any()==(b=='full')
        assert np.array_equal(np.bincount(8*bt+c,minlength=8*len(bs)).reshape(-1,8),z['n_train'])
        for bi in range(len(bs)):
            mat=[]
            for j in (0,3,5,6,7):
                sub=x[(bt==bi)&(c==j)].astype(float)
                assert len(sub)>0 and np.max(abs(sub.mean(0)-z['mu_train'][bi,j]))<1e-9
                mat.append(sub-sub.mean(0))
            yield bi,np.concatenate(mat,axis=0),[len(a) for a in mat]
```

## simplex · 原文件第 75–95 行

```python
def simplex(x,y):
    # Enumerate simplex faces using the equality-constrained KKT equations.
    guard()
    p=x.shape[-1];x=x.reshape(-1,p);y=y.ravel()
    assert 2<=p<=5 and len(x)==len(y)
    gram=x.T@x/len(y);rhs=x.T@y/len(y)
    best=None
    for bits in range(1,1<<p):
        idx=[j for j in range(p) if bits&(1<<j)]
        if len(idx)==1:small=np.ones(1)
        else:
            m=np.ones((len(idx)+1,len(idx)+1))
            m[-1,-1]=0;m[:-1,:-1]=gram[np.ix_(idx,idx)]
            small=np.linalg.lstsq(m,np.r_[rhs[idx],1.],rcond=None)[0][:-1]
        if small.min()<-1e-10:continue
        w=np.zeros(p);w[idx]=np.maximum(small,0.);w/=w.sum()
        loss=w@gram@w-2*w@rhs
        if best is None or loss<best[0]:best=(loss,w)
    w=best[1]
    assert np.isfinite(w).all()
    return w
```

## project · 原文件第 102–105 行

```python
def project(P,x):
    # input shapes batch, optional condition, genes, [features]
    if x.ndim==4:P=P[:,None]
    return P.swapaxes(-2,-1)@(P@x)
```
