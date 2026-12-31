"""Level 4 - what it costs to separate the practice from the teaching.
Status: [Proposed here] (labels as in the README's label table).

A trial at Cambridge offered a mindfulness course or nothing, and the course
doubled the odds of later reporting unity (odds ratio 2.01, 95 % interval 1.09
to 3.67). It cannot say whether the sitting or the talking did it. A two-by-two
design can: practice or a quiet control, each with or without being told what to
expect. The teaching question is then a main effect, and "teaching matters only
if you practise" is an interaction, which is much dearer. Sizes come from the
usual normal approximation for log odds, checked by simulation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.stats import norm  # noqa: E402
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

OR = 2.01                       # Galante 2024, unity
BASE = 0.15                     # share reporting unity, Wright 2024
BLUE, ORANGE = "#257de0", "#f47230"


def odds_up(p, ratio):
    o = p / (1 - p) * ratio
    return o / (1 + o)


def cells(ratio, kind):
    """Rates in the four cells: control plain, control told, practice plain, practice told."""
    hi = odds_up(BASE, ratio)
    return np.array([BASE, hi, BASE, hi]) if kind == "main" else np.array([BASE, BASE, BASE, hi])


def power(n, ratio, kind):
    p = cells(ratio, kind)
    se = np.sqrt((1 / (n * p * (1 - p))).sum()) / (2 if kind == "main" else 1)
    return norm.sf(norm.isf(0.025) - np.log(ratio) / se)


def people(ratio, kind, want=0.8):
    n = 5
    while power(n, ratio, kind) < want:
        n += 1
    return 4 * n


def simulate(n, ratio, kind, runs, g):
    x = g.binomial(n, cells(ratio, kind), (runs, 4)) + 0.5
    lo, v = np.log(x / (n + 1 - x)), 1 / x + 1 / (n + 1 - x)
    if kind == "main":
        eff, se = (lo[:, 1] + lo[:, 3] - lo[:, 0] - lo[:, 2]) / 2, np.sqrt(v.sum(1)) / 2
    else:
        eff, se = lo[:, 3] - lo[:, 2] - lo[:, 1] + lo[:, 0], np.sqrt(v.sum(1))
    return (eff / se > norm.isf(0.025)).mean()


def main(quick=False):
    g, runs = rng(4), (500 if quick else 20_000)
    print(f"DOES THE TEACHING DO IT? base rate {100 * BASE:.0f} %, odds times {OR} makes it {100 * odds_up(BASE, OR):.0f} %")
    need = {}
    for kind, words in (("main", "teaching matters at all"), ("inter", "teaching matters only with practice")):
        need[kind] = people(OR, kind)
        s = simulate(need[kind] // 4, OR, kind, runs, g)
        print(f"  {words:38s} {need[kind]:6,d} people finishing for 80 % power (simulation gives {100 * s:.0f} %)")
    keep = 205 / 670
    print(f"  only {100 * keep:.0f} % finished in the Cambridge trial, so enrol {need['main'] / keep:,.0f} and {need['inter'] / keep:,.0f}")
    r = 3.0
    print(f"  if the effect were odds times {r:.0f}: {people(r, 'main'):,d} and {people(r, 'inter'):,d} finishing")

    N = np.arange(20, 1001, 5)
    fig, ax = plt.subplots(figsize=(11, 5.4))
    for kind, col, lab, xy in (("main", BLUE, "does teaching matter at all?", (800, 0.93)),
                               ("inter", ORANGE, "does it matter only\nwith practice?", (2350, 0.52))):
        ax.plot(4 * N, [power(n, OR, kind) for n in N], color=col, lw=2.8)
        ax.text(*xy, lab, color=col, fontsize=12, va="center")
        ax.plot(need[kind], 0.8, "o", color=col, ms=9, mec="white")
        ax.annotate(f"{need[kind]:,d}", (need[kind], 0.8), textcoords="offset points", xytext=(8, -16), fontsize=11, color=col)
    ax.axhline(0.8, color="0.75", lw=1, ls="--")
    ax.set(xlim=(0, 4000), ylim=(0, 1.02), xlabel="people who finish the study", ylabel="chance of getting the answer")
    ax.xaxis.set_major_formatter(lambda v, pos: f"{v:,.0f}")
    ax.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
