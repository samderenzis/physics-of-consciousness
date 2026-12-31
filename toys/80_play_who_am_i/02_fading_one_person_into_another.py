"""Level 2 - Fade one person's memories into another's and ask who is halfway.
Status: [Proposed here] for reading it as a person; the memory is a standard Hopfield net.

Two people are two sets of memories, each held in the links between 400 cells. Mix the links:
80 % the first person and 20 % the second, then half and half, and so on. At each mix, hint at a
memory of each person and see whether it comes back whole.

A second way of getting there replaces whole cells, one after another, instead of fading. Then
each person is asked only about the cells that are still theirs.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import BLUE, ORANGE, faint_grid, finish  # noqa: E402


def person(memories, cells, generator):
    """A life: random memories, and the links that hold them."""
    life = generator.choice([-1.0, 1.0], (memories, cells))
    links = life.T @ life          # whole numbers, so a cell pulled equally both ways is exactly level
    np.fill_diagonal(links, 0)
    return life, links


def comes_back(links, life, own, hints, generator):
    """Share of hinted memories that return whole (95 % of one's own cells right), 10 % of the hint wrong."""
    if own.sum() < 0.05 * len(own):
        return 0.0
    pick = generator.integers(0, len(life), hints)
    state = life[pick] * np.where(generator.random((hints, life.shape[1])) < 0.10, -1, 1)
    for _ in range(25):
        pull = state @ links.T
        new = np.where(pull == 0, state, np.sign(pull))
        half = generator.random(state.shape) < 0.5
        state = np.where(half, new, state)
    same = (state == life[pick])[:, own].mean(1)
    return float(np.mean(same > 0.95))


def journey(memories, how, cells, trials, mixes, generator):
    """Recall of both people along the way from the first to the second."""
    out = np.zeros((len(mixes), 2))
    for _ in range(trials):
        a, wa = person(memories, cells, generator)
        b, wb = person(memories, cells, generator)
        order = generator.permutation(cells)
        for i, m in enumerate(mixes):
            mine = theirs = np.ones(cells, bool)
            if how == "fade":
                steps = len(mixes) - 1         # whole steps of the fade, to keep the links whole numbers
                links = (steps - i) * wa + i * wb
            else:
                swapped = np.zeros(cells, bool)
                swapped[order[:int(round(m * cells))]] = True
                links = np.where(swapped[:, None], wb, wa)
                mine, theirs = ~swapped, swapped
            out[i] += [comes_back(links, a, mine, 40, generator), comes_back(links, b, theirs, 40, generator)]
    return out / trials


def main(quick=False):
    g = rng(9202)
    cells = 200 if quick else 400
    trials = 3 if quick else 10
    mixes = np.linspace(0, 1, 21)
    lives = {"thin": cells // 40, "medium": int(cells * 0.05), "rich": int(cells * 0.10)}
    results = {}
    print(f"{cells} cells. Share of hinted memories that come back whole, at the halfway point\n")
    print("  life      memories each   way        first person   second person")
    for how in ("fade", "swap cells"):
        for name, count in lives.items():
            r = journey(count, how, cells, trials, mixes, g)
            results[(how, name)] = r
            print(f"  {name:8s}  {count:8d}        {how:10s} {r[10, 0]:10.0%}   {r[10, 1]:12.0%}")
    rich = results[("fade", "rich")]
    empty = mixes[(rich.max(1) < 0.5)]
    if len(empty):
        print(f"\n  rich lives, fading: neither person answers half their hints from "
              f"{empty.min():.0%} to {empty.max():.0%} of the way")

    fig, axes = plt.subplots(3, 1, figsize=(7, 9.2), sharex=True)
    titles = {"thin": "Few memories: halfway is both people",
              "medium": "More memories", "rich": "Many memories: halfway is nobody"}
    for ax, name in zip(axes, lives):
        r = 100 * results[("fade", name)]
        faint_grid(ax)
        ax.fill_between(100 * mixes, r.max(1), color="#f1f1f1", lw=0)
        ax.plot(100 * mixes, r[:, 0], color=BLUE, lw=3)
        ax.plot(100 * mixes, r[:, 1], color=ORANGE, lw=3)
        ax.set_ylim(-3, 108)
        ax.set_title(f"{titles[name]} ({lives[name]} each)")
        ax.set_ylabel("memories kept, %")
    axes[2].text(3, 70, "first person", color="#191919")
    axes[2].text(97, 70, "second person", color="#191919", ha="right")
    axes[2].set_xlabel("How far the first person has faded into the second, %")
    finish(fig, __file__, "Fade one person into another: with thin lives halfway is both, with rich lives it is nobody")


if __name__ == "__main__":
    main(quick=quick_flag())
