"""Level 3 - "conscious moments" from recruitment plus the threshold integral of E_G dt = hbar.
Status: [Speculative] (labels as in the README's label table).

Tubulins join a growing superposition as a Poisson process at rate r. Each
adds e to E_G. The superposition self-collapses when the accumulated
integral of E_G over time reaches hbar (one reading of Orch OR's criterion).
For linear growth this gives t* = sqrt(2 hbar / (e r)), so the moment rate
rises as sqrt(r): faster recruitment gives faster "frames" of experience.
Runs that do not reach the threshold within t_max are counted as misses
(NaN), not as t_max, so they cannot bias the mean; the miss fraction is printed.
Some 10^11 tubulins join in each run, so the randomness averages out and every
run at one rate takes the same time: the moments here have no spread.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import HBAR, np, plt, rng, savefig, quick_flag  # noqa: E402


def simulate(rate, e_per, n_events, dt, gen, t_max=0.2):
    steps = int(t_max / dt)
    joins = gen.poisson(rate * dt, size=(n_events, steps))
    e_g = np.cumsum(joins, axis=1) * e_per
    integral = np.cumsum(e_g, axis=1) * dt
    hit = integral >= HBAR
    t = (hit.argmax(axis=1) + 1) * dt
    return np.where(hit.any(axis=1), t, np.nan)


def main(quick=False):
    gen = rng(1)
    e_per = 1.08e-43                                # J per tubulin (toy 02, nuclear-mass model)
    r0 = 2 * HBAR / (e_per * 0.025**2)              # rate giving a 25 ms mean in the smooth limit
    n = 300 if quick else 2000
    fig, ax = plt.subplots(figsize=(7, 4))
    for f, col in [(0.25, "tab:blue"), (1, "tab:green"), (4, "tab:red")]:
        t = simulate(f * r0, e_per, n, 2e-4, gen)
        theory = np.sqrt(2 * HBAR / (e_per * f * r0))
        miss = np.isnan(t).mean()
        mean = np.nanmean(t)
        print(f"rate x{f:<4}: mean moment {mean*1e3:6.2f} ms (theory {theory*1e3:6.2f} ms)"
              f" -> {1/mean:5.1f} Hz; missed threshold in {miss:.1%} of runs")
        ax.hist(t[~np.isnan(t)] * 1e3, bins=np.arange(0, 61, 1.0), alpha=0.7, color=col, label=f"recruitment x{f}")
    ax.set(xlabel="time to self-collapse (ms)", ylabel="count", title="Orch OR moment durations")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
