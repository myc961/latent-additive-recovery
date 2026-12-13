"""Verify the four-method archive. Optionally render all 16 hexbin plates.

Run from the repository root
    python gallery/replay.py
    python gallery/replay.py --render gallery/plots
"""
import argparse
import csv
import hashlib
import itertools
from pathlib import Path

import numpy as np


HERE = Path(__file__).resolve().parent
METRICS = ('ate_pearson', 'ate_r2', 'top20_pearson', 'top20_r2')
MODELS = ('Base', 'Tune001', 'SumABC', 'CellFMPT')
SEEDS = (1905, 1906, 1907, 42, 314, 2718)
SETS = ('GSE90063', 'GSE211862')
BUDGETS = ('zero', 'full')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def direction(r):
    return r['dataset'], r['budget'], int(r['panel']), r['target']


def pair_metrics(y, p):
    """Columns correspond to genes. The two leading axes index model and seed."""
    y0 = y - y.mean()
    p0 = p - p.mean(axis=-1, keepdims=True)
    ss_y = np.sum(y0**2)
    ss_p = np.sum(p0**2, axis=-1)
    require(ss_y > 1e-20 and (ss_p > 1e-20).all(), 'Undefined correlation')
    r = np.sum(y0*p0, axis=-1) / np.sqrt(ss_y*ss_p)
    r2 = 1 - np.sum((p-y)**2, axis=-1)/ss_y
    return r, r2


def evaluate(y, p):
    top = np.argsort(np.abs(y), kind='stable')[-20:]
    return np.stack((*pair_metrics(y, p), *pair_metrics(y[top], p[..., top])), axis=-1)


def verify(csv_path):
    raw = HERE / 'effects.npz'
    require(hashlib.sha256(raw.read_bytes()).hexdigest() ==
            'fb0e5bd4dc99bcd3d78ea4ed7a1aaedd3bb49faa5863417565103ed6417d2317',
            'Vector archive checksum mismatch')
    with np.load(raw, allow_pickle=False) as z:
        genes, truth, pred = z['genes'], z['truth'], z['predictions']
        require(tuple(z['methods']) == MODELS and tuple(z['seeds']) == SEEDS, 'Axis order')
    require(truth.shape == genes.shape == (48, 2000), 'Reference shape')
    require(pred.shape == (48, 4, 6, 2000), 'Prediction shape')
    require(np.isfinite(pred).all() and np.isfinite(truth).all(), 'Invalid values')
    rows = sorted(read(HERE/'directions.csv'), key=lambda t: int(t['truth_row']))
    require(len(rows) == len(set(map(direction, rows))) == 48, 'Direction keys')
    for ds, budget, panel in itertools.product(SETS, BUDGETS, range(1, 5)):
        r = [t for t in rows if direction(t)[:3] == (ds, budget, panel)]
        require(len(r) == 3 and len(set(t['atoms'] for t in r)) == 1, 'Panel count')
        require(sorted(t['target'] for t in r) == sorted(r[0]['atoms'].split('+')), 'Rotations')
    scores = {}
    for r in read(csv_path):
        if r['method'] not in MODELS:
            continue
        key = (*direction(r), r['method'], int(r['seed']))
        require(key not in scores, f'Duplicate result {key}')
        scores[key] = np.array([float(r[k]) for k in METRICS])
    means = []
    worst = 0.0
    for i, row in enumerate(rows):
        require(i == int(row['truth_row']) and len(set(genes[i])) == 2000, 'Row or gene keys')
        require(hashlib.sha256(truth[i].astype('<f8').tobytes()).hexdigest()
                == row['truth_sha256'], 'Reference checksum mismatch')
        require(hashlib.sha256('\n'.join(genes[i]).encode()).hexdigest()
                == row['genes_sha256'], 'Gene order mismatch')
        vals = evaluate(truth[i], pred[i])
        for m, method in enumerate(MODELS):
            for j, seed in enumerate(SEEDS):
                key = (*direction(row), method, seed)
                diff = float(np.max(np.abs(vals[m, j]-scores.pop(key))))
                require(diff < 1e-9, f'{key} mismatched scores, maximum error {diff}')
                worst = max(worst, diff)
        means.append(vals.mean(axis=1))
    require(not scores, 'Unmatched result rows')
    means = np.array(means)
    print(f'Verified 1,152 predictions and 4,608 scores. Max absolute error {worst:.3g}.')
    for method, values in zip(MODELS, means.mean(axis=0)):
        print(f'{method:10s}', '  '.join(f'{v:.6f}' for v in values))
    return rows, truth, pred, means


def render(rows, truth, pred, means, folder):
    import matplotlib as mpl
    from matplotlib.backends.backend_agg import FigureCanvasAgg
    from matplotlib.figure import Figure

    folder.mkdir(exist_ok=True, parents=True)
    ink, soft, teal = '#123648', '#405d69', '#00685f'
    # Preserve the full range and a common axis scale per target, including other
    # panels and the second protocol. Each bin counts gene-by-seed observations.
    lims = {}
    for i, row in enumerate(rows):
        key = row['dataset'], row['target']
        hi = max(np.max(np.abs(truth[i])), np.max(np.abs(pred[i])))
        lims[key] = max(lims.get(key, 0), np.ceil(1.08*hi*10)/10)
    width, height = 17.8, 17.6
    inch = 3.60
    dx, dy = 4.04, 4.88
    scale = mpl.colors.LogNorm(1, 12000)
    for ds, budget, panel in itertools.product(SETS, BUDGETS, range(1, 5)):
        select = [i for i, t in enumerate(rows) if direction(t)[:3] == (ds, budget, panel)]
        it = rows[select[0]]
        fig = Figure(figsize=(width, height), dpi=135, facecolor='white')
        FigureCanvasAgg(fig)

        def label(x, y, s, size=14, color=ink, ha='left', bold=False, **kwargs):
            fig.text(x/width, 1-y/height, s, color=color, fontsize=size,
                     ha=ha, va='center', weight='bold' if bold else 'normal', **kwargs)

        def rule(y, col):
            fig.add_artist(mpl.lines.Line2D([0.035, 0.976], [1-y/height]*2,
                           color=col, linewidth=1.0, transform=fig.transFigure))

        label(.63, .43, ds+'   /   '+('Zero' if budget=='zero' else 'Full')+
              '   /   Panel '+str(panel), 23, bold=True)
        label(17.27, .43, '  +  '.join(it['atoms'].split('+')), 20, teal, 'right', True)
        label(.64, .91, 'Observed and predicted single-target effects across 2,000 genes. '
              'Scores are means of six seed-specific evaluations.', 15, soft)
        rule(1.24, '#91b5b4')
        for m, name in enumerate(('LatentAdditive', 'Tune001', 'SumABC', 'CellFMPT')):
            center = 1.54+dx*m+inch/2
            label(center, 1.61, name, 19, ink if m==0 else teal, 'center', True)
        for r, i in enumerate(select):
            row = rows[i]
            target = row['target']
            extent = lims[ds, target]
            top = 2.62+r*dy
            label(.67, top+inch/2-.17, target, 14.5, ink, 'center', True)
            label(.67, top+inch/2+.13, 'n = '+row['target_test'], 11.8, soft, 'center')
            if r:
                rule(top-.93, '#c9dadd')
            for m in range(4):
                x0 = 1.54+m*dx
                rp, r2, tp, t2 = means[i, m]
                for z, (k, u, v) in enumerate((('ATE', rp, r2), ('Top20', tp, t2))):
                    line = top-.49+z*.29
                    label(x0+.03, line, k, 12.1, soft, 'left', True)
                    label(x0+2.08, line, f'r {u:.4f}', 12.7, ink, 'right', not z)
                    label(x0+inch-.01, line, f'R² {v:.4f}', 12.7, ink, 'right', not z)
                ax = fig.add_axes([x0/width, 1-(top+inch)/height, inch/width, inch/height])
                a, b = np.tile(truth[i], 6), pred[i, m].reshape(-1)
                d = ax.hexbin(a, b, gridsize=48, mincnt=1, cmap='viridis', norm=scale,
                              extent=(-extent, extent, -extent, extent), linewidths=0)
                require(int(d.get_array().sum())==12000, 'Bin count mismatch')
                ax.plot([-extent, extent], [-extent, extent], color='#677882', lw=1.1,
                        linestyle=(0, (4, 4)), zorder=0.8)
                ax.set_axisbelow(True)
                ax.axhline(0, color='#d6e2e8', lw=.75, zorder=.2)
                ax.axvline(0, color='#d6e2e8', lw=.75, zorder=.2)
                tick = max(0.1, np.floor(extent*.75*10)/10)
                if extent > 1:
                    tick = np.floor(extent*.8*2)/2
                ax.set(xticks=[-tick,0,tick], yticks=[-tick,0,tick],
                       xlim=(-extent, extent), ylim=(-extent, extent))
                ax.tick_params(axis='both', labelsize=11.5, colors=soft, length=3.2)
                ax.tick_params(axis='y', labelleft=(m==0))
                for side in ('top','right'):
                    ax.spines[side].set_visible(False)
                for side in ('left','bottom'):
                    ax.spines[side].set_color('#94abb4')
        label(.66, 3.05, 'Predicted', 12.0, soft, 'center')
        label(.66, 3.31, 'effect  ↑', 12.0, soft, 'center')
        label(9.4, 16.52, 'Observed effect', 14, soft, 'center', True)
        rule(16.80, '#91b5b4')
        label(.65, 17.18, 'Dashed line: perfect agreement.   n: held-out single-target cells.', 12.5, soft)
        label(12.55, 17.18, 'Gene–seed pairs per bin', 12.0, soft, 'right')
        cax = fig.add_axes([12.82/width, .48/height, 4.31/width, .115/height])
        cb = fig.colorbar(d, cax=cax, orientation='horizontal', ticks=[1,10,100,1000,12000])
        cb.set_ticklabels(['1','10','100','1,000','12,000'])
        cb.ax.tick_params(labelsize=10.5, colors=soft, length=2)
        cb.ax.minorticks_off()
        cb.outline.set_linewidth(.4)
        fig.savefig(folder/f'{ds}-{budget}-p{panel}.png', dpi=135, facecolor='white')
        fig.clear()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--scores', type=Path, default=HERE.parent/'results'/'main.csv')
    parser.add_argument('--render', type=Path, metavar='OUTPUT_DIR')
    args = parser.parse_args()
    values = verify(args.scores)
    if args.render:
        render(*values, args.render)
        print('Wrote 16 figures with 192 panels.')


if __name__ == '__main__':
    main()
