"""Level 3 - how many astonishing turnarounds chance alone supplies.
Status: [Proposed here] (labels as in the README's label table).

Two counts and one design.
1. MISSED FLIGHTS. Every flight has people who booked and did not board, for
   everyday reasons. So every crash leaves people who "should have been on it".
2. SUDDEN HUNCHES. In a big population, some people drop a plan on a strong
   feeling each year, and some plans really were about to go wrong. If the two
   are unrelated, the matches per year are
       people x hunches per person-year x chance that a dropped plan would have ended badly.
   Every input is an assumption with a wide range; the toy draws them all and
   reports the spread.
3. WHAT WOULD SETTLE IT. Booked-but-not-boarded counts for crashed flights and
   for the same flight on ordinary days. The toy asks how many crashes are
   needed to see a given rise in no-shows, allowing no-show rates to vary from
   day to day.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from scipy.stats import t as student  # noqa: E402

BOOKED = 150
NOSHOW = (0.05, 0.15)     # assumed range of everyday no-show rates
PEOPLE = 3.4e8            # about the United States
HUNCH = (0.01, 1.0)       # strong plan-changing hunches per person per year, assumed
BAD = (1e-6, 1e-4)        # chance the dropped plan would have ended in death or serious injury


def loguniform(g, lo, hi, n):
    return np.exp(g.uniform(np.log(lo), np.log(hi), n))


def power(g, crashes, lift, base=0.10, spread=0.03, controls=10, sims=2000):
    """Share of simulated studies that detect the lift (one-sided 0.5 %)."""
    a = base * (base * (1 - base) / spread**2 - 1)
    b = a * (1 - base) / base
    p = g.beta(a, b, (sims, crashes, controls + 1))
    rate = p.copy()
    rate[..., 0] = np.minimum(1, p[..., 0] * lift)
    frac = g.binomial(BOOKED, rate) / BOOKED
    diff = frac[..., 0] - frac[..., 1:].mean(axis=-1)
    z = diff.mean(axis=1) / (diff.std(axis=1, ddof=1) / np.sqrt(crashes))
    return np.mean(z > student.ppf(0.995, crashes - 1))


def needed(g, lift, sims):
    for n in (4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100, 120, 160, 240):
        if power(g, n, lift, sims=sims) >= 0.8:
            return n
    return None


def main(quick=False):
    g = rng(3)
    n = 20000 if quick else 200000
    sims = 300 if quick else 2000
    lo, hi = (BOOKED * r for r in NOSHOW)
    print(f"1. A flight with {BOOKED} booked leaves {lo:.0f} to {hi:.0f} people behind for everyday reasons, crash or no crash.")
    m = PEOPLE * loguniform(g, *HUNCH, n) * loguniform(g, *BAD, n)
    q = np.percentile(m, [5, 50, 95])
    print(f"2. Chance matches per year in {PEOPLE/1e6:.0f} million people: middle {q[1]:,.0f}, "
          f"90 % range {q[0]:,.0f} to {q[2]:,.0f}; over 50 years about {50*q[1]:,.0f}.")
    lifts = [1.25, 1.5, 2.0, 3.0]
    need = {}
    for L in lifts:
        need[L] = needed(g, L, sims)
        print(f"3. No-shows up by {100*(L-1):.0f} % before a crash: {need[L]} crashes needed (80 % power, one-sided 0.5 %)")
    grid = [5, 10, 20, 40, 80, 160]
    fig, ax = plt.subplots(1, 2, figsize=(10.5, 4.2))
    ax[0].hist(np.log10(m), bins=60, color="#8a94a6")
    ax[0].axvline(np.log10(q[1]), color="#c8553d")
    ax[0].text(np.log10(q[1]) + 0.05, ax[0].get_ylim()[1] * 0.93, f"middle guess: {q[1]:,.0f} a year", color="#c8553d", fontsize=8)
    t = [0, 1, 2, 3, 4]
    ax[0].set_xticks(t, [f"{10**k:,}" for k in t])
    ax[0].set_yticks([])
    ax[0].set_xlabel("astonishing escapes a year, by chance alone (US-sized country)")
    ax[0].set_title("Assumptions vary widely; the answer is never zero", fontsize=10)
    for L, c in zip(lifts, ("#b8c4d6", "#7f9fc4", "#2f6690", "#16324f")):
        p = [100 * power(g, k, L, sims=sims) for k in grid]
        ax[1].plot(grid, p, "o-", color=c, ms=4)
        i = {1.25: 3, 1.5: 1, 2.0: 0, 3.0: 0}[L]
        ax[1].text(grid[i] * 1.08, p[i] - 6, f"+{100*(L-1):.0f} %", fontsize=8, color="#333", ha="left")
    ax[1].axhline(80, ls="--", lw=1, color="#333")
    ax[1].set_xscale("log")
    ax[1].set_xticks(grid, [str(k) for k in grid])
    ax[1].set_xlim(3.8, 180)
    ax[1].set_ylim(0, 107)
    ax[1].set_xlabel("crashed flights with full booking records")
    ax[1].set_ylabel("chance the study would see it, %")
    ax[1].set_title("Extra no-shows before a crash", fontsize=10)
    for a in ax:
        a.spines[["top", "right"]].set_visible(False)
    fig.suptitle("[Proposed here] Luck without a cause, and the count that would settle it")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
