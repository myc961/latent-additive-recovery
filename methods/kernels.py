"""Portable post-processing functions for one fold and one model seed.

All inputs are group-level arrays. The caller must separate fitting and
scoring. Never pass test responses to these functions.
"""

import itertools

import numpy as np


def effect(predicted, control):
    """Group effect from matched control rows and model responses."""
    return np.mean(predicted, axis=0, dtype=float) - np.mean(control, axis=0, dtype=float)


def evidence(train, query, full):
    """Compute empirical candidates for one query within a training fold.

    train maps bit masks 1, 2, 4, 3, 5, 6, 7 to control-subtracted
    training means of shape (batch, gene). In zero mode omit the hidden
    single even when evaluating the two visible proxy queries.
    """
    seen = [j for j in (1, 2, 4) if j in train]
    if query not in (1, 2, 4) or len(seen) != (3 if full else 2):
        raise ValueError("Incorrect query or availability of single conditions")
    others = [k for k in seen if k != query]
    mean = np.mean([train[k] for k in others + [3, 5, 6, 7]], axis=0)
    pairs = np.mean([train[query | k] - train[k] for k in others], axis=0)
    triple = train[7] - train[7 ^ query]
    return np.stack([mean, pairs, triple] + ([train[query]] if full else []), axis=-1)


def weights(X, y):
    """Solve min MSE(Xw,y), w>=0, sum(w)=1 on visible validation data.

    Enumerate all candidate supports. The candidate axis is last.
    """
    k = X.shape[-1]
    if not 2 <= k <= 6 or X.shape[:-1] != y.shape:
        raise ValueError("Expected 2 to 6 candidate columns and aligned labels")
    x, y = np.asarray(X, float).reshape(-1, k), np.asarray(y, float).ravel()
    if not len(y) or not np.isfinite(x).all() or not np.isfinite(y).all():
        raise ValueError("Invalid validation data")
    gram, rhs = x.T @ x / len(y), x.T @ y / len(y)
    best = np.inf
    for n in range(1, k + 1):
        for support in itertools.combinations(range(k), n):
            idx = list(support)
            a = np.ones((n + 1, n + 1))
            a[:n, :n], a[n, n] = gram[np.ix_(idx, idx)], 0.
            v = np.linalg.lstsq(a, np.r_[rhs[idx], 1.], rcond=None)[0][:-1]
            if min(v) < -1e-10:
                continue
            w = np.zeros(k)
            w[idx] = np.maximum(v, 0.)
            w /= w.sum()
            objective = w @ gram @ w - 2 * w @ rhs
            if objective < best:
                best, answer = objective, w
    return answer


def tune_terms(fine, shared, empirical):
    """Columns F', F'+b, M, P, T, and optionally S.

    shared is the gene-wise mean of observed training effects minus
    fine predictions for visible singles, averaged over batches and labels.
    """
    return np.concatenate([fine[..., None], (fine + shared)[..., None], empirical], axis=-1)


def pair_global(f0, predicted, validated):
    """A. f0 [batch,gene], predictions/labels [batch,visible_single,gene]."""
    x = np.broadcast_to(f0[:, None, :], predicted.shape)
    den = (x ** 2).sum()
    alpha = np.clip((x * (predicted - validated)).sum() / den, 0., 1.) if den else 0.
    return -alpha * f0


def subspace_parts(f, support):
    """B. Split around the support mean for a single batch and query.

    support shape [visible_condition,gene]. Exclude the proxy label when
    calibrating a zero-measurement query and use training means only.
    """
    center = support.mean(axis=0)
    _, s, v = np.linalg.svd(support - center, full_matrices=False)
    basis = v[s > s[0] * 1e-10]
    along = ((f - center) @ basis.T) @ basis
    return center, along, f - center - along


def shrink(component, centered_validation):
    """Fit each orthogonal component globally on the visible single labels."""
    den = np.sum(component ** 2)
    return np.clip(np.sum(component * centered_validation) / den, 0., 1.) if den else 1.


def sum_abc(base, paired, sub, dual):
    """Inputs are complete branch predictions, not residuals or scores."""
    return base + (paired - base) + (sub - base) + (dual - base)


def within_axes(groups, rank=8):
    """Right singular vectors from centered groups for one training batch.

    Supply arrays [cells,genes] ordered as Ctrl, AB, AC, BC, ABC.
    SVD gives the same projection as the Gram-matrix procedure for a
    nondegenerate cutoff. Individual vector signs need not coincide.
    """
    if len(groups) != 5 or any(len(g) == 0 for g in groups):
        raise ValueError("Five non-empty groups required")
    x = np.concatenate([np.asarray(g, float) - np.mean(g, axis=0, dtype=float)
                        for g in groups])
    _, s, vh = np.linalg.svd(x, full_matrices=False)
    if len(s) <= rank or s[rank - 1] ** 2 <= max(
            s[0] ** 2 * 1e-10, s[rank] ** 2 + s[0] ** 2 * 1e-11):
        raise ValueError("Rank or gap too small")
    return vh[:rank]


def project(axes, terms):
    """axes [batch,rank,gene], terms [batch,(query),gene,channel]."""
    a = axes[:, None] if terms.ndim == 4 else axes
    return a.swapaxes(-1, -2) @ (a @ terms)


def cell_weights(axes, terms, y):
    """Fit two weight vectors on visible validation singles only."""
    x_in = project(axes, terms)
    y_in = project(axes, y[..., None])[..., 0]
    return weights(x_in, y_in), weights(terms - x_in, y - y_in)


def cell_mix(terms, along, w_in, w_out):
    """Mix the two projections. Terms and along use the same averaging."""
    return along @ w_in + (terms - along) @ w_out
