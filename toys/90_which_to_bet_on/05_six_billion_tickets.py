"""Level 5 - the finished book, tried on billions of lottery tickets.
Status: [Proposed here].

A lottery is a crowd naming numbers before they are drawn, and everyone sees the draw. If the draw is
already on the page, picks should lean toward it. A lean of e per ball multiplies tickets matching k
balls by (1 + e)^k. The toy starts from the totals over 1,537 French draws, because the lottery doesn't
allow its tables to be passed on. data/section90_lottery/from_the_files.py works from the tables.
"""
import csv
import os
import sys
from math import comb

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

ODDS = [comb(5, k) * comb(44, 5 - k) / comb(49, 5) for k in range(6)]
LOW = ODDS[0] + ODDS[1]  # the smallest prize: the Chance number with 0 or 1 ball
FAIR = ODDS[4] / LOW
STEPS = np.linspace(-0.6, 3.0, 36001)
CURVE = (1 + STEPS) ** 4 * LOW / (ODDS[0] + ODDS[1] * (1 + STEPS))
T95_YEARS = 1.833  # one-sided 95 % for 9 degrees of freedom


def table(name):
    with open(os.path.join(ROOT, "data", "section90_lottery", name), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def lean(times_fair):
    """The lean a ball that would lift the 4-ball prize this many times above fair odds."""
    return np.interp(times_fair, CURVE, STEPS)


def by_hand(ceiling, game):
    """The same ceiling, in % a ball, if only half the tickets can lean and the other half are filled in by machine."""
    half = 1 + STEPS / 2
    if game == "EuroMillions":                                                          # there it needs exactly 1 ball
        shown, wanted = (1 + half ** 4) / (1 + half), (1 + ceiling / 100) ** 3
    else:
        shown = (1 + half ** 4) / 2 * LOW / (ODDS[0] + ODDS[1] * (1 + half) / 2)
        wanted = np.interp(ceiling / 100, STEPS, CURVE)
    return 100 * float(np.interp(wanted, shown, half - 1))


def made_up(runs, draws, swing=0.42):
    """Fair draws with no foresight, where favourites make the 4-ball prize swing. The lean each way of counting finds."""
    s = np.exp(swing * rng(5).normal(size=(runs, draws)) - swing ** 2 / 2)
    return 100 * lean(s).mean(), 100 * lean(s.mean(1)).mean()


def main(quick=False):
    print(toy_title(__file__))
    rows = {}
    for r in table("totals.tsv"):
        rows.setdefault(r["kind"], []).append((r["group"], int(r["draws"]), int(r["four"]), int(r["small"])))
    _, draws, four, small = rows["all"][0]
    print(f"  {draws:,} French draws, about {small / LOW * 10 / 1e9:.2f} billion tickets (worked back from the smallest prize)")
    print(f"  {four:,} tickets had 4 balls and the Chance number, {four / small / FAIR:.4f} times the fair number: a lean of {100 * lean(four / small / FAIR):+.2f} % a ball")
    y = np.array([r[2:] for r in rows["year"]], dtype=float)
    left = 100 * lean((four - y[:, 0]) / (small - y[:, 1]) / FAIR)
    err = np.sqrt((len(y) - 1) / len(y) * ((left - left.mean()) ** 2).sum())
    top = 100 * lean(four / small / FAIR) + T95_YEARS * err
    print(f"  From its {len(y)} yearly totals alone the error is {err:.2f}, and the lean is at most {top:.2f}. The mark fixed first was 1: {'ruled out' if top < 1 else 'not ruled out'}.")
    times = [r[2] / r[3] / FAIR for r in rows["balls_31_or_lower"]]
    for (c, n, _, _), t in zip(rows["balls_31_or_lower"], times):
        print(f"  {c} of the 5 balls were 31 or lower in {n:4d} draws: {t:.2f} times the fair number of 4-ball winners")
    logs, totals = made_up(20 if quick else 200, draws)
    print(f"  Made-up draws with no foresight and favourites like these: draw by draw finds {logs:+.1f} %, totals find {totals:+.1f} %")
    print("\n  every count so far, from the full tables     lean a ball, %   at most   against the mark of 1 %")
    record = table("record.tsv")
    for r in record:
        print(f"  {r['game']:20s} {int(r['draws']):5,d} draws, {r['way']:12s}  {float(r['lean']):+5.2f} +- {r['error']}   {float(r['ceiling']):+5.2f}    {r['verdict']}")
    limits = [f"{by_hand(float(r['ceiling']), r['game']):.1f} % ({r['game']})" for r in record if r["way"] == "totals" and r["verdict"] == "lost"]
    print("  All this is for a lean that every ticket shares. Half are reported to be filled in by machine.")
    print(f"  If only the other half can lean, the limit for them is {' and '.join(limits)}.")
    if quick:
        return
    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 6), gridspec_kw={"width_ratios": [1, 1.1]})
    a.bar(range(6), times, color=BLUE, width=0.62)
    a.axhline(1, color=SOFT, lw=1.5, ls="--")
    a.text(1.5, 1.03, "fair", color=SOFT, ha="center")
    for c, t in enumerate(times):
        a.text(c, t + 0.03, f"{t:.2f}", ha="center")
    a.set(xlabel="how many of the 5 balls drawn were 31 or lower", ylabel="4-ball winners, times the fair number", ylim=(0, 2.15))
    a.set_title("Birthdays swing the winners, with no foresight at all")
    faint_grid(a)
    shown = [r for r in record if r["way"] == "totals"]
    for x, r in enumerate(shown):
        e, c = float(r["lean"]), float(r["ceiling"])
        b.errorbar(x, e, yerr=c - e, fmt="o", ms=11, lw=3, color=SOFT if r["verdict"] == "undecided" else BLUE, capsize=6)
    b.axhline(0, color=SOFT, lw=1.5)
    b.axhline(1, color=ORANGE, lw=2, ls="--")
    b.text(2.45, 1.08, "the mark", color=ORANGE, ha="right")
    b.set_xticks(range(len(shown)), [f"{r['game'].split(',')[0]},\n{int(r['draws']):,} draws" for r in shown], fontsize=12)
    b.set(ylabel="lean toward the numbers to come, % a ball", xlim=(-0.5, 2.5))
    b.set_title("The fair count sits on luck")
    faint_grid(b)
    finish(fig, __file__, "Billions of tickets show no sign of a lean toward the draw, and rule out 1 in 100 a ball shared by all", 70)


if __name__ == "__main__":
    main(quick=quick_flag())
