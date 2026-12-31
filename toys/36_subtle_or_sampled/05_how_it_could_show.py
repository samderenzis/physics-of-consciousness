"""Level 5 - the four escapes priced, and which one this section can actually buy.
Status: [Proposed here] for the pricing; the component figures are sourced in the section.

Toy 36.2 named the four ways physics has got round a quantity that cancels in every
difference: excite it, unscreen it, go round a loop, or add it up. This toy asks
what each would cost here, so the section ends with a number rather than a hope.

    excite it      needs a stated excitation and its energy. The section has none,
                   so this one cannot be priced at all, which is worth printing.
    unscreen it    needs a regime where the alignment fails. Sleep and anaesthesia
                   are the candidates and they fail for a stated reason: nothing is
                   reported from inside them either way, so there is no contrast
                   there either.
    go round a loop a closed cycle that returns the brain to its starting state and
                   leaves a residue. Priced here against the smallest residue a
                   repeated-measures design could resolve.
    add it up      a per-observer effect below noise, summed. Priced here, and it
                   is the only one of the four with a finished protocol elsewhere
                   in the study.

The pricing uses the study's usual one-sided alpha of 0.005 at 80 per cent power,
and the answer is that the collective route is the cheap one at any effect size a
person would call noticeable, while the loop route is cheaper still if the residue
is large and impossible if it is small. The honest closing figure is the one for an
effect of a per cent: about 117,000 observers, which is larger than every anomalies
database in section 20 put together, and smaller than a single week of any online
panel. That is the sense in which this idea is testable.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

ZA, ZB = 2.575829, 0.841621     # one-sided alpha 0.005, 80 per cent power
EFFECTS = (0.05, 0.02, 0.01, 0.002)
RESIDUES = (0.5, 0.2, 0.1, 0.05)      # in units of the within-person standard deviation
GANZFELD_TRIALS = 1198                # section 20's meta-analysis, for comparison


def observers_for(effect):
    """Observers needed for a per-observer effect, in standard deviations."""
    return int(np.ceil(((ZA + ZB) / effect) ** 2))


def sittings_for(residue):
    """Repeated-measures sittings for a path-dependent residue, in person-SD units."""
    return int(np.ceil(((ZA + ZB) / residue) ** 2))


def collective_block():
    """Price the add-it-up route, the one with a finished protocol elsewhere."""
    print("Add it up: a per-observer effect too small to see, summed over observers.\n")
    print("  effect per observer   observers needed   against section 20's 1,198 trials")
    for effect in EFFECTS:
        n = observers_for(effect)
        print(f"  {effect:>13.3f}       {n:>14,}   {n / GANZFELD_TRIALS:>8.0f} times as many")
    print()
    cheap = observers_for(0.01)
    print(f"  At one per cent of a standard deviation the cost is {cheap:,} observers.")
    print("  Every anomalies database in section 20 put together is smaller than that,")
    print("  and a single week of an online panel is larger, which is what makes this")
    print("  the one route of the four that is merely expensive rather than undefined.\n")
    return cheap


def loop_block():
    """Price the go-round-a-loop route against a residue a design could resolve."""
    print("Go round a loop: return the brain to its starting state and look for a")
    print("residue that depends on the path taken, as a Berry phase does.\n")
    print("  residue (person SD)   sittings needed")
    for residue in RESIDUES:
        print(f"  {residue:>13.2f}       {sittings_for(residue):>12,}")
    print()
    print(f"  A half-SD residue takes {sittings_for(0.5)} sittings, which is one study. A")
    print(f"  twentieth takes {sittings_for(0.05):,}, which is not. So this route is cheap or")
    print("  impossible with nothing in between, and which it is depends on a number")
    print("  nobody has: how large the residue would be. The design is the useful part,")
    print("  because unlike the other three it says what to do on a Tuesday.\n")
    return sittings_for(0.5)


def undefined_block():
    """Say plainly which routes cannot be priced, and why."""
    rows = (
        ("excite it", "no stated excitation, so no energy and no sample size"),
        ("unscreen it", "sleep and anaesthesia report nothing from inside either way"),
    )
    print("Two of the four cannot be priced at all, and saying so is the result:\n")
    for name, why in rows:
        print(f"  {name:<14}{why}")
    print()
    print("  Printing an unpriceable route as unpriceable is the difference between a")
    print("  hypothesis and a picture. Two of these four are still a picture.\n")
    return len(rows)


def main(quick=False):
    print(toy_title(__file__))
    print()
    cheap = collective_block()
    sittings = loop_block()
    unpriced = undefined_block()
    print(f"So one route costs {cheap:,} observers, one costs {sittings} sittings at its")
    print(f"cheapest, and {unpriced} cannot be priced at all.\n")
    if quick:
        return
    effects = np.logspace(-3, -1, 40)
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.loglog(effects, [observers_for(e) for e in effects], "-", label="observers, summed")
    ax.loglog(RESIDUES, [sittings_for(r) for r in RESIDUES], "o-", label="sittings, loop")
    ax.axhline(GANZFELD_TRIALS, ls="--", color="grey")
    ax.text(effects[0], GANZFELD_TRIALS * 1.3, "section 20's whole meta-analysis",
            fontsize=8, color="grey")
    ax.set_xlabel("effect or residue, in standard deviations")
    ax.set_ylabel("observations needed")
    ax.set_title(f"The collective route costs {cheap:,} observers at one per cent")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
