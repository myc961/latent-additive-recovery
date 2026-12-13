"""Check exported losses and redraw the training panels. No model fitting.

python learning-curves/redraw.py --check     # standard library only
python learning-curves/redraw.py             # Pillow and DejaVu Sans
"""
from pathlib import Path
from collections import defaultdict, Counter
from functools import lru_cache
import argparse, csv, math, importlib.util
HERE = Path(__file__).resolve().parent
SEEDS = ('1905','1906','1907','42','314','2718')
PHASES = ('Base','Mean00','Dual111')


def records(name):
    with (HERE/name).open(encoding='utf-8-sig') as stream:
        yield from csv.DictReader(stream)


def key(r):
    return tuple(r[f] for f in ('dataset','budget','panel','target','seed','phase'))


def check():
    if not __debug__:
        raise RuntimeError('Run without -O for verification.')
    info = {}
    traces = defaultdict(list)
    for r in records('checkpoints.csv'):
        k = key(r)
        assert k not in info and k[4] in SEEDS and k[5] in PHASES
        assert k[3] in r['triplet'].split('+')
        info[k] = r
    for r in records('traces.csv'):
        k = key(r)
        assert (not r['objective']) == (k[5]=='Base' and k[4]=='1905')
        t = int(r['step'])
        train, val = float(r['train_mse']), float(r['val_mse'])
        obj = float(r['objective']) if r['objective'] else None
        assert all(math.isfinite(x) and x>=0 for x in [train, val, obj] if x is not None)
        traces[k].append((t, train, val, obj))
    assert info.keys()==traces.keys() and len(info)==864
    directions = sorted({k[:4] for k in info})
    assert len(directions)==48
    for d in directions:
        for s in SEEDS:
            for p in PHASES:
                k = d+(s,p)
                a, m = traces[k], info[k]
                assert len(a)==int(m['records']) and a[-1][0]==int(m['last'])
                assert [v[0] for v in a] == list(range(int(p=='Base'), a[-1][0]+1))
                assert p!='Mean00' or a[-1][0]==40
                assert p!='Dual111' or a[-1][0]<=100
                best = min(a,key=lambda v:v[2])
                assert best[0] == int(m['selected'])
                assert [a[0][2],best[2],a[-1][2]] == [float(m[n]) for n in ('val_start','val_selected','val_last')]
    expected = {'Base':35022,'Mean00':11808,'Dual111':6675}
    assert Counter({p:sum(len(a) for k,a in traces.items() if k[5]==p) for p in PHASES})==expected
    print(f'{len(directions)} directions, {len(info)} traces, {sum(map(len,traces.values()))} observations verified.')
    return info, traces, directions


def font_dir():
    candidates = [Path('/usr/share/fonts/truetype/dejavu'), Path('/usr/local/share/fonts')]
    spec = importlib.util.find_spec('matplotlib')
    if spec and spec.origin:
        candidates.insert(0,Path(spec.origin).parent/'mpl-data'/'fonts'/'ttf')
    for directory in candidates:
        if all((directory/f'DejaVuSans{s}.ttf').is_file() for s in ('','-Bold')):
            return directory
    raise FileNotFoundError("Install matplotlib to supply DejaVu Sans.")


@lru_cache(None)
def font(size,bold=False):
    from PIL import ImageFont
    return ImageFont.truetype(str(font_dir()/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),size)


def draw_page(key4,info,traces,output):
    from PIL import Image, ImageDraw
    dataset,budget,panel,target=key4
    navy='#153646'
    muted='#425E70'
    teal='#00685C'
    orange='#A53F17'
    grid='#DCE5E9'
    image = Image.new('RGB',(1860,2230),'white')
    draw = ImageDraw.Draw(image)
    def text(x,y,label,size=25,color=navy,bold=False,anchor='lm',space=0):
        f=font(size,bold)
        box=draw.textbbox((x,y),str(label),font=f,anchor=anchor)
        assert min(box)>0 and box[2]<image.width and box[3]<image.height
        assert not space or box[2]-box[0] <= space, (label,space)
        draw.text((x,y),str(label),font=f,anchor=anchor,fill=color)
    draw.rectangle((0,0,1859,10),fill=teal)
    text(36,63,f'{dataset}   /   {budget.capitalize()}   /   Triplet {panel}   /   {target}',44,bold=True)
    text(1820,63,'6 seeds',32,muted,True,'rm')
    for x,c,s in [(42,teal,'Training'),(293,orange,'Validation MSE')]:
        draw.line((x,125,x+55,125),fill=c,width=6)
        text(x+70,125,s,27,c,True)
    draw.ellipse((672,114,694,136),outline=navy,width=4)
    text(716,125,'Selected checkpoint',27,navy,True)
    text(1820,125,'Independent y-ranges for each trace',26,muted,False,'rm')
    for col,(name,detail) in enumerate([
        ('LatentAdditive','Base  /  training MSE  /  epoch'),
        ('Tune001','Mean00  /  weighted MSE  /  step'),
        ('SumABC','Dual111  /  scaled MSE  /  step')]):
        x=112+col*575
        draw.rectangle((x,174,x+564,272),fill=navy)
        text(x+282,202,name,32,'white',True,'mm')
        text(x+282,244,detail,24,'#D5F1EC',False,'mm')
    text(56,225,'Seed',24,muted,True,'mm')
    for row,seed in enumerate(SEEDS):
        top=290+row*304
        draw.rectangle((18,top,1844,top+300),fill='#F1F6F8' if row%2==0 else 'white')
        text(57,top+150,seed,26,navy,True,'mm')
        for col,phase in enumerate(PHASES):
            k=key4+(seed,phase)
            data=traces[k]
            chosen=int(info[k]['selected'])
            x=112+575*col
            left,right=x+176,x+538
            start,stop=data[0][0],data[-1][0]
            def xx(t):
                return round(left+(right-left)*(t-start)/(stop-start))
            if col:draw.line((x-4,top+8,x-4,top+292),fill='#B4C7CF',width=2)
            text(left,top+28,'Selected '+str(chosen),24,navy,True)
            text(right,top+28,'End '+str(stop),24,muted,False,'rm')
            for j,(color,field) in enumerate([(teal,1 if phase=='Base' else 3),(orange,2)]):
                ys=[t[field] for t in data]
                y1=top+64+j*109
                y2=y1+78
                lo,hi=min(ys),max(ys)
                def yy(v):
                    return (y1+y2)//2 if hi==lo else round(y2-(v-lo)*(y2-y1)/(hi-lo))
                labels=[format(n,'.4g') for n in (hi,lo)]
                digits=4
                while lo!=hi and labels[0]==labels[1]:
                    digits+=1
                    labels=[format(n,f'.{digits}g') for n in (hi,lo)]
                for y,txt in zip((y1,y2),labels):
                    text(left-16,y,txt,22,color,False,'rm',156)
                    draw.line((left,y,right,y),fill='#C7D8DE',width=2)
                for y in range(y1,y2,10):
                    draw.line((xx(chosen),y,xx(chosen),min(y+5,y2)),fill=muted,width=2)
                coords=[(xx(r[0]),yy(r[field])) for r in data]
                draw.line(coords,fill=color,width=4,joint='curve')
                cx,cy=coords[chosen-start]
                draw.ellipse((cx-7,cy-7,cx+7,cy+7),fill='white',outline=navy,width=3)
            for t in (start,(start+stop)//2,stop):
                text(xx(t),top+278,t,22,muted,False,'mm')
    text(34,2154,'Base is shared by all four methods. CellFMPT fits validation weights without a new training loop.',26,navy)
    text(34,2198,'Step 0 starts from the selected Base model. Lines connect recorded observations without smoothing.',25,muted)
    output.mkdir(parents=True,exist_ok=True)
    image.save(output/f'panel{panel}-{target}.png',dpi=(180,180))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check',action='store_true',help='Verify without plotting.')
    parser.add_argument('--output',type=Path,default=HERE/'plots')
    options=parser.parse_args()
    info,traces,directions=check()
    if not options.check:
        for unit in directions:
            draw_page(unit,info,traces,options.output/f'{unit[0]}-{unit[1]}')
        print(f'{len(directions)} panels written.')
