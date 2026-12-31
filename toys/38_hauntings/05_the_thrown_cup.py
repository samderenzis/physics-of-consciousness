"""Level 5 - The thrown cup, and what it would cost.

Status: [Speculative] for the mechanisms; [Established] for the energy
arithmetic. Objects moved or thrown are the reported feature that strains the
picture hardest, because throwing a cup takes real energy and the rest of this
section's model supplies direction rather than energy. This toy prices the
throw, prices three ways of borrowing the energy, and reports which survive.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, np, plt, quick_flag, savefig, toy_title  # noqa: E402

T_ROOM = 300.0
KT = KB * T_ROOM
LANDAUER = KT * np.log(2.0)        # J, the work one bit of selection buys
CUP_KG = 0.100
CUP_SPEED = 1.0                    # m/s, a gentle throw
CUP_LIFT = 1.0                     # m
AIR_DENSITY = 1.2                  # kg/m3
AIR_CP = 1005.0                    # J/(kg K)
BODY_CAPACITANCE = 100e-12         # F, a person to ground

MECHANISMS = (
    ("biasing the air's own collisions", "a ratchet drawing on room heat",
     "needs one bit of selection per kT ln 2 of work, which is priced below"),
    ("steering the person's own muscles", "ideomotor action, as on a Ouija board",
     "needs no new energy at all: the muscles already have it"),
    ("releasing stored static charge", "a discharge in dry air",
     "a few millijoules, priced below, which moves a small thing and throws nothing"),
)


def throw_block():
    """What the throw itself costs."""
    print("What a thrown cup costs")
    print()
    ke = 0.5 * CUP_KG * CUP_SPEED ** 2
    pe = CUP_KG * 9.81 * CUP_LIFT
    total = ke + pe
    print(f"  {CUP_KG * 1000:.0f} g at {CUP_SPEED:.0f} m/s:"
          f" {ke:.3f} J of kinetic energy")
    print(f"  lifting it {CUP_LIFT:.0f} m:          {pe:.3f} J")
    print(f"  both together:           {total:.3f} J")
    print()
    print(f"  In thermal units that is {total / KT:.3e} kT, so the throw is")
    print("  twenty orders of magnitude above anything this section's model")
    print("  calls a nudge. Stating that plainly is the point: the model does")
    print("  not reach this, and pretending otherwise would be the easy move.")
    return total


def demon_block(total):
    """What it would cost to take the energy out of the room's heat."""
    print()
    print("Borrowing it from the room: what information would buy")
    print()
    bits = total / LANDAUER
    print(f"  one bit of selection buys {LANDAUER:.3e} J at {T_ROOM:.0f} K")
    print(f"  so {total:.3f} J needs {bits:.3e} bits")
    print()
    print("  That is Szilard's price, and it is not a loophole: the second law is")
    print("  satisfied because the cost is paid in information rather than heat.")
    print("  But the number is the objection. A human brain is often put at")
    print("  something like 1e15 operations a second, so even if every one were")
    print(f"  a perfect act of selection it would take {bits / 1e15:.0f} s"
          f" of the whole brain")
    print("  to throw one cup, and nothing like that is observed.")
    print()
    print("  Where the energy would come from, and what it would do to the room:")
    for vol in (1.0, 30.0, 60.0):
        dT = total / (AIR_DENSITY * vol * AIR_CP)
        print(f"    taking it from {vol:4.0f} m3 of air cools that air by"
              f" {dT:.2e} K")
    one_k = AIR_DENSITY * 1.0 * AIR_CP * 1.0
    print()
    print(f"  And here the arithmetic cuts against the reports rather than for")
    print(f"  them. A cold spot of one kelvin in a cubic metre is {one_k:.0f} J,")
    print(f"  which is {one_k / total:.0f} times MORE energy than the throw needs.")
    print("  So a reported cold spot is not evidence for a throw: it is three")
    print("  orders of magnitude too large to be the throw's bill, and if both")
    print("  happen they are not the same transaction.")
    return bits, one_k / total


def static_block(total):
    """What a static discharge could actually move."""
    print()
    print("Borrowing it from static: what dry air stores")
    print()
    for kv in (1.0, 10.0, 30.0):
        e = 0.5 * BODY_CAPACITANCE * (kv * 1e3) ** 2
        print(f"  a body charged to {kv:5.1f} kV holds {e * 1e3:8.3f} mJ"
              f"   ({e / total * 100:7.3f} % of the throw)")
    best = 0.5 * BODY_CAPACITANCE * (3e4) ** 2
    print()
    print(f"  Dry air and a carpet get a person to 30 kV, holding {best * 1e3:.0f} mJ,")
    print(f"  which is {total / best:.0f} times short of the throw. Static can")
    print("  tip a balanced object, raise hair, click a radio and sting a hand.")
    print("  It cannot throw a cup across a room, and it is the best-stocked")
    print("  store that an ordinary room actually has.")
    return best


def verdict_block(bits, static_j, total):
    """Which of the three survive."""
    print()
    print("Which of the three survive")
    print()
    for name, precedent, cost in MECHANISMS:
        print(f"  {name}")
        print(f"    precedent: {precedent}")
        print(f"    cost:      {cost}")
    print()
    print(f"  Two of the three fail on a number: the demon route needs"
          f" {bits:.1e} bits,")
    print(f"  and static's best store of {static_j * 1e3:.0f} mJ is"
          f" {total / static_j:.0f} times short of the throw.")
    print()
    print("  One survives, and it is the unglamorous one. Steering the focus")
    print("  person's own muscles needs no new energy, because the energy is")
    print("  already in the muscles, and ideomotor action is a documented effect")
    print("  with a documented mechanism. It also predicts exactly what the")
    print("  sceptical literature reports: that cases centre on one person, and")
    print("  that the events stop when that person is watched closely.")
    print()
    print("  The awkward part, stated rather than buried: that prediction is also")
    print("  what fraud predicts. Ideomotor action and deliberate throwing differ")
    print("  in awareness and not in physics, so no measurement of the cup can")
    print("  separate them. Only the person's own account can, and that is the")
    print("  weakest evidence there is. This section records that as a limit on")
    print("  what any poltergeist study could establish, not as a verdict.")
    print()
    print("  The word 'energy', as used around these cases, is doing no work.")
    print(f"  The conserved quantity has a number, {total:.3f} J, and three")
    print("  candidate sources, two of which fail on that number alone.")
    return 1


# Section 33 settled on a coupling that reads matter without moving it, because anything
# that moved matter would have been measured. This section's own reports move matter. The
# two cannot both hold, so this block prices the attempted reconciliations.
GANZFELD_BITS = 0.0178       # bits a forced-choice trial, the study's own measured figure
TORCH_WORK = 2.5e-9          # J, closing a barely-open torch contact


def reading_needed(work, kt=KT):
    """Bits a steering account has to read to borrow this much work from the room."""
    return work / (kt * np.log(2.0))


def trials_worth(bits, per_trial=GANZFELD_BITS):
    """How many trials of the study's own measured channel that reading would take."""
    return bits / per_trial


def reconciliation_block(total):
    """Whether a read-only coupling and a matter-moving one can be the same thing."""
    print()
    print("Can one coupling do both? What section 33 settled on, against this section")
    print()
    print("  Section 33 concluded the coupling must read matter without moving it,")
    print("  because anything that moved matter enough to see would have been measured. Steering")
    print("  looks like the way out, since it supplies direction and borrows the")
    print("  energy. It is not, and the reason is the reading rather than the energy.")
    cup_bits = reading_needed(total)
    torch_bits = reading_needed(TORCH_WORK)
    print(f"    to steer a {total:.3f} J throw it must read {cup_bits:.2e} bits of the")
    print(f"    room's molecular state, and to close a torch contact {torch_bits:.2e}")
    print("  Reading the molecular state IS a coupling to matter, so a coupling that")
    print("  reads enough to steer is not weakly coupled at all. The way out closes.")
    print()
    print("  Set that reading beside the only channel capacity this study has measured,")
    print(f"  {GANZFELD_BITS} bits a forced-choice trial:")
    print(f"    the throw needs {trials_worth(cup_bits):.2e} trials' worth of it,"
          f" {trials_worth(cup_bits) / 3.156e7:.2e} years at one a second")
    print(f"    the torch contact needs {trials_worth(torch_bits):.2e} trials' worth")
    print("  So the two couplings can coexist only if the one that moves matter is")
    print(f"  {trials_worth(cup_bits):.0e} times the bandwidth of the one that carries")
    print("  thoughts. That inverts the usual picture, in which hauntings are the faint")
    print("  thing and telepathy the strong one, and it is the opposite of what every")
    print("  version of 'barely coupled' in this study says.")
    print()
    print("  Three ways out, and what each costs:")
    print("    two couplings: doubles the ontology, and the matter-moving one still has")
    print("      to explain why no experiment ever met it, which was section 33's reason")
    print("      for read-only in the first place, so nothing has been gained")
    print("    different phenomena: the reports that move matter stop bearing on")
    print("      consciousness at all, and this section stops informing the study")
    print("    the reports are wrong about moving matter: the felt touches and the")
    print("      voices survive, since those need no work, and only the throws go")
    print("  The third is the cheapest and the evidence already leans that way, since")
    print("  the throws are the part of the record most often shown to be fraud.")
    print()
    print("  What would decide it: the profile page's knife-edge detector. A coupling")
    print("  that moves matter shows there, because that is what a balanced contact is")
    print("  for. A read-only coupling never shows on any instrument, and then the only")
    print("  evidence that could ever exist is testimony, which the study should say")
    print("  out loud rather than keep looking for an experiment.")
    return cup_bits, torch_bits, trials_worth(cup_bits)


def main(quick=False):
    print(toy_title(__file__))
    print()
    total = throw_block()
    bits, cold_ratio = demon_block(total)
    static_j = static_block(total)
    survivors = verdict_block(bits, static_j, total)

    masses = np.logspace(-3, 0, 200 if not quick else 40)
    energies = 0.5 * masses * CUP_SPEED ** 2 + masses * 9.81 * CUP_LIFT

    fig, ax = plt.subplots(figsize=(7.6, 4.4))
    ax.loglog(masses * 1000, energies, lw=2, label="lifting and throwing it")
    ax.axhline(static_j, ls="--", lw=1.5, color="0.3",
               label=f"a 30 kV static discharge ({static_j * 1e3:.0f} mJ)")
    ax.axhline(KT, ls=":", lw=1.5, color="0.55",
               label="the thermal quantum at 300 K")
    crossing = static_j / (0.5 * CUP_SPEED ** 2 + 9.81 * CUP_LIFT)
    ax.axvline(crossing * 1000, lw=1.0, color="0.7")
    ax.set_xlabel("mass of the object (g)")
    ax.set_ylabel("energy to lift and throw it (J)")
    ax.set_title("What a room's largest ordinary store can actually move")
    ax.legend(fontsize=8, loc="lower right")
    ax.grid(alpha=0.3, which="both")
    savefig(fig, __file__)

    print()
    print(f"[figure] static reaches {crossing * 1000:.1f} g, so a paperclip and not")
    print(f"         a cup; the demon's bill is {bits:.1e} bits, and a one-kelvin")
    print(f"         cold spot is {cold_ratio:.0f} times the throw's whole energy")
    cup_bits, torch_bits, worth = reconciliation_block(total)
    print()
    print(f"[figure] steering the throw means reading {cup_bits:.2e} bits of the room, which is")
    print(f"         {worth:.1e} trials' worth of the only channel capacity this study has measured")
    return total, bits, static_j, cold_ratio, crossing, survivors, torch_bits


if __name__ == "__main__":
    main(quick=quick_flag())
