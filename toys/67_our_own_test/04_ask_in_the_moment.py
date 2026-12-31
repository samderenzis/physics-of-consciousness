"""Level 1 - The one test that could decide the sharp form: ask at the time, not afterwards.
Status: [Proposed here] exact counting, no simulation.

People agree to squeeze a hand to a soft tone if they are aware of anything or of nothing
at all. Silent gaps with no tone give the rate of stray squeezes. If awareness is
always there, squeezes in the deepest state level off above the stray rate. If it is made
by the working brain, they fall to it. Works out how many tones settle it.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _common import quick_flag, np, plt, savefig  # noqa: E402
from scipy.stats import binom  # noqa: E402

STRAY, SOFT, GREY, BLUE, AMBER = 0.05, "#52514e", "#d9d8d4", "#2a78d6", "#eda100"


def needed(rate, alpha=.01, power=.9):
    for n in range(5, 1000):
        k = int(binom.isf(alpha, n, STRAY)) + 1
        if binom.sf(k - 1, n, rate) >= power:
            return n, k


def main(quick=False):
    for r in (.10, .15, .20, .30):
        n, k = needed(r)
        print(f"true rate in the deepest state {r:.0%}: {n} tones, theory passes at {k} squeezes or more")
    d = np.linspace(0, 1, 200)
    fall = 1 / (1 + np.exp(14 * (d - .45)))
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(d, .2 + .75 * fall, color=BLUE, lw=2)
    ax.plot(d, STRAY + .9 * fall, color=AMBER, lw=2)
    ax.axhline(STRAY, color=SOFT, lw=1, ls=(0, (3, 2)))
    ax.text(.02, STRAY + .015, "stray squeezes", fontsize=9, color=SOFT)
    ax.text(.8, .235, "always there, and felt", fontsize=9, color=SOFT)
    ax.text(.8, .085, "made by the brain", fontsize=9, color=SOFT)
    ax.set(xlim=(0, 1), ylim=(0, 1), xlabel="depth, from awake to the deepest state", ylabel="share of tones answered", xticks=[])
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.grid(axis="y", color=GREY, lw=.6)
    fig.suptitle("What the two views expect if you ask in the moment (drawn, not measured)")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
