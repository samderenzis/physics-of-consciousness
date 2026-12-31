"""Level 2 - a blank after a trance: nothing happened, nothing stored, or locked?
Status: [Proposed here].

Kihlstrom (2021) gave 64 easily hypnotised people word lists and the suggestion
to forget them. Straight afterwards they recalled 1 to 8 per cent. After an
agreed signal they recalled 91 to 100 per cent. So a nearly complete blank can
sit on top of a complete memory. Three histories end in the same words, "I
remember nothing", and three questions together tell them apart: did the person
answer during it, can they pick the right word from two, and does the signal
bring it back. The toy turns the published hit and false-alarm rates into a
two-choice score and prices the test for one person and for a small group.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from scipy.stats import binom, norm  # noqa: E402

BLUE, ORANGE, GREY = "#257de0", "#f47230", "0.72"
# experiment: (people, recalled while told to forget, recalled after the signal, hits, false alarms at the middle criterion)
EXPS = {"experiment 1": (16, 0.03, 1.00, 0.67, 0.36), "experiment 2": (24, 0.075, 0.94, 0.81, 0.18), "experiment 3": (24, 0.01, 0.99, 0.56, 0.24)}
# reported blanks in different settings: (blank, asked)
BLANKS = [("possession drama, Bali\n(possessed players)", 7, 7), ("same drama\n(players not possessed)", 0, 5),
          ("spiritualist mediums, US", 7, 18), ("clinical trance and\npossession cases", 80, 402)]


def two_choice(hit, fa):
    """Share right when picking the old word from a pair, for the d' implied by the hit and false-alarm rates."""
    return norm.cdf((norm.ppf(hit) - norm.ppf(fa)) / np.sqrt(2))


def words_needed(p, power=0.8, alpha=0.05):
    """Fewest two-choice questions for which a one-sided exact test against guessing reaches the power."""
    for n in range(5, 2000):
        k = int(binom.isf(alpha, n, 0.5)) + 1
        if binom.sf(k - 1, n, p) >= power:
            return n, k
    raise ValueError("no size found")


def main(quick=False):
    print("A NEARLY COMPLETE BLANK OVER A COMPLETE MEMORY (Kihlstrom 2021)")
    pcs = {}
    for name, (n, during, after, hit, fa) in EXPS.items():
        pcs[name] = two_choice(hit, fa)
        print(f"  {name}: {n} people, recalled {100 * during:.0f} % while blank, {100 * after:.0f} % after the signal; "
              f"picking the right word from two while blank: {100 * pcs[name]:.0f} % (guessing is 50 %)")
    low = min(pcs.values())
    n1, k1 = words_needed(low)
    print("\nTHE TEST: plant words during the trance, ask afterwards")
    print(f"  one person, if their blank is locked like the weakest of the three experiments: {n1} pairs, {k1} or more right")
    sims = 5_000 if quick else 200_000
    got = (rng(2).binomial(n1, low, sims) >= k1).mean()
    luck = (rng(3).binomial(n1, 0.5, sims) >= k1).mean()
    print(f"  check by simulation: a locked blank passes {100 * got:.0f} % of the time, an empty one {100 * luck:.0f} %")
    print("  what each history predicts        answers during   picks right word   signal brings it back")
    for h, a, b, c in (("experienced, stored, locked", "yes", "yes", "yes"), ("experienced, never stored", "yes", "no", "no"), ("nothing experienced", "no", "no*", "no")):
        print(f"    {h:30s} {a:>12s} {b:>16s} {c:>18s}")
    print("  * unless words leave a trace without being experienced, which a second list played under deep sedation would measure")
    print("\nHOW OFTEN THE BLANK COMES")
    for name, k, n in BLANKS:
        print(f"  {name.replace(chr(10), ' ')}: {k} of {n} ({100 * k / n:.0f} %)")

    fig, ax = plt.subplots(1, 2, figsize=(14, 5.8), gridspec_kw={"width_ratios": [1.15, 1]})
    a = ax[0]
    x = np.arange(3)
    for off, vals, col, lab in ((-0.27, [v[1] for v in EXPS.values()], GREY, "recalled while blank"),
                                (0.0, list(pcs.values()), ORANGE, "picks the right word\nfrom two while blank"),
                                (0.27, [v[2] for v in EXPS.values()], BLUE, "recalled after\nthe signal")):
        a.bar(x + off, 100 * np.array(vals), 0.25, color=col)
        for xi, v in zip(x + off, vals):
            a.text(xi, 100 * v + 1.5, f"{100 * v:.0f}", ha="center", fontsize=10.5, color="0.2")
        a.plot([], [], "s", ms=10, color=col, label=lab)
    a.plot([-0.55, 2.74], [50, 50], color="0.5", lw=1, ls="--", zorder=0)
    a.text(2.78, 50, "guessing", fontsize=10, color="0.4", va="center", ha="left")
    a.set_xticks(x, [f"{k}\n({v[0]} people)" for k, v in EXPS.items()], fontsize=11)
    a.set(ylim=(0, 135), ylabel="per cent of the words", xlim=(-0.55, 3.15), yticks=range(0, 101, 20))
    a.legend(frameon=False, fontsize=10, ncol=3, loc="upper left", handletextpad=0.3, columnspacing=1.2)
    a.set_title("A blank can be a locked memory", fontsize=12.5, loc="left")
    b = ax[1]
    ys = np.arange(len(BLANKS))
    b.barh(ys, [100 * k / n for _, k, n in BLANKS], 0.55, color=ORANGE)
    for y, (_, k, n) in zip(ys, BLANKS):
        b.text(100 * k / n + 2, y, f"{k} of {n}", va="center", fontsize=11)
    b.set_yticks(ys, [r[0] for r in BLANKS], fontsize=10.5)
    b.invert_yaxis()
    b.set(xlim=(0, 118), xticks=range(0, 101, 25), xlabel="per cent who report a blank")
    b.set_title("Whether the blank comes depends on the setting", fontsize=12.5, loc="left")
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
