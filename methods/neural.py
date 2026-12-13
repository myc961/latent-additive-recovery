"""Neural parts of the adaptations. PyTorch and external fold inputs required.

The original PerturBench model and trained weights are not vendored.
The following single-run implementations omit experiment orchestration,
GPU batching across variants and checkpoint file formats.
"""

from copy import deepcopy
import math

import torch
from torch import nn


def base_loss(pred, observed):
    """Gaussian reconstruction, sum over genes and mean over valid rows."""
    return (pred - observed).square().sum(-1).mean()


def group_prediction(model, controls, batch_onehot):
    """Run a PerturBench-compatible module on every training control and dose.

    Returns [batch,condition,gene] mean expression, before subtracting the
    training-control reference. Each control belongs to a single batch.
    """
    tags = controls.new_tensor([[(mask >> j) & 1 for j in range(3)] for mask in range(8)])
    pooled = batch_onehot.T.double()
    pooled = pooled / pooled.sum(1, keepdim=True)
    output = model(controls.repeat_interleave(8, dim=0), tags.repeat(len(controls), 1),
                   {"batch": batch_onehot.repeat_interleave(8, dim=0)})
    return (pooled @ output.double().reshape(len(controls), -1)).reshape(len(pooled), 8, -1)


def mean00(model, controls, batch_onehot, train_mean, train_count, val_mean, val_count):
    """Tune001 fine-tuning. All summaries are [batch,condition,(gene)] tensors.

    Supply means on the model expression scale. Missing conditions have
    zero counts. The optimizer sees only training labels. Call explicitly
    on a trained, fold-specific model. Returns the selected state and trace.
    """
    net = deepcopy(model).requires_grad_(True).eval()
    opt = torch.optim.Adam(net.parameters(), lr=3e-5, foreach=False)
    tr, va = train_count > 0, val_count > 0
    tr[:, 0] = va[:, 0] = False
    if not tr.any() or not va.any() or (va & ~tr).any():
        raise ValueError("Invalid support for group supervision")
    mass = train_count[tr].double()
    mass = (mass / mass.sum()).float()
    history, best = [], math.inf
    for step in range(41):
        opt.zero_grad(set_to_none=True)
        p = group_prediction(net, controls, batch_onehot).float()
        train = ((p[tr] - train_mean[tr].float()).square().mean(-1) * mass).sum()
        val = (p[va].detach() - val_mean[va].float()).square().mean()
        history.append((step, train.item(), val.item()))
        if val.item() < best:
            selected, best, best_step = deepcopy(net.state_dict()), val.item(), step
        if step < 40:
            train.backward()
            nn.utils.clip_grad_norm_(net.parameters(), 1., error_if_nonfinite=True)
            opt.step()
    net.load_state_dict(selected)
    return net, best_step, history


class Dual111(nn.Module):
    """Shared and centered condition-specific corrections on frozen features."""

    def __init__(self, seed):
        super().__init__()
        rng = torch.Generator().manual_seed(seed)

        def factors():
            a = (2 * torch.rand((128, 8), generator=rng, dtype=torch.float64) - 1) / math.sqrt(128)
            return nn.ParameterList([nn.Parameter(a),
                                     nn.Parameter(torch.zeros(8, 2000, dtype=torch.float64))])

        self.common, self.private = factors(), factors()

    def forward(self, h, f, visible):
        # h [batch,8,128] contains means of the decoder's last hidden inputs.
        # f [batch,8,2000] contains base predictions as effects, not expressions.
        # visible contains training non-control indices only.
        h0 = h[:, :1]
        diff = h - h0
        scale0 = h0.square().mean().sqrt().clamp_min(1e-8)
        scale1 = diff[:, visible].square().mean().sqrt().clamp_min(1e-8)
        shared = torch.tanh((h0 / scale0) @ self.common[0]) @ self.common[1] / 8.
        spec = torch.tanh((diff / scale1) @ self.private[0]) @ self.private[1] / 8.
        return f + shared + (spec - spec[:, visible].mean(1, keepdim=True))


def fit_dual(seed, hidden, base, visible, train_y, val_y, val_mask):
    """Train the two correction heads on supplied control-subtracted effects.

    All arrays are tensors. hidden, base, train_y and val_y have all 8
    condition slots. The Boolean val_mask selects measured validation rows.
    """
    h, f = hidden.detach().double(), base.detach().double()
    tr = train_y[:, visible].detach().double()
    if not val_mask.any() or val_mask[:, [i for i in range(8) if i not in visible]].any():
        raise ValueError("Validation must use observed training conditions")
    val = val_y[val_mask].detach().double()
    head = Dual111(seed).to(h.device)
    opt = torch.optim.Adam(head.parameters(), lr=0.002)
    scale = tr.square().mean().clamp_min(1e-10)
    best, major, last, history = math.inf, math.inf, 0, []
    for step in range(101):
        opt.zero_grad(set_to_none=True)
        pred = head(h, f, visible)
        loss = (pred[:, visible] - tr).square().mean() / scale
        score = (pred[val_mask].detach() - val).square().mean().item()
        history.append((step, loss.item(), score))
        if score < best:
            selected, best, best_step = deepcopy(head.state_dict()), score, step
        if score < major * .999:
            major, last = score, step
        if step == 100 or step - last >= 20:
            break
        loss.backward()
        for group in (head.common, head.private):
            norm = sum(p.grad.square().sum() for p in group).sqrt().clamp_min(1.)
            for p in group:
                p.grad.div_(norm)
        opt.step()
    head.load_state_dict(selected)
    return head, best_step, history
