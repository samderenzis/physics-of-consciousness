"""Level 5 - the design that separates reading a record from reaching the event.
Status: [Established] for the power calculations, [Speculative] for the claim tested.

Apparent knowledge of a past event has four possible sources, and an experiment
that does not separate them has measured nothing about witnessing.

  R0  ordinary leakage: someone involved knew, and the viewer learned it
  R1  a living witness remembers it, and the claim is mind-to-mind after all
  R2  a physical record of it survives, and the claim is reading that record
  R3  the event itself, reached with no record and no rememberer in between

Only R3 is the new claim. R1 is section 13's claim wearing different clothes,
so a retrocognition result on an event that somebody remembers adds nothing to
the telepathy case: it is the same hypothesis tested on an older target. This
is the point the parapsychological literature most often leaves unaddressed,
and it is cheap to address, because each source is removed by a choice of
target rather than by a new piece of apparatus.

  target type                     removes      what it costs to set up
  sealed, one person knows        R0           blinding, which is standard
  sealed, nobody now knows        R0 R1        a sealed archive, a dead hand
  record destroyed after sealing  R0 R1 R2     verified destruction
  never recorded, never witnessed R0 R1 R2     a generator, witnessed by none

The last row is the decisive one and is also the hardest to judge, because
with no record there is nothing to score against. The way out is a target
generated now, sealed, scored by a machine against the generator's log, and
the log destroyed after scoring: the log exists when the scoring happens and
not when the viewing happens.

This toy prices each arm. Two-proportion power, the standard formula, says how
many trials separate an arm that scores above chance from one that does not.
That number is what makes the design a proposal rather than a wish.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

Z_A = 2.575829  # one-sided alpha 0.005, the threshold sections 13 and 32 use.
                # Section 22's toy 5 takes the same alpha two-sided, so its z is
                # 2.807 and its sample sizes are 14 % larger; the sections say so.
Z_LAX = 1.959964  # two-sided alpha 0.05, for comparison only
Z_B = 0.841621   # power 0.80
CHANCE = 0.25    # a forced choice among four
CLAIMED = 0.32   # the hit rate the ganzfeld meta-analyses report
TRIAL_MINUTES = 30.0
SECTION_13_FIGURE = 465.0  # toy 13.3's search, at the same alpha and power

# Each arm removes a different explanation. The trial count is the same in all
# of them, because power depends on the hit rate and not on how the target was
# made, so what separates the arms is the difficulty of preparing them.
ARMS = [
    ("sealed, one person knows the target", "R0",
     "blinding, which is standard practice"),
    ("sealed in an archive, nobody now living knows", "R0, R1",
     "a sealed archive and a provenance record"),
    ("recorded, sealed, then the record destroyed", "R0, R1, R2",
     "verified destruction, witnessed and logged"),
    ("generated and sealed, never witnessed by anyone", "R0, R1, R2",
     "machine generation, machine scoring, log destroyed after scoring"),
]


def n_one_arm(p=CLAIMED, p0=CHANCE, za=Z_A):
    """Trials to show one arm beats chance, one-sample proportion test.

    Rounded up, because a design has to run whole trials and the figure
    below the ceiling does not reach the stated power. Section 13's toy 3
    uses the same formula and finds the same figure by searching n.
    """
    exact = (za * np.sqrt(p0 * (1 - p0)) + Z_B * np.sqrt(p * (1 - p))) ** 2 / (p - p0) ** 2
    return float(math.ceil(exact))


def n_two_arms(p1, p2, za=Z_A):
    """Trials per arm to tell two hit rates apart, rounded up for the same reason."""
    num = (za + Z_B) ** 2 * (p1 * (1 - p1) + p2 * (1 - p2))
    return float(math.ceil(num / (p1 - p2) ** 2))


def z_for(alpha):
    """One-sided normal quantile, by bisection on the error function."""
    import math
    lo, hi = 0.0, 10.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if 0.5 * math.erfc(mid / math.sqrt(2.0)) > alpha:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def family_block():
    """What testing four arms at once costs, and what sequential testing saves."""
    k = len(ARMS)
    a_fam = 0.005 / k
    z_fam = z_for(a_fam)
    print(f"\nFour arms tested together")
    print(f"  arms                                     {k}")
    print(f"  alpha a arm, to keep 0.005 overall       {a_fam:.5f}")
    print(f"  the matching z                           {z_fam:.3f} against {Z_A:.3f}")
    n_plain = n_one_arm()
    n_corr = n_one_arm(za=z_fam)
    print(f"  trials an arm, uncorrected               {n_plain:.0f}")
    print(f"  trials an arm, corrected                 {n_corr:.0f}")
    print(f"  the correction costs                     {n_corr - n_plain:.0f}"
          f" trials an arm, {(n_corr / n_plain - 1) * 100:.0f} per cent")
    print(f"  the whole four-arm programme             {k * n_corr:.0f} trials,"
          f" {hours(k * n_corr):.0f} hours")
    assert z_fam > Z_A, "a stricter alpha needs a larger z"
    assert n_corr > n_plain, "the correction cannot make the test cheaper"

    print("\n  Sequential testing gets some of that back, and how much depends on")
    print("  which way the result goes. Wald's test between h = 0.25 and h = 0.32")
    print("  (toy 13.5) stops as soon as the evidence is decisive:")
    p0, p1, b = CHANCE, CLAIMED, 0.20
    s0 = p0 * np.log(p1 / p0) + (1 - p0) * np.log((1 - p1) / (1 - p0))
    s1 = p1 * np.log(p1 / p0) + (1 - p1) * np.log((1 - p1) / (1 - p0))
    print("    alpha        no effect   a real effect   fixed sample")
    for a in (0.005, 0.00125):
        asn0 = np.log(b / (1 - a)) / s0
        asn1 = np.log((1 - b) / a) / s1
        print(f"    {a:.5f}    {asn0:9.0f}   {asn1:13.0f}   {n_one_arm(za=z_for(a)):12.0f}")
    print("  So if there is nothing there the test ends in a few hundred trials, and if")
    print("  there is something it costs about a tenth less than the fixed design. The")
    print("  saving is real and it is not the order-of-magnitude one the null case")
    print("  suggests. It is bought with a stopping rule fixed in advance and published,")
    print("  which is the condition section 13 says the early literature failed.")
    assert np.log(b / (1 - 0.005)) / s0 < n_one_arm(), "the null case must stop sooner"
    return n_corr


def binary_deviation(k=4, h=CLAIMED):
    """The hit rate of a k-choice trial, re-expressed as a two-choice bias.

    A forced choice among four at hit rate h carries log2(k) + h*log2(h) +
    (1-h)*log2((1-h)/(k-1)) bits.  A binary symmetric channel with error e
    carries 1 - H(e).  Setting the two equal gives the deviation from chance a
    yes-or-no question would show at the same channel strength, which is what
    the discriminator below has to measure.
    """
    def entropy(p):
        if p <= 0.0 or p >= 1.0:
            return 0.0
        return -p * np.log2(p) - (1.0 - p) * np.log2(1.0 - p)
    q = (1.0 - h) / (k - 1)
    bits = np.log2(k) + h * np.log2(h) + (1.0 - h) * np.log2(q)
    lo, hi = 0.0, 0.5
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if 1.0 - entropy(mid) > bits:
            lo = mid
        else:
            hi = mid
    e = 0.5 * (lo + hi)
    return bits, 0.5 - e


def false_memory_block():
    """Whether what is read is the sender's mind or the world itself.

    R1 and R3 differ on one thing that costs nothing to arrange: when the
    rememberer is wrong.  Put the sender in front of a word list built so that
    a word never shown is recalled as shown, record which way the sender's own
    belief went, and ask the receiver.  Reading the mind predicts the sender's
    answer, including the false one.  Reading the world predicts the list.  On
    those trials the two hypotheses point in opposite directions, so the
    measurement is the ordinary binomial one on that subset alone.

    The test assumes the effect is real at the published size, which is the
    frame this section works in: it does not ask whether there is a channel,
    only which of the two readings would produce what is reported.
    """
    bits, dev = binary_deviation()
    print("\nIs it the sender's mind that is read, or the world?")
    print(f"  the published hit rate carries {bits:.4f} bits in a trial, which in a")
    print(f"  yes-or-no question is a deviation of {dev:.4f} from chance")
    print("  on a trial where the sender sincerely misremembers, the two readings")
    print(f"  predict {0.5 + dev:.3f} and {0.5 - dev:.3f}, so the gap to find is {2 * dev:.3f}")
    for za, name in ((Z_A, "alpha 0.005"), (Z_LAX, "alpha 0.05")):
        n_lure = ((za + Z_B) * np.sqrt(0.25) / dev) ** 2
        print(f"  {name}: {n_lure:,.0f} trials on which the sender is wrong")
        for rate in (0.40, 0.55, 0.70):
            for share in (0.25, 0.50):
                tot = n_lure / (rate * share)
                print(f"      lure taken as seen {rate:.0%} of the time, lures {share:.0%} of probes"
                      f" -> {tot:,.0f} trials, {hours(tot):,.0f} h")
    n_strict = ((Z_A + Z_B) * np.sqrt(0.25) / dev) ** 2
    print("  so the cheapest version is smaller than the databases already collected,")
    print("  and the study could find no report of anyone having run it")
    assert 100.0 < n_strict < 2000.0
    return n_strict


def hours(n):
    return n * TRIAL_MINUTES / 60.0


def main(quick=False):
    n1 = n_one_arm()
    print("Showing one arm beats chance")
    print(f"  hit rate claimed                         {CLAIMED:.2f} against {CHANCE:.2f}")
    print(f"  trials at alpha 0.005, 80 % power        {n1:.0f}")
    print(f"  sitting time                             {hours(n1):.0f} hours")
    print(f"  at the laxer alpha 0.05                  {n_one_arm(za=Z_LAX):.0f} trials")
    print(f"  Section 13 finds {SECTION_13_FIGURE:.0f} by searching n, which is the same figure.")
    assert n1 == SECTION_13_FIGURE, "this must match section 13's figure exactly"

    print("\nThe arms. Every arm costs the same number of trials, because power")
    print(f"depends on the hit rate and not on the target, so each is {n1:.0f} trials")
    print("and what tells them apart is what it takes to prepare them.")
    print("\n  target                                              removes   to prepare")
    for label, removes, setup in ARMS:
        print(f"  {label:50s} {removes:9s} {setup}")

    n2 = n_two_arms(CLAIMED, CHANCE)
    print(f"\nTelling two arms apart, which is the actual question")
    print(f"  record-exists arm                        {CLAIMED:.2f}")
    print(f"  record-destroyed arm, if reading records {CHANCE:.2f}")
    print(f"  trials per arm                           {n2:.0f}")
    print(f"  which is the order of section 62's 1,100 a cell, at the same alpha")
    print(f"  trials in both                           {2 * n2:.0f}")
    print(f"  sitting time in both                     {hours(2 * n2):.0f} hours")
    print(f"  at 4 sittings a week, one site           {2 * n2 / 4 / 52:.1f} years")
    print(f"  across 8 sites                           {2 * n2 / 4 / 52 / 8:.1f} years")
    assert 800 < n2 < 1200, "the two-arm comparison should need about a thousand a side"

    print("\n  That is the whole cost of the decisive experiment: about"
          f" {2 * n2:.0f} trials.")
    print("  It is larger than most published studies and smaller than the"
          " ganzfeld database,")
    print("  which already holds thousands of trials, none of them in a"
          " record-destroyed arm.")

    family_block()
    false_memory_block()

    print("\nThe viewpoint arm, which no trial count can replace")
    print("  A scene witnessed from somewhere has an occluded side. A record read")
    print("  from a photograph does not. So a target with a feature visible from one")
    print("  vantage only, and hidden from the camera that made the record, splits the")
    print("  two readings on a single trial rather than on a hit rate:")
    print("    reports the hidden feature   -> not reading the surviving record")
    print("    reports the camera's framing -> not witnessing from the claimed place")
    for n_feat in (1, 2, 3, 4):
        p_guess = 0.5 ** n_feat
        print(f"    {n_feat} independent hidden features: chance of guessing all"
              f" {p_guess:.3f}, so {int(np.ceil(np.log(0.05) / np.log(p_guess)))}"
              f" clean trials give p < 0.05")

    print("\nThe moment arm")
    print("  A target that changes at a known instant inside the viewing window has")
    print("  three answers, not two: the state before, the state after, and a mixture.")
    print("  Witnessing picks a moment. Reading a record picks the recorded moment.")
    print("  Chance gives the mixture. A 3-way response over 60 trials separates a")
    print("  2-to-1 preference for one state from uniform answering at p < 0.05 by")
    print("  the chi-square test, so this arm is cheap:")
    for n_tr in (30, 60, 120):
        exp = n_tr / 3.0
        obs = np.array([n_tr * 0.5, n_tr * 0.25, n_tr * 0.25])
        chi = ((obs - exp) ** 2 / exp).sum()
        print(f"    {n_tr:4d} trials, a 50/25/25 split gives chi-square {chi:5.2f}"
              f" on 2 df, critical 5.99 -> {'separates' if chi > 5.99 else 'does not'}")

    print("\nWhat the arms would show, if the claim is true in each reading")
    print("  if it is R1, mind to mind:   only the remembered-target arm scores")
    print("  if it is R2, record reading: the destroyed-record arm falls to chance")
    print("  if it is R3, the event:      every arm scores alike, including the")
    print("                               never-witnessed one, which is the result")
    print("                               that would require new physics")
    print("  if it is R0, leakage:        the sealed arms fall to chance")

    print("\nFalsifier for this section. The never-witnessed arm at chance while the")
    print("remembered arm scores above it would place the whole effect inside section")
    print("13's claim and leave nothing here to explain. That is the cheaper outcome")
    print("and the one no published programme has tested for.")

    labels = [a[0].split(",")[0] for a in ARMS]
    removed = [len(a[1].split(",")) for a in ARMS]
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.2, 4.3))
    y = np.arange(len(ARMS))
    ax.barh(y, removed, color=["0.7", "0.6", "tab:orange", "tab:red"])
    ax.set_yticks(y)
    ax.set_yticklabels(labels, fontsize=8)
    ax.set_xlabel("explanations the arm removes")
    ax.set_xticks([0, 1, 2, 3])
    ax.set_title(f"What each arm rules out, at {n1:.0f} trials each")
    ax.grid(True, axis="x", alpha=0.3)

    eps = np.linspace(0.02, 0.15, 200)
    bx.plot(eps, [n_two_arms(CHANCE + e, CHANCE) for e in eps], lw=2)
    bx.axvline(CLAIMED - CHANCE, color="tab:red", ls="--", lw=1.5,
               label=f"reported lift, {CLAIMED - CHANCE:.2f}")
    bx.axhline(n2, color="0.5", ls=":", lw=1.2, label=f"{n2:.0f} per arm")
    bx.set_yscale("log")
    bx.set_xlabel("hit rate above chance")
    bx.set_ylabel("trials per arm")
    bx.set_title("Telling the record arm from the no-record arm")
    bx.legend(fontsize=8)
    bx.grid(True, which="both", alpha=0.3)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
