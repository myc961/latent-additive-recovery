"""Read-only fold check against archived vectors and optionally a fresh Base fit."""
import argparse
from pathlib import Path
import sys
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "gallery"))
import replay as archive


def fresh(args, i):
    key = f"{args.dataset}_{args.target}"
    fold = f"panel{args.panel}__{key}"
    if args.budget == "zero":
        path = (args.triplet31 / "runs" / f"panel{args.panel}" / "LatentAdditive"
                / key / "zero" / "paired_vectors.npz")
        # The paired file contains only values. The truth comparison below
        # checks the ordered reference, not an independent gene-ID signature.
        with np.load(path, allow_pickle=False) as z:
            return z["truth"], z["prediction"]
    root = args.triplet31 / "training/experiments/full"
    with np.load(root / "data" / fold / "train.npz", allow_pickle=False) as data, \
            np.load(ROOT / "gallery/effects.npz", allow_pickle=False) as z:
        np.testing.assert_array_equal(data["genes"], z["genes"][i])
    path = root / "table_jobs/predictions/LatentAdditive" / (fold + ".npz")
    with np.load(root / "heldout" / fold / "truth.npz", allow_pickle=False) as t, \
            np.load(path, allow_pickle=False) as p:
        np.testing.assert_array_equal(t["batches"], p["batches"])
        n = t["test_batch_counts"].astype(float)
        valid = n > 0
        archive.require(valid.any() and (n >= 0).all(), "Test counts")
        return tuple(np.average(a[valid], axis=0, weights=n[valid])
                     for a in (t["batch_truth"], p["pred"]))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--dataset", choices=archive.SETS, default="GSE90063")
    cli.add_argument("--budget", choices=archive.BUDGETS, default="zero")
    cli.add_argument("--panel", type=int, choices=range(1, 5), default=1)
    cli.add_argument("--target", default="Stat3")
    cli.add_argument("--seed", type=int, choices=archive.SEEDS, default=1905)
    cli.add_argument("--triplet31", type=Path, help="Also compare a fresh seed-1905 fit")
    args = cli.parse_args()
    if args.triplet31 and args.seed != 1905:
        cli.error("The fixed triplet31 entry points use seed 1905.")
    rows, truth, pred, _ = archive.verify(ROOT / "results/main.csv")
    key = (args.dataset, args.budget, args.panel, args.target)
    ids = [i for i, r in enumerate(rows) if archive.direction(r) == key]
    if len(ids) != 1:
        cli.error("Unknown direction. See gallery/directions.csv")
    i, j = ids[0], archive.SEEDS.index(args.seed)
    print("\nDirection", *key, "seed", args.seed, "test cells", rows[i]["target_test"])
    def show(name, values):
        print(f"{name:14s}", *(f"{v: .6f}" for v in values))
    print("Method        ", *archive.METRICS)
    scores = archive.evaluate(truth[i], pred[i, :, j])
    for method, values in zip(archive.MODELS, scores):
        show(method, values)
    if args.triplet31:
        ref, estimate = fresh(args, i)
        archive.require(ref.shape == estimate.shape == (2000,), "Gene count")
        np.testing.assert_allclose(ref, truth[i], rtol=0, atol=1e-8)
        archive.require(np.isfinite(estimate).all(), "Invalid predictions")
        new = archive.evaluate(ref, estimate)
        b = archive.MODELS.index("Base")
        show("New Base", new)
        show("New - stored", new - scores[b])
        print("Max absolute prediction difference", np.max(np.abs(estimate - pred[i, b, j])))
        print("Reported differences are descriptive. No model acceptance threshold was applied.")


if __name__ == "__main__":
    main()
