"""Level 3 - the redundant record: why coarse facts are public and fine ones are not.
Status: [Established] for the optics and for quantum Darwinism,
[Derived here] for the redundancy budget and the room's light lifetime.

Toy 32.2 showed the fine record scrambling in nanoseconds. Something must
survive, because people do agree about what happened. Quantum Darwinism says
what: the environment holds many redundant copies of a few coarse facts, and
any observer reading a small fragment learns the same thing (Zurek 2009). That
is why a fact is a fact, and it is also the ceiling on what a record can tell.

This toy counts the copies and then watches them go.

Counting them. An object of cross-section sigma in a room lit with power P
scatters, per second,

    N = P sigma / (4 pi r^2 E_photon)

photons, each one carrying where the object is. Any of them, reaching any
observer, carries the same coarse fact. That number is the redundancy.

Watching them go. In a room of volume V and surface S, light travels a mean
4V/S between surfaces, so a bounce takes 4V/(S c), and a fraction (1 - a) of
the energy survives each bounce for absorptivity a. The light field therefore
decays with time constant

    tau_light = -4V / (S c ln(1 - a)).

For an ordinary room that is about ten nanoseconds, the same scale as the gas
scrambling. So within a few tens of nanoseconds of an event in a closed room,
the only record left is what matter absorbed and kept: a photograph, an
instrument, a memory, a chemical change. Everything else has become heat,
which toy 32.2 counts in bits and finds unreadable.

This is the quantitative form of the section's central distinction. A claim of
witnessing can be fed by the coarse record, which is public, redundant and
lasting, or it must reach the fine record, which is neither.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C  # noqa: E402

E_PHOTON = 2.0 * 1.602177e-19   # joule, a 2 eV visible photon
P_ROOM = 100.0          # watt of visible light
R_LAMP = 1.0            # metre from lamp to object
SIGMA = 0.01            # square metre, the face of a small object
ROOM = (3.0, 4.0, 2.5)  # metre, a room
ALBEDO = 0.5            # fraction of light a wall returns
PHOTONS_TO_LOCALISE = 100   # how many photons an observer needs for a coarse fact


def scattered_per_second(P=P_ROOM, sigma=SIGMA, r=R_LAMP):
    """Photons per second leaving an object, each carrying where it is."""
    return P * sigma / (4.0 * np.pi * r ** 2 * E_PHOTON)


def room_geometry(dims=ROOM):
    x, y, z = dims
    V = x * y * z
    S = 2.0 * (x * y + y * z + z * x)
    return V, S


def light_lifetime(dims=ROOM, albedo=ALBEDO):
    """Time constant of the light field in a room. Units: second."""
    V, S = room_geometry(dims)
    bounce = 4.0 * V / (S * C)
    return -bounce / np.log(albedo), bounce


def main(quick=False):
    N = scattered_per_second()
    V, S = room_geometry()
    tau, bounce = light_lifetime()

    print("How many copies of a coarse fact the room makes")
    print(f"  light in the room                        {P_ROOM:.0f} W")
    print(f"  face of the object                       {SIGMA:.2f} m^2 at {R_LAMP:.0f} m")
    print(f"  photons leaving it each second           {N:.2e}")
    print(f"  observers it could independently reach   {N / PHOTONS_TO_LOCALISE:.2e} per second")
    print(f"  at {PHOTONS_TO_LOCALISE} photons each, which is why the fact is public")
    assert N > 1e15, "a lit room should make a vast number of copies"

    print("\nHow long those copies last in a closed room")
    print(f"  room                                     {ROOM[0]:.0f} x {ROOM[1]:.0f}"
          f" x {ROOM[2]:.1f} m, V = {V:.0f} m^3, S = {S:.0f} m^2")
    print(f"  mean free path between surfaces  4V/S    {4 * V / S:.2f} m")
    print(f"  time for one bounce                      {bounce * 1e9:.1f} ns")
    print(f"  wall albedo                              {ALBEDO:.2f}")
    print(f"  time constant of the light field         {tau * 1e9:.1f} ns")
    for factor, label in [(np.e, "to 1/e"), (1e3, "to a thousandth"),
                          (1e6, "to a millionth")]:
        t = tau * np.log(factor)
        print(f"    {label:18s}                   {t * 1e9:.0f} ns")

    print("\nThe three clocks of a record in a room, all within a factor of ten:")
    print(f"  fine microstate scrambles (toy 32.2)     6.5 ns")
    print(f"  light field falls to 1/e                 {tau * 1e9:.1f} ns")
    print(f"  light field falls to a millionth         {tau * np.log(1e6) * 1e9:.0f} ns")
    print("  light of any Earth scene has left Earth  43 ms (section 18)")
    print("\nSo a closed room forgets optically and mechanically on the same nanosecond")
    print("scale. After that the record is only what matter kept on purpose or by")
    print("accident, and the amount it kept is the ceiling on what any channel reading")
    print("the record can deliver.")

    print("\nWhat this does and does not show. It does not show that records are poor:")
    print("a photograph is a superb record, and so is a memory. It shows that the record")
    print("is a sample, chosen by what absorbed the light, and not the scene. A claim to")
    print("witness a past event therefore faces a fork, which is the section's point and")
    print("toy 32.5's design: either the report stays inside what the surviving record")
    print("holds, in which case no new physics is needed and none is shown, or it goes")
    print("beyond it, in which case the channel reaches the fine record that these three")
    print("clocks say is gone.")

    print("\nFalsifier. If a sealed-record trial returns detail that is demonstrably absent")
    print("from every surviving record, with the record inventory fixed in advance, the")
    print("fork closes on the second branch and this arithmetic says what has to be")
    print("explained: a channel that reads correlations among 10^26 molecules.")

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    albedos = np.linspace(0.05, 0.95, 80)
    taus = np.array([light_lifetime(albedo=a)[0] for a in albedos])
    ax.plot(albedos, taus * 1e9, 'k-', lw=1.5)
    ax.axvline(ALBEDO, color="tab:blue", ls=":", lw=1, label=f"albedo {ALBEDO:.2f}")
    ax.axhline(6.5, color="tab:red", ls="--", lw=1, label="gas scrambling, 6.5 ns")
    ax.set_xlabel("wall albedo")
    ax.set_ylabel("light-field time constant (ns)")
    ax.set_title("Even a bright room forgets in tens of nanoseconds")
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.3)

    ts = np.linspace(0, 200e-9, 300)
    bx.semilogy(ts * 1e9, np.exp(-ts / tau), 'k-', lw=1.5, label="light left in the room")
    bx.axvline(6.5, color="tab:red", ls="--", lw=1, label="gas scrambling")
    bx.set_xlabel("time after the event (ns)")
    bx.set_ylabel("fraction of the light still there")
    bx.set_ylim(1e-9, 2)
    bx.set_title("The optical record of a closed room")
    bx.legend(fontsize=8)
    bx.grid(True, which="both", alpha=0.3)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
