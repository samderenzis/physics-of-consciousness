"""Level 5 - how many participants a prefrontal-TMS study needs to separate higher-order from first-order views.
Status: [Proposed here] (labels as in the README's label table).

Rounis et al. (2010) reported that theta-burst TMS to dorsolateral prefrontal
cortex lowered metacognitive sensitivity without changing d'; Bor et al.
(2017) failed to replicate it in two experiments. Higher-order theories
predict a drop in metacognitive efficiency M; first-order theories predict
none. The design here is within-subject (sham and active TMS). Each
participant's M is measured with noise that shrinks with the number of
trials (sd 0.35 at 200 trials, scaling as 1/sqrt(trials); an assumption),
plus a person-by-session interaction of sd 0.15 (an assumption). The toy
gives the number of participants for 80 % power to detect a drop of 0.1,
0.2 or 0.3 in M (one-sided, alpha 0.05), and for a first-order result, the
number needed to show the drop is smaller than 0.1 (equivalence test, two
one-sided tests). Monte Carlo checks the analytic numbers.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

Z95, Z80 = 1.6449, 0.8416


def sd_diff(trials, inter=0.15):
    est = 0.35 * np.sqrt(200 / trials)
    return np.sqrt(2 * est**2 + inter**2)


def n_detect(delta, trials):
    return int(np.ceil(((Z95 + Z80) * sd_diff(trials) / delta) ** 2)) + 1


def n_equiv(bound, trials):
    # TOST with true difference 0, 80 % power: n = ((z_a + z_{b/2}) sd / bound)^2
    return int(np.ceil(((Z95 + 1.2816) * sd_diff(trials) / bound) ** 2)) + 1


def mc_power(n, delta, trials, g, reps=2000):
    d = g.normal(delta, sd_diff(trials), (reps, n))
    t = d.mean(1) / (d.std(1, ddof=1) / np.sqrt(n))
    crit = Z95 + (Z95**3 + Z95) / (4 * (n - 1))   # t quantile, Cornish-Fisher style
    return float(np.mean(t > crit))


def main(quick=False):
    g = rng(2505)
    reps = 500 if quick else 4000
    for trials in [200, 400, 800]:
        row = [f"{trials} trials per session:"]
        for delta in [0.1, 0.2, 0.3]:
            n = n_detect(delta, trials)
            row.append(f"drop {delta}: n = {n} (MC power {mc_power(n, delta, trials, g, reps):.2f})")
        row.append(f"equivalence within 0.1: n = {n_equiv(0.1, trials)}")
        print("  ".join(row))
    fig, ax = plt.subplots(figsize=(6.5, 4))
    deltas = np.linspace(0.05, 0.4, 50)
    for trials in [200, 400, 800]:
        ax.plot(deltas, [n_detect(dl, trials) for dl in deltas], label=f"{trials} trials/session")
    ax.set(yscale="log", xlabel="true drop in metacognitive efficiency M", ylabel="participants for 80 % power",
           title="Prefrontal TMS and metacognition: sample size")
    ax.legend(fontsize=8)
    print("A null result separates the views only at the equivalence sample size, which is larger than the "
          "sample needed to detect a drop of 0.2 at every trial count.")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
