"""Recombine recorded predictions for four folds. No training or downloads."""

from pathlib import Path
import csv
import numpy as np

from kernels import cell_mix, sum_abc, tune_terms

HERE = Path(__file__).resolve().parent
GALLERY = HERE.parent / "gallery"


def read(path):
    with path.open(encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def coefficients(row, name, labels):
    w = np.array([float(row[name + k]) for k in labels])
    if np.any(w < 0.) or abs(w.sum() - 1.) > 1e-9:
        raise ValueError("Invalid weights")
    return w


def identity(row):
    return tuple(row[k] for k in ("dataset", "budget", "panel", "target"))


def replay():
    index = {identity(r): int(r["truth_row"]) for r in read(GALLERY / "directions.csv")}
    records = read(HERE / "coefficients.csv")
    if len(records) != 288 or len(index) != 48:
        raise ValueError("Unexpected number of evaluation units")
    done = set()
    with np.load(HERE / "components.npz", allow_pickle=False) as z, \
            np.load(GALLERY / "effects.npz", allow_pickle=False) as gallery:
        methods = list(gallery["methods"])
        all_predictions = gallery["predictions"]
        for row in records:
            dataset, budget, panel, target = identity(row)
            i = index[identity(row)]
            j = list(gallery["seeds"]).index(int(row["seed"]))
            key = f"{budget}__panel{panel}__{dataset}_{target}__{row['seed']}__"
            extra = "S" if budget == "full" else ""
            wt = coefficients(row, "tune_", "FBMPT" + extra)
            wi = coefficients(row, "cell_along_", "FMPT" + extra)
            wo = coefficients(row, "cell_outside_", "FMPT" + extra)
            if key + "fine" not in z:
                continue
            base = all_predictions[i, methods.index("Base"), j]
            columns = z[key + "terms"]
            np.testing.assert_allclose(columns[:, 0], base, rtol=0., atol=5e-6)
            design = tune_terms(z[key + "fine"], z[key + "bias"], columns[:, 1:])
            recon = {
                "Tune001": design @ wt,
                "SumABC": sum_abc(base, z[key + "PairGlobal"], z[key + "Sub11"],
                                  z[key + "Dual111"]),
                "CellFMPT": cell_mix(columns, z[key + "along"], wi, wo),
            }
            for model, value in recon.items():
                expected = all_predictions[i, methods.index(model), j]
                if not np.isfinite(value).all():
                    raise ValueError("Non-finite effects")
                np.testing.assert_allclose(value, expected, rtol=0., atol=1e-10)
                print(key + model, "max error", f"{np.max(np.abs(value - expected)):.3g}")
                done.add((dataset, budget, model))
    if len(done) != 12:
        raise ValueError("Some example checks are missing")
    print("Verified 12 predicted vectors for 4 examples and 288 parameter rows.")


if __name__ == "__main__":
    replay()
