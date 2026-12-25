"""Level 5 - the two theories' preregistered predictions in the 2025 adversarial test.
Status: [Contested] (labels as in the README's label table).

For stimuli shown for 0.5, 1.0 and 1.5 s, the toy generates what each theory
predicted (Cogitate Consortium, Nature 2025):
  * GNW: prefrontal ignition at stimulus onset AND a second ignition at
    offset, when the workspace content is updated;
  * IIT: posterior activity (and synchrony) sustained for as long as the
    stimulus is experienced.
It then prints what was reported: no offset ignition in prefrontal cortex,
and no sustained content-specific synchronisation in posterior cortex,
though some posterior activity did track duration. Both theories lost points.

DERIVED HERE (what the two nulls actually exclude):
  * a null's strength is set by three things the reports do not state together:
    the denominator, the unit that is really independent, and the Bayes factor.
    The two flagship nulls of this test differ on all three.
  * 0 of 655 prefrontal electrodes bounds the share of igniting sites at
    0.456 % (one-sided 95 %, Clopper-Pearson), or at most 2 of the 655.
    The paper's own exploratory pass found 1 such electrode, in the inferior
    frontal sulcus; at 1 of 655 the bound is 0.722 %, looser by 1.58.
  * ignition is predicted of a brain, not of a site, and the 655 electrodes
    came from 31 patients. On the patient as the unit, 0 of 31 bounds the
    share at 9.21 %, which is 20.2 times looser than the electrode count
    suggests. Which bound is right is a question about the theory, not the data.
  * the synchrony null runs from BF01 = 1.15 to 4.9, so at its weakest end it
    leaves the null at 53.5 % from even odds, against at least 75 % for the
    offset null (BF01 > 3 at every prefrontal electrode). The offset null
    carries at least 2.61 times the weight of the weakest synchrony null.
  * the synchrony that was found lasted up to 0.75 s, which is longer than the
    shortest stimulus used. So only 2 of the 3 durations can bear on a
    prediction of synchrony lasting as long as the experience; on the 0.5 s
    trials the measured effect already met it.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# As reported by the Cogitate Consortium (2025).
PFC_ELECTRODES = 655          # prefrontal electrodes in the maintenance analysis
PFC_PATIENTS = 31             # patients those electrodes came from
EXPLORATORY_HITS = 1          # electrodes with the predicted pattern, exploratory pass
BF_OFFSET = 3.0               # BF01 > 3 at every prefrontal electrode
BF_SYNC = (1.15, 4.9)         # BF01 range for the posterior synchrony null
SYNC_WINDOW = 0.75            # s, the longest the synchrony effects lasted
DURATIONS = (0.5, 1.0, 1.5)   # s, the three stimulus durations
PARTICIPANTS = 237            # included participants across fMRI, MEG and iEEG


def cp_upper(k, n, alpha=0.05):
    """One-sided upper bound on a proportion for k hits in n, Clopper-Pearson.

    Bisects on the binomial lower tail P(X <= k), so it needs no special
    functions and no scipy.
    """
    def tail(p):
        return sum(math.comb(n, i) * p ** i * (1.0 - p) ** (n - i) for i in range(k + 1))

    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if tail(mid) > alpha:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def units_for_bound(target, alpha=0.05):
    """Smallest number of hit-free units whose upper bound reaches the target share."""
    n = 1
    while cp_upper(0, n, alpha) > target:
        n += 1
    return n


def posterior_from_bf(bf):
    """Posterior probability of the null from BF01, starting at even odds."""
    return bf / (1.0 + bf)


def covered_fraction(window, dur):
    """How much of a trial a synchrony effect of the given length covers."""
    return min(window, dur) / dur


def gnw_trace(t, dur):
    on = np.exp(-((t - 0.3) / 0.08)**2)
    off = np.exp(-((t - dur - 0.3) / 0.08)**2)
    return on + 0.8 * off


def iit_trace(t, dur):
    rise = 1 / (1 + np.exp(-(t - 0.1) / 0.02))
    fall = 1 / (1 + np.exp((t - dur - 0.1) / 0.02))
    return 0.8 * rise * fall


def null_prices_block():
    """Price the two nulls: the denominator, the unit, and the Bayes factor."""
    print()
    print("What the two nulls exclude (derived here)")
    print("  the offset null, by the electrode:")
    u0 = cp_upper(0, PFC_ELECTRODES)
    u1 = cp_upper(EXPLORATORY_HITS, PFC_ELECTRODES)
    print(f"    0 of {PFC_ELECTRODES} -> at most {u0 * 100:.3f} % of sites, "
          f"1 in {1.0 / u0:.0f}, or {u0 * PFC_ELECTRODES:.2f} electrodes")
    print(f"    {EXPLORATORY_HITS} of {PFC_ELECTRODES} (exploratory pass) -> at most {u1 * 100:.3f} %, "
          f"1 in {1.0 / u1:.0f}; the one electrode loosens it by {u1 / u0:.2f}")
    print("  the offset null, by the patient (ignition is predicted of a brain):")
    up = cp_upper(0, PFC_PATIENTS)
    print(f"    0 of {PFC_PATIENTS} -> at most {up * 100:.2f} %, 1 in {1.0 / up:.1f}")
    print(f"    the two bounds differ by {up / u0:.1f}, and only the theory says which unit is right")
    need = units_for_bound(0.01)
    print(f"    to bound the share at 1 % by the patient takes {need} patients with no offset ignition,")
    print(f"    which is {need / PFC_PATIENTS:.1f} times this test's iEEG sample of {PFC_PATIENTS}")
    print("  evidential weight, from even odds:")
    p_off = posterior_from_bf(BF_OFFSET)
    p_lo, p_hi = (posterior_from_bf(b) for b in BF_SYNC)
    print(f"    offset, BF01 > {BF_OFFSET:.0f} at every electrode -> null at {p_off * 100:.1f} % or better")
    print(f"    synchrony, BF01 = {BF_SYNC[0]:.2f} to {BF_SYNC[1]:.1f} -> null at "
          f"{p_lo * 100:.1f} % to {p_hi * 100:.1f} %")
    print(f"    so the offset null carries at least {BF_OFFSET / BF_SYNC[0]:.2f} times "
          f"the weakest synchrony null")
    print(f"  the synchrony found lasted up to {SYNC_WINDOW:.2f} s:")
    informative = 0
    for dur in DURATIONS:
        frac = covered_fraction(SYNC_WINDOW, dur)
        if SYNC_WINDOW < dur:
            informative += 1
            print(f"    {dur:.1f} s stimulus: covers {frac * 100:.0f} %, "
                  f"short by {dur - SYNC_WINDOW:.2f} s")
        else:
            print(f"    {dur:.1f} s stimulus: covers the whole trial, so the prediction was met")
    print(f"    {informative} of the {len(DURATIONS)} durations can bear on "
          f'"as long as the experience"')
    print(f"  for scale, the whole test included {PARTICIPANTS} participants across all three methods.")
    return u0, u1, up


def main(quick=False):
    t = np.linspace(-0.2, 2.2, 600 if quick else 2400)
    fig, ax = plt.subplots(1, 3, figsize=(16, 4))
    for dur, col in [(0.5, "tab:blue"), (1.0, "tab:green"), (1.5, "tab:red")]:
        ax[0].plot(t, gnw_trace(t, dur), color=col, label=f"{dur} s stimulus")
        ax[1].plot(t, iit_trace(t, dur), color=col)
        for a in ax:
            a.axvline(dur, color=col, ls=":", lw=0.8)
    ax[0].set(title="GNW prediction: prefrontal onset + offset ignition", xlabel="time (s)",
              ylabel="activity (a.u.)")
    ax[1].set(title="IIT prediction: sustained posterior activity", xlabel="time (s)")
    ax[0].legend()

    ns = np.unique(np.round(np.logspace(0.5, 3.1, 40 if quick else 140)).astype(int))
    bounds = [cp_upper(0, int(n)) * 100.0 for n in ns]
    bx = ax[2]
    bx.plot(ns, bounds, color="tab:purple", label="bound on the share, 0 hits")
    for n, lab, col in ((PFC_PATIENTS, f"{PFC_PATIENTS} patients", "tab:orange"),
                        (PFC_ELECTRODES, f"{PFC_ELECTRODES} electrodes", "tab:blue")):
        u = cp_upper(0, n) * 100.0
        bx.plot([n], [u], "o", color=col)
        bx.annotate(f"{lab}\n{u:.2f} %", (n, u), textcoords="offset points", xytext=(6, 6),
                    fontsize=8, color=col)
    bx.set(xscale="log", yscale="log", xlabel="independent units with no hit",
           ylabel="upper bound on the share (%)",
           title="What a null excludes depends on the unit")
    bx.legend(fontsize=8)
    savefig(fig, __file__)

    print("Reported (Cogitate Consortium 2025):")
    print(f"  GNW: onset responses in PFC, but no offset ignition in any of {PFC_ELECTRODES} PFC electrodes,")
    print(f"       from {PFC_PATIENTS} patients, with BF01 > {BF_OFFSET:.0f} at every prefrontal electrode.")
    print("  IIT: no sustained content-specific synchronisation in posterior cortex;")
    print(f"       the effects were brief (under {SYNC_WINDOW:.2f} s) and low-frequency (2 to 25 Hz),")
    print(f"       with BF01 = {BF_SYNC[0]:.2f} to {BF_SYNC[1]:.1f}, and gamma connectivity was found but not sustained;")
    print("       some posterior activity did track stimulus duration.")
    null_prices_block()


if __name__ == "__main__":
    main(quick=quick_flag())
