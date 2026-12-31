"""Level 5 - one blind design that tells the candidate mechanisms apart.
Status: [Proposed here] (labels as in the README's label table).

Four-choice blind trials (chance 25 %) in a factorial design: distance
(same building or opposite sides of the Earth), shielding (none or a
shielded room) and "match" (sender and receiver trained to a shared state,
or not). Each candidate mechanism of section 22 predicts a pattern of hit
rates; the effect size is a placeholder, a hit rate of 32 % in the best
condition, the ganzfeld figure of section 13.

  null              25 % everywhere
  ordinary carrier  falls with distance as received power ~ 1 / r^2 and
                    with shielding (assumed above about 1 MHz, where a
                    shielded room blocks it; toy 62.3); arrives after the
                    light time
  shared mode       no distance or shielding effect; depends on match
  (outside space-   (a resonance of width Gamma: hits fall as detuning grows)
   time, "tuning")
  preferred-frame   no distance effect; a timing offset of tens of
  signal            microseconds that swings with the sidereal day (toy 22.2)

The toy prints each model's predicted hit rates and the number of trials per
cell needed to tell each pair apart at alpha = 0.005, power 0.8, using the
contrast where they differ most. A timing arm at antipodal sites adds the
decisive check between "instant" and "at light speed": 42.5 ms apart, against
an event-related timing jitter of about 30 ms (placeholder).

REMOTE VIEWING THE SUN: "NOW" OR "AS THE LIGHT LEFT"? The Sun is a natural
distant target whose state changes on a scale of minutes: whether a flare
is in progress. Light takes 8.32 min to arrive, while every reasonable frame
agrees on the Sun's "now" to within a second (toy 22.2). A viewer asked at
time t whether a flare is under way can match
  lag 0          the Sun's state now (a link that ignores light speed),
  lag -8.32 min  the state a telescope shows at t (light-bound), or
  lag +F         the state shown in the feedback seen later (section 18).
The Sun's flare state is modelled as a two-state Markov process (mean flare
10 min, mean quiet 90 min: placeholders), whose correlation falls as
exp(-|lag| / tau) with tau = 9 min. If responses correlate with the state
at the true lag with strength rho0, the toy gives the number of sessions
needed to tell lag 0 from lag -8.32 min at z = 3 with 80 % power, from the
standard error of a difference of two dependent correlations, and checks
one case by simulation.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C  # noqa: E402

Z_A, Z_B = 2.807, 0.842      # two-sided alpha 0.005, power 0.8
H0, H1 = 0.25, 0.32
CELLS = list(itertools.product(("near", "far"), ("open", "shielded"), ("matched", "unmatched")))


def predict(model, cell):
    dist, shield, match = cell
    gain = H1 - H0
    if model == "null":
        return H0
    if model == "ordinary carrier":
        g = gain * (1.0 if dist == "near" else 1e-12) * (1.0 if shield == "open" else 0.05)
        return H0 + g
    if model == "shared mode (tuning)":
        return H0 + gain * (1.0 if match == "matched" else 0.2)
    if model == "preferred-frame signal":
        return H0 + gain
    raise ValueError(model)


def n_per_cell(p1, p2):
    if abs(p1 - p2) < 1e-12:
        return np.inf
    pbar = (p1 + p2) / 2
    return ((Z_A * np.sqrt(2 * pbar * (1 - pbar)) + Z_B * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) / (p1 - p2)) ** 2


SUN_LAG = 499.0 / 60.0                   # min, light time Sun to Earth
ON, OFF = 10.0, 90.0                     # min, mean flare and quiet durations (placeholders)
TAU = 1.0 / (1.0 / ON + 1.0 / OFF)       # min, correlation time of the two-state process


def sessions_needed(rho0, lag=SUN_LAG, tau=TAU, z=3.0, zb=0.8416):
    """Sessions to tell the true lag from one `lag` away, via the difference of two correlations."""
    r_xy = np.exp(-lag / tau)
    diff = rho0 * (1 - r_xy)
    se1 = np.sqrt(2 * (1 - r_xy))
    return ((z + zb) * se1 / diff) ** 2


def simulate_power(rho0, n, trials, rng):
    """Fraction of simulated studies in which lag 0 beats lag -8.3 min at z = 3 (truth: lag 0)."""
    p_on = ON / (ON + OFF)
    wins = 0
    for _ in range(trials):
        s0 = rng.random(n) < p_on                                 # state now
        stay = np.exp(-SUN_LAG / TAU)
        s1 = np.where(rng.random(n) < stay, s0, rng.random(n) < p_on)   # state 8.3 min earlier
        z0 = (s0 - p_on) / np.sqrt(p_on * (1 - p_on))
        noise = rng.standard_normal(n)
        resp = rho0 * z0 + np.sqrt(1 - rho0**2) * noise
        c0 = np.corrcoef(resp, s0)[0, 1]
        c1 = np.corrcoef(resp, s1)[0, 1]
        se = np.sqrt(2 * (1 - np.exp(-SUN_LAG / TAU)) / n)
        wins += (c0 - c1) / se > 3.0
    return wins / trials


def solar_arm(quick):
    print(f"\nremote viewing the Sun: light delay {SUN_LAG:.2f} min, flare-state correlation time {TAU:.1f} min "
          f"(placeholder durations); state 8.32 min apart correlates {np.exp(-SUN_LAG / TAU):.2f}")
    for rho0 in (0.05, 0.1, 0.2, 0.3):
        print(f"  response-state correlation {rho0:.2f}: about {sessions_needed(rho0):7.0f} sessions "
              f"to tell 'now' from 'as the light left'")
    rng = np.random.default_rng(22)
    n = int(np.ceil(sessions_needed(0.2)))
    pw = simulate_power(0.2, n, 200 if quick else 1000, rng)
    print(f"  simulation check at correlation 0.20 with {n} sessions: power {pw:.2f} (target 0.80)")
    print("  a feedback-bound link instead matches the state shown in the feedback, at whatever lag that image has")


def main(quick=False):
    models = ["null", "ordinary carrier", "shared mode (tuning)", "preferred-frame signal"]
    print("predicted hit rate per cell")
    print(f"{'cell':32s} " + " ".join(f"{m:>22s}" for m in models))
    table = {m: [predict(m, c) for c in CELLS] for m in models}
    for i, c in enumerate(CELLS):
        print(f"{' / '.join(c):32s} " + " ".join(f"{table[m][i]:22.3f}" for m in models))
    print("\ntrials per cell to separate two models (largest single-cell contrast)")
    for a, b in itertools.combinations(models, 2):
        best = min(n_per_cell(x, y) for x, y in zip(table[a], table[b]))
        print(f"{a:24s} vs {b:24s}: {best:8.0f}" if np.isfinite(best) else
              f"{a:24s} vs {b:24s}: same pattern; only the timing arm separates them")
    delta, sigma = 0.0425, 0.030
    n_t = ((Z_A + Z_B) * sigma / delta) ** 2 * 2
    print(f"\ntiming arm: instant vs light speed at antipodes ({delta * 1e3:.1f} ms), jitter {sigma * 1e3:.0f} ms: "
          f"about {np.ceil(n_t):.0f} correct trials per arm")
    solar_arm(quick)
    fig, ax = plt.subplots(figsize=(7, 4))
    x = np.arange(len(CELLS))
    for k, m in enumerate(models):
        ax.bar(x + (k - 1.5) * 0.2, table[m], width=0.2, label=m)
    ax.axhline(H0, color="k", lw=0.6)
    ax.set_xticks(x)
    ax.set_xticklabels(["\n".join(c) for c in CELLS], fontsize=7)
    ax.set(ylabel="predicted hit rate", ylim=(0.2, 0.34), title="Each mechanism leaves a different pattern")
    ax.legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
