"""Level 5 - sample size for a cross-cultural survey of hard-problem intuitions.
Status: [Proposed here] (labels as in the README's label table).

Chalmers' meta-problem asks why people judge that experience is hard to
explain. If the judgement comes from a self-model every human brain builds,
it should be found across cultures and training; if it is learned, it should
vary. A survey: several cultures x two training levels (no philosophy;
graduate philosophy or neuroscience), each person answering whether
"explaining the brain fully would still leave out what it is like" is true.
The toy gives the number of people per group for 80 % power (two-sided,
alpha 0.05) to detect a difference in endorsement of 5, 10 or 15 points
around a base rate of 60 % (an assumption), with a Bonferroni correction for
all pairwise comparisons among the groups, and checks one cell by Monte Carlo.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _sdt import norm_ppf  # noqa: E402


def n_per_group(p1, p2, alpha=0.05, power=0.8):
    za, zb = norm_ppf(1 - alpha / 2), norm_ppf(power)
    pbar = (p1 + p2) / 2
    num = (za * np.sqrt(2 * pbar * (1 - pbar)) + zb * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return int(np.ceil(num / (p1 - p2) ** 2))


def main(quick=False):
    base = 0.60
    for cultures in [3, 5]:
        groups = 2 * cultures
        pairs = groups * (groups - 1) // 2
        alpha = 0.05 / pairs
        row = [f"{cultures} cultures x 2 training levels ({pairs} comparisons):"]
        for diff in [0.05, 0.10, 0.15]:
            n = n_per_group(base, base - diff, alpha)
            row.append(f"{int(diff * 100)} points -> {n} per group ({n * groups} total)")
        print("  ".join(row))
    g = rng(2705)
    n = n_per_group(0.6, 0.5, 0.05 / 15)
    reps = 1000 if quick else 10000
    a = g.binomial(n, 0.6, reps) / n
    b = g.binomial(n, 0.5, reps) / n
    p = (a + b) / 2
    z = (a - b) / np.sqrt(2 * p * (1 - p) / n)
    print(f"Monte Carlo, 10 points, 6 groups: n = {n} per group gives power {np.mean(np.abs(z) > norm_ppf(1 - 0.05 / 30)):.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    diffs = np.linspace(0.04, 0.2, 40)
    for cultures in [3, 5]:
        groups = 2 * cultures
        alpha = 0.05 / (groups * (groups - 1) // 2)
        ax.plot(diffs * 100, [n_per_group(0.6, 0.6 - d, alpha) for d in diffs], label=f"{cultures} cultures")
    ax.set(yscale="log", xlabel="difference in endorsement (points)", ylabel="people per group",
           title="Is the hard-problem intuition universal? Survey size")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
