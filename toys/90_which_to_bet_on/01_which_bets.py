"""Level 1 - which bold ideas are worth betting on.
Status: [Proposed here].

Every bold idea of the study gets three marks by rules written first: how big it would be if true,
how soon it could lose, and how likely one reader thinks it is. Only the first two set the rank. The
toy ranks them, then shakes every mark by one step to see how much of the order is real.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def table(name):
    with open(os.path.join(ROOT, "data", "section90_bets", name), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def main(quick=False):
    print(toy_title(__file__))
    ideas = {r["id"]: r for r in table("ledger.tsv")}
    marks = {r["id"]: [int(r[k]) for k in ("size", "testability", "odds")] for r in table("scores.tsv")}
    failed = [i for i in ideas if i not in marks]
    stuck = [i for i in marks if marks[i][1] == 0]
    live = [i for i in marks if marks[i][1] > 0]

    def whose(i):
        w = ideas[i]["whose"]
        return 0 if w.startswith("study") else 1 if any(k in w for k in ("sharp", "worked", "numbers")) else 2

    live.sort(key=lambda i: (-marks[i][0] - marks[i][1], -marks[i][0], whose(i), -marks[i][2]))
    a = np.array([marks[i] for i in live])
    print(f"  {len(ideas)} ideas: {len(live)} ranked, {len(stuck)} too big to lose, {len(failed)} already failed")
    runs, r, top = 1000 if quick else 10000, rng(0), np.zeros(len(live))
    for _ in range(runs):
        b = np.clip(a[:, :2] + r.integers(-1, 2, (len(live), 2)), 0, 5)
        top[np.argsort(-(b.sum(1) + 0.01 * b[:, 0] + 0.001 * r.random(len(live))))[:5]] += 1
    first = [k for k in range(len(live)) if a[k, :2].sum() == a[0, :2].sum()]
    print(f"  {len(first)} ideas tie at {a[0, :2].sum()} of 10:")
    for k in first:
        print(f"    {ideas[live[k]]['name']:42s} size {a[k, 0]}, testable {a[k, 1]}, odds {a[k, 2]}; in the top five in {100 * top[k] / runs:.0f} % of shaken runs")
    best_other = max(top[k] for k in range(len(live)) if k not in first)
    print(f"  The best of the rest gets there in {100 * best_other / runs:.0f} %.")
    print(f"  Link between size and testability: {np.corrcoef(a[:, 0], a[:, 1])[0, 1]:+.2f}")
    print("  The author's view: size {0}, testable {1}, odds {2}, on the list of ideas too big to lose".format(*marks["A01"]))
    fig, ax = plt.subplots(figsize=(11, 7))
    allm = np.array([marks[i] for i in marks])
    spots = {}
    for m in allm:
        spots.setdefault((m[1], m[0]), []).append(m[2])
    for (t, s), o in spots.items():
        n = len(o)
        side = int(np.ceil(np.sqrt(n)))
        for j, q in enumerate(sorted(o, reverse=True)):
            ax.plot(t + (j % side - (side - 1) / 2) * 0.13, s + (j // side - (side - 1) / 2) * 0.13, "o", ms=9,
                    color=ORANGE if s + t >= 9 else BLUE, alpha=0.25 + 0.15 * q)
    ax.annotate("the seven worth\nbetting on", (4.4, 4.45), ha="center", va="center", fontsize=13, color=ORANGE, fontweight="bold")
    ax.annotate("the author's view\nand its neighbours", (-0.2, 4.55), fontsize=12, color=INK, va="center")
    ax.text(5.35, 0.62, "darker = better odds", ha="right", color=SOFT)
    ax.set(xlabel="how soon could it lose?  (0 = never, 5 = this month)", ylabel="how big if true?", xlim=(-0.4, 5.45), ylim=(0.5, 5.5))
    ax.set_xticks(range(6))
    faint_grid(ax, "both")
    finish(fig, __file__, "Seven ideas are both huge and able to lose soon", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
