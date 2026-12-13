# mean_ema/train.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `e2ae3271836d39d76f2f7edb0ebdcf3b53aaa43189b7298806978ac297c978e0`。

## optimize · 原文件第 93–120 行

```python
def optimize(origin,forward,cfg):
    net=copy.deepcopy(origin).requires_grad_(True).eval()
    ema=copy.deepcopy(origin).requires_grad_(False).eval()
    params=list(net.parameters());shadow=list(ema.parameters())
    opt=torch.optim.Adam(params,lr=3.e-5,foreach=True)
    history=[];best={};states={};vec={};step_at={}
    for j in range(41):
        guard()
        opt.zero_grad(set_to_none=True)
        for k,obj in enumerate((net,ema)):
            code=cfg+str(k)
            with torch.set_grad_enabled(k==0 and j<40):
                pred,tr,weighted,val=forward(obj)
                loss=tr if cfg=='1' else weighted
                values=torch.stack([loss,tr,val]).detach().cpu().tolist()
                assert all(np.isfinite(values)),(code,j,values)
                history.append(dict(code=code,step=j,loss=values[0],train_mse=values[1],val_mse=values[2]))
                if values[2]<best.get(code,float('inf')):
                    best[code]=values[2];step_at[code]=j
                    states[code]={name:t.detach().clone() for name,t in obj.state_dict().items()}
                    vec[code]=pred.detach().clone()
                if k==0 and j<40:loss.backward()
        if j<40:
            guard()
            torch.nn.utils.clip_grad_norm_(params,1.,error_if_nonfinite=True)
            opt.step()
            with torch.no_grad():torch._foreach_lerp_(shadow,params,0.1)
    return history,states,vec,step_at
```
