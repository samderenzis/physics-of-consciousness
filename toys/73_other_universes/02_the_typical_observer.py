"""Level 1 - The typical observer.
Status: [Proposed here]. Observer selection is a standard, disputed argument; applying it to slivers is ours.

Many universes are drawn from one source. Each gets a random amount f of the mind sliver. If minds
are more numerous where there is more of it, then observers are found with weight f, and what a
typical observer sees around them is not what a typical universe holds:

    seen / average = E[f^2] / E[f]^2 = 1 + (relative spread)^2 .
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402


def main(quick=False):
    print(toy_title(__file__) + "\n")
    gen, worlds = rng(1020), 20000 if quick else 400000
    print("   sides in the sliver   observers see, against the average   worlds with under 1/20 of the average")
    keep = {}
    for k in (1, 3, 10, 100):
        f = gen.chisquare(k, worlds) / k
        seen = (f ** 2).mean() / f.mean()
        keep[k] = f
        print(f"   {k:>12}          {seen:>12.2f} times (theory {1 + 2 / k:.2f})           {100 * (f < 0.05).mean():5.1f} %")
    f = keep[1]
    need = 4.0
    lucky = (f > need).mean()
    print(f"\n   If minds needed {need:.0f} times the average amount, {100 * lucky:.1f} % of worlds would have any, and every observer would live in one.")
    print("   What this explains: why we find ourselves in a world that has the mind sliver at all.")
    print("   What it does not explain: why there is a source, why minds are felt, or how much of the sliver we have.")
    print("   And from inside one world nobody can check it. One world is one draw.")
    print(f"\nIn one line: with a one-sided sliver the typical observer sees {(f ** 2).mean() / f.mean():.1f} times the average, and {100 * (f < 0.05).mean():.0f} % of worlds have almost none.")
    fig, ax = plt.subplots(figsize=(10, 5.2))
    edges = np.linspace(0, 8, 33)
    mid = (edges[1:] + edges[:-1]) / 2
    plain = np.histogram(f, edges)[0] / len(f)
    seen = np.histogram(f, edges, weights=f)[0] / f.sum()
    ax.bar(mid - 0.055, 100 * plain, width=0.1, color="#bdbdbd", label="worlds")
    ax.bar(mid + 0.055, 100 * seen, width=0.1, color=BLUE, label="observers")
    for x, word, colour in ((1.0, "average world", "#8a8a8a"), ((f ** 2).mean() / f.mean(), "what observers find on average", ORANGE)):
        ax.axvline(x, color=colour, lw=2)
        ax.text(x + 0.08, 33 if x < 2 else 25, word, color=INK)
    ax.set_xlabel("how much of the mind sliver a world got (average = 1)")
    ax.set_ylabel("share, %")
    ax.set_ylim(0, 40)
    ax.legend(loc="center right")
    faint_grid(ax)
    finish(fig, __file__, "Most worlds got little of the mind sliver. Observers live in the ones that got more.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
