# pooled/pool.py · 实验实现节选

[配置与模块索引](../catalog/README.md) · [实现文件目录](README.md) · [可运行的核验入口](../../VERIFICATION.md)

以下为归档脚本的原始行，保留函数内部依赖和缩进，供核对方法。数据加载、环境配置与历史运行入口可能省略。各段需要原脚本上下文，无法单独执行。

原脚本 SHA-256 为 `cda35e0ff1edaa1f8c358f5bc7822b11b015af4072469037438a894bdb16f514`。

## recipes · 原文件第 70–82 行

```python
def recipes(preview):
    out={}
    for i in range(1,32):
        bits=format(i,'05b')
        letters=''.join(a for a,b in zip(ORDER,bits) if b=='1')
        if preview and 'N' in letters:continue
        label='Pool'+bits
        out[label]=dict(method=label,bits=bits,members=letters,size=len(letters),
                        fixed_main=int(bits=='11111'),sources=' + '.join(COMPONENTS[x][1] for x in letters),
                        **{'weight_'+c:1/len(letters) if c in letters else 0 for c in ORDER})
    count=4 if preview else 5
    check(Counter(r['size'] for r in out.values())=={k:math.comb(count,k) for k in range(1,count+1)},'subset inventory')
    return out
```

## compute · 原文件第 136–195 行

```python
def compute(preview,book,tables):
    codes=['Base',*book]
    active=ORDER[:-1] if preview else ORDER
    lookup={code:np.array([active.index(v) for v in r['members']],int) for code,r in book.items()}
    logits={};directions=[];panels={};folds={};err=0.;avg_gap=0.
    rows=tables['more_seeds']
    for (s,b,f,m),t in rows.items():
        if m!='Base':continue
        ds,p,target=t['dataset'],int(t['panel']),t['target']
        atoms=tuple(sorted(t['atoms'].split('+')))
        check(s in SEEDS and (ds,b) in DB and 1<=p<=4 and f==f'panel{p}__{ds}_{target}','fold identity',f)
        check(len(set(atoms))==len(atoms)==3 and target in atoms and panels.setdefault((ds,p),atoms)==atoms,'triplet',f)
        check(folds.setdefault((ds,b,p,target),f)==f and int(t['target_test'])>0,'test metadata',f)
        check((int(t['target_train'])==int(t['target_val'])==0)==(b=='zero'),'single-target access',f)
    check(len(panels)==8 and len(folds)==48,'settings coverage')
    with ExitStack() as stack:
        bank={a:stack.enter_context(np.load(R/a/FILES[a][1],allow_pickle=False)) for a in tables}
        for name,z in bank.items():
            check(len(z.files)==len(set(z.files)),'duplicate array key',name)
        for (ds,b,p,target),f in sorted(folds.items()):
            stem=b+'__'+f+'__'
            y=vector(bank['more_seeds'],stem+'truth')
            for name,z in bank.items():
                check(np.array_equal(y,vector(z,stem+'truth')),'observed effects disagree',name,stem)
            top=np.argsort(np.abs(y),kind='stable')[-20:]
            other=sorted(range(2000),key=lambda k:abs(y[k]))[-20:]
            check(np.array_equal(top,other),'top 20 ordering')
            truth_hash=matrix_hash(y)
            for s in SEEDS:
                pref=stem+str(s)+'__'
                template=rows[s,b,f,'Base']
                labels={k:template[k] for k in ('dataset','budget','fold','panel','target','atoms','target_train','target_val','target_test')}
                single={}
                for letter in '0'+active:
                    name,src=('more_seeds','Base') if letter=='0' else COMPONENTS[letter]
                    record=tables[name][s,b,f,src]
                    check(all(record[k]==v for k,v in labels.items()),name,'direction metadata',pref)
                    x=vector(bank[name],pref+src)
                    err=max(err,numeric_check(score(x,y,top),[record[k] for k in MET],pref+src))
                    single[letter]=x
                matrix=np.stack([single[c] for c in active])
                for code in codes:
                    if code=='Base':
                        x=single['0'];members='Base';bits=''
                    else:
                        members=book[code]['members'];bits=book[code]['bits']
                        x=np.mean(matrix[lookup[code]],axis=0,dtype=np.float64)
                        # Rebuild from individual archive entries by the recorded recipe.
                        again=sum(single[k]*book[code]['weight_'+k] for k in active)
                        avg_gap=max(avg_gap,numeric_check(again,x,pref+code))
                        if len(members)==1:check(np.array_equal(x,single[members]),'singleton mismatch')
                    m=score(x,y,top)
                    err=max(err,numeric_check(m,independent(x,y,other),pref+code))
                    key=code,s,ds,b,p,target
                    check(key not in logits,'repeated pooled result')
                    logits[key]=m
                    directions.append(dict(seed=s,**labels,method=code,bits=bits,members=members,
                        **dict(zip(MET,m)),prediction_sha256=matrix_hash(x),truth_sha256=truth_hash))
    check(len(logits)==len(directions)==len(codes)*288,'pooled coverage')
    return directions,logits,panels,err,avg_gap
```
