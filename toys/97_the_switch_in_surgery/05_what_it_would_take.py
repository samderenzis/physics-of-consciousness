"""Level 5 - what recording would actually settle whether the switch is a fold?
Status: [Proposed here], a design and not a result.

The surgeries cannot answer the study's question: the dose goes in over about three minutes and
comes out over about twenty seconds, so there is no slow ramp to fit an exponent to. This asks
what would be enough. A fold makes the relaxation time grow as the distance from threshold to the
power -1/2, a continuous switch as -1. With the scatter the real windows show, how long must the
ramp be, and how many people, before those two can be told apart?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402

WINDOW_S = 20.0
NOISE = 0.10          # what one window's reading wanders by, from toy 97.4
NEAREST = 0.02        # no window sits closer to threshold than this, in units of the threshold dose
TRIALS = 300


def one_ramp(generator, minutes, z, known_threshold, noise=NOISE, drift=0.0):
    """Fit an exponent to one ramp. The dose climbs evenly in time, as a pump does, so the windows
    crowd far from the threshold and thin out near it. With the threshold unknown it is fitted too,
    which is the honest case: nothing in a recording marks the bifurcation's own dose."""
    n = max(4, int(minutes * 60.0 / WINDOW_S))
    dose = np.linspace(0.0, 1.0, n + 1)[1:]          # threshold dose is 1
    dist = np.maximum(1.0 - dose, NEAREST)
    tau = dist ** (-z) * np.exp(generator.normal(0.0, noise, n))
    if drift:
        tau = tau * np.exp(np.log(drift) * np.linspace(0.0, 1.0, n))
    if known_threshold:
        return -np.polyfit(np.log(dist), np.log(tau), 1)[0], n
    best, best_cost = np.nan, np.inf
    for guess in np.linspace(1.0, 1.6, 61):          # the threshold is somewhere past the last window
        d = np.maximum(guess - dose, NEAREST / 2)
        slope, intercept = np.polyfit(np.log(d), np.log(tau), 1)
        cost = float(np.sum((np.log(tau) - (slope * np.log(d) + intercept)) ** 2))
        if cost < best_cost:
            best, best_cost = -slope, cost
    return best, n


def spread(minutes, z, trials, known_threshold=False, noise=NOISE, drift=0.0):
    """Mean and scatter of the fitted exponent over many ramps."""
    vals = [one_ramp(rng(9700 + i), minutes, z, known_threshold, noise, drift)[0] for i in range(trials)]
    return float(np.mean(vals)), float(np.std(vals))


def people_needed(sd_one, gap=0.5, sigmas=4.0):
    """How many people to separate two exponents that differ by `gap`, at `sigmas` of confidence."""
    return int(np.ceil((sigmas * sd_one / gap) ** 2))


def main(quick=False):
    trials = TRIALS if not quick else 60
    print(toy_title(__file__))
    print(f"  one window is {WINDOW_S:.0f} s and wanders by {NOISE * 100:.0f} %; the dose climbs evenly"
          f" in time and no window sits closer than {NEAREST:.2f} of the way to threshold")
    print("  with the threshold dose fitted as well, which is the honest case:")
    print("  ramp length        fitted exponent for a fold (0.50)   for a continuous switch (1.00)")
    rows = []
    for minutes in (3, 5, 10, 20, 40):
        m_fold, s_fold = spread(minutes, 0.5, trials)
        m_cont, s_cont = spread(minutes, 1.0, trials)
        need = people_needed(max(s_fold, s_cont))
        n = max(4, int(minutes * 60.0 / WINDOW_S))
        rows.append((minutes, n, m_fold, s_fold, m_cont, s_cont, need))
        print(f"    {minutes:3d} min ({n:3d} windows)          {m_fold:.2f} +- {s_fold:.2f}"
              f"                        {m_cont:.2f} +- {s_cont:.2f}")
    best = rows[-1]
    short = rows[0]
    print(f"  scatter alone is not the obstacle: {best[0]} minutes gives +- {best[3]:.2f} and even"
          f" {short[0]} minutes gives +- {short[3]:.2f}, so one person's ramp would separate 0.50 from 1.00"
          f" if nothing else moved")
    k_fold, k_sd = spread(20, 0.5, trials, known_threshold=True)
    print(f"  if a separate mark told you the threshold dose exactly, a 20 minute ramp gives"
          f" {k_fold:.2f} +- {k_sd:.2f} in one person, so scatter is not what stands in the way")
    print("  what does stand in the way: a measure that drifts with the spectrum rather than with the threshold")
    for drift in (2.0, 3.0, 5.0):
        d_fold, d_sd = spread(20, 0.5, trials, drift=drift)
        d_cont, _ = spread(20, 1.0, trials, drift=drift)
        print(f"    a measure that also rises {drift:.0f}-fold along the ramp for its own reasons:"
              f" a fold reads {d_fold:.2f} +- {d_sd:.2f}, a continuous switch {d_cont:.2f}"
              f"  ->  {'still separable' if abs(d_fold - d_cont) > 4 * d_sd else 'TOLD APART NO LONGER'}")
    drifted, _ = spread(20, 0.5, trials, drift=3.0)
    print(f"  the slow-wave power in these recordings rises about threefold over an induction, which on its own"
          f" moves a fold's exponent from 0.50 to {drifted:.2f}: the measure has to be cleaned first")
    print("  two things the ramp also has to have, which the surgeries do not:")
    print("    a mark of consciousness that is not read off the same EEG (a squeeze of the hand to a command)")
    print("    a relaxation measured from a knock, not from the resting signal, since a resting"
          " autocorrelation follows the spectrum (toy 97.2)")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    dist = np.linspace(0.60, NEAREST, 120)
    for z, colour, label in ((0.5, "#b71c1c", "a fold, exponent 0.50"), (1.0, "#1565c0", "continuous, exponent 1.00")):
        ax.plot(dist, dist ** (-z), color=colour, lw=2, label=label)
    ax.set_xlabel("distance from the threshold dose")
    ax.set_ylabel("relaxation time, threshold value = 1")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.invert_xaxis()
    ax.set_xticks([0.5, 0.2, 0.1, 0.05, 0.02])
    ax.set_xticklabels(["0.5", "0.2", "0.1", "0.05", "0.02"])
    ax.minorticks_off()
    ax.set_title("What the two answers look like", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, which="both")

    mins = [r[0] for r in rows]
    ax2.errorbar(mins, [r[2] for r in rows], yerr=[r[3] for r in rows], fmt="o-", color="#b71c1c",
                 capsize=3, label="fold")
    ax2.errorbar(mins, [r[4] for r in rows], yerr=[r[5] for r in rows], fmt="o-", color="#1565c0",
                 capsize=3, label="continuous")
    ax2.axvspan(0, 3, color="#9e9e9e", alpha=0.25, label="what a surgery gives")
    ax2.set_xlabel("length of the dose ramp, minutes")
    ax2.set_ylabel("fitted exponent, one person")
    ax2.set_title("Scatter is not what keeps them apart, at any length", fontsize=10)
    ax2.legend(fontsize=8)
    ax2.grid(alpha=0.3)
    savefig(fig, __file__)
    return {"rows": rows, "people_at_40_min": best[6]}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: a 40 minute ramp in {result['people_at_40_min']} people separates a fold from a"
          f" continuous switch; a 3 minute induction does not")
