"""Small signal-detection helpers for the higher-order and metacognition toys (section 25).

Type 1 is the first-order task (was there a signal?); type 2 is the observer's
judgement of its own type-1 answer (confidence). The measures follow
Maniscalco & Lau (2012) in spirit:
    d'        type-1 sensitivity, z(hit rate) - z(false-alarm rate)
    meta-d'   the d' an ideal observer would need to produce the observed
              type-2 discrimination (here matched on the area under the
              type-2 ROC, a simpler stand-in for their maximum-likelihood fit)
    M         metacognitive efficiency, meta-d' / d'
"""
from math import erf, sqrt

import numpy as np

_erf = np.vectorize(erf)


def norm_cdf(x):
    return 0.5 * (1 + _erf(np.asarray(x, dtype=float) / sqrt(2)))


def norm_ppf(p):
    """Inverse normal CDF by bisection (accurate to about 1e-10; no scipy needed)."""
    p = np.atleast_1d(np.asarray(p, dtype=float))
    lo, hi = np.full_like(p, -12.0), np.full_like(p, 12.0)
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        below = norm_cdf(mid) < p
        lo = np.where(below, mid, lo)
        hi = np.where(below, hi, mid)
    out = 0.5 * (lo + hi)
    return out if out.size > 1 else float(out[0])


def dprime(stim, resp):
    """d' from stimulus (1 signal, 0 noise) and response arrays, log-linear corrected."""
    stim, resp = np.asarray(stim), np.asarray(resp)
    hit = (np.sum(resp[stim == 1]) + 0.5) / (np.sum(stim == 1) + 1)
    fa = (np.sum(resp[stim == 0]) + 0.5) / (np.sum(stim == 0) + 1)
    return norm_ppf(hit) - norm_ppf(fa)


def type2_auc(correct, conf):
    """P(confidence on a correct trial > confidence on an error), ties counted half."""
    correct = np.asarray(correct, bool)
    c1, c0 = np.asarray(conf)[correct], np.asarray(conf)[~correct]
    if len(c1) == 0 or len(c0) == 0:
        return 0.5
    allv = np.concatenate([c1, c0])
    order = allv.argsort(kind="mergesort")
    ranks = np.empty(len(allv))
    ranks[order] = np.arange(1, len(allv) + 1)
    # average ranks over ties
    vals, inv = np.unique(allv, return_inverse=True)
    sums = np.bincount(inv, weights=ranks)
    cnts = np.bincount(inv)
    ranks = (sums / cnts)[inv]
    r1 = ranks[: len(c1)].sum()
    return (r1 - len(c1) * (len(c1) + 1) / 2) / (len(c1) * len(c0))


def auc2_ideal(d, grid=np.linspace(0, 10, 4001)):
    """Type-2 AUC of an ideal observer with sensitivity d, criterion at 0, confidence |x|."""
    if d <= 0:
        return 0.5
    pc = norm_cdf(d / 2)
    f_err = np.exp(-0.5 * (grid + d / 2) ** 2) / sqrt(2 * np.pi) / (1 - pc)
    surv_cor = (1 - norm_cdf(grid - d / 2)) / pc
    return float(np.trapezoid(f_err * surv_cor, grid))


_DGRID = np.linspace(0, 5, 251)
_AGRID = None


def meta_d(correct, conf):
    """meta-d' from the type-2 AUC (inverts auc2_ideal; 0 when AUC <= 0.5)."""
    global _AGRID
    if _AGRID is None:
        _AGRID = np.array([auc2_ideal(d) for d in _DGRID])
    a = type2_auc(correct, conf)
    if a <= 0.5:
        return 0.0
    return float(np.interp(a, _AGRID, _DGRID))


def simulate(n, d, conf_noise=0.0, criterion=0.0, rng=None, signal_mean_shift=0.0):
    """One block of a yes/no task. Returns stim, resp, correct, evidence, confidence.

    Confidence is |y - criterion| where y = x + noise of sd conf_noise, so
    conf_noise = 0 gives an ideal metacognitive observer (meta-d' = d').
    """
    rng = np.random.default_rng(0) if rng is None else rng
    stim = rng.integers(0, 2, n)
    x = rng.normal(0, 1, n) + np.where(stim == 1, d / 2, -d / 2) + signal_mean_shift
    resp = (x > criterion).astype(int)
    correct = resp == stim
    y = x + rng.normal(0, 1, n) * conf_noise
    conf = np.abs(y - criterion)
    return stim, resp, correct, x, conf
