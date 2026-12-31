"""Level 5 - what is hard to explain away, by fixed rules.
Status: [Proposed here] (labels as in the README's label table).

Eighteen lines of evidence are marked by rules fixed before the papers were opened. Five marks say how
solid the finding is. One says how much is left over after the best ordinary explanation. The score is
one times the other, so a solid finding with nothing left over scores nothing, and so does a mystery
that rests on nothing solid. One reader gave the marks.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

HERE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
QUESTIONS = ["whole", "first", "control", "repeated", "fail"]
CLAIMS = {"A": "the person goes on", "B": "consciousness goes on", "C": "something is kept, nobody there",
          "D": "death takes longer than we thought"}


def load():
    """Names, the five marks, the left-over mark and the claim each line would support if real."""
    rows = list(csv.DictReader(open(os.path.join(HERE, "data", "section66_marks.tsv"), encoding="utf-8"), delimiter="\t"))
    marks = np.array([[int(r[q]) for q in QUESTIONS] for r in rows])
    return rows, marks, np.array([int(r["left"]) for r in rows])


def places(solid, left):
    """Place of each line, best first. Ties go to the more solid finding."""
    order = np.lexsort((-solid, -(solid * left)))
    out = np.empty(len(order), int)
    out[order] = np.arange(1, len(order) + 1)
    return out


def main(quick=False):
    print(toy_title(__file__), "\n")
    rows, marks, left = load()
    solid = marks.sum(1)
    score, base = solid * left, places(solid, left)
    drops = np.array([places(np.delete(marks, q, 1).sum(1), left) for q in range(5)])
    order = np.argsort(base, kind="stable")
    print("  place  solid  left over  score  if one question is dropped  line")
    for i in order:
        d = drops[:, i]
        flag = "  unsteady" if abs(d - base[i]).max() > 2 else ""
        print(f"   {base[i]:2d}     {solid[i]:2d}       {left[i]}       {score[i]:2d}         {d.min():2d} to {d.max():2d}{'':14s}{rows[i]['line']}{flag}")
    print(f"\n  Highest score: {score.max()} of 30. Lines with nothing left over: {(left == 0).sum()} of {len(rows)}.")
    print(f"  The {(left == 0).sum()} lines with nothing left over are the more solid ones: {solid[left == 0].mean():.1f} of 10 against {solid[left > 0].mean():.1f}.")
    for c, name in CLAIMS.items():
        n = sum(r["if_real"] == c for r in rows)
        m = sum(r["supports"] == c for r in rows)
        print(f"  {c}, {name}: {n} would show it if real, {m} support it as things stand")
    print("\n  One more point, or one less, for what is left over:")
    for i in order[:6]:
        up, down = left.copy(), left.copy()
        up[i], down[i] = min(3, left[i] + 1), left[i] - 1
        print(f"    {rows[i]['line']:46s} place {places(solid, up)[i]} to {places(solid, down)[i]}")
    j = [r["line"] for r in rows].index("Sounds heard in cardiac arrest (2026)")
    s2, l2 = solid.copy(), left.copy()
    s2[j], l2[j] = 6, 2
    print(f"  The 2026 sound study taken at its word (6 solid, 2 left over): score {s2[j] * l2[j]}, place {places(s2, l2)[j]}\n")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(10.5, 7))
    y = np.arange(len(rows))
    ax.barh(y, solid[order], color=MUTED, alpha=0.3, height=0.72, label="how solid the finding is (of 10)")
    ax.barh(y, score[order], color=[ORANGE if rows[i]["if_real"] in "AB" else BLUE for i in order], height=0.36,
            label="how hard it is to explain away (of 30)")
    ax.set_yticks(y)
    ax.set_yticklabels([rows[i]["line"] for i in order])
    ax.invert_yaxis()
    for k, i in enumerate(order):
        ax.text(max(solid[i], score[i]) + 0.15, k, f"{score[i]}", va="center", fontsize=9.5, color=INK)
    ax.set_xlim(0, 13.5)
    ax.legend(frameon=False, loc="lower right")
    clean(ax, "marks", "", "")
    fig.suptitle("Nothing scores above 8 of 30, and the solid findings are mostly explained", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
