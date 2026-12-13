# paired_anchor/score.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `f510c884678a5717b4392f678763ebbd93ce662710652b0d15d14347691182bc`。

## metric · 原文件第 33–40 行

```python
def metric(p,y):
    def pair(x,z):
        xc=x-np.mean(x);zc=z-np.mean(z)
        xx=np.dot(xc,xc);zz=np.dot(zc,zc)
        return [np.dot(xc,zc)/np.sqrt(xx*zz) if min(xx,zz)>1e-20 else np.nan,
                1-np.dot(x-z,x-z)/zz if zz>1e-20 else np.nan]
    ix=np.argsort(np.abs(y),kind='stable')[-20:]
    return np.array(pair(p,y)+pair(p[ix],y[ix]))
```
