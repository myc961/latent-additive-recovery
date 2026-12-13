# latent_difference/inputs.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `89cad1a56e12e2e0837c7864e6d16309bb5d141d292eb060ef6dff556b986c81`。

## partners · 原文件第 102–105 行

```python
def partners(j,support):
    use=[k for k in range(1,8) if not k&j and (support[:,k]>0).all() and (support[:,k|j]>0).all()]
    assert len(use) in (2,3)
    return use
```

## probe · 原文件第 107–128 行

```python
def probe(net,F,search,ctx):
    # The per-condition offset is constant across cells in eval mode. All eight real doses
    # and the counterfactual latent-space differences share exactly the same training controls.
    tags=torch.tensor([[(k>>i)&1 for i in range(3)] for k in range(8)],dtype=torch.float32)
    E=net.pert_encoder(tags)
    assert E.shape==(8,32)
    transported=torch.stack([E[0]+(E[k|j]-E[k]) for j,k in search])
    shifts=torch.cat([E,transported]).to(DEVICE)
    results=[];nb=len(ctx['bs']);net=net.to(DEVICE)
    for i,cells in enumerate(ctx['cells']):
        out=[]
        for a in range(0,len(cells),256):
            x=torch.as_tensor(cells[a:a+256],device=DEVICE)
            bc=torch.zeros(len(x),nb,device=DEVICE);bc[:,i]=1.
            latent=net.gene_encoder(torch.cat((x,bc),1))
            inp=torch.cat([latent[None]+shifts[:,None],bc[None].expand(len(shifts),-1,-1)],dim=2)
            y=net.decoder(inp.reshape(-1,32+nb),library_size=None).reshape(len(shifts),len(x),2000)
            out.append(y.detach().cpu().numpy())
        results.append(np.concatenate(out,1).mean(axis=1,dtype=float)-ctx['mu'][i])
    y=np.stack(results);err=float(np.max(abs(y[:,:8]-F)))
    assert np.isfinite(y).all() and err<5e-6,('ordinary dose disagreement',err)
    return E.numpy().astype(float),y[:,8:],err
```
