"""Level 1 - What salt water is, and what it is not.

Status: [Speculative] for the leak it is supposed to block; [Established] for
the conductivity and skin-depth arithmetic, which is ordinary electromagnetism.
The folk practice flicks salt water into the corners of a room. This toy asks
what that could physically do, and the answer is sharper than either side of
the argument usually allows.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

MU0 = 4e-7 * np.pi
EPS0 = 8.8541878128e-12
ETA0 = np.sqrt(MU0 / EPS0)        # the impedance of free space, 376.7 ohms
DROPLET_M = 1e-4                  # a flicked droplet's film, 0.1 mm, generous

# Conductivity in siemens per metre, from standard tables.
MEDIA = (
    ("seawater, 3.5 per cent salt", 5.0),
    ("a saturated brine", 20.0),
    ("tap water", 0.05),
    ("distilled water", 5.5e-6),
    ("dried salt crystals", 1e-12),
    ("human tissue at 1 MHz", 0.6),
    ("aluminium foil", 3.5e7),
    ("room air", 2.4e-14),
)

# What a leak could be, and whether a conductor touches it at all.
CHANNELS = (
    ("an electromagnetic field above a megahertz", True,
     "blocked by any decent conductor, including foil, and by a thick enough film"),
    ("a slow magnetic field, far below a kilohertz", False,
     "needs mu-metal; an ordinary sheet of conductor is nearly transparent to it"),
    ("a hidden sector mixing with photons", True,
     "partly blocked, in proportion to the mixing, so weakly"),
    ("gravity or a scalar coupled to mass", False,
     "nothing in a room blocks it, at any thickness"),
    ("a neutrino", False,
     "170 m of seawater barely touches one, so a film does nothing"),
    ("a quantum outcome", False,
     "not a field in the room, so there is nothing for a conductor to act on"),
)


def skin_depth(sigma, f):
    """Depth at which a field in a conductor falls to 1/e."""
    return np.sqrt(2.0 / (2.0 * np.pi * f * MU0 * sigma))


def attenuation_db(thickness, sigma, f):
    """Absorption inside the conductor alone, ignoring both interfaces."""
    return 20.0 * (thickness / skin_depth(sigma, f)) * np.log10(np.e)


def slab_loss_db(thickness, sigma, f):
    """Transmission loss through an unbroken slab in air, interfaces included.

    Absorption is only one of the two terms. A wave meeting a conductor is
    mostly reflected at the first face, because the impedance mismatch is
    enormous, and the standard slab formula carries that term and the internal
    reflections with it. Leaving it out, which this toy did before 25 December
    2026, understates a continuous film by more than fifty times.
    """
    omega = 2.0 * np.pi * f
    gamma = np.sqrt(1j * omega * MU0 * (sigma + 1j * omega * EPS0))
    eta = np.sqrt(1j * omega * MU0 / (sigma + 1j * omega * EPS0))
    r = (eta - ETA0) / (eta + ETA0)
    t12 = 2.0 * eta / (eta + ETA0)
    t23 = 2.0 * ETA0 / (eta + ETA0)
    phase = np.exp(-gamma * thickness)
    t = t12 * t23 * phase / (1.0 - (r ** 2) * phase ** 2)
    return float(-20.0 * np.log10(abs(t)))


def inventory_block():
    """What each substance's conductivity buys it."""
    print("What is actually in the bowl")
    print()
    for label, sigma in MEDIA:
        d = skin_depth(sigma, 1e6)
        print(f"  {label:30s} {sigma:12.3g} S/m   skin depth at 1 MHz {d:12.4g} m")
    print()
    ratio = 5.0 / 0.05
    print(f"  Salt is what makes the difference: seawater conducts {ratio:.0f} times")
    print(f"  better than tap water, so its skin depth is {np.sqrt(ratio):.0f} times shorter.")
    print("  That ratio is the whole physical content of 'salt water, not water'.")
    print()
    print("  What a film does, counted properly. Absorption inside the water is")
    print("  only one of the two terms, and it is the smaller one: most of a wave")
    print("  meeting a conductor is turned back at the surface.")
    film = 0.01
    db = attenuation_db(film, 5.0, 1e6)
    slab = slab_loss_db(film, 5.0, 1e6)
    drop = slab_loss_db(DROPLET_M, 5.0, 1e6)
    print(f"    absorption alone through a {film * 100:.0f} cm film   {db:12.2f} dB")
    print(f"    the whole unbroken slab, interfaces included {slab:8.2f} dB")
    print(f"    so reflection carries {slab - db:.2f} dB of it, {slab / db:.0f} times the absorption")
    print()
    print("  That is the correction this toy needed, and it cuts against the")
    print("  section's old wording: an unbroken sheet of brine is not a feeble")
    print("  shield at a megahertz. It clears a tenfold cut on its own.")
    print()
    print("  What the practice does is still not that, for two reasons it cannot")
    print("  escape, and the second is the one that does the work:")
    print(f"    a {DROPLET_M * 1e3:.1f} mm droplet film gives {drop:.2f} dB, because reflection")
    print("      needs a continuous surface and thinness eats the rest")
    print("    flicked drops cover corners, not walls, and a shield with gaps is")
    print("      not a shield: a field goes round it, as it does through a window")
    print("    dried salt is an insulator, so once the water evaporates the corner")
    print("      stops conducting altogether, and the protection should lapse")
    return ratio, db, slab, drop


def channel_block():
    """Which leaks a conductor could touch at all."""
    print()
    print("What a conductor could and could not block")
    print()
    touched = 0
    for name, blocked, note in CHANNELS:
        mark = "blocks " if blocked else "nothing"
        touched += 1 if blocked else 0
        print(f"  [{mark}] {name}")
        print(f"            {note}")
    print()
    print(f"  A conductor touches {touched} of the {len(CHANNELS)} channels, and the one")
    print("  it touches best is the one nobody proposes: a megahertz-band field.")
    print("  So the practice, read as screening, is aimed at the only channel")
    print("  that no account of hauntings has ever suggested.")
    return touched


def verdict_block(drop):
    """What this leaves of the idea."""
    print()
    print("Where that leaves it")
    print()
    print("  Coverage and continuity decide this, not conductivity, and that is")
    print("  a sharper claim than the one this toy made before: a bucket of brine")
    print("  poured over a wall would screen a megahertz field, and the practice")
    print("  is not that. Three predictions follow that the practice itself would")
    print("  not make:")
    thinner = skin_depth(5.0, 1e6) / skin_depth(3.5e7, 1e6)
    print(f"    1. kitchen foil should work better, being {thinner:,.0f} times thinner")
    print("       than a film of the same absorption, and continuous besides")
    thin = slab_loss_db(DROPLET_M, 5.0, 1e6) / slab_loss_db(DROPLET_M, 0.05, 1e6)
    thick = slab_loss_db(0.01, 5.0, 1e6) / slab_loss_db(0.01, 0.05, 1e6)
    print(f"    2. fresh water should work a little, not zero: a droplet film\n       gives {thin:,.0f} times less than brine and an unbroken 1 cm sheet {thick:.0f} times less")
    print("    3. the protection should lapse when the corner dries")
    print()
    print(f"  Not one of the three has been tested, and a {drop:.2f} dB droplet film")
    print("  is the reason to test them: whatever the practice does, a sprinkle")
    print("  does not screen, so if it works it works by something else, and the")
    print("  something else has its own signature.")
    return 3


def main(quick=False):
    print(toy_title(__file__))
    print()
    ratio, db, slab, drop = inventory_block()
    touched = channel_block()
    predictions = verdict_block(drop)

    freqs = np.logspace(1, 9, 200 if not quick else 40)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    for label, sigma in (("seawater", 5.0), ("tap water", 0.05),
                         ("aluminium foil", 3.5e7)):
        ax.loglog(freqs, skin_depth(sigma, freqs), lw=1.8, label=label)
    ax.axhline(0.01, ls="--", lw=1.4, color="0.35", label="a 1 cm film")
    ax.set_xlabel("frequency (Hz)")
    ax.set_ylabel("skin depth (m)")
    ax.set_title("A film is thin against every band that matters")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, which="both")

    thick = np.logspace(-4, 0, 200 if not quick else 40)
    bx.loglog(thick * 100, [slab_loss_db(t, 5.0, 1e6) for t in thick], lw=1.8,
              label="seawater, interfaces included")
    bx.loglog(thick * 100, attenuation_db(thick, 5.0, 1e6), lw=1.8, ls="--",
              label="seawater, absorption only")
    bx.loglog(thick * 100, attenuation_db(thick, 0.05, 1e6), lw=1.4,
              label="tap water, absorption only")
    bx.axvline(DROPLET_M * 100, ls="-.", lw=1.2, color="0.35",
               label="a flicked droplet film")
    bx.axhline(20.0, ls=":", lw=1.4, color="0.5", label="20 dB, a tenfold cut")
    bx.set_xlabel("thickness of the film (cm)")
    bx.set_ylabel("transmission loss at 1 MHz (dB)")
    bx.set_title("Reflection carries a continuous film, not absorption")
    bx.legend(fontsize=7)
    bx.grid(alpha=0.3, which="both")
    savefig(fig, __file__)

    needed = 20.0 / (20.0 * np.log10(np.e)) * skin_depth(5.0, 1e6)
    print()
    print(f"[figure] on absorption alone a tenfold cut would need {needed * 100:.1f} cm of")
    print(f"         seawater; counted properly an unbroken {0.01 * 100:.0f} cm film already gives")
    print(f"         {slab:.2f} dB, and a sprinkle gives {drop:.2f} dB, which is the figure that")
    print("         bears on the practice")
    return ratio, db, touched, predictions, needed, slab, drop


if __name__ == "__main__":
    main(quick=quick_flag())
