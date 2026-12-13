"""Check catalogue pages against archived per-direction scores. Standard library only."""
import csv
import hashlib
import math
import re
import statistics
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1] / "results" / "exploration"
METRICS = ("ate_pearson", "ate_r2", "top20_pearson", "top20_r2")
KEY = ("dataset", "budget", "panel", "target", "seed")


def read(path):
    with path.open(encoding="utf-8-sig", newline="") as stream:
        return list(csv.DictReader(stream))


def require(ok, details):
    if not ok:
        raise ValueError(details)


def number(s):
    if not s:
        return None
    value = float(s)
    require(math.isfinite(value), s)
    return value


def mean(values):
    values = list(values)
    return None if None in values else statistics.fmean(values)


def same(a, b):
    if a is None or b is None:
        return a is b
    return abs(a - b) < 1e-9


def show(value, delta=False):
    if value is None:
        return "—"
    return format(value, "+.6f" if delta else ".6f").replace("-", "−")


def verify():
    configs = read(HERE / "configurations.csv")
    cards = {c["id"]: c for c in configs}
    require(len(configs) == len(cards) == 234, "card count")
    require(len({c["family"] for c in configs}) == 29, "family count")
    raw = defaultdict(dict)
    paths = sorted((SRC / "targets").glob("*.csv")) + [SRC / "limited.csv", SRC / "single-seed.csv"]
    for path in paths:
        for row in read(path):
            method = row["method"]
            if path.name == "single-seed.csv" and method != "Base":
                method = "s/" + method
            k = tuple(row[col] for col in KEY)
            v = tuple(number(row[col]) for col in METRICS)
            if k in raw[method]:
                require(method == "Base" and path.name == "single-seed.csv"
                        and all(map(same, v, raw[method][k])), (method, k))
            else:
                raw[method][k] = v
    require(set(cards) == set(raw), "method keys")
    require(sum(map(len, raw.values())) == 58848, "unique scores")
    summaries = read(HERE / "scores.csv")
    by_key = {(r["id"], r["dataset"], r["budget"]): r for r in summaries}
    require(len(summaries) == len(by_key) == 1164, "setting count")
    explored = (SRC / "README.md").read_text("utf-8") + (SRC / "supplement.md").read_text("utf-8")
    counts = Counter()
    for m, c in cards.items():
        page = (HERE / c["page"]).read_text("utf-8")
        require("catalog/" + c["page"] + ")" in explored, (m, "missing link"))
        require(all(c[k] and c[k].replace("|", "&#124;") in page for k in
                    ("problem", "backbone", "modules", "change", "formula", "loss", "source", "kind")), m)
        require("../implementation/" in page, (m, "implementation"))
        samples = raw[m]
        ref = c["compare"]
        groups = defaultdict(list)
        for key in samples:
            groups[key[:2]].append(key)
        counts[len(samples), len(groups)] += 1
        if len(groups) == 4:
            groups["all", "all"] = list(samples)
        for (ds, protocol), keys in groups.items():
            record = by_key.pop((m, ds, protocol))
            require(record["reference"] == ref and record["profile"] == c["scope"], m)
            require(len(keys) == int(record["observations"]), m)
            require(len({k[-1] for k in keys}) == int(record["seed_count"]), m)
            values = [mean(samples[k][i] for k in keys) for i in range(4)]
            require(all(same(number(record[col]), v) for col, v in zip(METRICS, values)), (m, ds, protocol))
            shown = [show(v) for v in values]
            for other, col in [("Base", "delta_base"), (ref, "delta_reference")]:
                if not other or other == m:
                    require(not record[col], (m, col))
                    continue
                delta = values[0] - mean(raw[other][k][0] for k in keys)
                require(same(number(record[col]), delta), (m, col))
                if col == "delta_base" or other != "Base":
                    shown.append(show(delta, True))
            label = ("四项等权平均" if ds == "all" else
                     ds + " · " + {"zero": "零测", "full": "全测"}[protocol])
            line = "| " + " | ".join([label] + shown) + " |"
            require(line in page.replace("**", ""), (m, line))
    require(not by_key and counts == {(288, 4): 192, (48, 4): 26, (144, 4): 14, (144, 2): 2}, counts)
    print("PASS: 234 cards, 29 families, 58,848 scores, 1,164 summaries and matched comparisons.")


def verify_excerpts():
    directory = HERE.parent / "implementation"
    entries = read(directory / "manifest.csv")
    for e in entries:
        page = (directory / e["page"]).read_text("utf-8")
        anchor = "## {} · 原文件第 {}–{} 行".format(e["symbol"], e["start"], e["end"])
        fence = chr(96) * 3
        block = page.split(anchor + "\n\n" + fence + "python\n", 1)[1].split("\n" + fence, 1)[0]
        require(e["source_sha256"] in page, e["file"])
        require(hashlib.sha256(block.encode()).hexdigest() == e["excerpt_sha256"], anchor)
    print(f"PASS: {len(entries)} source excerpts match manifest hashes.")


if __name__ == "__main__":
    verify()
    verify_excerpts()
