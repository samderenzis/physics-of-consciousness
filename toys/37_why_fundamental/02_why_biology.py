"""Level 2 - Why living matter and not a rock.

Status: [Speculative]. If consciousness is a fundamental field, something has
to say why a brain couples to it and granite does not. Five answers are on
offer. This toy asks each for its selectivity, meaning how much more
strongly living matter would couple than dead matter of the same mass, and
ranks them by what they actually deliver.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, np, plt, quick_flag, savefig, toy_title  # noqa: E402

T_BODY = 310.0
KT = KB * T_BODY
BOHR_MAGNETON = 9.2740100783e-24     # J/T
EARTH_FIELD = 50e-6                  # T

# Power density, W/kg, as the stand-in for how far from equilibrium a thing is.
POWER_DENSITY = (
    ("human brain", 20.0 / 1.4),
    ("human body at rest", 100.0 / 70.0),
    ("bacterial culture", 1.0),
    ("the Sun, mass averaged", 3.828e26 / 1.989e30),
    # Its own radioactivity: the median of 17,827 granites, 2.79 uW a cubic metre at
    # 2,711 kg a cubic metre (Hasterok and Webb 2017).
    ("granite, its own radioactivity", 2.79e-6 / 2711.0),
)

# Critical exponents for the susceptibility, chi ~ |t|^-gamma.
EXPONENTS = (("mean field", 1.0), ("3D Ising", 1.237), ("2D Ising", 1.75))
DISTANCES = (0.10, 0.03, 0.01)       # how close to critical a brain is claimed to sit


def dissipation_block():
    """How far the living sits from the dead on a far-from-equilibrium axis."""
    print("1. Far from equilibrium: dissipation per kilogram")
    print()
    brain = POWER_DENSITY[0][1]
    for label, w in POWER_DENSITY:
        print(f"   {label:30s} {w:12.3g} W/kg   {w / brain:12.3g} x a brain")
    span = brain / POWER_DENSITY[-1][1]
    # The ratio works out at 1.4e10, which is 10.1 orders of magnitude. It is
    # written here so a reader can check the figure quoted elsewhere without
    # running the toy, and so the figure cannot drift from the computation.
    print()
    print(f"   brain against granite: a factor of {span:.3g},"
          f" about {np.log10(span):.0f} orders of magnitude")
    print("   This is the only candidate that separates living from dead by")
    print("   anything like the margin the question needs. It also makes the Sun")
    print("   less of a candidate than a bacterium, which is the right answer.")
    return span


def criticality_block():
    """What sitting near a critical point actually buys in sensitivity."""
    print()
    print("2. Near criticality: the gain in susceptibility")
    print()
    best = 0.0
    for label, gamma in EXPONENTS:
        row = "   %-12s" % label
        for eps in DISTANCES:
            gain = eps ** -gamma
            best = max(best, gain)
            row += f"  {eps:.0%} off: {gain:8.1f}"
        print(row)
    print()
    print(f"   the largest gain on offer is {best:.0f}, or"
          f" {np.log10(best):.1f} orders of magnitude")
    print("   Criticality is often given as the answer to this question, and it")
    print("   is not large enough to be one on its own. It sharpens a coupling")
    print("   that already exists; it does not create a difference in kind.")
    return best


def other_candidates_block():
    """Integration, quantum-sensitive chemistry, and selection by evolution."""
    print()
    print("3. The other three, and what each can and cannot deliver")
    print()
    zeeman = 2.0 * BOHR_MAGNETON * EARTH_FIELD
    print("   Integration and recurrence")
    print("     Selectivity: unbounded in principle, since a rock's recurrence is")
    print("     nil, but the measure itself is disputed and uncomputable at scale,")
    print("     so no number can be put here honestly. That is its weakness.")
    print()
    print("   Quantum-sensitive chemistry, the radical pair being the clear case")
    print(f"     Zeeman energy in Earth's field: {zeeman:.3g} J"
          f" = {zeeman / KT:.3g} kT")
    print(f"     That is {KT / zeeman:.0f} times UNDER the thermal quantum, so the")
    print("     effect cannot work by energy. It works because spin coherence")
    print("     outlasts the reaction, which is a timing argument, not a size one.")
    print("     Selectivity: real but narrow, since it needs the specific chemistry.")
    print()
    print("   Selected for by evolution")
    print("     Selectivity: whatever it was when selection began, which this")
    print("     answer does not supply. It explains why a coupling would be kept,")
    print("     never why there was one to keep. On its own it is not an answer.")
    return zeeman / KT


def verdict_block(span, best):
    """Rank what the five actually offer."""
    print()
    print("Where that leaves the question")
    print()
    print(f"   dissipation          {np.log10(span):5.1f} orders, and it is measurable today")
    print(f"   criticality          {np.log10(best):5.1f} orders, and it needs a coupling already there")
    print("   integration            n/a  unbounded in words, uncomputable in practice")
    print("   radical pairs          n/a  works by coherence time, not by coupling size")
    print("   evolution              n/a  explains keeping a coupling, not having one")
    print()
    print("   Only one of the five answers the question as asked. That is worth")
    print("   saying plainly, because the other four are quoted as though they do.")
    print("   It also gives the idea its sharpest test: a coupling that tracks")
    print("   dissipation should show in a cell culture as readily as in a brain,")
    print("   and a culture can be anaesthetised, starved and warmed on a bench.")
    return np.log10(span) / max(np.log10(best), 1e-9)


def main(quick=False):
    print(toy_title(__file__))
    print()
    span = dissipation_block()
    best = criticality_block()
    ratio = other_candidates_block()
    advantage = verdict_block(span, best)

    eps = np.logspace(-4, -0.5, 200 if not quick else 40)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    for label, gamma in EXPONENTS:
        ax.loglog(eps * 100, eps ** -gamma, lw=1.8, label=f"{label} (gamma {gamma})")
    ax.axhline(span, ls="--", lw=1.4, color="0.35",
               label="what dissipation gives")
    ax.set_xlabel("distance from the critical point (per cent)")
    ax.set_ylabel("gain in susceptibility")
    ax.set_title("Criticality cannot reach what dissipation gives")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, which="both")

    names = [n for n, _ in POWER_DENSITY]
    vals = [w for _, w in POWER_DENSITY]
    bx.barh(range(len(names)), vals, color="0.45")
    bx.set_yticks(range(len(names)))
    bx.set_yticklabels(names, fontsize=8)
    bx.set_xscale("log")
    bx.set_xlabel("power density (W/kg)")
    bx.set_title("How far each thing sits from equilibrium")
    bx.grid(alpha=0.3, axis="x", which="both")
    savefig(fig, __file__)

    print()
    print(f"[figure] dissipation beats the best criticality gain by a factor of"
          f" {span / best:.3g}, or {advantage:.1f} times as many orders")
    return span, best, ratio, advantage


if __name__ == "__main__":
    main(quick=quick_flag())
