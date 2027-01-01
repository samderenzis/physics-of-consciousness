"""Level 5 - what recording would actually settle whether the switch is a fold?
Status: [Proposed here], a design and not a result.

The surgeries cannot answer the study's question: the dose goes in over about three minutes and
comes out over about twenty seconds, so there is no slow ramp to fit an exponent to. This asks
what would be enough. A fold makes the relaxation time grow as the distance from threshold to the
power -1/2, a continuous switch as -1. With the scatter the real windows show, how long must the
ramp be, and how many people, before those two can be told apart?

The test that is priced: each person gives one fitted exponent, and a two-sided one-sample t-test asks
whether the group's mean differs from what the rival would give, at p below 0.025 (half of 0.05, since the
width of the hysteresis is tested beside it) with a 90 % chance of success. People differ, by an amount
nobody has measured, so the answer is a table and not a number. Until version 1.17.1 this toy gave one
number, (4 sd / gap) squared, which left out how people differ and named no test.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scipy.stats import chi2, norm, t as student  # noqa: E402
from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402

WINDOW_S = 20.0
NOISE = 0.10          # what one window's reading wanders by, from toy 97.4
NEAREST = 0.02        # no window sits closer to threshold than this, in units of the threshold dose
TRIALS = 300
ALPHA, POWER = 0.025, 0.90
DROP_OUT = 0.20       # share of people whose recording can't be used, chosen here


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


def power_of(n, sd, gap, two_groups=False):
    """Chance that a two-sided t-test finds a gap between means, with n people (in each group, if there are two)."""
    df = 2 * n - 2 if two_groups else n - 1
    shift = gap / sd * np.sqrt(n / 2 if two_groups else n)
    edge = student.ppf(1 - ALPHA / 2, df)
    spread = np.sqrt(chi2.ppf((np.arange(4000) + 0.5) / 4000, df) / df)      # how far the group's own scatter can be off
    return float(np.mean(norm.cdf(shift - edge * spread) + norm.cdf(-shift - edge * spread)))


def people_needed(sd_fit, sd_people, gap, two_groups=False):
    """Fewest people for that chance to reach POWER, when one person's fit scatters by sd_fit and people differ by sd_people."""
    sd = np.hypot(sd_fit, sd_people)
    n = 2
    while power_of(n, sd, gap, two_groups) < POWER:
        n += 1
    return n


def drawn_power(n, sd_fit, sd_people, gap, trials):
    """The same chance by drawing made-up groups, as a check on the formula."""
    g = rng(9790)
    x = gap + g.normal(0, sd_people, (trials, n)) + g.normal(0, sd_fit, (trials, n))
    score = x.mean(1) / (x.std(1, ddof=1) / np.sqrt(n))
    return float(np.mean(np.abs(score) > student.ppf(1 - ALPHA / 2, n - 1)))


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
        n = max(4, int(minutes * 60.0 / WINDOW_S))
        rows.append((minutes, n, m_fold, s_fold, m_cont, s_cont))
        print(f"    {minutes:3d} min ({n:3d} windows)          {m_fold:.2f} +- {s_fold:.2f}"
              f"                        {m_cont:.2f} +- {s_cont:.2f}")
    best = rows[-1]
    short = rows[0]
    print(f"  scatter within one ramp is not the obstacle: {best[0]} minutes gives +- {best[3]:.2f} and even"
          f" {short[0]} minutes gives +- {short[3]:.2f}, against a gap of {best[4] - best[2]:.2f}, if nothing else moved")
    twenty = rows[3]
    gap, fit = twenty[4] - twenty[2], max(twenty[3], twenty[5])
    print(f"  how many people, for a {twenty[0]} minute ramp: t-test at p < {ALPHA}, {POWER:.0%} chance, gap {gap:.2f},"
          f" a fifth of the recordings lost")
    print("    people differ by   one group against the rival's value   two groups, each   formula and drawn chance")
    people = {}
    for differ in (0.0, 0.1, 0.2, 0.3, 0.5):
        one, two = people_needed(fit, differ, gap), people_needed(fit, differ, gap, two_groups=True)
        people[differ] = int(np.ceil(one / (1 - DROP_OUT)))
        print(f"    +- {differ:.1f}             {people[differ]:3d} ({one} usable)                       "
              f"{int(np.ceil(two / (1 - DROP_OUT))):3d} ({two} usable)        "
              f"{power_of(one, np.hypot(fit, differ), gap):.2f} and {drawn_power(one, fit, differ, gap, 20000 if not quick else 2000):.2f}")
    print("    nobody has measured how much people differ here, so no single number is right. Nor do more people")
    print("    help against a measure that drifts: every one of them would be wrong the same way")
    k_fold, k_sd = spread(20, 0.5, trials, known_threshold=True)
    print(f"  if a separate mark told you the threshold dose exactly, a 20 minute ramp gives"
          f" {k_fold:.2f} +- {k_sd:.2f} in one person, so scatter is not what stands in the way")
    print("  what does stand in the way, one person at a time: a measure that drifts with the spectrum rather than with the threshold")
    for drift in (2.0, 3.0, 5.0):
        d_fold, d_sd = spread(20, 0.5, trials, drift=drift)
        d_cont, _ = spread(20, 1.0, trials, drift=drift)
        print(f"    a measure that also rises {drift:.0f}-fold along the ramp for its own reasons:"
              f" a fold reads {d_fold:.2f} +- {d_sd:.2f}, a continuous switch {d_cont:.2f}"
              f"  ->  {'apart from each other, but both off' if abs(d_fold - d_cont) > 4 * d_sd else 'no longer told apart'}")
    drifted, _ = spread(20, 0.5, trials, drift=3.0)
    print(f"  so a threefold drift moves a fold's exponent from 0.50 to {drifted:.2f}, past the 1.00 of a continuous switch."
          f" The threefold is the rise in slow-wave power over")
    print("  an induction; the autocorrelation time itself moved far less before the crossing (toy 97.1), so this is a what-if")
    print("  two things the ramp also has to have, which the surgeries do not:")
    print("    a mark of consciousness that is not read off the same EEG (a squeeze of the hand to a command)")
    print("    a relaxation measured from a knock, not from the resting signal, since a resting"
          " autocorrelation can't tell a slow recovery from a slow rhythm (toy 97.2)")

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
    return {"rows": rows, "people": people}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: if nothing drifts, a 20 minute ramp needs {result['people'][0.1]} people if they differ by 0.1 and"
          f" {result['people'][0.5]} if they differ by 0.5; if the measure drifts, no number of people is enough")
