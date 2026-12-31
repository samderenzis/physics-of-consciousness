"""Level 4 - what "less detailed here" would have to mean, and what it predicts.
Status: [Speculative] for the hypothesis; the narrowing figures are sourced in the section.

The hypothesis this section isolates is that consciousness is fundamental, that it
emerges into a person at lower detail than its source, and that unusual experiences
are what the limiting system loosening looks like. That is the filter idea of
Bergson, James and Huxley with a quantity attached, which is what makes it a
hypothesis rather than a picture.

A narrowing of that kind is already measured, and the figures are the ones section
19 and section 32 use. Sight delivers of the order of 10^7 bits a second to the
optic nerve. What a person can report runs at tens of bits a second. The ratio is
about five orders of magnitude, and nobody disputes it: the dispute is only over
whether anything is lost that was ever experienced, or only ever processed.

So this toy prices the hypothesis against its own best evidence rather than against
its critics. If the filter is the thing that narrows 10^7 to 50, then loosening it
has to widen that ratio, and the width is measurable. It works out what a stated
percentage of loosening would do to the reportable rate, and how many trials it
takes to see each one, using the study's usual one-sided alpha of 0.005 at 80 per
cent power.

The result is the honest part. A loosening large enough to explain a reported
experience of overwhelming richness would raise the reportable rate by orders, which
no study of any altered state has found: reports from psychedelics and near-death
states are of richer content, not of faster reporting, and those are different
quantities. The hypothesis can survive that, but only by saying the filter limits
richness and not rate, which costs it the one measured number it had.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.special import erfcinv  # noqa: E402
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

SENSORY = 1.0e7          # bits/s delivered to the optic nerve (section 19)
REPORTABLE = 50.0        # bits/s a person can report (section 19)
ZA, ZB = 2.575829, 0.841621     # one-sided alpha 0.005, 80 per cent power
LOOSENINGS = (0.10, 0.50, 1.00, 10.0, 100.0)
RATE_SD = 0.25           # relative spread of the reportable rate between people


def orders_of_narrowing():
    """How many orders separate what arrives from what gets out."""
    return float(np.log10(SENSORY / REPORTABLE))


def trials_for(relative_effect):
    """Trials to detect a relative change in the reportable rate."""
    return int(np.ceil(((ZA + ZB) * RATE_SD / relative_effect) ** 2))


def narrowing_block():
    """Print the measured narrowing the hypothesis would have to be about."""
    orders = orders_of_narrowing()
    print(f"What arrives: {SENSORY:.0e} bits a second. What gets out: {REPORTABLE:.0f}.")
    print(f"The narrowing is {orders:.2f} orders of magnitude, and it is not in dispute.\n")
    print("If a filter is what does the narrowing, loosening it is a measurable change")
    print("in the rate, and the cost of seeing each size of loosening is this:\n")
    print("  loosening   reportable rate becomes   trials to detect it")
    for factor in LOOSENINGS:
        print(f"  {factor * 100:>6.0f} %    {REPORTABLE * (1 + factor):>18.0f} bit/s"
              f"      {trials_for(factor):>8,}")
    print()
    print(f"  A tenth more is cheap, {trials_for(0.10):,} trials, and nobody has run it in")
    print("  any altered state. That is the test the hypothesis is owed.\n")
    return orders


def richness_block():
    """Where the hypothesis has to retreat, and what the retreat costs."""
    print("Now the part that goes against it.\n")
    needed = SENSORY / REPORTABLE
    print(f"  An experience described as taking in everything at once would need the")
    print(f"  rate to rise by a factor of about {needed:,.0f} to match what arrives, which")
    print(f"  is {np.log10(needed):.1f} orders beyond anything measured in any state. No study")
    print("  of psychedelics, hypoxia or recovered cardiac arrest reports a faster rate")
    print("  of report. They report richer content, which is a different quantity.\n")
    print("  So the hypothesis has two versions. The one about rate is cheap to test and")
    print("  so far unsupported. The one about richness keeps the reports but gives up")
    print("  the measured number, and then owes a new one: what richness is, in units")
    print("  that two laboratories would read the same way. Until it has that, the")
    print("  richness version predicts the reports it was built from and nothing else.\n")
    return needed


# Six pictures sit beside the filter, and the useful question is not which is right
# but which predicts something the filter does not. Each row is one picture, what it
# says loosening does, and whether that differs observably from "the valve opens".
# The last field says whether the difference is reachable with methods that exist.
BEYOND = (
    ("filter", "more of the same, every dimension rising together", "the baseline", True),
    ("slice", "the angle of the cut turns, so some content is lost as other"
              " content arrives", "a trade-off instead of a rise", True),
    ("tuning", "neighbouring modes bleed in", "content belonging to other people"
               " or other times", True),
    ("hologram", "the same whole at higher resolution", "no new regions, only"
                 " sharper ones", False),
    ("decoder", "the unpacking improves", "errors with the structure of a wrong"
                " codebook, not absence", True),
    ("participant", "the part acts on the whole", "traffic running outward, which"
                    " would leave a trace behind", False),
    ("window", "the moving now widens", "past and future content, scaling together",
     True),
)


def fisher_n(r1, r0, alpha=0.005, power=0.80, controls=0):
    """Subjects needed to tell a correlation of r1 from one of r0, one-sided.

    `controls` is the number of variables partialled out, which costs one degree
    of freedom each: the Fisher transform of a partial correlation uses
    n - 3 - controls in place of n - 3.
    """
    za = float(np.sqrt(2.0) * erfcinv(2.0 * alpha))
    zb = float(np.sqrt(2.0) * erfcinv(2.0 * (1.0 - power)))
    gap = abs(np.arctanh(r1) - np.arctanh(r0))
    return int(np.ceil(((za + zb) / gap) ** 2 + 3.0 + controls))


def confounded_cov(var_intensity, var_slice):
    """Covariance of two ratings when a common intensity rides over a trade-off.

    Write vividness as I + S and clarity as I - S, with I the overall intensity
    of the state and S the slice's trade-off. Then Cov = Var(I) - Var(S), so a
    real trade-off shows as a positive raw correlation whenever the common term
    is the larger of the two. The sign of the raw correlation is therefore not a
    test of the slice at all, which is the fault corrected here on 25 December
    2026: what has to be correlated is the residuals after intensity is taken
    out, and that needs intensity measured.
    """
    return var_intensity - var_slice


def beyond_block():
    """Which of the six pictures earns its keep, and what the cheapest test costs."""
    print("(c) six pictures beside the filter, and what each adds:")
    distinct, reachable = 0, 0
    for name, does, differs, now in BEYOND:
        if differs == "the baseline":
            continue
        distinct += 1
        reachable += int(now)
        print(f"    {name:12s} loosening {does}")
        print(f"    {'':12s}   -> {differs}"
              f"{'' if now else ' (no method for this yet)'}")
    print(f"    all {distinct} predict something the filter does not, and {reachable}"
          f" of them are reachable with methods that exist.")
    print("(d) the cheapest of those tests, because it needs no new instrument:")
    print("    the filter says every dimension of an altered state rises together,")
    print("    the slice says some fall as others rise, so once overall intensity is")
    print("    taken out, the sign of the correlation between two dimensions decides it.")
    rows = []
    for r in (0.3, 0.2, 0.1):
        n_zero, n_split = fisher_n(-r, 0.0), fisher_n(-r, r)
        rows.append((r, n_zero, n_split, fisher_n(-r, r, controls=1)))
        print(f"    at |r| = {r}: {n_zero:,} subjects against a null of no relation,"
              f" and only {n_split:,} to tell a trade-off from a rise")
    print("    Published phenomenology datasets are already larger than that, but only one")
    print("    that also rated overall intensity can be used, for the reason that follows.")
    print()
    print("(e) but the RAW correlation does not test the slice, whatever")
    print("    its sign. Write vividness as I + S and clarity as")
    print("    I - S, with I the state's overall intensity and S the trade-off:")
    for vi, vs in ((4.0, 1.0), (1.0, 1.0), (1.0, 4.0)):
        cov = confounded_cov(vi, vs)
        verdict = "positive, so a real trade-off reads as a rise" if cov > 0 else (
            "zero, so the trade-off is invisible" if cov == 0 else
            "negative, the only case the sign test gets right")
        print(f"      Var(I) = {vi:.0f}, Var(S) = {vs:.0f}: Cov = {cov:+.0f}, {verdict}")
    print("    So the sign flips with the ratio of two variances and not with the")
    print("    truth of the picture. The repair is cheap and is an analysis change,")
    print("    not a bigger study: measure overall intensity, partial it out, and")
    print("    correlate the residuals. One control costs one degree of freedom, so")
    for r, _, n_split, n_part in rows:
        print(f"      at |r| = {r}: {n_split:,} subjects becomes {n_part:,}")
    print("    which is why this stays the cheapest test in the section. What it is")
    print("    no longer is a test anyone can run on two columns of an existing")
    print("    dataset: a third column, overall intensity, has to be in it.")
    return distinct, reachable, rows


def main(quick=False):
    print(toy_title(__file__))
    print()
    orders = narrowing_block()
    needed = richness_block()
    print(f"So the measured narrowing is {orders:.2f} orders and the reports would need")
    print(f"a factor of {needed:,.0f} more, which is where the two versions part.\n")
    distinct, reachable, split = beyond_block()
    print()
    print(f"[figure] all {distinct} pictures beside the filter predict something it does"
          f" not, {reachable} of them measurably,")
    print(f"         and {split[0][2]:,} subjects would tell a trade-off from a rise")
    if quick:
        return
    factors = np.logspace(-1, 2, 40)
    trials = [trials_for(f) for f in factors]
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.loglog(factors * 100, trials, "-")
    for factor in LOOSENINGS:
        ax.plot(factor * 100, trials_for(factor), "o", color="tab:orange")
    ax.set_xlabel("loosening of the filter, per cent")
    ax.set_ylabel("trials to detect it")
    ax.set_title("A tenth more reportable bandwidth is a cheap experiment")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
