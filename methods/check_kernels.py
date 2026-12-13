"""Algebra and shape checks on synthetic arrays only. No optimizer steps."""

import numpy as np
import torch
from kernels import (cell_mix, cell_weights, effect, evidence, pair_global,
                     project, shrink, subspace_parts, sum_abc, tune_terms,
                     weights, within_axes)
from neural import Dual111, base_loss, group_prediction


def check():
    rng = np.random.default_rng(817)
    tr = {i: np.full((1, 20), i, dtype=float) for i in (2, 4, 3, 5, 6, 7)}
    mpt = evidence(tr, 1, False)
    np.testing.assert_allclose(mpt[:, :, 1:], 1.)
    np.testing.assert_allclose(mpt[:, :, 0], 4.5)
    assert tune_terms(tr[3], np.zeros(20), mpt).shape == (1, 20, 5)
    assert evidence({1: tr[2], **tr}, 1, True).shape == (1, 20, 4)
    np.testing.assert_allclose(effect(tr[7], tr[3]), 4.)
    signal = rng.normal(size=(1, 2, 20, 4))
    target = signal @ np.array([.5, .2, .3, 0.])
    np.testing.assert_allclose(signal @ weights(signal, target), target, atol=1e-10)
    axes = within_axes([rng.normal(size=(9, 20)) for _ in range(5)])[None]
    along = project(axes, signal)
    np.testing.assert_allclose(project(axes, along), along, atol=1e-10)
    w = cell_weights(axes, signal, target)
    np.testing.assert_allclose(cell_mix(signal, along, *w), target, atol=1e-10)
    np.testing.assert_allclose(pair_global(tr[2], target + 1, target), -1.)
    center, a, b = subspace_parts(target[0, 0], signal[0, 1].T)
    np.testing.assert_allclose(center + a + b, target[0, 0])
    np.testing.assert_allclose(shrink(a, a / 2), .5)
    np.testing.assert_allclose(sum_abc(tr[3], tr[2], tr[4], tr[5]), 5.)
    head = Dual111(1905)
    assert sum(p.numel() for p in head.parameters()) == 34048
    h = torch.tensor(rng.normal(size=(2, 8, 128)))
    f = torch.tensor(rng.normal(size=(2, 8, 2000)))
    pred = head(h, f, [2, 3, 4, 5, 6, 7])
    torch.testing.assert_close(pred, f)
    assert base_loss(pred, f).item() == 0.
    x = torch.arange(12.).reshape(4, 3)
    b = torch.tensor([[1., 0.], [1., 0.], [0., 1.], [0., 1.]])
    out = group_prediction(lambda ctrl, dose, batch: ctrl + dose, x, b)
    torch.testing.assert_close(out[0, 7], x[:2].double().mean(0) + 1)
    print("Synthetic algebra and forward checks passed. No training performed.")


if __name__ == "__main__":
    check()
