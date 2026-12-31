"""Level 4 - the traits, one by one: people in seven states, the Sun, a black hole and four controls.
Status: [Proposed here]. Numbers in the cells are published, calculated or, where marked, from a model; plain dots are judged.

First a count. Fifteen traits of a waking person were judged for the Sun and for seven other
things (1 yes, 0.5 in part, 0 no; data/section45_trait_scores.tsv). If ordinary things share as
many as the Sun does, the count says nothing special about the Sun. Then the chart: traits that
come and go with consciousness in people are separated from traits that do not, and from the one
trait that goes with self-awareness, and each is read across to the Sun and a black hole. Whether
either is conscious is marked unknown, neither yes nor no. Judging a star by lines found in
people is an assumption.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, savefig  # noqa: E402

INK, SOFT, GRID = "#191919", "#666666", "#dddddd"
BLUE, ORANGE, AQUA, GREY = "#257de0", "#f47230", "#00a583", "#8a8a8a"
COLS = ["Awake", "Lucid\ndream", "Ordinary\ndream", "Sense of\nself lost", "Deep\nsleep", "Propofol", "Xenon",
        "The Sun", "Black\nhole", "Bell", "Candle", "Storm", "Computer"]
X = [0, 1, 2, 3, 4, 5, 6, 7.5, 8.6, 10, 11, 12, 13]
HUE = [BLUE] * 7 + [ORANGE, AQUA] + [GREY] * 4
Q, D = None, "-"      # Q unknown, D not checked
ROWS = [
    ("WHAT WE ARE TRYING TO EXPLAIN", None, None),
    ("Conscious", [2, 2, 2, 2, 1, 0, 0, Q, Q, Q, Q, Q, Q], {4: "little"}),
    ("Aware of itself", [2, 2, 1, 0, 0, 0, 0, Q, Q, Q, Q, Q, Q], {}),
    ("DOES NOT FOLLOW CONSCIOUSNESS", None, None),
    ("Reacts when poked", [2] * 13, {}),
    ("Notices as a whole\n(the whole of it responds)", [2, D, 1, D, 0, 0, 2, 2, 2, 2, 2, 1, 1], {}),
    ("Holds itself steady", [2, D, 1, D, 2, 1, D, 2, 2, 0, 1, 1, 1], {}),
    ("Acts on what happened", [2, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 2], {}),
    ("Power used per kilogram\n(watts)", [2, D, 2, D, 1, 1, D, 0, D, 0, 2, D, D],
     {0: "14.8", 2: "15.5", 4: "8.3", 5: "6.6", 7: "0.0002", 9: "0", 10: "far more"}),
    ("SEPARATES PEOPLE FROM STARS, BUT NOT AWAKE FROM ASLEEP", None, None),
    ("Keeps a message\nby rewriting it", [2, 2, 2, 2, 2, 2, 2, 0, 0, 0, 0, 0, 2], {10: "shape only", 11: "shape only"}),
    ("FOLLOWS CONSCIOUSNESS IN PEOPLE", None, None),
    ("Rich, varied response\n(pulse index, line at 0.31)", [2, D, 2, 2, 0, 0, 0, 0, 0, 0, D, D, D],
     {0: "0.53", 2: "0.48", 3: "raised*", 4: "0.25", 5: "0.26", 6: "0.23", 7: "like a bell*", 8: "0.2, model"}),
    ("Keeps a record of it", [2, 2, 1, 2, 0, 0, 0, 1, 1, 0, 0, 0, 2], {7: "one cycle", 8: "13 bits"}),
    ("FOLLOWS SELF-AWARENESS", None, None),
    ("Uses a picture of itself", [2, 2, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 1], {}),
]


def dot(ax, x, y, s, hue):
    if s is None:
        ax.text(x, y, "?", ha="center", va="center", fontsize=17, color=SOFT)
    elif s == "-":
        ax.text(x, y, "not\nchecked", ha="center", va="center", fontsize=8, color=SOFT)
    elif s == 2:
        ax.scatter(x, y, s=330, color=hue, zorder=3)
    elif s == 1:
        ax.scatter(x, y, s=330, facecolor="white", edgecolor=hue, lw=2, zorder=3)
        ax.scatter(x, y, s=85, color=hue, zorder=4)
    else:
        ax.scatter(x, y, s=330, facecolor="white", edgecolor=hue, lw=2, zorder=3)


def chart():
    fig, ax = plt.subplots(figsize=(15.5, 16.4))
    ax.set(xlim=(-4.0, 13.7), ylim=(-23.1, 2.4))
    ax.axis("off")
    for grp, a, b in (("PEOPLE", 0, 6), ("SKY", 7.5, 8.6), ("CONTROLS", 10, 13)):
        ax.text((a + b) / 2, 1.75, grp, ha="center", fontsize=10.5, color=SOFT, weight="bold")
        ax.plot([a - .38, b + .38], [1.5, 1.5], color=GRID, lw=1.5)
    for x, c in zip(X, COLS):
        ax.text(x, 0.85, c, ha="center", va="center", fontsize=11.5, color=INK, weight="bold")
    y = -0.25
    top = y
    for lab, vals, txt in ROWS:
        if vals is None:
            ax.text(-3.9, y, lab, fontsize=11, weight="bold", color=INK, va="center")
            ax.plot([-3.9, 13.5], [y - .42, y - .42], color=INK, lw=1)
            y -= 1.15
            continue
        ax.text(-3.9, y, lab, fontsize=12, color=INK, va="center", linespacing=1.3)
        for i, (x, s) in enumerate(zip(X, vals)):
            dot(ax, x, y + (0.14 if i in txt else 0), s, HUE[i])
            if i in txt:
                ax.text(x, y - 0.42, txt[i], ha="center", va="center", fontsize=9.5, color=INK)
        ax.plot([-3.9, 13.5], [y - .68, y - .68], color=GRID, lw=.8)
        y -= 1.3
    ax.fill_between([7.0, 9.1], y + .6, 1.35, color="#f7f5f2", zorder=0)
    yk = y - .05
    for x, s, t in ((-3.7, 2, "clearly there"), (-1.3, 1, "partly there"), (1.0, 0, "absent, or none seen")):
        dot(ax, x, yk, s, "#444444")
        ax.text(x + .32, yk, t, va="center", fontsize=10.5, color=INK)
    ax.text(4.2, yk, "?", fontsize=16, color=SOFT, va="center", ha="center")
    ax.text(4.45, yk, "unknown, neither yes nor no", va="center", fontsize=10.5, color=INK)
    ax.text(-3.9, yk - .75, "Numbers are published or calculated, except the black hole's 0.2, which comes from a model. Plain dots are judged from published descriptions.\n"
            "* Not the pulse test. The Sun: a year of its ringing holds no more pattern than a bell with the same tones. Sense of self lost: brain signals under psychedelics.\n"
            "The black hole is the one heard ringing on 14 January 2025. Judging a star by lines found in people is an assumption.\n"
            "We only learn of consciousness from reports, and a report needs a record, so the record row is partly built in.",
            fontsize=10, color=SOFT, va="top", linespacing=1.5)
    fig.suptitle("[Proposed here] What the Sun and a black hole share with people makes no difference to consciousness, and a bell shares it too", fontsize=15, x=0.01, ha="left")
    savefig(fig, __file__)


def tally():
    """Total score of each thing on the fifteen judged traits, and who shares each of the Sun's."""
    path = os.path.join(ROOT, "data", "section45_trait_scores.tsv")
    lines = [ln.rstrip("\n").split("\t") for ln in open(path, encoding="utf-8")]
    names, marks = lines[0][1:], np.array([[float(x) for x in ln[1:]] for ln in lines[1:]])
    return names, [ln[0] for ln in lines[1:]], marks


def main(quick=False):
    names, traits, marks = tally()
    print(f"  {len(traits)} traits of a waking person, judged by this study: 1 yes, 0.5 in part, 0 no")
    print("  " + ", ".join(f"{n} {v:g}" for n, v in zip(names, marks.sum(0))))
    sun = marks[:, 0] > 0
    alone = [t for t, m, s in zip(traits, marks, sun) if s and not (m[1:] > 0).any()]
    print(f"  the Sun has {int(sun.sum())} of them at least in part; shared with none of the ordinary things: {len(alone)}")
    print("  traits none of the eight has: " + "; ".join(t.lower() for t, m in zip(traits, marks) if not m.any()))
    if quick:
        print("  (nothing to shorten in this toy)")
    chart()


if __name__ == "__main__":
    main(quick=quick_flag())
