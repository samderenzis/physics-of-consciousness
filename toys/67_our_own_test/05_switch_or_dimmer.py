"""Level 5 - Does a near-death experience switch on, or brighten?

Status: [Proposed here] Borrowed from how physicists tell freezing (a jump) from fading (a slope).
A switch means two kinds of people. A dimmer means one slope. Each model predicts people it has not seen.
Data: 285 people, 16 questions (Kondziella and others, 2019).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title
from _weird import BLUE, ORANGE, AQUA, SOFT, INK, faint_grid, finish
from _odd import survey, rasch_fit, rasch_world
r = rng(9105)
_, _, S = survey()
X = (S > 0).astype(float)
Z = np.linspace(-4, 4, 41)
W0 = np.exp(-Z * Z / 2)
W0 /= W0.sum()


def score(X, P, w):
    l = X @ np.log(P).T + (1 - X) @ np.log(1 - P).T + np.log(w)
    m = l.max(1)
    return m + np.log(np.exp(l - m[:, None]).sum(1))


def slope(train, test):
    b, sd, _ = rasch_fit(train)
    return score(test, 1 / (1 + np.exp(-(sd * Z[:, None] - b))), W0)


def kinds(train, test, k, starts=4):
    best = None
    for _ in range(starts):
        q = r.dirichlet(np.ones(k), len(train))
        for _ in range(120):
            w, P = q.mean(0), (q.T @ train + .5) / (q.sum(0)[:, None] + 1)
            l = train @ np.log(P).T + (1 - train) @ np.log(1 - P).T + np.log(w)
            q = np.exp(l - l.max(1, keepdims=True))
            q /= q.sum(1, keepdims=True)
        s = score(train, P, w).sum()
        if best is None or s > best[0]:
            best = (s, w, P)
    return (score(test, best[2], best[1]) if test is not None else best[1:])


def contest(X, folds=10):
    f = r.permutation(len(X)) % folds
    out = np.zeros((3, len(X)))
    for i in range(folds):
        a, b = X[f != i], X[f == i]
        out[0, f == i], out[1, f == i], out[2, f == i] = slope(a, b), kinds(a, b, 2), kinds(a, b, 3)
    return out.sum(1)


def main(quick=False):
    print(toy_title(__file__))
    p = r.permutation(len(X))
    for name, Y in (("everyone", X), ("half one", X[p[:142]]), ("half two", X[p[142:]])):
        s = contest(Y)
        print(f"{name}: two kinds against the slope {s[1]-s[0]:+.1f}, three kinds against the slope {s[2]-s[0]:+.1f} (above zero beats the slope)")
    b, sd, _ = rasch_fit(X)
    w, P = kinds(X, None, 2)
    w3, P3 = kinds(X, None, 3, 10)
    o = np.argsort(P3.sum(1), kind="stable")
    print("the three kinds: shares", np.round(w3[o], 2), "and mean number of yes out of 16", np.round(P3[o].sum(1), 1), "| the same order on", int((np.diff(P3[o], axis=0) > 0).all(0).sum()), "of 16 questions")
    won, third = [0, 0], []
    n = 2 if quick else 8
    for _ in range(n):
        s = contest(rasch_world(b, sd, 285, r).astype(float), 5)
        won[0] += s[1] > s[0]
        third.append(s[2] - s[0])
        s = contest((r.random((285, 16)) < P[(r.random(285) < w[1]).astype(int)]).astype(float), 5)
        won[1] += s[1] > s[0]
    print(f"check on made-up people: two kinds wins {won[0]} of {n} slope worlds and {won[1]} of {n} switch worlds")
    print("three kinds against the slope in slope worlds:", np.round(third, 1))
    top = X.sum(1) >= 12
    print(f"{top.sum()} people say yes to 12 or more; without them, two kinds against the slope", np.round(np.diff(contest(X[~top])[:2]), 1))
    seen = np.bincount(X.sum(1).astype(int), minlength=17)
    want = np.mean([np.bincount(rasch_world(b, sd, 285, r).sum(1), minlength=17) for _ in range(300)], 0)
    fig, ax = plt.subplots(figsize=(7.2, 5.6))
    ax.bar(range(17), seen, width=.78, color=BLUE, label="285 people")
    three = np.zeros(17)
    for share, q in zip(w3, P3):
        d = np.array([1.0])
        for u in q:
            d = np.convolve(d, [1 - u, u])
        three += 285 * share * d
    ax.plot(range(17), three, color=AQUA, lw=2.5, marker="s", ms=6, label="what three groups give")
    ax.plot(range(17), want, color=ORANGE, lw=2.5, marker="o", ms=6, label="what a plain slope gives")
    ax.set_xlabel("How many of 16 features they said yes to")
    ax.set_ylabel("People")
    ax.set_xticks(range(0, 17, 4))
    ax.annotate("a small group says yes\nto nearly everything", (14, 5.5), (10.6, 22), fontsize=12, arrowprops=dict(arrowstyle="-", color=SOFT))
    ax.legend(loc="upper right")
    faint_grid(ax)
    finish(fig, __file__, "Not a switch, and not quite a dimmer. Three groups fit best: a little, some, nearly everything.")


if __name__ == "__main__":
    main(quick=quick_flag())
