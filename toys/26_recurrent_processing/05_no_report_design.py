"""Level 5 - a no-report test of recurrent processing: participants and trials needed.
Status: [Proposed here] (labels as in the README's label table).

RPT predicts that a recurrence marker (for example figure-ground modulation
in EEG) is present for seen stimuli even when nothing has to be reported,
while ignition markers (for example a late P3b) may vanish once report is
removed. A design: in no-report blocks, compare unmasked (seen) and
strongly masked (unseen) figures; the marker difference per trial has
effect size d_trial against trial noise, and people differ in their true
effect with an sd equal to its mean (an assumption). The toy gives the number
of participants needed for 80 % power (one-sided paired test, alpha 0.05)
for d_trial = 0.05, 0.1, 0.2 and 100 to 400 trials per condition, and checks
one cell by Monte Carlo.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

Z95, Z80 = 1.6449, 0.8416


def subject_sd(d_trial, trials, het=1.0):
    # per-subject estimate of the mean difference (in trial-noise units): sampling + heterogeneity
    return np.sqrt(2 / trials + (het * d_trial) ** 2)


def n_subjects(d_trial, trials):
    return int(np.ceil(((Z95 + Z80) * subject_sd(d_trial, trials) / d_trial) ** 2)) + 1


def main(quick=False):
    g = rng(2605)
    for d in [0.05, 0.1, 0.2]:
        print(f"d_trial {d}: " + ", ".join(f"{tr} trials -> {n_subjects(d, tr)} participants"
                                         for tr in [100, 200, 400]))
    d, tr = 0.1, 200
    n = n_subjects(d, tr)
    reps = 500 if quick else 4000
    est = g.normal(d, subject_sd(d, tr), (reps, n))
    t = est.mean(1) / (est.std(1, ddof=1) / np.sqrt(n))
    print(f"Monte Carlo, d_trial 0.1, 200 trials, {n} participants: power {np.mean(t > Z95 + (Z95**3 + Z95) / (4 * (n - 1))):.2f}")
    print("Heterogeneity sets a floor: with a relative sd of 1, even infinite trials need "
          f"{int(np.ceil((Z95 + Z80) ** 2)) + 1} participants.")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    trs = np.arange(50, 801, 10)
    for d in [0.05, 0.1, 0.2]:
        ax.plot(trs, [n_subjects(d, x) for x in trs], label=f"d_trial = {d}")
    ax.set(yscale="log", xlabel="trials per condition", ylabel="participants for 80 % power",
           title="No-report test of recurrence: sample size")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
