"""Level 2 - Why the floor under sleep could not be tested, and what could test it.
Status: [Proposed here] made-up sleepers only.

Invents awakenings in which 30 % of the deepest ones truly hold some experience, and asks how
often a study notices that floor. The answer hangs on how tightly the depth gauge is
tied to experience, far more than on the number of awakenings.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _common import np, plt, quick_flag, rng, savefig  # noqa: E402
from scipy.optimize import minimize  # noqa: E402

SOFT, GREY = "#52514e", "#d9d8d4"
BLUES = ("#86b6ef", "#2a78d6", "#184f95")


def nll(p, y, z, floor):
    c = 1 / (1 + np.exp(-np.clip(p[2], -30, 30))) if floor else 0.0
    q = np.clip(c + (1 - c) / (1 + np.exp(-(p[0] - np.exp(np.clip(p[1], -5, 3)) * z))), 1e-6, 1 - 1e-6)
    return -(y * np.log(q) + (1 - y) * np.log(1 - q)).sum()


def notices(n, slope, floor, reps, g):
    hit = 0
    for _ in range(reps):
        z = g.normal(size=n)
        y = (g.random(n) < floor + (1 - floor) / (1 + np.exp(slope * z - .1))).astype(float)
        a = minimize(nll, [.3, np.log(slope)], (y, z, False), method="Nelder-Mead").fun
        b = min(minimize(nll, [0., np.log(slope) + .3, c], (y, z, True), method="Nelder-Mead").fun for c in (-2., -.5))
        hit += 2 * (a - b) > 2.71
    return hit / reps


def main(quick=False):
    g, reps, sizes = rng(4), 20 if quick else 60, (150, 287, 600, 1200, 2600)
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for slope, col in zip((.5, 1.5, 3.), BLUES):
        s = [notices(n, slope, .3, reps, g) for n in sizes]
        ax.plot(sizes, s, "-o", color=col, lw=2, ms=8, mec="white", mew=1.5)
        ax.text(sizes[-1] * 1.05, s[-1] - (.035 if slope == 1.5 else 0), f"tie {slope}", va="center", fontsize=9, color=SOFT)
        print(f"tie {slope}: " + ", ".join(f"{n} awakenings {v:.2f}" for n, v in zip(sizes, s)), f"| no floor, false alarm {notices(287, slope, 0., reps, g):.2f}")
    ax.axhline(.8, color=SOFT, lw=1, ls=(0, (3, 2)))
    ax.set(xscale="log", ylim=(0, 1.03), xlim=(140, 3500), xlabel="awakenings in the study", ylabel="share of studies that notice")
    ax.set_xticks(sizes, [str(n) for n in sizes])
    ax.minorticks_off()
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GREY, lw=.6)
    print("the tie found in the real recordings: 0.17")
    fig.suptitle("Noticing a true floor of 30 %, simulated (real tie: 0.17)")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
