"""Shared pieces of section 69's toys and toy 67.5: loading the coded lists and answer tables, and the Rasch dull alternative."""
import os

import numpy as np

from _common import ROOT

DATA = os.path.join(ROOT, "data", "section69_lists")
ANSWERS = os.path.join(ROOT, "data", "section67_test", "data", "neardeath_answers.tsv")


def open_lists(name, frame=True):
    """[(id, [(kind.middle, kind.middle/detail), ...])]; frame=False drops the 'woke up' marks."""
    out = []
    for line in open(os.path.join(DATA, name), encoding="utf-8"):
        if line.startswith("#") or not line.strip():
            continue
        i, items = line.strip().split("|")
        row = [(x.split("/")[0], x) for x in items.split(";")]
        if not frame:
            row = [r for r in row if r[0] not in ("ret.wake", "ret.reenter", "ret.fade")]
        out.append((i, row))
    return out


def coverage(lists):
    """Incidence-based numbers: kinds seen, Chao2 floor on kinds that exist, and Good-Turing coverage (Chao & Jost 2012)."""
    m = len(lists)
    count = {}
    for items in lists:
        for x in set(items):
            count[x] = count.get(x, 0) + 1
    q = np.array(list(count.values()))
    u, q1, q2 = q.sum(), (q == 1).sum(), (q == 2).sum()
    if u == 0:
        return dict(seen=0, floor=0, cover=np.nan, once=0, twice=0)
    q0 = (m - 1) / m * (q1 * q1 / (2 * q2) if q2 else q1 * (q1 - 1) / 2)
    a = (m - 1) * q1 / ((m - 1) * q1 + 2 * q2) if q1 else 0
    return dict(seen=len(q), floor=len(q) + q0, cover=1 - q1 / u * a, once=int(q1), twice=int(q2))


def rasch_fit(X, rounds=60, grid=41):
    """Rasch model with a bell-shaped depth, fitted by EM; missing answers are nan.

    Returns difficulties, spread of depth, and each person's expected answers given their other totals."""
    X = np.asarray(X, float)
    M = ~np.isnan(X)
    Y = np.where(M, X, 0.0)
    z = np.linspace(-4, 4, grid)
    w0 = np.exp(-z * z / 2)
    w0 /= w0.sum()
    share = (Y.sum(0) + .5) / (M.sum(0) + 1)
    b, sd = np.log((1 - share) / share), 1.5
    for _ in range(rounds):
        p = 1 / (1 + np.exp(-(sd * z[:, None] - b)))
        ll = Y @ np.log(p).T + (M - Y) @ np.log(1 - p).T + np.log(w0)
        r = np.exp(ll - ll.max(1, keepdims=True))
        r /= r.sum(1, keepdims=True)
        n = r.T @ M                       # expected people at each depth who were asked each question
        y = r.T @ Y
        for _ in range(2):
            p = 1 / (1 + np.exp(-(sd * z[:, None] - b)))
            v = n * p * (1 - p)
            b = b + np.clip(((n * p - y).sum(0)) / (v.sum(0) + 1e-6), -1, 1)
            p = 1 / (1 + np.exp(-(sd * z[:, None] - b)))
            v = n * p * (1 - p)
            sd = max(.05, sd + float(np.clip(((y - n * p) * z[:, None]).sum() / ((v * (z * z)[:, None]).sum() + 1e-6), -.3, .3)))
    p = 1 / (1 + np.exp(-(sd * z[:, None] - b)))
    ll = Y @ np.log(p).T + (M - Y) @ np.log(1 - p).T + np.log(w0)
    r = np.exp(ll - ll.max(1, keepdims=True))
    r /= r.sum(1, keepdims=True)
    return b, sd, r @ p


def leftover(X):
    """Links between features once depth is taken out: correlations of (answer - expected). Upper triangle and full."""
    X = np.asarray(X, float)
    _, _, E = rasch_fit(X)
    R = X - E
    k = X.shape[1]
    C = np.eye(k)
    for i in range(k):
        for j in range(i):
            ok = ~np.isnan(R[:, i]) & ~np.isnan(R[:, j])
            C[i, j] = C[j, i] = np.corrcoef(R[ok, i], R[ok, j])[0, 1] if ok.sum() > 5 and R[ok, i].std() * R[ok, j].std() > 0 else 0
    return C


def rasch_world(b, sd, n, rng):
    t = rng.normal(0, sd, n)
    return (rng.random((n, len(b))) < 1 / (1 + np.exp(-(t[:, None] - b)))).astype(int)


def rasch_same_totals(X, rng, sweeps=20):
    """A shuffled table with every person's total and every feature's total kept exactly (swap moves)."""
    X = np.array(X)
    n = len(X)
    for _ in range(sweeps * n):
        i, j = rng.integers(n, size=2)
        d = np.flatnonzero(X[i] != X[j])
        if len(d) < 2:
            continue
        ones = X[i][d].sum()
        new = np.zeros(len(d), int)
        new[rng.permutation(len(d))[:ones]] = 1
        X[i][d] = new
        X[j][d] = 1 - new
    return X


def survey():
    """285 people x 16 answers, 0/1/2, and whether the danger was real or felt."""
    rows = [l.rstrip("\n").split("\t") for l in open(ANSWERS, encoding="utf-8")]
    return rows[0][1:], np.array([r[0] for r in rows[1:]]), np.array([[int(v) for v in r[1:]] for r in rows[1:]])
