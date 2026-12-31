"""Level 2 - Do the accounts look like strangers, or like people passing on one story?

Status: [Proposed here] Borrowed from how copied manuscripts and copied exams are caught: copies share odd details in clumps.
Count pairs of people who share two or more RARE details, and divide by what shuffling gives (every person keeps their
number of details, every detail keeps its number of people).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title
from _weird import BLUE, ORANGE, SOFT, INK, faint_grid, finish
from _odd import open_lists, rasch_fit, rasch_world, survey
r = rng(9104)


def table(lists):
    names = sorted({x[0] for _, row in lists for x in row})
    at = {n: j for j, n in enumerate(names)}
    X = np.zeros((len(lists), len(names)), int)
    for i, (_, row) in enumerate(lists):
        for x in row:
            X[i, at[x[0]]] = 1
    return X


def swapped(X):
    X = X.copy()
    a, b = (q.copy() for q in np.nonzero(X))
    for p, q in r.integers(len(a), size=(6 * len(a), 2)):
        i, j, k, l = a[p], b[p], a[q], b[q]
        if i != k and j != l and not X[i, l] and not X[k, j]:
            X[i, j] = X[k, l] = 0
            X[i, l] = X[k, j] = 1
            b[p], b[q] = l, j
    return X


def clump(X, n):
    c = X.sum(0)
    R = X[:, (c >= 2) & (c <= .15 * len(X))]
    f = lambda R: (lambda S: (S * (S - 1) / 2).sum())(np.triu(R @ R.T, 1))
    luck = np.array([f(swapped(R)) for _ in range(n)])
    return f(R) / max(luck.mean(), .1), np.mean(luck >= f(R))


def retold(n, k):
    """Each teller hears one earlier telling, loses an eighth of it and adds one or two things."""
    X = np.zeros((n, k), int)
    X[0, r.choice(k, 12, replace=False)] = 1
    for i in range(1, n):
        x = X[r.integers(i)].copy()
        x[(x == 1) & (r.random(k) < .12)] = 0
        x[r.choice(k, r.poisson(1.5), replace=False)] = 1
        X[i] = x
    return X


def main(quick=False):
    print(toy_title(__file__))
    n = 60 if quick else 300
    acc = table(open_lists("open_lists_accounts.txt", False) + open_lists("open_lists_accounts_new.txt", False))
    dre = table(open_lists("open_lists_dreams.txt", False))
    (ra, pa), (rd, pd) = clump(acc, n), clump(dre, n)
    b, sd, _ = rasch_fit(acc.astype(float), 30)
    m = 4 if quick else 20
    alone = [clump(rasch_world(b, sd, len(acc), r), 40)[0] for _ in range(m)]
    copy = [clump(retold(*acc.shape), 40)[0] for _ in range(m)]
    part = []
    for _ in range(m):
        W = rasch_world(b, sd, len(acc), r)
        k = len(acc) // 3
        W[:k] = retold(k, acc.shape[1])
        part.append(clump(W, 40)[0])
    print(f"accounts {ra:.2f} (luck {pa:.2f}), dreams {rd:.2f} (luck {pd:.2f})")
    for word, v in (("made-up strangers", alone), ("a third retold", part), ("all retold", copy)):
        print(f"{word:18s} middle {np.median(v):.2f}, from {min(v):.2f} to {max(v):.2f}")
    _, _, S = survey()
    X = (S > 0).astype(int)
    twins = lambda X: sum(q * (q - 1) // 2 for q in np.unique(X[X.sum(1) >= 5], axis=0, return_counts=True)[1])
    bb, s2, _ = rasch_fit(X.astype(float))
    w = [twins(rasch_world(bb, s2, len(X), r)) for _ in range(n)]
    print(f"285 answer sheets, five or more yes: {twins(X)} pairs of exact twins, {np.mean(w):.1f} expected from strangers")
    fig, ax = plt.subplots(figsize=(7.2, 5.8))
    lab = ["Real accounts", "Ordinary dreams", "Made-up strangers", "Made-up: a third\npassed on one story", "Made-up: everyone\npassed on one story"]
    for y, v, col in ((4, [ra], BLUE), (3, [rd], BLUE), (2, alone, ORANGE), (1, part, ORANGE), (0, copy, ORANGE)):
        ax.scatter(v, np.full(len(v), y) + (r.random(len(v)) - .5) * .25 * (len(v) > 1), s=230 if len(v) == 1 else 60, color=col, edgecolor="white", linewidth=1.5, zorder=3)
    ax.axvline(1, color=INK, lw=1)
    ax.set_yticks([4, 3, 2, 1, 0], lab)
    ax.set_xscale("log")
    ax.set_xticks([1, 2, 5, 10], ["as chance", "2 times", "5 times", "10 times"])
    ax.minorticks_off()
    ax.set_xlabel("Rare details shared in clumps, against chance")
    faint_grid(ax, "x")
    finish(fig, __file__, "On odd details, the accounts agree like strangers, not like people passing on one story.")


if __name__ == "__main__":
    main(quick=quick_flag())
