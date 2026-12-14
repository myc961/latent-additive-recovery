"""Validate scores, baselines and Markdown from the PRS ablation. Standard library only."""
from pathlib import Path
import csv
import hashlib
import itertools
import math
import statistics

D = Path(__file__).resolve().parent
ROOT = D.parents[1]
KEY = ("dataset", "budget", "panel", "target", "seed")
METRICS = ("ate_pearson", "ate_r2", "top20_pearson", "top20_r2")
METHODS = ("Base", "P", "R", "S", "PR", "PS", "RS", "PRS")
SETTINGS = list(itertools.product(("GSE90063", "GSE211862"), ("zero", "full")))
ALL = ("all", "all")
SEEDS = ("1905", "1906", "1907", "42", "314", "2718")


def read(file):
    with file.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def show(x, delta=False):
    return format(x, "+.6f" if delta else ".6f").replace("-", "−")


def verify():
    text = (D / "README.md").read_text(encoding="utf-8")
    for line in (D / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        checksum, name = line.split("  ")
        require(hashlib.sha256((D / name).read_bytes().replace(b"\r\n", b"\n")).hexdigest() == checksum, name)
    folds = read(ROOT / "protocol" / "folds.csv")
    keys = {tuple(f[k] for k in KEY[:-1]) + (seed,) for f in folds for seed in SEEDS}
    require(len(keys) == 288 and len(folds) == 48, "expected 48 folds and 6 seeds")
    scores = {m: {} for m in METHODS}
    for r in read(D / "scores.csv"):
        run = tuple(r[k] for k in KEY)
        series = scores[r["method"]]
        values = tuple(float(r[c]) for c in METRICS)
        require(run in keys and run not in series and all(map(math.isfinite, values)), run)
        series[run] = values
    for m, series in scores.items():
        require(series.keys() == keys, m)
    archive = {}
    for file in (ROOT / "results" / "exploration" / "targets").glob("*.csv"):
        for r in read(file):
            if r["method"] == "Base":
                k = tuple(r[c] for c in KEY)
                require(k not in archive, k)
                archive[k] = tuple(float(r[c]) for c in METRICS)
    require(archive.keys() == keys, "archived Base coverage")
    for k, vals in archive.items():
        require(all(abs(a-b) < 1e-9 for a, b in zip(vals, scores["Base"][k])), k)
    totals = {}
    for r in read(D / "summary.csv"):
        s, m = (r["dataset"], r["budget"]), r["method"]
        require(s in SETTINGS + [ALL] and (s, m) not in totals, (s, m))
        ix = sorted(k for k in keys if s == ALL or k[:2] == s)
        require(len(ix) == (288 if s == ALL else 72), s)
        vals = []
        for i, f in enumerate(METRICS):
            avg = statistics.fmean(scores[m][k][i] for k in ix)
            diff = statistics.fmean(scores[m][k][i] - scores["Base"][k][i] for k in ix)
            require(abs(avg - float(r[f])) < 1e-9 and abs(diff-float(r["delta_"+f])) < 1e-9, (s, m, f))
            vals.append(show(float(r[f])))
        wins = sum(statistics.fmean(scores[m][k][0]-scores["Base"][k][0]
                   for k in ix if k[:-1] == fold) > 1e-6 for fold in {k[:-1] for k in ix})
        require(wins == int(r["win_directions"]) and len(ix) == int(r["n_runs"]), (s, m))
        totals[s, m] = r
        if s != ALL:
            row = "| " + " | ".join([m] + vals) + " |"
            require(row in text.split("### " + s[0] + " · " + {"zero":"零测", "full":"全测"}[s[1]] + "\n")[1].split("\n##")[0], row)
    require(len(totals) == 40, "summaries")
    for m in METHODS:
        vals = [show(float(totals[s, m]["ate_pearson"])) for s in SETTINGS + [ALL]]
        diff = "参照" if m == "Base" else show(float(totals[ALL, m]["delta_ate_pearson"]), True)
        wins = "—" if m == "Base" else totals[ALL, m]["win_directions"] + "/48"
        row = "| " + " | ".join([m] + vals + [diff, wins]) + " |"
        require(row in text.replace("**", ""), row)
    old = {(r["id"], r["dataset"], r["budget"]): float(r["ate_pearson"])
           for r in read(ROOT / "methods" / "catalog" / "scores.csv")}
    for m, ref in (("P", "Diff01"), ("R", "EqualShrink"), ("R", "Gate1010"), ("S", "Dual111")):
        x = float(totals[ALL, m]["ate_pearson"])
        y = old[ref, "all", "all"]
        link = f"[{ref}](../catalog/{ref}.md)"
        prefix = "| " + " | ".join([m, link, show(x), show(y), show(x-y, True)]) + " |"
        require(prefix in text, (m, ref))
    for setting in SETTINGS:
        delta = float(totals[setting, "S"]["ate_pearson"]) - old[("Dual111",) + setting]
        require(show(delta, True) in text, ("Dual111", setting))
    for c in "PRS":
        diffs = []
        for m in METHODS:
            if c in m:
                other = m.replace(c, "") or "Base"
                delta = float(totals[ALL, m]["ate_pearson"]) - float(totals[ALL, other]["ate_pearson"])
                diffs.append(delta)
                require(m + " − " + other + " = " + show(delta, True) in text, (m, other))
        require("| **" + show(statistics.fmean(diffs), True) + "** |" in text, c)
    print("PASS: 288 archived Base runs, 2,304 rows, 160 means and deltas, 12 contrasts, 3 marginal means and 4 historical comparisons.")


if __name__ == "__main__":
    verify()
