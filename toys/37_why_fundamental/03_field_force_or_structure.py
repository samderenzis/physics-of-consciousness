"""Level 3 - A field, a force, a property-giver, a medium, or a structure.

Status: [Speculative]. If something fundamental underlies consciousness, it
has to be some kind of thing, and the kinds available are not many. This
toy lays the five candidates against four properties each would have to
carry, then asks which the measured evidence actually eliminates.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

PROPERTIES = ("carries energy", "pushes on matter",
              "has its own quanta", "fixed by the whole system")

# Each candidate, its four properties, its physics precedent, and its prediction.
CANDIDATES = (
    ("force-carrying field",
     (True, True, True, False),
     "electromagnetism, the weak force",
     "an anomalous force on charge or mass, at some range and strength"),
    ("Higgs-like property-giver",
     (True, False, True, False),
     "the Higgs field giving mass without pushing",
     "a threshold: things that couple have it, things that do not, do not"),
    ("medium or ground state",
     (True, False, True, False),
     "the vacuum, with Casimir-type edge effects",
     "an effect at a boundary, where the medium is cut"),
    ("pilot wave, guidance without force",
     (False, False, False, True),
     "Bohmian mechanics, which Bohm called active information",
     "the statistics stay exactly standard, so no signal, only correlation"),
    ("information or relational structure",
     (False, False, False, True),
     "holography, where the bulk is fixed by its boundary",
     "no new quantity at all, only a new reading of the ones there"),
)

# What has actually been measured, and which property each measurement bears on.
EVIDENCE = (
    ("no anomalous force on a neuron, within its power budget", "pushes on matter"),
    ("torsion balances see no new force above 38.6 um", "pushes on matter"),
    ("optical clocks agree to parts in 1e18", "carries energy"),
    ("no particle beyond the Standard Model at collider energies", "has its own quanta"),
)


def table_block():
    """The five candidates against the four properties."""
    print("What each candidate would have to carry")
    print()
    head = "   %-30s" % ""
    for prop in PROPERTIES:
        head += "%-26s" % prop
    print(head)
    for name, vals, _, _ in CANDIDATES:
        row = "   %-30s" % name
        for v in vals:
            row += "%-26s" % ("yes" if v else "no")
        print(row)
    return len(CANDIDATES)


def elimination_block():
    """Which candidates the measured evidence actually removes."""
    print()
    print("What the measurements rule out")
    print()
    killed = set()
    for finding, prop in EVIDENCE:
        idx = PROPERTIES.index(prop)
        hit = [n for n, vals, _, _ in CANDIDATES if vals[idx]]
        print(f"   {finding}")
        print(f"     bears on: {prop}")
        if prop == "pushes on matter":
            killed.update(hit)
            print(f"     rules out: {', '.join(hit) if hit else 'nothing'}")
        else:
            print(f"     would bear on {', '.join(hit)}, but only at the strength"
                  f" and range it was measured at, which does not reach here")
    print()
    print(f"   Eliminated: {len(killed)} of {len(CANDIDATES)}."
          f" Still standing: {len(CANDIDATES) - len(killed)}.")
    print("   The no-extra-force evidence is the whole of the case, and it")
    print("   touches exactly one column. A reader who has been told that")
    print("   physics rules this out has been told about one candidate.")
    return killed


def prediction_block():
    """What each survivor predicts, which is how they would be told apart."""
    print()
    print("What each would predict, and so how to tell them apart")
    print()
    for name, vals, precedent, prediction in CANDIDATES:
        mark = "ruled out" if vals[1] else "standing "
        print(f"   [{mark}] {name}")
        print(f"             precedent:  {precedent}")
        print(f"             prediction: {prediction}")
    print()
    print("   Two of the four survivors predict nothing new to measure, by")
    print("   construction, and say so honestly: guidance and structure both")
    print("   leave every statistic exactly where standard physics puts it.")
    print("   The other two do predict something, a threshold and a boundary")
    print("   effect, and neither has been looked for in living tissue.")
    return sum(1 for _, v, _, _ in CANDIDATES if not v[0] and not v[1])


def main(quick=False):
    print(toy_title(__file__))
    print()
    total = table_block()
    killed = elimination_block()
    unmeasurable = prediction_block()

    grid = np.array([[1 if v else 0 for v in vals] for _, vals, _, _ in CANDIDATES])
    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    ax.imshow(grid, cmap="Greys", vmin=0, vmax=1.6, aspect="auto")
    ax.set_xticks(range(len(PROPERTIES)))
    ax.set_xticklabels([p.replace(" ", "\n") for p in PROPERTIES], fontsize=8)
    ax.set_yticks(range(len(CANDIDATES)))
    ax.set_yticklabels([n for n, _, _, _ in CANDIDATES], fontsize=8)
    for i in range(grid.shape[0]):
        for j in range(grid.shape[1]):
            ax.text(j, i, "yes" if grid[i, j] else "no", ha="center", va="center",
                    fontsize=8, color="white" if grid[i, j] else "black")
    ax.set_title("Only the second column has been measured")
    savefig(fig, __file__)

    print()
    print(f"[figure] {len(killed)} of {total} candidates ruled out,"
          f" {unmeasurable} of the survivors predict nothing new by construction")
    return total, len(killed), unmeasurable


if __name__ == "__main__":
    main(quick=quick_flag())
