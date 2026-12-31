"""Level 1 - Every way through the five choices, and which ones say anything a test could catch.

Status: [Proposed here] The choices and the rules for what clashes are this study's, not the author's.
"""
import os
import sys
from itertools import product

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import GREEN, ORANGE, RED, blank, finish  # noqa: E402

FORKS = {"felt": ("no", "yes"), "where": ("thread", "spots"), "back": ("nothing", "a steady shape", "a push that varies"),
         "base": ("still and blank", "still, holds every moment", "gives and forgets", "keeps marks"), "way": ("two-way", "closes", "window")}


def verdict(where, back, base, way):
    """Whether anything is felt without form is left out: by itself it never changes the verdict."""
    if back == "a push that varies" and base == "still and blank":
        return "contradicts itself"          # what never varies brings 0 bits of news (toy 74.4)
    if back == "nothing":
        return "says nothing new"            # whatever is felt or met below never reaches a report
    if back == "a push that varies" and where == "thread":
        return "already sunk by physics"     # toy 86.3: it would push on superconductors too
    if way == "two-way":
        return "already sunk by accounts"    # toy 87.3
    return "can be tested"


def main(quick=False):
    rows = [(c, verdict(*c[1:])) for c in product(*FORKS.values())]
    names = ["says nothing new", "contradicts itself", "already sunk by physics", "already sunk by accounts", "can be tested"]
    count = {n: sum(v == n for _, v in rows) for n in names}
    print(f"ways through the five choices: {len(rows)}")
    for n in names:
        print(f"  {n:26s} {count[n]:3d}")
    ok = [c for c, v in rows if v == "can be tested"]
    print("of those that can be tested, something comes back up in", sum(c[2] != "nothing" for c in ok), "of", len(ok))
    single = {}
    for i, f in enumerate(FORKS):              # which one choice, made alone, decides the most
        by = [np.mean([v == "can be tested" for c, v in rows if c[i] == o]) for o in FORKS[f]]
        single[f] = max(by) - min(by)
        print(f"  choosing only '{f}' moves the chance of being testable from {100*min(by):.0f} to {100*max(by):.0f} %")
    print("the choice that decides most:", max(single, key=single.get))
    colors = dict(zip(names, ["#c9c9c9", "#8d8d8d", RED, ORANGE, GREEN]))
    fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 5.6), width_ratios=[1.25, 1])
    side = 12
    order = sorted(rows, key=lambda r: names.index(r[1]))
    for k, (_, v) in enumerate(order if not quick else order[::2]):
        a.add_patch(plt.Rectangle((k % side, -(k // side)), .86, .86, color=colors[v]))
    a.set_xlim(-.2, side)
    a.set_ylim(-(len(order) // side) + .7, 1.2)
    a.set_aspect("equal")
    blank(a)
    a.set_title("Each square is one version of the theory")
    y = 0
    for n in names[::-1]:
        b.barh(y, count[n], color=colors[n])
        b.text(count[n] + 1, y, f"{count[n]}  {n}", va="center", fontsize=13)
        y -= 1
    b.set_xlim(0, 118)
    blank(b)
    finish(fig, __file__, "Whether anything comes back up from consciousness decides more than any other choice.", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
