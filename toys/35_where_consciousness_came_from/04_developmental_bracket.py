"""Level 4 - the developmental clock, and the two-week trap inside it.
Status: [Established] for the published brackets and the obstetric clocks; the
conversion result and the reading of the disagreement are Derived here.

The third of section 35's clocks is the shortest and the only one with human
data on both sides of it. Two literatures put a date on when a human brain
first has the machinery that most physical theories of consciousness ask for,
and they are usually quoted as if they disagreed.

    Rados, Judas and Kostovic (2006), from the Zagreb collection of fetal
    brains, put the peak of the "waiting" period at 22 to 26 postovulatory
    weeks, when thalamocortical afferents have accumulated in the subplate but
    have not yet engaged the cortical plate, and the blurring of the fetal
    lamination at 27 to 30 postovulatory weeks.

    Falsaperla and colleagues (2022), reviewing eight papers, conclude it is
    "rather unlikely that the infant can be seen as a conscious human before
    24 weeks of gestational age, thus before all the thalamocortical
    connections are established".

Read as printed, 24 sits in the middle of 22 to 26, which makes the second
paper look like a cautious restatement of the first. It is not, because the
two use different clocks. Obstetric gestational age counts from the last
menstrual period, about two weeks before ovulation, so gestational age is
postovulatory age plus two. Convert and the second paper's 24 gestational
weeks is 22 postovulatory weeks, which is the first paper's lower edge, not
its middle. The toy checks the conversion both ways and prints how far the
unconverted reading is wrong as a fraction of the window: a two-week error on
a four-week window is half of it.

This matters for section 35's scoring. The dates agree on an edge, and an edge
is what a threshold theory wants. But the thing the first paper measured is not
an edge. It is an accumulation: axons arriving and waiting over weeks, with
the subplate generating spontaneous and then evoked activity throughout
(Kostovic 2020). The same literature is therefore read as a step by the
clinical reviews and as a ramp by the anatomy, and the toy ends by naming the
measurement that would decide, which is the same one toy 35.3 prices: sample a
correlate at weekly intervals across the window instead of comparing its two
ends.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

LMP_TO_OVULATION_WEEKS = 2.0    # gestational age counts from the last menstrual period
WAITING_PEAK_POW = (22.0, 26.0)      # Rados et al. 2006, postovulatory weeks
LAMINATION_BLUR_POW = (27.0, 30.0)   # Rados et al. 2006, postovulatory weeks
TRILAMINAR_POW = 10.0                # Rados et al. 2006, postovulatory weeks
MIDFETAL_POW = (15.0, 22.0)          # Rados et al. 2006, postovulatory weeks
FALSAPERLA_GA = 24.0                 # Falsaperla et al. 2022, gestational weeks
TERM_GA = 40.0                       # gestational weeks


def ga_from_pow(weeks):
    return weeks + LMP_TO_OVULATION_WEEKS


def pow_from_ga(weeks):
    return weeks - LMP_TO_OVULATION_WEEKS


def fraction_through(weeks_ga, term=TERM_GA):
    return weeks_ga / term


def clock_block():
    print("The two clocks")
    print(f"  gestational age = postovulatory age + {LMP_TO_OVULATION_WEEKS:.0f} weeks")
    print("\n  Rados et al. 2006, in postovulatory weeks, and the same in gestational")
    for name, span in (("trilaminar wall", (TRILAMINAR_POW, TRILAMINAR_POW)),
                       ("fetal lamination", MIDFETAL_POW),
                       ("waiting peak", WAITING_PEAK_POW),
                       ("lamination blurs", LAMINATION_BLUR_POW)):
        lo, hi = span
        if lo == hi:
            print(f"    {name:18} {lo:.0f} pow        = {ga_from_pow(lo):.0f} GA")
        else:
            print(f"    {name:18} {lo:.0f} to {hi:.0f} pow  "
                  f"= {ga_from_pow(lo):.0f} to {ga_from_pow(hi):.0f} GA")
    print(f"\n  Falsaperla et al. 2022     {FALSAPERLA_GA:.0f} GA       "
          f"= {pow_from_ga(FALSAPERLA_GA):.0f} pow")
    return pow_from_ga(FALSAPERLA_GA)


def agreement_block(falsaperla_pow):
    lo, hi = WAITING_PEAK_POW
    width = hi - lo
    print("\nWhere the second date actually sits in the first paper's window")
    print(f"  window                  {lo:.0f} to {hi:.0f} postovulatory weeks, "
          f"{width:.0f} weeks wide")
    print(f"  converted date          {falsaperla_pow:.0f} pow, which is the "
          f"window's lower edge")
    naive = (FALSAPERLA_GA - lo) / width
    real_pos = (falsaperla_pow - lo) / width
    print(f"  read without converting {FALSAPERLA_GA:.0f} looks like "
          f"{naive:.0%} of the way through")
    print(f"  read after converting   it is {real_pos:.0%} of the way through")
    print(f"  so the unconverted reading is wrong by "
          f"{abs(naive - real_pos):.0%} of the window, which is the two weeks")
    assert abs(falsaperla_pow - lo) < 1e-9, (falsaperla_pow, lo)
    assert abs(naive - 0.5) < 1e-9, naive
    print("\n  the two papers name the same date, and the disagreement is a unit")
    print("  mismatch, which is the same fault this study's shared-quantity gate")
    print("  was built for after round 30")
    return width, naive


def shape_block():
    lo, hi = WAITING_PEAK_POW
    blur_lo, blur_hi = LAMINATION_BLUR_POW
    print("\nWhether the data show a step or a ramp")
    print(f"  the window runs {ga_from_pow(lo):.0f} to {ga_from_pow(hi):.0f} GA, "
          f"{fraction_through(ga_from_pow(lo)):.0%} to "
          f"{fraction_through(ga_from_pow(hi)):.0%} of a 40-week gestation")
    print(f"  afferents then engage the plate and the lamination blurs by "
          f"{ga_from_pow(blur_hi):.0f} GA")
    print(f"  so the machinery arrives over {blur_hi - lo:.0f} weeks, "
          f"{(blur_hi - lo) / TERM_GA:.0%} of gestation, not at an instant")
    print("  the clinical reviews read that as a step at the window's edge and")
    print("  the anatomy reads it as an accumulation, from the same observations")
    print("  the measurement that separates them is toy 35.3's: sample a")
    print("  correlate weekly across the window rather than at its two ends")
    weeks = np.arange(lo, blur_hi + 1.0)
    return weeks


def figure(weeks):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))

    lo, hi = WAITING_PEAK_POW
    blur_lo, blur_hi = LAMINATION_BLUR_POW
    bars = [("trilaminar wall", TRILAMINAR_POW, TRILAMINAR_POW + 0.6),
            ("fetal lamination", MIDFETAL_POW[0], MIDFETAL_POW[1]),
            ("waiting peak", lo, hi),
            ("lamination blurs", blur_lo, blur_hi)]
    for k, (name, start, stop) in enumerate(bars):
        ax.barh(k, stop - start, left=start, height=0.55, color=f"C{k}")
    ax.axvline(pow_from_ga(FALSAPERLA_GA), color="C3", ls="--", lw=1.6,
               label="2022 review, converted")
    ax.axvline(FALSAPERLA_GA, color="C7", ls=":", lw=1.6,
               label="the same figure, unconverted")
    ax.set_yticks(range(len(bars)))
    ax.set_yticklabels([b[0] for b in bars], fontsize=8)
    ax.set_xlabel("postovulatory weeks")
    ax.set_title("the two weeks move the date off the edge")
    ax.legend(fontsize=8, loc="lower right")

    ramp = np.clip((weeks - weeks[0]) / (weeks[-1] - weeks[0]), 0.0, 1.0)
    step = np.where(weeks >= lo + 1e-9, 1.0, 0.0)
    bx.step(ga_from_pow(weeks), step, where="post", color="C3", lw=2,
            label="a step at the edge")
    bx.plot(ga_from_pow(weeks), ramp, color="C0", lw=2, marker="o", ms=4,
            label="an accumulation")
    bx.set_xlabel("gestational weeks")
    bx.set_ylabel("the correlate, scaled")
    bx.set_title("both readings fit the published edges")
    bx.legend(fontsize=8)
    savefig(fig, __file__)


# What becomes of the thing, priced. Five answers are on offer and three of them
# turn on one question: how much information a brain is, and how much of it is the
# part anybody means by a person.
KB_J = 1.380649e-23        # J/K
LN2 = 0.6931471805599453
BRAIN_KG = 1.4             # kg
M_WATER = 0.018015         # kg/mol
S_MOLAR = 70.0             # J/(K mol), liquid water near body temperature
SYNAPSES = 1.0e14          # synapses in a human brain
BITS_PER_SYNAPSE = 4.7     # the study's own figure, section 19
LIGHT = 299792458.0        # m/s
AU_M = 1.495978707e11      # m
EARTH_M2 = 5.1e14          # m2


def microstate_bits(mass=BRAIN_KG):
    """Information needed to name the microstate of that much warm wet matter."""
    return mass / M_WATER * S_MOLAR / (KB_J * LN2)


def pattern_bits(synapses=SYNAPSES, per=BITS_PER_SYNAPSE):
    """Information in the connectome, which is the part people mean."""
    return synapses * per


def shell_area(seconds):
    """Area of the sphere the information occupies, if it leaves at light speed."""
    return 4.0 * np.pi * (LIGHT * seconds) ** 2


def what_becomes_block():
    """The information question that three of the five answers turn on."""
    micro, mind = microstate_bits(), pattern_bits()
    print("(d) what a brain is, in information:")
    print(f"    as matter, the microstate      {micro:.2e} bits")
    print(f"    as a pattern, the connectome   {mind:.2e} bits")
    print(f"    so the part anybody means is one part in {micro / mind:.1e}")
    print("    Unitarity says the microstate information is never destroyed. It does")
    print("    not say it stays together, and the pattern is the tiny part of it.")
    rows = []
    for label, secs in (("one second", 1.0), ("one hour", 3600.0),
                        ("one day", 86400.0), ("one year", 3.15576e7)):
        area = shell_area(secs)
        rows.append((label, secs, area))
        print(f"    after {label:11s} it has reached {LIGHT * secs / AU_M:>8.3g} AU,"
              f" a shell of {area:.2e} m2")
    worst = rows[1]
    print(f"    Catching the {worst[0]} shell means standing over"
          f" {worst[2] / EARTH_M2:.2e} Earths of it,")
    print("    which is section 32's result for past light, reached again from the")
    print("    other end: preserved in principle and gone in practice are both true.")
    return micro, mind, rows


def rejoining_block(ratios=(1e-3, 1e-6, 1e-12)):
    """What the rejoining picture says exactly, and what it predicts."""
    print("(e) the rejoining picture, stated precisely:")
    print("    Page's result for a part of a pure whole: the part's entropy falls")
    print("    short of maximal by about half the ratio of the two dimensions.")
    short = []
    for ratio in ratios:
        deficit = ratio / 2.0
        short.append(deficit)
        print(f"    a part {ratio:.0e} of the whole: short of maximal by"
              f" {deficit:.1e} of a nat")
    print("    So a brain-sized part of a universe-sized whole is mixed to within")
    print("    far less than a part in a trillion, and nothing of the whole reads off")
    print("    the part. That is the picture's strength and its fatal weakness: it")
    print("    predicts no measurable difference at death, which is round 42's")
    print("    read-only problem again.")
    return short


def main(quick=False):
    print(toy_title(__file__))
    falsaperla_pow = clock_block()
    agreement_block(falsaperla_pow)
    weeks = shape_block()
    micro, mind, rows = what_becomes_block()
    short = rejoining_block()
    print()
    print(f"[figure] the pattern is one part in {micro / mind:.1e} of the matter's"
          f" information,")
    print(f"         gone over {rows[1][2] / EARTH_M2:.2e} Earths within an hour,"
          f" and a part of a pure whole")
    print(f"         is mixed to within {short[-1]:.0e} of a nat, so rejoining"
          f" predicts nothing visible")
    if not quick:
        figure(weeks)


if __name__ == "__main__":
    main(quick=quick_flag())
