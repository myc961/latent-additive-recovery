"""Verify the released effect vectors, scores, seed means and exploratory rankings offline.
Run from any directory with Python >=3.10 and NumPy. No model fitting or downloads.
"""
import csv
import itertools
import math
import statistics
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent
SETS = list(itertools.product(("GSE90063", "GSE211862"), ("zero", "full")))
COLS = ("ate_pearson", "ate_r2", "top20_pearson", "top20_r2")
MODELS = ("Base", "Tune001", "SumABC", "CellFMPT")
SEEDS = ("1905", "1906", "1907", "42", "314", "2718")
BL = ("TrainMean", "PartnerSubtraction", "TripleMinusPair", "TripleCorrection", "Zero")


def rows(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as h:
        return list(csv.DictReader(h))


def require(test, context):
    if not test:
        raise ValueError(context)


def vals(r, prefix=""):
    return tuple(float(r[prefix+k]) if r[prefix+k] else None for k in COLS)


def match(actual, expected, ident):
    for key, a, b in zip(COLS, actual, expected):
        ok = a is None and b is None
        if a is not None and b is not None:
            ok = math.isfinite(a) and math.isfinite(b) and abs(a-b) < 1e-9
        require(ok, (ident, key, a, b))


def avg(xs):
    return tuple(statistics.fmean(v) if None not in v else None for v in zip(*xs))


def diff(a, b):
    return tuple(x-y if None not in (x, y) else None for x, y in zip(a, b))


def score(p, y):
    """Full-panel Pearson and predictive R², followed by the same pair on Top20."""
    require(p.shape == y.shape == (2000,) and np.isfinite([p, y]).all(), "invalid vectors")
    def pair(x, t):
        a, b = x-x.mean(), t-t.mean()
        vx, vy = a@a, b@b
        r = (a@b)/np.sqrt(vx*vy) if min(vx, vy)>1e-20 else None
        r2 = 1 - ((x-t)@(x-t))/vy if vy>1e-20 else None
        return r, r2
    top = np.argsort(abs(y), kind="stable")[-20:]
    return pair(p, y) + pair(p[top], y[top])


def direction(r):
    return r["dataset"], r["budget"], r["panel"], r["target"]


def setting(r):
    return r["dataset"], r["budget"]


def keyed(table, key):
    out = {key(r): r for r in table}
    require(len(out) == len(table), "duplicate rows")
    return out


def verify_primary():
    model = keyed(rows("results/main.csv"), lambda r: (*direction(r),r["method"],r["seed"]))
    fixed = keyed(rows("results/baselines.csv"), lambda r: (*direction(r),r["method"]))
    folds = keyed(rows("protocol/folds.csv"), direction)
    public = keyed(rows("gallery/directions.csv"), direction)
    require(len(folds)==len(public)==48 and len(model)==1152 and len(fixed)==264, "coverage")
    group_scores, target_scores = defaultdict(list), defaultdict(list)
    with np.load(ROOT/"gallery/effects.npz", allow_pickle=False) as effects, np.load(
            ROOT/"results/baseline-vectors.npz", allow_pickle=False) as raw:
        require(tuple(effects["methods"].astype(str)) == MODELS, "method order")
        require(tuple(effects["seeds"].astype(str)) == SEEDS, "seed order")
        predictions, truth = effects["predictions"], effects["truth"]
        require(predictions.shape == (48,4,6,2000) and truth.shape == (48,2000), "shape")
        require({int(r["truth_row"]) for r in public.values()} == set(range(48)), "rows")
        for d, f in folds.items():
            dataset, budget, panel, target = d
            require(all(f[k] == public[d][k] for k in f), ("fold metadata", d))
            i = int(public[d]["truth_row"])
            stem = f"{budget}__panel{panel}__{dataset}_{target}__"
            require(np.allclose(raw[stem+"truth"],truth[i],rtol=0,atol=1e-9), ("truth", d))
            require(int(f["target_test"])>0, d)
            for col in ("target_train", "target_val"):
                require((int(f[col])==0) if budget=="zero" else (int(f[col])>0), (d,col))
            for j,m in enumerate(MODELS):
                for k,s in enumerate(SEEDS):
                    key = (*d,m,s)
                    v = score(predictions[i,j,k],truth[i])
                    match(v, vals(model[key]), key)
                    group_scores[dataset,budget,m].append(v)
                    target_scores[(*d,m)].append(v)
            for m in BL + (("ObservedFullMean",) if budget=="full" else ()):
                key = (*d,m)
                v = score(raw[stem+m],truth[i])
                match(v,vals(fixed[key]),key)
                group_scores[dataset,budget,m].append(v)
                target_scores[key].append(v)
    for file, vals_by_key, make_key in [
            ("results/scores-summary.csv",group_scores,lambda r:(*setting(r), r["method"])),
            ("results/scores-per-target.csv",target_scores,lambda r:(*direction(r), r["method"]))]:
        table = keyed(rows(file), make_key)
        require(set(table)==set(vals_by_key),file)
        for k, bucket in vals_by_key.items():
            match(avg(bucket),vals(table[k]),k)
    triplets = defaultdict(list)
    for (ds,b,p,t,m), scores in target_scores.items():
        triplets[ds,b,p,m].append(avg(scores))
    triple_table = keyed(rows("results/scores-per-triplet.csv"),lambda r:(*setting(r),r["panel"],r["method"]))
    require(set(triplets)==set(triple_table),"triplet keys")
    for k,v in triplets.items():
        require(len(v)==3,k)
        match(avg(v),vals(triple_table[k]),k)
    print("PASS: 1,152 model and 264 baseline scores from 2,000-gene vectors; target, triplet and setting summaries.")
    return model, set(folds)


def verify_exploration(model, directions):
    # These rows contain scores, not the 188 other prediction tensors.
    root = "results/exploration/"
    per_seed, per_direction = defaultdict(list), defaultdict(list)
    unique = set()
    for ds,b in SETS:
        for r in rows(root+f"targets/{ds}-{b}.csv"):
            d,m,s = direction(r),r["method"],r["seed"]
            k = (*d,m,s)
            require(k not in unique and d in directions and s in SEEDS and d[:2]==(ds,b), k)
            unique.add(k)
            if m in MODELS:
                match(vals(r),vals(model[k]),k)
            per_seed[ds,b,m,s].append(vals(r))
            per_direction[ds,b,m,d[2],d[3]].append(vals(r))
    methods = {k[-2] for k in unique}
    require(len(methods)==192 and len(unique)==55296, "exploration coverage")
    seed_table = keyed(rows(root+"by-seed.csv"),lambda r:(*setting(r),r["method"],r["seed"]))
    summary = keyed(rows(root+"summary.csv"),lambda r:(*setting(r),r["method"]))
    require(len(seed_table)==5760 and len(summary)==960, "aggregate counts")
    for m in methods:
        for s in SEEDS:
            per_seed["all","all",m,s] = [avg(per_seed[ds,b,m,s]) for ds,b in SETS]
    for ds,b in SETS+[("all","all")]:
        for m in methods:
            for s in SEEDS:
                key = ds,b,m,s
                match(avg(per_seed[key]),vals(seed_table[key]),key)
            key = ds,b,m
            v = avg([avg(per_seed[ds,b,m,s]) for s in SEEDS])
            match(v,vals(summary[key]),key)
            ref = vals(summary[ds,b,"Base"])
            match(diff(v,ref),vals(summary[key],"delta_"),key)
    print("PASS: 55,296 archived records, 5,760 per-seed aggregates and 960 summaries for 192 configurations.")
    for m in MODELS:
        r=summary["all","all",m]
        print(f"{m:12} ATE-Pearson {float(r['ate_pearson']):.6f}   delta {float(r['delta_ate_pearson']):+.6f}")


if __name__ == "__main__":
    verify_exploration(*verify_primary())
