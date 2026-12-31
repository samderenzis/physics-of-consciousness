"""Level 1 - every idea crossed with every other.
Status: [Proposed here].

36 ideas from this study and from outside it are each marked for which of 18 facts
about experience they explain (2 fully, 1 in part) and which kinds of quantity they use.
A crossing scores a point for every fact that it explains fully and that no member does.
Members must share a kind of quantity, since two ideas that share none cannot meet in a
formula. All pairs and threes are scored, and shuffled marks show what luck would give.
The result is a warning: the ranking does no better than luck. The theories of this section
came from ideas that turned out to share a formula, and are placed on the grid afterwards.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import DATA, INK, clean  # noqa: E402

FACTS = {"one": "one viewpoint", "split": "minds split and join", "even": "no off state is ever noticed", "bare": "awareness without content",
         "snap": "sudden on and off", "here": "here, now and me", "flow": "time flows", "slow": "thought is slow", "same": "same self, new matter",
         "priv": "private", "shape": "qualities have a shape", "good": "good and bad", "told": "we can talk about it", "drug": "gone with the wiring intact",
         "small": "the cerebellum hardly matters", "edge": "the edge of the self moves", "depth": "self-knowledge runs out", "flip": "sudden flips"}
THEORIES = [("The still note", ("pan", "settle", "twice")), ("The turning", ("steer", "oneway", "loop")), ("The free setting", ("here", "soft")),
            ("The free door", ("soft", "steer")), ("The price of agreement", ("work", "settle")), ("Walk round the colours", ("round", "curve")),
            ("Whole-number moments", ("wind", "tip")), ("Where you end", ("edge", "last")), ("The paid-for now", ("arrow", "price", "zero")),
            ("Rooms in the sky", ("idea", "sky")), ("The kept-up self", ("mend", "last")), ("Leftover feelings", ("affect", "round"))]


def load():
    """Names, the marks (ideas by facts) and the kinds of quantity each idea uses."""
    rows = [r.rstrip("\n").split("\t") for r in open(os.path.join(DATA, "section57_ideas.tsv"), encoding="utf-8")][1:]
    keys = list(FACTS)
    marks = np.zeros((len(rows), len(keys)), int)
    for i, r in enumerate(rows):
        for g in r[3].split():
            marks[i, keys.index(g[:-1])] = int(g[-1])
    return [r[0] for r in rows], [r[1] for r in rows], marks, [set(r[4].split()) for r in rows]


def score(marks, group):
    """Facts fully explained together and by no member alone."""
    m = marks[list(group)]
    return int(((m.sum(0) >= 2) & (m.max(0) < 2)).sum())


def meets(kinds, group):
    """True when the group hangs together through shared kinds of quantity."""
    links = sum(bool(kinds[a] & kinds[b]) for a, b in itertools.combinations(group, 2))
    return links >= len(group) - 1


def main(quick=False):
    print(toy_title(__file__), "\n")
    ids, names, marks, kinds = load()
    n = len(ids)
    tot = {}
    for size in (2, 3):
        groups = [g for g in itertools.combinations(range(n), size) if meets(kinds, g)]
        s = np.array([score(marks, g) for g in groups])
        tot[size] = (groups, s)
        every = len(list(itertools.combinations(range(n), size)))
        print(f"  {'pairs' if size == 2 else 'threes'}: {every:,} in all, {len(groups):,} share a quantity, {int((s > 0).sum()):,} explain something new")
        for i in np.argsort(-s, kind="stable")[:4]:
            print(f"      {s[i]}  " + "  x  ".join(names[k] for k in groups[i]))
    gen = rng(910)
    luck = []
    for _ in range(3 if quick else 40):
        m = np.array([gen.permutation(r) for r in marks])
        luck.append(max(score(m, g) for g in tot[2][0]))
    print(f"\n  Best pair scores {tot[2][1].max()}; with the marks shuffled the best pair scores {np.mean(luck):.1f} on average.")
    print("  So a mechanical ranking finds nothing. The theories below came from shared formulas instead.\n")
    print("  theory                    new facts   facts covered   share a quantity")
    for name, g in THEORIES:
        ix = tuple(ids.index(k) for k in g)
        print(f"  {name:25s} {score(marks, ix):9d} {int((marks[list(ix)].sum(0) >= 2).sum()):15d}   {'yes' if meets(kinds, ix) else 'no'}")
    print()
    if quick:
        return
    grid = np.full((n, n), np.nan)
    for (a, b), v in zip(*tot[2]):
        grid[a, b] = grid[b, a] = v
    from matplotlib.colors import ListedColormap
    fig, ax = plt.subplots(figsize=(10.5, 9.6))
    top = int(np.nanmax(grid))
    shades = ["#eef4fc", "#a9cdf5", "#5fa2e9", "#257de0", "#12427a"][:top + 1]
    im = ax.imshow(grid, cmap=ListedColormap(shades), vmin=-0.5, vmax=top + 0.5)
    for name, g in THEORIES:
        for a, b in itertools.combinations([ids.index(k) for k in g], 2):
            ax.plot([b, a], [a, b], "s", ms=11, mfc="none", mec="#f47230", mew=2, ls="none")
    ax.set_xticks(range(n))
    ax.set_xticklabels(names, rotation=90, fontsize=7.5)
    ax.set_yticks(range(n))
    ax.set_yticklabels(names, fontsize=7.5)
    clean(ax)
    ax.grid(False)
    for e in (16.5, 26.5):
        ax.axhline(e, color=INK, lw=0.8)
        ax.axvline(e, color=INK, lw=0.8)
    bar = fig.colorbar(im, ax=ax, ticks=range(top + 1), shrink=0.35, pad=0.02)
    bar.set_label("facts explained by the pair\nand by neither alone", fontsize=9)
    fig.suptitle("Every idea crossed with every other (white: nothing in common; orange: became a theory here)", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
