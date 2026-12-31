"""The picture of section 89's sorting: four questions put to 23 signs.
Status: [Proposed here].

It reads data/section89_birthmarks/sorting.tsv. It is a tool because a section holds five toys.
"""
import csv
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "toys"))
from _common import plt, quick_flag  # noqa: E402
from _weird import BLUE, GRID, ORANGE, SOFT, finish  # noqa: E402

SCORE = {"other_workshop": {"none known": 1, "partly": .5, "yes": 0}, "agreed_clock": {"flat": 1, "not known": .5, "moves": 0},
         "untouched_end": {"yes": 1, "no such record": .5, "no": 0}, "off_the_line": {"yes": 1, "nobody looked": .5, "no": 0}}
HEADS = ["No ordinary route\nmakes it", "Doesn't change\nwith handling", "There in the\nfreshest records", "Holds something no\nordinary route gives"]
GROUPS = {"origin": "ORIGIN (of the laws, not of consciousness)", "made on the way": "MADE ON THE WAY",
          "can't tell, open": "CAN'T TELL, OPEN", "can't tell, leans made": "CAN'T TELL, LEANS TO MADE"}


def signs():
    with open(os.path.join(ROOT, "data", "section89_birthmarks", "sorting.tsv"), encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    for r in rows:
        r["group"] = r["verdict"] + (", " + r["beside"] if r["beside"] else "")
    return sorted(rows, key=lambda r: (list(GROUPS).index(r["group"]), r["kind"]))


def main(quick=False):
    rows = signs()
    for g in GROUPS:
        here = [r["sign"] for r in rows if r["group"] == g]
        print(f"{g}: {len(here)} ({', '.join(here)})")
    print(f"{len(rows)} signs in all")
    fig, ax = plt.subplots(figsize=(12.5, 11.5))
    y, last = 0, None
    for r in rows:
        if r["group"] != last:
            y += 1.0
            ax.text(-3.1, y - .62, GROUPS[r["group"]], fontweight="bold", fontsize=12.5, va="center")
            y, last = y + .15, r["group"]
        ax.text(-3.1, y, r["sign"], va="center", fontsize=12.5)
        for j, (question, marks) in enumerate(SCORE.items()):
            v = marks[r[question]]
            ax.scatter(j, y, s=150, color=BLUE if v == 1 else ORANGE if v == 0 else "white", edgecolor=SOFT if v == .5 else "white",
                       lw=1.4, marker="X" if v == 0 else "o", zorder=3)
        ax.plot([-3.1, 3.3], [y + .42] * 2, color=GRID, lw=.7)
        y += .84
    for j, h in enumerate(HEADS):
        ax.text(j, -.75, h, ha="center", va="bottom", fontsize=11.5)
    for j, (c, m, e, t) in enumerate(((BLUE, "o", "white", "speaks for a birthmark"), ("white", "o", SOFT, "not known"), (ORANGE, "X", "white", "speaks against"))):
        ax.scatter(-3.02 + 2.2 * j, y + .75, s=150, color=c, marker=m, edgecolor=e, lw=1.4)
        ax.text(-2.85 + 2.2 * j, y + .75, t, va="center", fontsize=12)
    ax.set_xlim(-3.2, 3.6)
    ax.set_ylim(y + 1.2, -1.9)
    ax.axis("off")
    finish(fig, __file__, "Four questions put to 23 signs. No sign of consciousness passes all four.", 90)
    if quick:
        print("  (quick mode changes nothing here)")


if __name__ == "__main__":
    main(quick=quick_flag())
