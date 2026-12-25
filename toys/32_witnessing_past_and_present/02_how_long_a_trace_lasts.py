"""Level 2 - how long the fine record of an event stays readable from the present.
Status: [Established] for the gas numbers and the no-hiding theorem,
[Derived here] for the collision count and the bit budget.

Unitary physics does not destroy information. Braunstein & Pati (2007) proved
that information missing from a system is not hidden in its correlations with
the rest: it is in the rest, and in principle recoverable. So the past is in
the present state. This toy asks what recovering it would take, for the
ordinary case of an event in a room.

Two numbers do the work.

First, how fast the microscopic record scrambles. For hard spheres a sideways
error of size delta at one collision tilts the outgoing path by about delta/d,
where d is the molecular diameter, and over the next free flight of length
l that tilt becomes a sideways error of l/d times delta. So each collision
multiplies the error by

    A = l / d,

and an error of relative size eps0 reaches order one after

    n = ln(1 / eps0) / ln(A)

collisions. Taking the smallest perturbation anyone would call physical, the
gravitational pull of one electron at the edge of the observable universe,
gives eps0, and n comes out near 60. At air's collision rate that is a few
nanoseconds.

What that perturbation is took a correction on 25 December 2026. The toy used
the electron's acceleration itself, which is wrong in a way that flatters the
argument: a source that far away pulls every molecule in the room almost
equally, and a common acceleration moves the gas as one body without
disturbing any collision. What scrambles a collision is the *difference* in
pull across the gap the molecules travel, the tidal term

    a_tidal = 2 G m l / R^3,

which is smaller than the common pull by 2l/R, about 3e-34. Fifteen more
collisions cover that, because the amplification is exponential, so the clock
moves from 6.5 ns to about 8.6 ns and the conclusion is untouched. The lesson
is the one the audit kept finding: an error that makes the case look stronger
is the one to look for first.

Second, how big the record is. An event that dumps heat Q into surroundings at
temperature T raises their entropy by Q/T, which in bits is

    bits = Q / (T k_B ln 2).

That is a ceiling on the number of yes-or-no facts the environment could hold
about the event, by Landauer's own exchange rate, and not the number it does
hold: entropy counts microstates consistent with a macrostate, while what a
reader would need is the mutual information between the event and the room,
which this toy does not compute. The two numbers together say the ceiling is
enormous and that whatever is under it is spread across many-body correlations
within nanoseconds.

What survives instead is the coarse fact, held in many redundant copies, which
is what quantum Darwinism describes and why witnesses agree (section 18). The
prediction that follows is in the section: a claim of witnessing should get
coarse facts right and fine detail wrong, unless the channel reads a microstate
that stopped being readable a few nanoseconds after the event.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, KB  # noqa: E402

G = 6.67430e-11          # m^3 kg^-1 s^-2, CODATA
M_ELECTRON = 9.1093837e-31   # kg, CODATA
R_UNIVERSE = 4.40e26     # m, comoving radius of the observable universe (about 46.5 Gly)
D_N2 = 3.70e-10          # m, kinetic diameter of nitrogen (quoted 3.64 to 3.75)
M_N2 = 28.0134 * 1.66054e-27   # kg
P_ATM = 101325.0         # Pa
T_ROOM = 298.0           # K
L_TEXTBOOK = 68e-9       # m, mean free path of air at 25 C and 1 atm, textbook value
ROOM_VOLUME = 30.0       # m^3
CANDLE_POWER = 10.0      # W radiated by a candle flame
CANDLE_SECONDS = 1.0


def mean_free_path(T=T_ROOM, P=P_ATM, d=D_N2):
    """l = kT / (sqrt(2) pi d^2 P). Units: metre."""
    return KB * T / (np.sqrt(2.0) * np.pi * d ** 2 * P)


def mean_speed(T=T_ROOM, m=M_N2):
    """Maxwell-Boltzmann mean speed, sqrt(8kT/pi m). Units: metre per second."""
    return np.sqrt(8.0 * KB * T / (np.pi * m))


def electron_pull(R=R_UNIVERSE):
    """Gravitational acceleration from one electron at distance R. Units: m/s^2.

    This is the common pull on the whole room, which scrambles nothing: it is
    kept only to show how much smaller the tidal term below is.
    """
    return G * M_ELECTRON / R ** 2


def electron_tide(separation, R=R_UNIVERSE):
    """Difference in that pull across a separation. Units: m/s^2.

    The leading term of G m / (R - s)^2 - G m / R^2 is 2 G m s / R^3, and this
    is the quantity that disturbs a collision, because a uniform acceleration
    does not.
    """
    return 2.0 * G * M_ELECTRON * separation / R ** 3


def collisions_to_forget(eps0, amplification):
    """How many collisions turn a relative error eps0 into one of order unity."""
    return np.log(1.0 / eps0) / np.log(amplification)


def bits_of_record(Q, T):
    """Entropy Q/T expressed as bits, by Landauer's exchange rate."""
    return Q / (T * KB * np.log(2.0))


def main(quick=False):
    l_derived = mean_free_path()
    v = mean_speed()
    tau = l_derived / v
    print("The gas, from first principles")
    print(f"  mean free path   l = kT / (sqrt(2) pi d^2 P) = {l_derived * 1e9:.1f} nm")
    print(f"  textbook value for air at 25 C, 1 atm        {L_TEXTBOOK * 1e9:.0f} nm")
    print(f"  mean speed       v = sqrt(8kT/pi m)          {v:.0f} m/s")
    print(f"  time between collisions  tau = l / v         {tau * 1e12:.1f} ps")
    assert abs(l_derived - L_TEXTBOOK) / L_TEXTBOOK < 0.05, \
        "the derived mean free path must agree with the textbook value"

    A = l_derived / D_N2
    a_common = electron_pull()
    a = electron_tide(l_derived)
    dx = 0.5 * a * tau ** 2
    eps0 = dx / D_N2
    n = collisions_to_forget(eps0, A)
    n_common = collisions_to_forget(0.5 * a_common * tau ** 2 / D_N2, A)
    print("\nHow fast the fine record scrambles")
    print(f"  amplification per collision  A = l / d       {A:.0f}")
    print(f"  common pull of one electron at {R_UNIVERSE:.2e} m {a_common:.2e} m/s^2")
    print(f"  the tidal part of it across one free path     {a:.2e} m/s^2")
    print(f"  smaller by 2 l / R                            {2 * l_derived / R_UNIVERSE:.1e}")
    print(f"  tidal displacement in one collision time      {dx:.2e} m")
    print(f"  as a fraction of a molecular diameter         {eps0:.2e}")
    print(f"  collisions until that fraction reaches one    {n:.0f}")
    print(f"  which takes                                   {n * tau * 1e9:.1f} ns")
    print(f"  (the common pull, which scrambles nothing, would give {n_common:.0f}")
    print(f"   collisions and {n_common * tau * 1e9:.1f} ns: this toy used it until 25 December 2026)")
    assert 45 < n < 80, "the collision count should land near sixty"
    back = eps0 * A ** n
    assert abs(np.log10(back)) < 0.1, "the amplified error must come out of order one"
    print(f"  checking: {eps0:.2e} times {A:.0f}^{n:.0f} = {back:.3f}, of order one as required")

    print("\nWhat that means. To predict or retrodict the microstate of the air in a room")
    print(f"past about {n * tau * 1e9:.0f} nanoseconds, one would need the position of every electron")
    print("in the observable universe. The information is not gone: by the no-hiding")
    print("theorem it is in the rest of the state. It is in correlations among every")
    print("molecule that has since collided, which is a different thing from being")
    print("readable.")

    nmol = P_ATM * ROOM_VOLUME / (KB * T_ROOM)
    print(f"\n  molecules in a {ROOM_VOLUME:.0f} m^3 room, from PV = NkT      {nmol:.2e}")
    print("  so the number of parties to the correlation is of that order")

    Q = CANDLE_POWER * CANDLE_SECONDS
    bits = bits_of_record(Q, T_ROOM)
    print(f"\nHow big the record could be at most")
    print(f"  one second of a {CANDLE_POWER:.0f} W candle flame delivers       {Q:.0f} J")
    print(f"  entropy to a {T_ROOM:.0f} K environment                  {Q / T_ROOM:.4f} J/K")
    print(f"  the same in bits                               {bits:.2e}")
    print("  a visual scene a person could report is about   10^6 to 10^7 bits")
    print(f"  so the room's entropy is about {bits / 1e7:.0e} times the report's size.")
    print("  What that is NOT, and this toy said otherwise until 25 December 2026, is")
    print("  the number of facts the room holds about the candle. Thermodynamic")
    print("  entropy counts the microstates consistent with the room's macrostate; the")
    print("  information about the candle is the mutual information between candle and")
    print("  room, and nothing here computes it. The entropy is a ceiling on that")
    print("  number and no more, which is still worth having, because the ceiling is")
    print("  enormous and the access problem is what actually binds.")

    print("\nThe two kinds of record, side by side:")
    print(f"  fine microstate of the air in the room      unreadable after"
          f" {n * tau * 1e9:.1f} ns")
    print("  coarse fact that the candle was lit        lasts as long as its carrier")
    print("  How long that is this calculation does not say: it is set by the soot, the")
    print("  spent wax, a photograph or a memory, each with its own decay, and not by the")
    print("  gas. What the gas sets is the moment the fine detail stops being readable,")
    print("  and that is the only time scale derived here.")

    print("\nFalsifier for the section's use of this. If a claim of witnessing a past")
    print("event delivers fine detail that no surviving coarse record preserves, and does")
    print("so under the sealed-record design of toy 32.5, then the channel reads something")
    print("other than the redundant record, and this calculation says what it would have")
    print("to reach: the many-body correlations of every molecule in the room.")

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    ks = np.arange(0, 70)
    ax.semilogy(ks, eps0 * A ** ks, 'k-', lw=1.5)
    ax.axhline(1.0, color="tab:red", ls="--", lw=1, label="error of order one")
    ax.axvline(n, color="tab:blue", ls=":", lw=1, label=f"{n:.0f} collisions")
    ax.set_xlabel("collisions since the event")
    ax.set_ylabel("relative error in the path")
    ax.set_title("One distant electron, amplified")
    ax.legend(fontsize=8)
    ax.grid(True, which="both", alpha=0.3)

    powers = np.logspace(-1, 3, 60)
    bx.loglog(powers, bits_of_record(powers * 1.0, T_ROOM), 'k-', lw=1.5)
    bx.axhspan(1e6, 1e7, color="tab:orange", alpha=0.3, label="bits in a reportable scene")
    bx.set_xlabel("power of the event (W, for one second)")
    bx.set_ylabel("entropy added, in bits: a ceiling on the record")
    bx.set_title("The ceiling is vastly larger than the report")
    bx.legend(fontsize=8)
    bx.grid(True, which="both", alpha=0.3)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
