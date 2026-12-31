"""Level 4 - which theories could live inside one vast fundamental?
Status: [Proposed here].

Nine points of the author's picture were set against each theory before anything was run: fits, silent or
clashes. The toy adds them up, shakes the weights to see what is firm, and then reads the brain theories
a second way, as accounts of awareness and not of consciousness, which the author keeps apart.
"""
import os
import sys

TOP = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(TOP, "toys"))
sys.path.insert(0, os.path.join(TOP, "data", "section85_ratings"))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402
from ratings_fixed_before import AUTHOR, AUTHOR_POINTS  # noqa: E402

BRAIN = ["Workspace", "Free energy", "Recurrent", "Higher order", "Illusionism", "Affect"]
ABOUT_CONSCIOUSNESS = [1, 5, 6, 7]     # points on which a theory of awareness alone has nothing to say


def main(quick=False):
    print(toy_title(__file__))
    names = list(AUTHOR)
    t = np.array([AUTHOR[n] for n in names], float)
    again = t.copy()
    for n in BRAIN:
        if n != "Illusionism":         # it denies that there is anything else, so it can't be read that way
            again[names.index(n), ABOUT_CONSCIOUSNESS] = np.maximum(0, again[names.index(n), ABOUT_CONSCIOUSNESS])
    r = rng(12)
    shake = r.dirichlet(np.ones(t.shape[1]), 1000 if quick else 20000)
    top = np.bincount((shake @ t.T).argmax(1), minlength=len(names)) / len(shake)
    low = np.bincount((shake @ t.T).argmin(1), minlength=len(names)) / len(shake)
    order = np.argsort(-t.sum(1), kind="stable")
    for i in order:
        clash = [AUTHOR_POINTS[k] for k in np.nonzero(t[i] < 0)[0]]
        print(f"  {names[i]:20s} {t[i].sum():+.0f}, as awareness only {again[i].sum():+.0f}; top {100 * top[i]:.0f} %, bottom {100 * low[i]:.0f} % of weightings; clashes: {'; '.join(clash) or 'none'}")
    print(f"  clashes in all: {int((t < 0).sum())}, left when brain theories are about awareness only: {int((again < 0).sum())}")
    small = AUTHOR_POINTS.index("consciousness is a small sliver of it")
    print(f"  theories with a place for the small sliver: {int((t[:, small] > 0).sum())} of {len(names)}")
    fig, ax = plt.subplots(figsize=(11, 6))
    y = np.arange(len(names))[::-1]
    first, second = t.sum(1)[order], again.sum(1)[order]
    ax.hlines(y, first, second, color=SOFT, lw=2)
    ax.plot(first, y, "o", color=BLUE, ms=11)
    moved = first != second
    ax.plot(second[moved], y[moved], "o", color=ORANGE, ms=11)
    ax.axvline(0, color=SOFT, lw=0.8)
    ax.set_yticks(y, [names[i] for i in order])
    ax.text(7.6, 0.9, "as a theory of consciousness", color=BLUE, ha="right")
    ax.text(7.6, 0.1, "as a theory of awareness only", color=ORANGE, ha="right")
    ax.set(xlabel="points that fit, less points that clash", xlim=(-6, 8))
    faint_grid(ax, "x")
    finish(fig, __file__, "Most clashes go when the brain theories are about awareness and not about consciousness", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
