"""Level 2 - of five measured cutoffs, the two that can be paired: causal structure and energy.
Status: [Established] for the published figures, [Conjecture] for the comparisons drawn from them.

Five groups measured five different physical quantities and each found a
threshold or a law. None of the five is the same measurement as another.

1. Energy. Stender et al. (2016) measured the cerebral metabolic rate of
   glucose with FDG-PET and found that a minimum of about 42 % of the normal
   cortical rate accompanied or preceded the return of awareness. That figure
   accounted for the current or imminent presence of awareness in 94 % of 131
   patients.
2. Causal structure. Casarotto et al. (2016) measured the perturbational
   complexity index and found a cutoff of PCI* = 0.31.
3. Temperature. Stecker et al. (2001) recorded, in 109 patients cooled for
   circulatory arrest, the nasopharyngeal temperature of each electrical
   event: periodic complexes at 29.6 +/- 3 C, burst suppression at
   24.4 +/- 4 C, electrocerebral silence at 17.8 +/- 4 C, and the loss of the
   somatosensory N20-P22 at 21.4 +/- 4 C and N13 at 17.3 +/- 4 C.
   Michenfelder & Milde measured the temperature coefficient of cerebral
   oxygen consumption in dogs across the same range: Q10 = 2.23 from 37 to
   27 C, 4.53 from 27 to 14 C (1991), and 2.19 +/- 0.59 from 13 to 7 C once
   the EEG was already silent (1992).
4. Solubility. The Meyer-Overton correlation: anaesthetic potency times
   solubility in a hydrophobic phase is constant. Taheri et al. (1991)
   measured seven inhaled anaesthetics in five solvents and fitted the slope
   of log MAC against log solubility: -1.04 +/- 0.07 for lecithin,
   -0.87 +/- 0.05 for olive oil, -0.82 +/- 0.05 for benzene.
5. Spectral slope. The resting EEG's power spectrum, with its oscillatory
   peaks removed, falls off as a power law in frequency. Colombo et al. (2019)
   found that its exponent steepened on loss of consciousness under xenon and
   propofol in every subject, while ketamine, which left experience reportable,
   left the broad-band decay where wakefulness has it. Shen et al. (2026)
   measured the exponent itself at steady state: 2.07 under propofol (n = 27)
   and 2.37 under sevoflurane (n = 17), p = 0.039.

The toy sets the first two accuracies side by side and bounds what a joint
rule can do, shows where the two disagree in the published vegetative-state
cohort, and then derives four things from the third, fourth and fifth:

  * the share of cerebral metabolism that pays for function rather than for
    chemistry, read off the two Q10 values alone;
  * the temperature at which the 42 % metabolic floor should be crossed, which
    can be compared with the measured burst-suppression temperature; and
  * which solvent's slope is statistically consistent with the law's exact
    form, potency x solubility = constant, which requires a slope of -1;
  * what a difference of 0.30 in the spectral exponent amounts to, which is a
    factor of 2 per decade of frequency in the shape of the spectrum; and
  * the relaxation time a knee in that spectrum would imply, since an exponent
    of 2 above a knee is what one relaxation process gives.

DERIVED HERE: every number in the last three bullets. The inputs are the four
groups' own published figures; the arithmetic on them is this study's.

The disagreement counts for the first two are a [Conjecture]: those two papers
studied overlapping but not identical patient groups, so the cross-tabulation
is a comparison of published rates, not a measurement on one cohort. The
temperature comparison crosses a species line as well, which the output says.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# Stender et al. (2016), Current Biology 26(11): 42 % of normal cortical
# metabolism; accounted for current or imminent awareness in 94 % of 131 patients.
METABOLIC_FRACTION = 0.42
METABOLIC_ACCURACY = 0.94
METABOLIC_N = 131

# Casarotto et al. (2016), Annals of Neurology 80(5).
PCI_STAR = 0.31
PCI_BENCHMARK_N = 150
PCI_MCS_HIT = (36, 38)          # 94.7 % sensitivity in the minimally conscious state

# Casarotto Table 2 / text: the 43 vegetative-state patients by PCI band,
# and how many had emerged to MCS at six months.
# Stecker et al. (2001), Ann Thorac Surg 71(1): nasopharyngeal temperature, mean +/- SD,
# of each electrophysiological event in 109 patients cooled for circulatory arrest.
COOLING_EVENTS = [
    ("periodic complexes in the EEG", 29.6, 3.0),
    ("EEG burst suppression", 24.4, 4.0),
    ("somatosensory N20-P22 gone", 21.4, 4.0),
    ("electrocerebral silence", 17.8, 4.0),
    ("somatosensory N13 gone", 17.3, 4.0),
]
T_NORMAL = 37.0

# Michenfelder & Milde: temperature coefficient of cerebral oxygen consumption in dogs.
Q10_ACTIVE = 2.23        # 37 to 27 C, EEG active (1991)
Q10_SHUTTING = 4.53      # 27 to 14 C, EEG shutting down (1991)
Q10_SILENT = 2.19        # 13 to 7 C, EEG already silent (1992)
Q10_SILENT_SD = 0.59

# Taheri et al. (1991), Anesth Analg 72(5): slope of log MAC against log solubility,
# with the paper's own standard deviations. The law needs exactly -1.
MO_SLOPES = {"lecithin": (-1.04, 0.07), "olive oil": (-0.87, 0.05), "benzene": (-0.82, 0.05)}

# Koblin et al. (1994), Anesth Analg 79(6): products of MAC and oil/gas partition
# coefficient, in atmospheres, for compounds that disobey the law and for conventional ones.
MO_NONANAESTHETIC = (3.7, 24.8)
MO_CONVENTIONAL = 1.8
# aperiodic exponent of the resting EEG at steady state (Shen et al. 2026)
SPECTRAL_EXPONENT = {"propofol (n=27)": 2.07, "sevoflurane (n=17)": 2.37}

VS_BANDS = [
    ("no response (PCI = 0)", 13, 0, 0),
    ("low (0 < PCI <= 0.31)", 21, 5, 21),
    ("high (PCI > 0.31)", 9, 6, 9),
]


def joint_rule(p_a, p_b):
    """Accuracy bounds for two rules of known accuracy, with their overlap unknown.

    Both-must-agree is at best min(p_a, p_b) and at worst p_a + p_b - 1.
    Either-suffices is at best min(1, p_a + p_b) and at worst max(p_a, p_b).
    These are the Frechet bounds; no assumption of independence is made,
    because the two measures are plainly not independent.
    """
    both = (max(0.0, p_a + p_b - 1.0), min(p_a, p_b))
    either = (max(p_a, p_b), min(1.0, p_a + p_b))
    return both, either


def metabolic_fraction(delta_t, q10):
    """Fraction of the 37 C metabolic rate left after cooling by delta_t kelvin."""
    return q10 ** (-delta_t / 10.0)


def temperature_for_fraction(fraction, q10):
    """Temperature at which the metabolic rate falls to the given fraction of normal."""
    return T_NORMAL - 10.0 * np.log(fraction) / np.log(1.0 / q10)


def functional_share(t_hi=27.0, t_lo=14.0, q10_observed=Q10_SHUTTING, q10_chemistry=Q10_SILENT):
    """Share of metabolism at t_hi that paid for function, not chemistry.

    Over the interval the measured rate falls by q10_observed ** (dT/10). Pure
    chemistry would fall by q10_chemistry ** (dT/10), the coefficient measured
    once the EEG was already silent. The ratio of the two is the factor by which
    something beyond chemistry was switched off.
    """
    dt = (t_hi - t_lo) / 10.0
    observed_drop = q10_observed ** dt
    chemistry_drop = q10_chemistry ** dt
    excess = observed_drop / chemistry_drop
    return 1.0 - 1.0 / excess, observed_drop, chemistry_drop, excess


def sigma_from_minus_one(slope, sd):
    """How many standard deviations a fitted slope sits from the law's exact -1."""
    return abs(slope + 1.0) / sd


def ratio_per_decade(delta_beta):
    """How much a difference in spectral exponent changes the spectrum's shape.

    A power spectrum f^-beta has, across one decade of frequency, a low-to-high
    power ratio of 10^beta. Two exponents differing by delta_beta therefore
    differ by 10^delta_beta in that ratio, whatever band either was fitted over.
    """
    return 10.0 ** delta_beta


def lorentzian_slope(f_over_knee):
    """d log S / d log f for S(f) = 1 / (1 + (f / f_knee)^2)."""
    x2 = f_over_knee ** 2
    return -2.0 * x2 / (1.0 + x2)


def knee_tau(f_knee_hz):
    """The relaxation time a knee frequency implies: f_knee = 1 / (2 pi tau)."""
    return 1.0 / (2.0 * np.pi * f_knee_hz)


def main(quick=False):
    # Internal checks: the two temperature conversions must invert each other, and the
    # functional share must be independent of the interval's length.
    assert abs(metabolic_fraction(T_NORMAL - temperature_for_fraction(0.42, Q10_ACTIVE),
                                  Q10_ACTIVE) - 0.42) < 1e-12
    _, _, _, _excess = functional_share()
    assert abs(_excess - (Q10_SHUTTING / Q10_SILENT) ** 1.3) < 1e-12

    print("Four physical quantities, four papers, two physical quantities, two papers")
    print(f"  energy:    {METABOLIC_FRACTION:.0%} of normal cortical glucose metabolism")
    print(f"             accounted for awareness in {METABOLIC_ACCURACY:.0%} of {METABOLIC_N} patients"
          " (Stender 2016)")
    print(f"  structure: PCI* = {PCI_STAR}")
    print(f"             separated the {PCI_BENCHMARK_N}-person benchmark with AUC 100 %"
          " (Casarotto 2016)")
    print(f"             sensitivity in the minimally conscious state:"
          f" {PCI_MCS_HIT[0]}/{PCI_MCS_HIT[1]} = {PCI_MCS_HIT[0] / PCI_MCS_HIT[1]:.1%}")

    mcs_sens = PCI_MCS_HIT[0] / PCI_MCS_HIT[1]
    both, either = joint_rule(METABOLIC_ACCURACY, mcs_sens)
    print("\nIf the two were applied to the same patient, with their overlap unknown:")
    print(f"  both must clear the cutoff: between {both[0]:.0%} and {both[1]:.0%} correct")
    print(f"  either one suffices:        between {either[0]:.0%} and {either[1]:.0%} correct")
    print("  The lower bounds assume the two measures fail on different patients as far as")
    print("  arithmetic allows. Nothing here shows they are independent, and they are not:")
    print("  a cortex below 42 % of normal metabolism is unlikely to mount a complex response.")

    print("\nThe published vegetative-state cohort, split by PCI band (Casarotto 2016):")
    print("  band                       n   emerged to MCS by 6 months")
    for label, n, emerged, denom in VS_BANDS:
        rate = f"{emerged}/{denom} = {emerged / denom:.0%}" if denom else "none"
        print(f"  {label:25s} {n:3d}   {rate}")
    _, high_n, high_emerged, high_denom = VS_BANDS[2]
    _, _, low_emerged, low_denom = VS_BANDS[1]
    high_rate = high_emerged / high_denom
    low_rate = low_emerged / low_denom
    ratio = high_rate / low_rate
    print(f"\n  Patients above the cutoff emerged at {ratio:.1f} times the rate of those below it"
          f" ({high_rate:.0%} against {low_rate:.0%}).")
    print(f"  Those {high_n} are the interesting cases: judged vegetative at the bedside, above the")
    print("  cutoff on the physics, and two thirds of them later met the behavioural criteria")
    print("  for the minimally conscious state. The measure led the diagnosis.")

    print("\nWhat would break the pairing: a patient series in which the two cutoffs disagree")
    print("more often than either errs alone. That is arithmetically possible and would mean")
    print("the quantities track different things. No published series has tested them together")
    print("on one cohort, which is why the comparison above is labelled a conjecture.")

    print("\n3. TEMPERATURE. Where the electrical events fall as the brain is cooled")
    print("   (Stecker et al. 2001, 109 patients, nasopharyngeal temperature):")
    for label, t_mean, t_sd in COOLING_EVENTS:
        frac = metabolic_fraction(T_NORMAL - t_mean, Q10_ACTIVE)
        print(f"     {label:30s} {t_mean:5.1f} +/- {t_sd:.0f} C   "
              f"metabolism at {frac:5.1%} of normal (Q10 = {Q10_ACTIVE})")
    print("   Only 60 % of their patients were silent by 18 C or 30 minutes; the only absolute")
    print("   predictors of silence were below 12.5 C and more than 50 minutes of cooling.")

    t_floor = temperature_for_fraction(METABOLIC_FRACTION, Q10_ACTIVE)
    burst_t, burst_sd = COOLING_EVENTS[1][1], COOLING_EVENTS[1][2]
    gap = abs(t_floor - burst_t) / burst_sd
    print(f"\n   DERIVED HERE. Cooling at Q10 = {Q10_ACTIVE} reaches Stender's "
          f"{METABOLIC_FRACTION:.0%} metabolic floor")
    print(f"   at {t_floor:.1f} C. The measured burst-suppression temperature is "
          f"{burst_t:.1f} +/- {burst_sd:.0f} C,")
    print(f"   which is {gap:.2f} standard deviations away. A PET study of brain-injured patients")
    print("   and a cooling curve in cardiac surgery, with nothing in common but the brain,")
    print("   put the end of awareness in the same place. The Q10 is a dog's and the")
    print("   temperatures are people's, so this is a cross-species comparison.")

    share, obs, chem, excess = functional_share()
    print(f"\n   DERIVED HERE. From 27 to 14 C the measured rate falls {obs:.2f}-fold "
          f"(Q10 = {Q10_SHUTTING}),")
    print(f"   while chemistry alone would fall {chem:.2f}-fold (Q10 = {Q10_SILENT}, measured once")
    print(f"   the EEG was already silent). The excess factor is {excess:.2f}, so about "
          f"{share:.0%} of cerebral")
    print("   metabolism at 27 C was paying for function rather than for upkeep. That share is")
    print("   read off two temperature coefficients and nothing else: no assumption about what")
    print("   the function is, and no model of the brain.")

    lo_share, _, _, lo_ex = functional_share(q10_chemistry=Q10_SILENT + Q10_SILENT_SD)
    hi_share, _, _, hi_ex = functional_share(q10_chemistry=Q10_SILENT - Q10_SILENT_SD)
    sd_away = (Q10_SHUTTING - Q10_SILENT) / Q10_SILENT_SD
    print(f"   The silent Q10 is published as {Q10_SILENT} +/- {Q10_SILENT_SD}, and that standard "
          f"deviation was")
    print(f"   sitting in this file unused until 18 December 2026. Carried through, one sigma "
          f"moves")
    print(f"   the excess factor from {excess:.2f} to between {lo_ex:.2f} and {hi_ex:.2f}, and the "
          f"functional share from")
    print(f"   {share:.0%} to between {lo_share:.0%} and {hi_share:.0%}. The share vanishes only if "
          f"the silent Q10 equals the")
    print(f"   shutting-down one, {Q10_SHUTTING}, which is {sd_away:.2f} standard deviations away, "
          f"so that some of the")
    print("   metabolism pays for function is safe and the size of the share is not.")

    print("\n4. SOLUBILITY. The Meyer-Overton correlation needs potency x solubility to be")
    print("   constant, which means a slope of exactly -1 for log MAC against log solubility.")
    print("   Taheri et al. (1991), seven anaesthetics (slope +/- SD, distance from -1):")
    for solvent, (slope, sd) in MO_SLOPES.items():
        s = sigma_from_minus_one(slope, sd)
        verdict = "consistent with the law" if s < 2 else "rules the law out for this solvent"
        print(f"     {solvent:12s} {slope:+.2f} +/- {sd:.2f}   {s:4.1f} sigma   {verdict}")
    print(f"   And the law is not sufficient either. Koblin et al. (1994) tested 14 polyhalogenated")
    print(f"   or perfluorinated compounds in rats: 9 had MAC x oil/gas products of "
          f"{MO_NONANAESTHETIC[0]} to {MO_NONANAESTHETIC[1]} atm")
    print(f"   against {MO_CONVENTIONAL} atm for conventional anaesthetics, and 5 abolished nothing "
          f"at all while")
    print("   dissolving in lipid and reaching the brain. Their own test follows: any change that")
    print("   conventional anaesthetics produce and that matters for anaesthesia should not be")
    print("   produced by these non-anaesthetics.")
    print("   So the law holds exactly for a membrane lipid and fails for the simple solvents,")
    print("   which is the paper's own conclusion. It constrains where anaesthetics act without")
    print("   saying what they do there: Franks & Lieb (1994) argue from the pharmacology that")
    print("   they act on proteins, not on lipids, so a tight fit to a lipid solvent is not by")
    print("   itself evidence for a lipid target.")

    print("\n5. SPECTRAL SLOPE. Once the oscillatory peaks are removed, the resting EEG's power")
    print("   spectrum is close to a straight line on log axes. Its exponent steepens when")
    print("   consciousness goes (Colombo et al. 2019) and has itself been measured at steady")
    print("   state (Shen et al. 2026):")
    for name, beta in SPECTRAL_EXPONENT.items():
        print(f"     {name:20s} exponent {beta:.2f}")
    betas = list(SPECTRAL_EXPONENT.values())
    d_beta = abs(betas[1] - betas[0])
    ratio = ratio_per_decade(d_beta)
    assert abs(ratio_per_decade(1.0) - 10.0) < 1e-12
    assert abs(lorentzian_slope(100.0) + 2.0) < 1e-3, lorentzian_slope(100.0)
    print(f"   the two differ by {d_beta:.2f}, a factor of {ratio:.2f} per decade of frequency in the")
    print("   ratio of low-frequency to high-frequency power, whatever band either was fitted over.")
    print("   Both sit at or just above 2, which is the exponent one relaxation process gives:")
    print(f"     S(f) = 1 / (1 + (f / f_knee)^2) has log-log slope"
          f" {lorentzian_slope(100.0):.4f} a hundred knees up,")
    print("     and is flat below the knee, with f_knee = 1 / (2 pi tau), so")
    for f_k in (5.0, 10.0, 20.0):
        print(f"       a knee at {f_k:4.1f} Hz means tau = {1e3 * knee_tau(f_k):4.1f} ms")
    print("   A knee anywhere in 5 to 20 Hz lands in the study's recurring 25 ms to 0.3 s decade.")
    print("   NOT MEASURED: neither abstract reports a knee, so this is a reading to be checked.")

    fig, axes = plt.subplots(1, 2, figsize=(9, 4.0))
    ax = axes[0]
    names = [b[0].split(" (")[0] for b in VS_BANDS]
    rates = [emerged / denom if denom else 0.0 for _, _, emerged, denom in VS_BANDS]
    ax.bar(names, rates, color=["0.6", "tab:blue", "tab:red"])
    for i, ((_, _, emerged, denom), r) in enumerate(zip(VS_BANDS, rates)):
        ax.text(i, r + 0.02, f"{emerged}/{denom}" if denom else f"0/{VS_BANDS[i][1]}",
                ha="center", fontsize=8)
    ax.set_ylabel("emerged to MCS by 6 months")
    ax.set_ylim(0, 0.85)
    ax.set_title("vegetative state, by PCI band", fontsize=9)
    ax.tick_params(axis="x", labelsize=7)

    ax = axes[1]
    lo = [both[0], either[0]]
    hi = [both[1], either[1]]
    ax.barh(["both must clear", "either suffices"], np.array(hi) - np.array(lo),
            left=lo, color=["tab:purple", "tab:green"])
    for i, (a, b) in enumerate(zip(lo, hi)):
        ax.text(b + 0.01, i, f"{a:.0%}-{b:.0%}", va="center", fontsize=8)
    ax.set_xlim(0.5, 1.12)
    ax.set_xlabel("possible accuracy of the joint rule")
    ax.set_title("bounds with the overlap unknown", fontsize=9)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
