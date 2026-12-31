"""Level 2 - which few tests bear on the most ideas.
Status: [Proposed here].

Ideas are stronger together when one result bears on several. Nine tests are listed with the ideas
each would touch. The toy adds up the bet scores each test reaches and picks tests one by one, best
value first, to see how few would do most of the work.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def table(name):
    with open(os.path.join(ROOT, "data", "section90_bets", name), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main(quick=False):
    print(toy_title(__file__))
    score = {r["id"]: int(r["size"]) + int(r["testability"]) for r in table("scores.tsv")}
    tests = [(r["test"], r["ideas"].split(), float(r["hours"])) for r in table("joins.tsv")]
    strong = {i for i, s in score.items() if s >= 8}
    left, order = list(tests), []
    seen = set()
    while left:
        left.sort(key=lambda t: -sum(score[i] for i in t[1] if i not in seen))
        order.append(left.pop(0))
        seen |= set(order[-1][1])
    got, hours, reach = set(), 0.0, []
    for name, ideas, h in order:
        got |= set(ideas)
        hours += h
        reach.append(len(got & strong))
        print(f"  {name:44s} {len(ideas)} ideas, {sum(score[i] for i in ideas):2d} points, {h:5.0f} hours of people's time; so far {len(got):2d} ideas")
    print(f"  All nine reach {len(got)} ideas, {len(got & strong)} of the {len(strong)} that score 8 or more, for {hours:,.0f} hours.")
    cheap = [t for t in tests if t[2] <= 100]
    few = {i for t in cheap for i in t[1]}
    print(f"  The {len(cheap)} cheapest take {sum(t[2] for t in cheap):.0f} hours and reach {len(few)}.")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(11.5, 6.5))
    y = np.arange(len(order))[::-1]
    for k, (name, ideas, h) in zip(y, order):
        ax.barh(k, sum(score[i] for i in ideas), color=ORANGE if h <= 100 else BLUE, height=0.62)
        ax.text(sum(score[i] for i in ideas) + 0.6, k, f"{len(ideas)} ideas, " + (f"{h:,.0f} hours" if h else "open data"), va="center", color=SOFT)
    ax.set_yticks(y, [t[0] for t in order])
    ax.set(xlabel="bet scores added up over the ideas each test touches", xlim=(0, 60))
    faint_grid(ax, "x")
    finish(fig, __file__, "Nine tests would put most of the big ideas at risk. Orange ones need 100 hours or less", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
