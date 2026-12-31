"""Level 1 - A thing that tries to picture itself.
Status: [Proposed here]. The mathematics is Cantor's (1891); using it as an engine is ours.

Take a thing with n different states. Every yes-or-no fact about itself is a way of sorting its
states into two heaps, and there are 2^n of those. It can hold at most n of them, one for each
state. So the share of itself it can know is

    share = n / 2^n .

Suppose it then grows to take in every fact it had. It now has 2^n states, and there are far
more new facts. Starting from nothing at all, that rule alone gives 0, 1, 2, 4, 16, 65,536 ...
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402


def missing_fact(table):
    """Cantor's step: the fact that disagrees with entry i about state i is nowhere in the table."""
    contrary = ~np.diag(table)
    return not (table == contrary).all(axis=1).any()


def nested(ax, x, y, r, contents, depth=0):
    """Draw a collection as a circle holding circles."""
    ax.add_patch(plt.Circle((x, y), r, fill=True, facecolor=("#e8f1fc", "#bcd8f7", "#7fb4ee")[depth % 3],
                            edgecolor=BLUE, lw=1.8))
    k = len(contents)
    for i, inner in enumerate(contents):
        nested(ax, x + (0 if k == 1 else (i - (k - 1) / 2) * 1.0 * r), y, r * (0.5 if k == 1 else 0.42), inner, depth + 1)


def main(quick=False):
    print(toy_title(__file__) + "\n")
    print("   step   states n   facts about itself   the most it can hold")
    n, rows = 0, []
    for step in range(6):
        facts = 2 ** n if n < 1000 else None
        share = n / facts if facts else 0.0
        rows.append((step, n, share))
        shown = f"{facts:,}" if facts and facts < 10 ** 9 else f"a number of {int(n * np.log10(2)) + 1:,} digits"
        print(f"   {step}      {n:>7,}   {shown:>26}   {100 * share:.4g} %")
        n = facts if facts else n
    gen, tries = rng(720), 200 if quick else 10000
    always = np.mean([missing_fact(gen.random((16, 16)) < 0.5) for _ in range(tries)])
    print(f"\n   {tries:,} random self-pictures with 16 entries: a true fact was missing from {100 * always:.0f} % of them")
    print("   It is a theorem, so it could not have come out otherwise.")
    print(f"\nIn one line: after four steps from nothing it can hold {100 * rows[4][2]:.3f} % of itself, and each look makes more to see.")
    fig, ax = plt.subplots(1, 2, figsize=(11, 5), gridspec_kw={"width_ratios": [1.25, 1]})
    empty = ()
    one = (empty,)
    row1 = [empty]
    row2 = [empty, one]
    row3 = [empty, one, (one,), (empty, one)]
    for y, row, word in ((2.2, row1, "1"), (1.1, row2, "2"), (0, row3, "4")):
        for i, c in enumerate(row):
            nested(ax[0], 0.8 + i * 1.05, y, 0.43, c)
        ax[0].text(0, y, word, ha="center", va="center", fontsize=20, fontweight="bold", color=INK)
    ax[0].text(0, -0.85, "then 16, then 65,536 ...", color=SOFT)
    ax[0].set_xlim(-0.4, 4.6)
    ax[0].set_ylim(-1.1, 2.8)
    ax[0].set_aspect("equal")
    blank(ax[0])
    ax[0].set_title("Start with nothing. Collect it.")
    pick = rows[1:5]
    ax[1].bar(range(4), [100 * r[2] for r in pick], color=BLUE, width=0.6)
    for i, r in enumerate(pick):
        ax[1].text(i, 100 * r[2] + 1.5, f"{100 * r[2]:.2g} %", ha="center", color=INK)
    ax[1].set_xticks(range(4), [f"{r[1]:,}" for r in pick])
    ax[1].set_xlabel("states it has")
    ax[1].set_ylabel("most of itself it can hold, %")
    ax[1].axhline(100, color=ORANGE)
    ax[1].text(3.4, 94, "all of itself", ha="right", color=INK)
    ax[1].set_ylim(0, 108)
    faint_grid(ax[1])
    finish(fig, __file__, "Each time it takes in all it is, there is more of it to take in.")


if __name__ == "__main__":
    main(quick=quick_flag())
