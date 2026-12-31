"""Level 1 - Counting what nobody has reported yet, the way ecologists count unseen species.

Status: [Proposed here] The reading and sorting are ours. Good-Turing coverage and Chao2 are standard.
Question: of the next 100 things someone tells, how many has somebody told before?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish
from _odd import open_lists, coverage
r = rng(9101)
first = open_lists("open_lists_accounts.txt", False)
fresh = open_lists("open_lists_accounts_new.txt", False)
dreams = open_lists("open_lists_dreams.txt", False)


def mentions(lists, kind):
    return [m for _, row in lists for m in sorted({x[0] for x in row if x[0].split(".")[0] == kind})]


def next_known(lists, kind, tries, size=40):
    pool = np.unique(mentions(lists, kind), return_inverse=True)[1]
    size = min(size, len(pool))
    return np.mean([1 - (np.bincount(r.permutation(pool)[:size]) == 1).sum() / size for _ in range(tries)])


def main(quick=False):
    print(toy_title(__file__))
    # the machinery on worlds whose true answer is known
    for true_kinds in (50, 200, 1000):
        p = 1 / np.arange(1, true_kinds + 1)
        p *= 8 / p.sum()
        out = [coverage([list(np.flatnonzero(r.random(true_kinds) < np.minimum(p, 1))) for _ in range(69)]) for _ in range(40)]
        print(f"made-up world with {true_kinds} kinds: sees {np.mean([o['seen'] for o in out]):.0f}, floor {np.mean([o['floor'] for o in out]):.0f}")
    for name, lists in (("first 45 accounts", first), ("all 69 accounts", first + fresh), ("48 dreams", dreams)):
        for grain in (0, 1):
            c = coverage([[x[grain] for x in row] for _, row in lists])
            print(f"{name:18s} {('middle', 'fine')[grain]:7s} seen {c['seen']:4d}  at least {c['floor']:5.0f} exist  next one known {c['cover']:.2f}")
    known = {x[0] for _, row in first for x in row}
    for label, kinds in (("feelings, body, return", ("feel", "body", "ret")), ("places, objects", ("place", "obj"))):
        new = [m for k in kinds for m in mentions(fresh, k)]
        print(f"24 fresh accounts, {label}: {sum(m in known for m in new)} of {len(new)} already on the list")
    rows = [("body", "Out of the body"), ("ret", "Coming back"), ("feel", "Feelings"), ("being", "Beings"), ("place", "Places"), ("obj", "Objects")]
    tries = 300 if quick else 20000
    a = [100 * next_known(first + fresh, k, tries) for k, _ in rows]
    d = [100 * next_known(dreams, k, tries) if len(mentions(dreams, k)) >= 20 else np.nan for k, _ in rows]
    for (k, n), x, y in zip(rows, a, d):
        print(f"{n:16s} accounts {x:3.0f} %   dreams {y:3.0f} %")
    fig, ax = plt.subplots(figsize=(7.2, 6.2))
    y = np.arange(len(rows))[::-1]
    for yy, u, v in zip(y, a, d):
        if np.isfinite(v):
            ax.plot([u, v], [yy, yy], color=SOFT, lw=2, zorder=1)
    ax.scatter(a, y, s=190, color=BLUE, label="near-death accounts", zorder=3, edgecolor="white", linewidth=2)
    ax.scatter(d, y - .0, s=70, color=ORANGE, label="ordinary dreams", zorder=4, edgecolor="white", linewidth=1.5)
    ax.set_yticks(y, [n for _, n in rows])
    ax.set_xlim(0, 105)
    ax.set_xlabel("Of the next 100 things told, how many are already known")
    faint_grid(ax, "x")
    ax.legend(loc="lower left", bbox_to_anchor=(-.02, 1.0), ncol=2)
    ax.text(4, 4.55, "Dreams rarely hold these two", color=SOFT, fontsize=12, va="center")
    finish(fig, __file__, "Feelings repeat, scenery repeats less, and ordinary dreams show the same pattern.")


if __name__ == "__main__":
    main(quick=quick_flag())
