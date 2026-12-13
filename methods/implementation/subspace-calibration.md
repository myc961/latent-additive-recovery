# subspace/calibration.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `a9ff6f256bf4277b2761063eaf95fc96a927b25a49670380f3b95111a82abbdf`。

## feat · 原文件第 22–40 行

```python
def feat(f,y):
    # f: seed,batch,gene. y: batch,visible condition,gene
    m=y.mean(axis=1)
    yc=y-m[:,None,:]
    _,sigma,basis=np.linalg.svd(yc,full_matrices=False)
    rank=(sigma>sigma[:,[0]]*1e-10).sum(1)
    assert (rank<=y.shape[1]-1).all()
    basis=basis*(sigma>sigma[:,[0]]*1e-10)[:,:,None]
    out={}
    for flag in (0,1):
        c=flag*m
        x=f-c
        out['Sub'+str(flag)+'0']=(c,x,None)
        for tag,u in [('Sub'+str(flag)+'1',basis),('Sham'+str(flag),basis[:,:,perm])]:
            px=((x.transpose(1,0,2)@u.transpose(0,2,1))@u).transpose(1,0,2)
            rem=x-px
            assert abs((px*rem).sum(2)).max()<1.e-9
            out[tag]=(c,px,rem)
    return out,rank
```

## scalar · 原文件第 41–43 行

```python
def scalar(v,t):
    den=(v*v).sum()
    return float(np.clip((v*t).sum()/den,0,1)) if den>0 else 1.
```
