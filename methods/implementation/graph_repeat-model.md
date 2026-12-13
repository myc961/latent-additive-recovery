# graph_repeat/model.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `e167f4fcd14b3a08dbd1a4ca14707b45dc6af676fb0493994a8fba0df574b27f`。

## base · 原文件第 34–37 行

```python
def base(nb):
    return LatentAdditive(n_genes=2000,n_perts=3,transform=None,context={'batch_count':nb},evaluation=None,
        n_layers=2,encoder_width=128,decoder_width=128,latent_dim=32,softplus_output=False,
        inject_covariates_encoder=True,inject_covariates_decoder=True,dropout=.1)
```

## ChatLayer · 原文件第 47–58 行

```python
class ChatLayer(nn.Module):
    def __init__(self):
        super().__init__()
        self.aj=nn.Linear(W,W,bias=False)
        self.ai=nn.Linear(W,W,bias=False)
        self.fuse_i=nn.Linear(W,W,bias=False)
        self.fuse_j=nn.Linear(W,W,bias=False)
        self.register_buffer("neighbors",NEIGHBORS)
    def forward(self,x):
        neighbor=x[:,self.neighbors]
        weight=torch.tanh(self.aj(x)[:,self.neighbors]+self.ai(x).unsqueeze(2))
        return self.fuse_i(x)+self.fuse_j((weight*neighbor).mean(2))
```

## Chat · 原文件第 59–69 行

```python
class Chat(nn.Module):
    def __init__(self):
        super().__init__()
        self.input=nn.Linear(NF,W)
        self.layers=nn.ModuleList([ChatLayer(),ChatLayer()])
        self.norms=nn.ModuleList([nn.LayerNorm(W),nn.LayerNorm(W)])
        self.head=nn.Linear(W,32,bias=False)
    def forward(self,x):
        x0=x=F.relu(self.input(x))
        for layer,norm in zip(self.layers,self.norms): x=norm(layer(x)+x0)
        return self.head(x)
```

## Variant · 原文件第 71–102 行

```python
class Variant(nn.Module):
    def __init__(self,nb,method,seed):
        super().__init__()
        assert method in METHODS+['Base','CHAT-GNN']
        self.net=base(nb)
        self.method=method
        mask=((torch.arange(8)[:,None] & torch.tensor([[1,2,4]]))>0).float()
        self.register_buffer('sets',mask)
        self.register_buffer('features',torch.cat([mask,mask.mean(-1,keepdim=True)],1)[None])
        with torch.random.fork_rng(devices=[]):
            torch.random.default_generator.manual_seed(4201+seed-1905)
            if method in ('Base','Effect'):self.branch=None
            else:
                self.branch=Chat()
                if method=='CHAT-GNN_Rewired':
                    p=np.array([0,3,5,6,7,4,2,1])
                    adj=np.zeros_like(ADJ);adj[np.ix_(p,p)]=ADJ
                    assert not (ADJ*adj).any() and (adj.sum(1)==3).all()
                    changed=torch.from_numpy(np.stack([np.flatnonzero(row) for row in adj]))
                elif method=='CHAT-GNN_Self':
                    changed=torch.arange(8)[:,None].repeat(1,3)
                else:changed=NEIGHBORS
                for layer in self.branch.layers:layer.neighbors=changed.clone()
                nn.init.zeros_(self.branch.head.weight)
    def correction(self,bc,which):
        z=self.branch(self.features)[0]
        return which@(z-z[:1])
    def forward(self,x,dose,bc,which):
        z=self.net.gene_encoder(torch.cat([x,bc],1))
        u=self.net.pert_encoder(dose)
        if self.branch is not None:u=u+self.correction(bc,which)
        return self.net.decoder(torch.cat([z+u,bc],1),library_size=None)
```
