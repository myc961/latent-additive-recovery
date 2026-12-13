# boost/core.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `1c24e89de8e5956eda8d3f200c89e347123339fdba92f2e74d71cf7fc888c043`。

## feats · 原文件第 73–74 行

```python
def feats(b,c):
    return ([0,1]+([2] if b=='full' else [])+([3,4] if c[1]=='1' else [])+([5,6,7,8] if c[0]=='1' else []))
```

## pack · 原文件第 75–85 行

```python
def pack(data,s):
    a,y,v,vy,q=fg.data(data,s)
    a,y,v,vy=(x.numpy().astype(np.float64) for x in (a,y,v,vy))
    b=data[0];nt,nv=(6,3) if b=='full' else (2,2)
    assert (a.shape,y.shape,v.shape,vy.shape,q.shape)==((nt,2000,9),(nt,2000),(nv,2000,9),(nv,2000),(data[4],2000,9))
    parts=(a,y,v,vy,q)
    h=hashlib.sha256()
    for x in parts:
        assert np.isfinite(x).all()
        h.update(x.tobytes(order='C'))
    return parts,h.hexdigest()
```

## arrays · 原文件第 86–94 行

```python
def arrays(parts,b,c):
    a,y,v,vy,q=parts
    channels=feats(b,c)
    X=np.ascontiguousarray(np.vstack((a.reshape(-1,9),v.reshape(-1,9)))[:,channels])
    Q=np.ascontiguousarray(q.reshape(-1,9)[:,channels])
    Y=np.r_[y.ravel(),vy.ravel()]
    offset=X[:,0] if c[2]=='1' else 0.
    query_offset=Q[:,0] if c[2]=='1' else 0.
    return X,Q,Y,offset,query_offset,y.size
```

## pairloss · 原文件第 95–97 行

```python
def pairloss(f,y,offset,n):
    d=(f+offset-y)**2
    return float(d[:n].mean()),float(d[n:].mean())
```

## fit · 原文件第 98–114 行

```python
def fit(parts,b,s,c,it):
    X,Q,y,offset,qoff,n=arrays(parts,b,c)
    model=HistGradientBoostingRegressor(random_state=s,max_iter=it,**PARAMS)
    guard(True)
    model.fit(X[:n],(y-offset)[:n])
    assert model.n_iter_==it and model.n_trees_per_iteration_==1
    curve=np.array([pairloss(p,y,offset,n) for p in model.staged_predict(X)])
    assert curve.shape==(it,2) and np.isfinite(curve).all()
    best=int(curve[:,1].argmin())+1
    pred=next(itertools.islice(model.staged_predict(Q),best-1,None))+qoff
    trees=[a[0].nodes for a in model._predictors]
    nodes=np.concatenate(trees)
    assert not nodes['is_categorical'].any()
    return dict(length=np.array(list(map(len,trees)),dtype=np.int16),nodes=nodes,
          intercept=np.array([float(model._baseline_prediction.ravel()[0])]),
          features=np.array(feats(b,c),dtype=np.int16),best=np.array([best],dtype=np.int16),
          curve=curve,pred=pred.reshape(-1,2000))
```
