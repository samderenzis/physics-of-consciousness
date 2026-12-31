"""Level 5 - how many times it would have had to arise, and what decides.
Status: [Established] for the divergence dates and the two declarations; the
parsimony count and the break-even ratio are Derived here.

Section 30 reports what the field is willing to say out loud about other
animals. The Cambridge Declaration (Low et al. 2012) names mammals, birds and
octopuses. The New York Declaration (Andrews, Birch and Sebo 2024) states
strong support for mammals and birds and "at least a realistic possibility"
for all vertebrates and many invertebrates, insects included. Take those at
face value and three lineages are in: vertebrates, cephalopods and insects.

That is a dating problem as much as a biological one, because those three
share a last common ancestor and the tree then forces a choice. Sperling and
Stockey (2018) put the bilaterian body plan near 650 Ma and the divergences
between sister phyla at 560 to 540 Ma; dos Reis and colleagues (2015) warn
that the fossil and clock evidence cannot pinpoint those events, which is the
honest state of the dates. Either way the common ancestor of the three is a
bilaterian of that age, with a nerve cord and no centralised brain of the kind
any current theory asks for.

So either consciousness is about 650 Myr old and was present in that animal,
in which case it needs far less machinery than every theory in Part I assumes
and it was then lost across the rest of the tree; or it arose three times
independently, in which case it is convergent and the three instances need not
share a mechanism at all.

The toy counts both under parsimony. One origin costs one gain plus a loss in
every bilaterian lineage nobody claims, and three origins cost three gains and
no losses, so one origin wins only when

    c_gain + L c_loss  <  3 c_gain,     break-even  c_loss / c_gain = 2 / L,

for L lineages that would have had to lose it. The three claimed lineages sit
in three phyla (chordates, molluscs, arthropods), so L is the number of
bilaterian phyla less three. The toy sweeps L and prints the break-even. At the
usual count a loss has to be more than
an order of magnitude easier than a gain before one origin is the cheaper
story. Nobody can measure that ratio, which is why this is argued rather than
settled, and the toy says so rather than picking a side.

It ends on what would settle it, and the answer is a measurement problem, not
a theoretical one. Section 31's correlates are almost all vertebrate: a
cortical response to a pulse, a cortical spectral exponent, cortical
metabolism. A cephalopod has no cortex and an insect has neither cortex nor
thalamus, so the quantities that track conscious states in people cannot be
read in the two lineages the argument turns on. The comparative test is
blocked by instruments, and the toy prices what an equivalent would need.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

BILATERIAN_BODY_PLAN_MA = 650.0     # Sperling and Stockey 2018
SISTER_PHYLA_MA = (560.0, 540.0)    # Sperling and Stockey 2018
MULTICELLULARITY_MA = 800.0         # Sperling and Stockey 2018
CLAIMED = ("vertebrates", "cephalopods", "insects")
BILATERIAN_PHYLA = 28               # the usual count, which the phylum concept sets
PHYLA_RANGE = (20, 34)              # the span across treatments
CLAIMED_PHYLA = ("chordates", "molluscs", "arthropods")
LOST = BILATERIAN_PHYLA - len(CLAIMED_PHYLA)          # phyla nobody claims
LOST_RANGE = tuple(n - len(CLAIMED_PHYLA) for n in PHYLA_RANGE)


def break_even(lineages):
    """How much cheaper a loss must be than a gain for one origin to win."""
    return (len(CLAIMED) - 1.0) / lineages


def cost_one_origin(lineages, loss_cost, gain_cost=1.0):
    return gain_cost + lineages * loss_cost


def cost_many_origins(gain_cost=1.0):
    return len(CLAIMED) * gain_cost


def dates_block():
    lo, hi = SISTER_PHYLA_MA
    print("What the dates say")
    print(f"  animal multicellularity {MULTICELLULARITY_MA:.0f} Ma")
    print(f"  bilaterian body plan    {BILATERIAN_BODY_PLAN_MA:.0f} Ma")
    print(f"  sister phyla diverge    {lo:.0f} to {hi:.0f} Ma")
    print(f"  claimed conscious       {', '.join(CLAIMED)}")
    print(f"  their common ancestor   a bilaterian near "
          f"{BILATERIAN_BODY_PLAN_MA:.0f} Ma, nerve cord, no centralised brain")
    print("  dos Reis et al. 2015: the data cannot pinpoint these divergences,")
    print("  so the age carries the clock's uncertainty and not a false precision")
    return BILATERIAN_BODY_PLAN_MA


def parsimony_block():
    print("\nOne origin against three, counted")
    print(f"  one origin   1 gain at {BILATERIAN_BODY_PLAN_MA:.0f} Ma "
          f"+ a loss in each lineage nobody claims")
    print(f"  three origins {len(CLAIMED)} gains, no losses")
    print("\n  lineages that must lose it   break-even loss/gain   "
          "how much easier a loss must be")
    rows = []
    for lineages in (5, 10, LOST, LOST_RANGE[1]):
        ratio = break_even(lineages)
        rows.append((lineages, ratio))
        print(f"  {lineages:26}   {ratio:19.3f}   {1.0 / ratio:24.1f} x")
        assert abs(cost_one_origin(lineages, ratio) - cost_many_origins()) < 1e-9
    print(f"\n  the usual {BILATERIAN_PHYLA} bilaterian phyla less the {len(CLAIMED_PHYLA)} claimed "
          f"leaves {LOST}, so losing it has to be {1.0 / break_even(LOST):.1f} times")
    print("  easier than gaining it before one origin is the cheaper story, and")
    print("  no measurement of that ratio exists, which is why this is argued")
    print(f"  the count itself is not firm either: {PHYLA_RANGE[0]} to "
          f"{PHYLA_RANGE[1]} phyla across treatments, which moves the")
    print(f"  break-even from {break_even(LOST_RANGE[0]):.3f} to "
          f"{break_even(LOST_RANGE[1]):.3f}")
    print("  and it could go either way from there: one early loss can cover several")
    print("  phyla, and a claimed phylum has members nobody claims, such as clams")
    return rows


def instruments_block():
    print("\nWhy the comparative test cannot be run yet")
    measures = (("cortical response to a pulse", "cortex", False, False),
                ("cortical spectral exponent", "cortex", False, False),
                ("cortical metabolic rate", "cortex", False, False))
    print("  section 31's measures, and whether the two lineages have the organ")
    for name, organ, ceph, insect in measures:
        print(f"    {name:30} needs {organ:8} "
              f"cephalopod {'yes' if ceph else 'no':3} "
              f"insect {'yes' if insect else 'no':3}")
    print("\n  so none of the quantities that track conscious states in people can")
    print("  be read in a cephalopod or an insect, and the shared quantity would")
    print("  have to be defined on the connectivity rather than on the anatomy")
    print("  that is the measurement section 35 asks for and nobody has built")
    return measures


def figure():
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))

    lineages = np.arange(2, 36)
    ax.plot(lineages, [break_even(n) for n in lineages], color="C0", lw=2,
            label="break-even loss/gain")
    ax.axvspan(LOST_RANGE[0], LOST_RANGE[1], color="C7", alpha=0.2,
               label="unclaimed phyla, across treatments")
    ax.axvline(LOST, color="C1", ls="--", lw=1,
               label=f"the usual count, {LOST}")
    ax.set_yscale("log")
    ax.set_xlabel("lineages that would have to lose it")
    ax.set_ylabel("loss cost / gain cost at break-even")
    ax.set_title("one origin needs cheap losses")
    ax.legend(fontsize=8)

    ratios = np.logspace(-2.2, 0.3, 200)
    one = [cost_one_origin(LOST, r) for r in ratios]
    bx.loglog(ratios, one, color="C0", lw=2, label="one origin")
    bx.axhline(cost_many_origins(), color="C3", ls="--", lw=2,
               label=f"{len(CLAIMED)} origins")
    bx.axvline(break_even(LOST), color="C1", ls=":", lw=1.5,
               label=f"break-even, {break_even(LOST):.3f}")
    bx.set_xlabel("loss cost / gain cost")
    bx.set_ylabel("total cost, in gains")
    bx.set_title("where the cheaper story changes")
    bx.legend(fontsize=8)
    savefig(fig, __file__)



# Three readings of a ground vaster than consciousness, as the author put it,
# scored by the test section 33 arrived at for any claim that our physics is
# a surface layer: name the dimensionless number that is small here and large
# there, because every effective theory in physics hid its parent behind one.
GROUNDS = {
    "one reality in layers": {
        "named_parameter": True,
        "published_maths": True,
        "predicts_something": False,
        "note": "Bohm and Hiley write the implicate order algebraically, so the layer "
                "has mathematics; the parameter would be the scale at which the "
                "algebra's hierarchy stops reproducing ordinary quantum mechanics",
    },
    "many unfoldings with different laws": {
        "named_parameter": False,
        "published_maths": True,
        "predicts_something": False,
        "note": "quantum graphity derives space from a non-spatial graph, so an "
                "unfolding is a real construction, but nothing fixes how many "
                "unfoldings there are or what distinguishes ours",
    },
    "knowing and structure as two aspects": {
        "named_parameter": False,
        "published_maths": True,
        "predicts_something": True,
        "note": "dual-aspect monism is written out as a neutral base with two "
                "aspects, and the idealist version of it carries one prediction "
                "that could be checked: that some impairments enrich inner life",
    },
}

# What the record holds on that one prediction.
ENRICHMENT = (
    ("psilocybin imaging", "only decreases in blood flow and signal, "
     "with the largest decrease predicting the strongest experience"),
    ("terminal lucidity", "124 dementia patients with a clear spell, over 80 per cent of them "
     "said to be fully back, most dying within hours or days"),
)


def ground_block():
    """Score the three readings of a ground by what each could ever show."""
    print()
    print("a ground vaster than consciousness: three readings, scored by what could show it")
    for name, s in GROUNDS.items():
        marks = [k for k in ("named_parameter", "published_maths", "predicts_something") if s[k]]
        print(f"    {name}: {len(marks)} of 3")
        print(f"        parameter named: {'yes' if s['named_parameter'] else 'no'}, "
              f"mathematics published: {'yes' if s['published_maths'] else 'no'}, "
              f"predicts something checkable: {'yes' if s['predicts_something'] else 'no'}")
        print(f"        {s['note']}")
    scoring = sum(1 for s in GROUNDS.values() if s["predicts_something"])
    print(f"    {scoring} of {len(GROUNDS)} reach a prediction, and it is the same one")
    print("    what the record already holds on that prediction:")
    for what, found in ENRICHMENT:
        print(f"        {what}: {found}")
    print("    both are consistent with it and neither was collected to test it, so the")
    print("    prediction is supported by cases chosen after the fact, which is the weakest")
    print("    kind of support a prediction can have and still have any")
    print("    the obstacle the three share is the other direction: no published account")
    print("    derives many separate minds from one ground, and the combination problem is")
    print("    named as open in its own literature rather than solved")
    return scoring


def main(quick=False):
    print(toy_title(__file__))
    dates_block()
    parsimony_block()
    instruments_block()
    reach = ground_block()
    print(f"    of the three readings, {reach} reaches a prediction")
    if not quick:
        figure()


if __name__ == "__main__":
    main(quick=quick_flag())
