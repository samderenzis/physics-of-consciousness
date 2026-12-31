"""Level 5 - two large unreplicated effects, and what it would take to confirm them.
Status: [Established] for the published results, [Proposed here] for everything inferred about replication.

Two results bear directly on the quantum theories in sections 1 to 6, and both
are large, small and unreplicated.

1. Xenon isotopes. Li et al. (2018) gave mice four stable isotopes of xenon
   with the same polarisability, 3.60 cubic angstroms, and so the same
   expected anaesthetic potency on any ordinary account. The two isotopes with
   non-zero nuclear spin were markedly weaker. The paper reports two rows of
   figures for loss of righting reflex ED50, with 80 mice in four groups of 20.
   What was measured, with 0.50 % isoflurane present throughout because xenon
   alone is too weak at one atmosphere: 15 +- 4 % for Xe-132 (spin 0), 16 +- 5 %
   for Xe-134 (spin 0), 22 +- 5 % for Xe-129 (spin 1/2), 23 +- 7 % for Xe-131
   (spin 3/2). What was then calculated for xenon on its own, and what the
   paper and everyone citing it quote: 70 +- 4, 72 +- 5, 99 +- 5 and 105 +- 7 %.
2. Microtubule stabilisation. Khan et al. (2024) gave male rats epothilone B
   subcutaneously, a drug that binds and stabilises microtubules and crosses into
   the brain, and found that 0.75 mg/kg delayed loss of the righting reflex under
   4 % isoflurane by 69 seconds, Cohen's d 1.9. The authors report that repeated
   exposure to isoflurane could not account for the delay.

The toy does four things. It recovers the conversion between the xenon paper's
two rows, which turns out to be one constant across all four isotopes and to
imply a value for isoflurane's own potency that can be checked against the
literature. It shows that the published uncertainties were carried across that
conversion unchanged, so the row everyone quotes cannot be read the way its
error bars invite. It converts both rows to effect sizes under both readings of
the published "+-" and prices a replication for each, because the four answers
span a factor of ninety and the study should not hide that. And it says what the
power calculation cannot tell you, which is the part that matters most here.

Nothing here disputes the direction of the effect, which is the same in the
measured row as in the calculated one. What changes is how large it is and how
big a replication has to be, and the honest answer to the second is a range.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# Li et al. (2018), Anesthesiology 129(2). Reported as mean +- the paper's spread.
# XENON is the row the paper headlines: ED50 calculated for xenon on its own.
XENON = [
    ("Xe-132", 0.0, 70.0, 4.0),
    ("Xe-134", 0.0, 72.0, 5.0),
    ("Xe-129", 0.5, 99.0, 5.0),
    ("Xe-131", 1.5, 105.0, 7.0),
]
# XENON_MEASURED is what the mice were actually given: the same four isotopes
# with 0.50 % isoflurane present, in the same order.
XENON_MEASURED = [
    ("Xe-132", 0.0, 15.0, 4.0),
    ("Xe-134", 0.0, 16.0, 5.0),
    ("Xe-129", 0.5, 22.0, 5.0),
    ("Xe-131", 1.5, 23.0, 7.0),
]
ISOFLURANE_PRESENT = 0.50   # %, present in every xenon measurement
XENON_N_TOTAL = 80
XENON_GROUPS = 4
POLARISABILITY = 3.60     # cubic angstroms, identical across the four isotopes

# Khan et al. (2024), eNeuro 11(8).
EPOTHILONE_D = 1.9
EPOTHILONE_DELAY_S = 69.0

Z_ALPHA_2 = 1.959963985   # two-sided alpha = 0.05
Z_BETA_80 = 0.841621234   # 80 % power
Z_BETA_90 = 1.281551566   # 90 % power


def cohens_d(m1, s1, m2, s2):
    """Standardised mean difference with a pooled standard deviation (equal group sizes)."""
    pooled = np.sqrt((s1 ** 2 + s2 ** 2) / 2.0)
    return abs(m2 - m1) / pooled


def sd_from_sem(sem, n):
    """If the published +- was a standard error, recover the standard deviation."""
    return sem * np.sqrt(n)


def group_means(rows):
    """Mean ED50 of the spin-zero isotopes and of the spin-bearing ones."""
    zero = [r[2] for r in rows if r[1] == 0.0]
    spin = [r[2] for r in rows if r[1] > 0.0]
    return float(np.mean(zero)), float(np.mean(spin))


def pooled_spread(rows, as_sem=False, n=None):
    """Pool the four published spreads, optionally reading each as a standard error."""
    spreads = [sd_from_sem(r[3], n) if as_sem else r[3] for r in rows]
    return float(np.sqrt(np.mean(np.square(spreads))))


def row_effect_size(rows, as_sem=False, n=None):
    """Standardised difference between the spin-zero and spin-bearing isotopes."""
    m0, m1 = group_means(rows)
    return (m1 - m0) / pooled_spread(rows, as_sem=as_sem, n=n)


def conversion_factors():
    """The calculated row divided by the measured row, isotope by isotope."""
    return [a[2] / m[2] for a, m in zip(XENON, XENON_MEASURED)]


def implied_isoflurane_ed50(factor):
    """What the conversion factor says isoflurane's own LORR ED50 must be.

    Inhaled anaesthetics add by fraction of their own ED50. If 0.50 % isoflurane
    supplies a fraction f of isoflurane's ED50, xenon has to supply the rest, so
    the xenon requirement measured in the mixture is (1 - f) of what xenon alone
    would need, and the conversion factor is 1 / (1 - f).
    """
    f = 1.0 - 1.0 / factor
    return f, ISOFLURANE_PRESENT / f


def n_per_group(d, z_beta=Z_BETA_80):
    """Per-group sample size for a two-sample comparison, normal approximation.

    n = 2 (z_alpha/2 + z_beta)^2 / d^2, rounded up, never below 2. This is the
    textbook approximation and is optimistic for very small n, where the t
    distribution matters.
    """
    raw = 2.0 * (Z_ALPHA_2 + z_beta) ** 2 / d ** 2
    return max(2, int(np.ceil(raw)))


def main(quick=False):
    per_group = XENON_N_TOTAL // XENON_GROUPS
    print(f"Xenon isotopes: same polarisability {POLARISABILITY} cubic angstroms,"
          f" {XENON_N_TOTAL} mice in {XENON_GROUPS} groups of {per_group}")
    print("  isotope   nuclear spin   ED50 (%)   published +-")
    for name, spin, ed50, spread in XENON:
        print(f"  {name:8s} {spin:12.1f}   {ed50:8.1f}   {spread:11.1f}")

    spin0 = [x for x in XENON if x[1] == 0.0]
    spinful = [x for x in XENON if x[1] > 0.0]
    m0 = float(np.mean([x[2] for x in spin0]))
    m1 = float(np.mean([x[2] for x in spinful]))
    print(f"\n  mean ED50, spin-zero isotopes: {m0:.1f} %")
    print(f"  mean ED50, isotopes with spin: {m1:.1f} %")
    print(f"  difference: {m1 - m0:.1f} percentage points, in the direction the spin"
          " hypothesis predicts")

    print(f"\nWhat the mice were actually given, with {ISOFLURANE_PRESENT:.2f} %"
          " isoflurane present throughout:")
    print("  isotope   nuclear spin   ED50 (%)   published +-")
    for name, spin, ed50, spread in XENON_MEASURED:
        print(f"  {name:8s} {spin:12.1f}   {ed50:8.1f}   {spread:11.1f}")

    print("\nThe conversion between the two rows, isotope by isotope:")
    factors = conversion_factors()
    for (name, _, ma, sa), (_, _, mm, sm), r in zip(XENON, XENON_MEASURED, factors):
        print(f"  {name:8s} {mm:5.1f} -> {ma:6.1f}   factor {r:.4f}"
              f"   spread {sm:.1f} -> {sa:.1f}")
    factor = float(np.mean(factors))
    spread_f = max(factors) - min(factors)
    print(f"  mean factor {factor:.4f}, and it varies by only {spread_f:.4f}"
          f" ({100.0 * spread_f / factor:.1f} % of the mean) across the four isotopes,")
    print("  so the second row is the first row multiplied by one constant.")

    frac, iso_ed50 = implied_isoflurane_ed50(factor)
    print(f"\n  By additivity that constant means {ISOFLURANE_PRESENT:.2f} % isoflurane"
          f" supplied {100.0 * frac:.1f} % of")
    print(f"  isoflurane's own ED50, so isoflurane's LORR ED50 in these mice was"
          f" {iso_ed50:.3f} %,")
    print("  which sits inside the range reported for mice and makes the conversion"
          " credible.")

    print("\n  But the published spreads are identical in the two rows, to the decimal"
          " point,")
    print("  while the means grow by that factor. Scaling them with the means would"
          " have given:")
    for (name, _, _, sa), (_, _, _, sm) in zip(XENON, XENON_MEASURED):
        print(f"  {name:8s} published +-{sa:.1f}, propagated +-{sm * factor:.1f}")
    print("  So the error bars on the row everyone quotes belong to the measurement"
          " before")
    print("  the conversion, and cannot be read as the spread of the calculated value.")

    print("\nEffect size, spin-zero isotopes against spin-bearing ones, four readings:")
    print("  row                          +- read as          d     per group, 80 % power")
    readings = []
    for row_label, rows in (("measured, with isoflurane", XENON_MEASURED),
                            ("calculated, xenon alone", XENON)):
        for spread_label, as_sem in (("standard deviation", False),
                                     ("standard error", True)):
            d = row_effect_size(rows, as_sem=as_sem, n=per_group)
            readings.append((row_label, spread_label, d))
            print(f"  {row_label:28s} {spread_label:18s} {d:6.3f} {n_per_group(d):12d}")
    ds = [r[2] for r in readings]
    print(f"  The four readings span a factor of {max(ds) / min(ds):.1f}, and the"
          " replication price with them.")
    print("  The honest statement is the range: somewhere between"
          f" {min(n_per_group(d) for d in ds)} and"
          f" {max(n_per_group(d) for d in ds)} mice per group,")
    print(f"  against the {per_group} the paper used. The two readings of the measured"
          " row are the")
    print("  ones to quote, because that row is the one that was measured.")

    print("\nWhat a replication would need, per group, at two-sided alpha = 0.05:")
    print("  effect                                     d        80 % power   90 % power")
    d_measured_sd = row_effect_size(XENON_MEASURED, as_sem=False)
    d_measured_sem = row_effect_size(XENON_MEASURED, as_sem=True, n=per_group)
    cases = [
        ("xenon measured, +- a standard deviation", d_measured_sd),
        ("xenon measured, +- a standard error", d_measured_sem),
        (f"epothilone B delay of righting reflex, {EPOTHILONE_DELAY_S:.0f} s", EPOTHILONE_D),
    ]
    for label, d in cases:
        print(f"  {label:40s} {d:6.2f}   {n_per_group(d):10d}   {n_per_group(d, Z_BETA_90):10d}")

    print("\n  Two of the three are small, which is the point worth taking away for"
          " those two:")
    print("  the published sample sizes are not their weakness, and a replication would"
          " not")
    print("  need a big study either. The third case is the warning. If the xenon"
          " paper's")
    print("  +- are standard errors of fitted ED50 values, which is the usual convention"
          " for")
    print("  an ED50, then the comparison that was actually measured needs"
          f" {n_per_group(d_measured_sem)} mice per")
    print("  group rather than 20, and the published study was underpowered for it.")

    print("\nWhat the power calculation cannot tell you, and what actually limits these:")
    print("  1. Neither result has been reproduced by an independent group. Power says")
    print("     nothing about that. A large effect in one laboratory is exactly the shape")
    print("     a systematic error takes, and small studies are where such errors hide.")
    print("  2. Both measure loss of the righting reflex in a rodent, which is")
    print("     responsiveness, not reportable experience. Toy 1 of this section shows")
    print("     those two come apart in people, under ketamine and in REM sleep.")
    print("  3. Epothilone B has effects besides stabilising microtubules, so the result")
    print("     constrains the mechanism less tightly than it first appears. The rats were")
    print("     all male, so the result does not speak to the other sex at all.")
    print("  4. The epothilone paper's own conclusion reaches further than its data: a delay")
    print("     in losing the righting reflex is consistent with microtubules being one")
    print("     target of the anaesthetic, and does not by itself show that experience is a")
    print("     quantum state of microtubules. Section 1 keeps that distinction.")
    print("  So the honest summary is: two striking results, each cheap to test again,")
    print("  neither tested again. That is why sections 1 to 6 keep their status labels.")

    print("\nFalsifier: an independent laboratory running the xenon isotope comparison,")
    print("blinded to isotope, reporting the measured ED50 values in the mixture rather")
    print("than only the calculated ones, saying whether its +- are deviations or errors,")
    print(f"and finding no difference between the spin-zero and spin-bearing isotopes."
          f" Size it")
    print(f"for the worst reading, {n_per_group(d_measured_sem)} mice per group, because"
          " the published study cannot")
    print("tell you which reading is right.")

    fig, axes = plt.subplots(1, 2, figsize=(9, 4.0))
    ax = axes[0]
    xs = [x[1] for x in XENON]
    ys = [x[2] for x in XENON]
    errs = [x[3] for x in XENON]
    colours = ["tab:blue" if x[1] == 0 else "tab:red" for x in XENON]
    ax.errorbar(xs, ys, yerr=errs, fmt="none", ecolor="0.5", capsize=3)
    for x, y, c, name in zip(xs, ys, colours, [x[0] for x in XENON]):
        ax.plot([x], [y], "o", color=c, ms=7)
        ax.annotate(name, (x, y), textcoords="offset points", xytext=(7, 4), fontsize=7)
    ax.set_xlabel("nuclear spin")
    ax.set_ylabel("ED50 for loss of righting reflex (%)")
    ax.set_xlim(-0.3, 1.9)
    ax.set_title("same polarisability, different spin", fontsize=9)

    ax = axes[1]
    labels = [c[0].replace("xenon measured, +- a ", "xenon, ") for c in cases]
    labels = [l.replace("epothilone B delay of righting reflex", "epothilone B") for l in labels]
    n80 = [n_per_group(c[1]) for c in cases]
    n90 = [n_per_group(c[1], Z_BETA_90) for c in cases]
    yy = np.arange(len(cases))
    ax.barh(yy - 0.2, n80, height=0.35, label="80 % power", color="tab:green")
    ax.barh(yy + 0.2, n90, height=0.35, label="90 % power", color="tab:purple")
    for i, (a_, b_) in enumerate(zip(n80, n90)):
        ax.text(a_ + 0.3, i - 0.2, str(a_), va="center", fontsize=7)
        ax.text(b_ + 0.3, i + 0.2, str(b_), va="center", fontsize=7)
    ax.axvline(per_group, color="k", ls="--", lw=1)
    ax.text(per_group, len(cases) - 0.4, f" published group size ({per_group})", fontsize=7)
    ax.set_yticks(yy)
    ax.set_yticklabels(labels, fontsize=7)
    ax.set_xlabel("animals per group a replication would need")
    ax.legend(fontsize=7, loc="lower right")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
