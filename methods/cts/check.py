"""Audit archived C/T/S scores, tables, calibration and validation choices. No training."""
import csv
import hashlib
import itertools
import math
import re
import statistics
from collections import defaultdict
from pathlib import Path

D = Path(__file__).resolve().parent
ROOT = D.parents[1]
METRICS = ("ate_pearson", "ate_r2", "top20_pearson", "top20_r2")
SEEDS = ("1905", "1906", "1907", "42", "314", "2718")
OLD = ("Base", "Tune001", "SumABC", "CellFMPT", "S")
ARMS = OLD + ("CT", "CS", "TS", "CTS")
SETS = list(itertools.product(("GSE90063", "GSE211862"), ("zero", "full")))
ALL = ("all", "all")


def require(ok, reason):
    if not ok:
        raise ValueError(str(reason))


def rows(file):
    with (D / file).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def fold(r):
    return tuple(r[x] for x in ("dataset", "budget", "panel", "target"))


def close(x, y):
    require(abs(float(x) - float(y)) < 1e-9, (x, y))


def verify():
    for entry in (D / "SHA256SUMS").read_text().splitlines():
        digest, name = entry.split("  ")
        content = (D / name).read_bytes()
        if name.endswith(".csv"):
            content = content.replace(b"\r\n", b"\n")
        require(hashlib.sha256(content).hexdigest() == digest, name)

    folds = {fold(r) for r in rows(ROOT / "protocol/folds.csv")}
    pairs = set(itertools.product(folds, SEEDS))
    require(len(folds) == 48 and len(pairs) == 288, "protocol")
    raw = rows("scores.csv")
    values = {(fold(r), r["seed"], r["method"]): tuple(float(r[m]) for m in METRICS) for r in raw}
    require(len(raw) == len(values) == 2592, "duplicate or missing results")
    require(set(values) == set(itertools.product(folds, SEEDS, ARMS)), "experiment keys")
    prior = rows(ROOT / "results/main.csv") + [r for r in rows("../prs/scores.csv") if r["method"] == "S"]
    require(len(prior) == 1440, "reference count")
    for r in prior:
        for m, v in zip(METRICS, values[fold(r), r["seed"], r["method"]]):
            close(r[m], v)
    for r in raw:
        for ref in OLD:
            close(r["delta_" + ref], float(r["ate_pearson"]) - values[fold(r), r["seed"], ref][0])

    def groups(s):
        return sorted(f for f in folds if s == ALL or f[:2] == s)

    table = {}
    for filename, count in [("summary.csv", 45), ("by_direction.csv", 432),
                            ("by_panel.csv", 144), ("by_seed.csv", 270)]:
        seen = set()
        for r in rows(filename):
            ds = (r["dataset"], r["budget"])
            arm = r["method"]
            batch = [f for f in groups(ds) if f[2] == r.get("panel", f[2]) and f[3] == r.get("target", f[3])]
            seeds = [r["seed"]] if "seed" in r else SEEDS
            obs = list(itertools.product(batch, seeds))
            k = (ds, arm, r.get("panel"), r.get("target"), r.get("seed"))
            require(k not in seen and obs, k)
            seen.add(k)
            avg = [statistics.fmean(values[f, t, arm][j] for f, t in obs) for j in range(4)]
            for m, v in zip(METRICS, avg):
                close(r[m], v)
            for ref in OLD:
                close(r["delta_" + ref], avg[0] - statistics.fmean(values[f, t, ref][0] for f, t in obs))
            if filename == "summary.csv":
                table[ds, arm] = avg
                close(r["sd_seed"], statistics.stdev(statistics.fmean(values[f, t, arm][0] for f in batch)
                                                     for t in SEEDS))
        require(len(seen) == count, filename)

    for r in rows("paired.csv") + rows("contrasts.csv"):
        ds = (r["dataset"], r["budget"])
        m, n = r.get("method", r.get("model")), r["reference"]
        close(r["delta"], table[ds, m][0] - table[ds, n][0])
        if "win_seed" not in r:
            continue
        g = groups(ds)
        d = {(f, t): values[f, t, m][0] - values[f, t, n][0] for f in g for t in SEEDS}
        sd = [statistics.fmean(d[f, t] for f in g) for t in SEEDS]
        fd = [statistics.fmean(d[f, t] for t in SEEDS) for f in g]
        for x, y in [("win_seed", sum(v > 1e-6 for v in sd)), ("win_direction", sum(v > 1e-6 for v in fd)),
                     ("tie_direction", sum(abs(v) <= 1e-6 for v in fd)), ("n_dir", len(fd)),
                     ("loss_direction", sum(v < -1e-6 for v in fd)), ("sd_seed", statistics.stdev(sd)),
                     ("min_seed", min(sd)), ("max_seed", max(sd))]:
            close(r[x], y)

    results = (D / "results.md").read_text(encoding="utf-8")
    home = (ROOT / "README.md").read_text(encoding="utf-8")
    labels = {"Base": "LatentAdditive", "CT": "CellFMPT ＋ Tune001", "TS": "Tune001 ＋ S",
              "CS": "CellFMPT ＋ S", "CTS": "CellFMPT ＋ Tune001 ＋ S"}
    for ds in SETS + [ALL]:
        for a in ARMS:
            short = "＋".join(a) if a not in OLD else labels.get(a, a)
            fields = " | ".join(f"{v:.6f}" for v in table[ds, a]).replace("-", "−")
            require(f"| {short} | {fields} |" in results, (ds, a))
            if ds == ALL:
                vals = " | ".join(f"{table[q, a][0]:.6f}" for q in SETS + [ALL])
                diff = table[ALL, a][0] - table[ALL, "Base"][0]
                fields = vals + " | " + (f"{diff:+.6f}" if a != "Base" else "参照")
            pat = re.escape("| [" + labels.get(a, a) + "]") + r"\([^)]+\)" + re.escape(" | " + fields + " |")
            require(re.search(pat, home), ("homepage", ds, a))

    for r in rows("weights.csv"):
        w = [float(r[k]) for k in "FBMPTS" if r[k]]
        require(min(w) >= 0 and bool(r["S"]) == r["unit"].startswith("full__"), "calibration terms")
        close(sum(w), 1)
    for r in rows("calibration.csv"):
        require(float(r["val_after"]) <= float(r["val_before"]) + 1e-9, r)
    logs = defaultdict(list)
    for r in rows("loss_traces.csv"):
        key = (fold(r), r["seed"], r["phase"])
        logs[key].append((int(r["step"]), float(r["val_mse"]), int(r["selected"]), float(r["train_mse"])))
    require(len(logs) == 1440, "checkpoint count")
    fresh = []
    for r in rows("checkpoints.csv"):
        f, t, phase = fold(r), r["seed"], r["phase"]
        seq = logs[f, t, phase]
        require((f, t) in pairs and [s[0] for s in seq] ==
                list(range(int(phase == "Base"), int(r["stop_step"]) + 1)), (f, t, phase))
        best = min(seq, key=lambda x: x[1])
        require(all(math.isfinite(x[1]) and math.isfinite(x[3]) for x in seq), "non-finite loss")
        require([s for s in seq if s[2]] == [best] and best[0] == int(r["selected"]), (f, t, phase))
        close(r["val_chosen"], best[1])
        if phase == "T-S":
            if r["source"] == "reuse_S":
                require(seq == logs[f, t, "S"] and logs[f, t, "Mean00"][0][2] == 1, "replay")
            else:
                require(r["source"] == "refit" and not logs[f, t, "Mean00"][0][2], "new fit")
                fresh.append(seq)
    require(len(fresh) == 205 and sum(map(len, fresh)) == 5338, "new S count")
    require(sum(v[0][2] for v in fresh) == 14 and sum(v[-1][1] > v[0][1] for v in fresh) == 182, "validation")
    print("PASS: 48 folds, 6 seeds, 2592 scores, 1440 historical matches, 205 new S fits, 83 reused.")


if __name__ == "__main__":
    verify()
