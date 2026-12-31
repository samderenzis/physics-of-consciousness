"""Level 2 - Why changing a room's electricity could interfere, and the test.

Status: [Speculative]. Two traditions alter a room's electrical state: salt
water in the corners and smoke through the air. If either works, five
mechanisms could be why. This toy asks what each predicts, and finds that two
of the traditions pull in opposite directions under one of them, which turns
a pair of folk practices into a discriminating experiment.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, QE, np, plt, quick_flag, savefig, toy_title  # noqa: E402

KT = KB * 300.0
ION_MOBILITY = 1.5e-4          # m2/(V s), small air ions
IONS_CLEAN = 5e8               # per m3, ordinary indoor air
IONS_SMOKY = 5e7               # per m3, after smoke soaks up small ions
CHARGES_SEAWATER = 6e25        # per m3, dissociated sodium and chloride

# Each mechanism, what it needs, and what it predicts for salt and for smoke.
MECHANISMS = (
    ("screening", "a continuous conductor without gaps",
     "salt: no (a droplet film is 0.8 dB)", "smoke: no (air stays 1e-14 S/m)",
     "both fail, one on gaps and thinness and the other on being an insulator"),
    ("loss of coherence", "many free charges to scatter off",
     "salt: yes, strongly", "smoke: the WRONG WAY, it removes ions",
     "the two traditions predict opposite effects, which is the test"),
    ("an energy sink", "somewhere for energy to drain to",
     "salt: yes, a grounded conductor", "smoke: no",
     "predicts an effect that grows with how well the water is earthed"),
    ("detuning", "a shift in the room's own electrical resonance",
     "salt: slightly", "smoke: slightly",
     "predicts the effect depends on where in the room, not how much"),
    ("the receiver", "a change in the person, not the room",
     "salt: no", "smoke: yes, scent and air ions reach the person",
     "predicts it works on the witness and not on a recorder"),
)


def charge_block():
    """How much each practice changes the free charge in the space."""
    print("What each practice does to the free charge")
    print()
    air_clean = IONS_CLEAN * QE * ION_MOBILITY * 2.0
    air_smoky = IONS_SMOKY * QE * ION_MOBILITY * 2.0
    print(f"  ordinary indoor air   {IONS_CLEAN:10.1e} ions/m3"
          f"   conductivity {air_clean:10.3g} S/m")
    print(f"  after smoke           {IONS_SMOKY:10.1e} ions/m3"
          f"   conductivity {air_smoky:10.3g} S/m")
    print(f"  inside seawater       {CHARGES_SEAWATER:10.1e} charges/m3"
          f"   conductivity {5.0:10.3g} S/m")
    print()
    print(f"  Seawater holds {CHARGES_SEAWATER / IONS_CLEAN:.1e} times more free charge")
    print("  per cubic metre than room air. Smoke moves the air's count the other")
    print(f"  way by a factor of {IONS_CLEAN / IONS_SMOKY:.0f}, because fine particles soak")
    print("  small ions up rather than making them.")
    print()
    print("  So on any mechanism that needs free charges, the two traditions are")
    print("  not variations on a theme. They are opposites.")
    return air_clean, CHARGES_SEAWATER / IONS_CLEAN


def mechanism_block():
    """Each candidate mechanism, and what it predicts."""
    print()
    print("Five ways it could work, and what each predicts")
    print()
    for name, needs, salt, smoke, prediction in MECHANISMS:
        print(f"  {name}")
        print(f"    needs:      {needs}")
        print(f"    {salt}")
        print(f"    {smoke}")
        print(f"    predicts:   {prediction}")
    print()
    print("  One of the five is already dead on arithmetic. One predicts the two")
    print("  traditions should disagree. One predicts an earthing dependence, one")
    print("  a position dependence, and one that the effect is on the witness")
    print("  rather than on the room. Those are four different experiments, and")
    print("  each of them is an afternoon's work.")
    return len(MECHANISMS)


def design_block():
    """The one design that separates them."""
    print()
    print("The design that tells them apart")
    print()
    rows = (
        ("salt water, earthed", "coherence, sink", "effect"),
        ("salt water, insulated", "coherence only", "effect, weaker"),
        ("fresh water, earthed", "sink only", "a weaker effect, not none"),
        ("kitchen foil, earthed", "screening, sink", "the strongest effect"),
        ("sage smoke", "receiver only", "effect on people, none on recorders"),
        ("unscented smoke", "receiver, no scent", "separates scent from smoke"),
        ("scent, no smoke", "expectation only", "the control that matters"),
    )
    print(f"  {'condition':24s} {'mechanisms it allows':24s} what it should give")
    for cond, mech, expect in rows:
        print(f"  {cond:24s} {mech:24s} {expect}")
    print()
    print("  Seven arms, drawn at random, with the occupants and the person")
    print("  scoring the reports blind to which arm is running. No arm needs")
    print("  anything exotic. The result that would kill the whole family is")
    print("  the one where every arm gives the same answer, because then the")
    print("  room is not what is changing.")
    return len(rows)


def main(quick=False):
    print(toy_title(__file__))
    print()
    air_clean, ratio = charge_block()
    count = mechanism_block()
    arms = design_block()

    # How a coherent pattern's survival time would scale with free charge.
    density = np.logspace(6, 27, 200 if not quick else 40)
    # Scattering rate goes as the density of scatterers, so the time goes as 1/n.
    survival = 1e-3 * (IONS_CLEAN / density)

    fig, ax = plt.subplots(figsize=(7.4, 4.4))
    ax.loglog(density, survival, lw=2, label="survival time, if charges scatter it")
    for n, label in ((IONS_SMOKY, "after smoke"), (IONS_CLEAN, "room air"),
                     (CHARGES_SEAWATER, "seawater")):
        ax.axvline(n, ls="--", lw=1.2, color="0.45")
        ax.text(n, survival.max() * 0.3, f" {label}", fontsize=7, rotation=90,
                va="top")
    ax.set_xlabel("free charges per cubic metre")
    ax.set_ylabel("how long a coherent pattern would last (s, arbitrary scale)")
    ax.set_title("Smoke and salt water move this quantity opposite ways")
    ax.legend(fontsize=8, loc="lower left")
    ax.grid(alpha=0.3, which="both")
    savefig(fig, __file__)

    print()
    print(f"[figure] the two traditions sit {ratio:.1e} apart on the one axis that")
    print(f"         a coherence mechanism cares about, and on opposite sides of")
    print(f"         room air, so {arms} arms would settle which of the {count} is right")
    return air_clean, ratio, count, arms


if __name__ == "__main__":
    main(quick=quick_flag())
