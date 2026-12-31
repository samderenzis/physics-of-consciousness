"""Level 5 - part fundamental, part emergent: does a mind loosen where gravity is strong?
Status: [Proposed here] (labels as in the README's label table).

The idea (this study's author, 26 December 2026): if consciousness is partly
fundamental and partly emergent, is there a point where it becomes more
malleable near black holes or stars, as a gradual change and not a transition?
Four things "strong gravity" can mean, tested against what a mind could feel:
    compactness   phi = G M / (r c^2)
    pull          g   = G M / r^2           (felt only by someone held up)
    tide          k   = 2 G M / r^3         (felt by everyone)
    clock rate    sqrt(1 - 2 phi)           (only ever a comparison of two places)
The equivalence principle says a small system in free fall cannot tell phi or g
from zero, so a mind on its own can only respond to k. What phi does change is
the rate at which two places keep step:
    s = 1 - sqrt(1 - 2 phi).
So the version that survives is about the bond between minds, or parts of one
mind, at different depths. Printed and drawn: the four measures at real places;
where a brain fails; the smooth loss of step s; what a bond with a grip K does
with it, sharp if noiseless and a smooth crossover with noise D, from the
stationary state of dx = (s - K sin x) dt + sqrt(2 D) dW; and the limits
already set by clocks and by people.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, np, plt, quick_flag, savefig  # noqa: E402

M_SUN, R_SUN, AU = 1.98847e30, 6.957e8, 1.495978707e11
K_FAIL = (53.0, 120.0, 187.0)          # 1/s^2, first impairment of nerve tissue, toy 16.2
K_FELT = 9.80665 / 1.8                 # 1/s^2, 1 g across a body, toy 16.2
BODY = 0.15                            # m
PLACES = [                             # name, mass (kg), distance from its centre (m)
    ("Earth's surface", 5.972e24, 6.371e6),
    ("Sun's surface", M_SUN, R_SUN),
    ("white dwarf (0.6 suns, 8,900 km)", 0.6 * M_SUN, 8.9e6),
    ("neutron star (1.4 suns, 12 km)", 1.4 * M_SUN, 1.2e4),
    ("horizon, 10 suns", 10 * M_SUN, None),
    ("horizon, Sgr A*", 4.3e6 * M_SUN, None),
    ("horizon, M87*", 6.5e9 * M_SUN, None),
]
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"


def measures(M, r):
    r = 2 * G * M / C ** 2 if r is None else r
    phi = G * M / (r * C ** 2)
    return phi, G * M / r ** 2, 2 * G * M / r ** 3


def out_of_step(phi):
    return 1 - np.sqrt(np.clip(1 - 2 * phi, 0, None))


def togetherness(s, K, D, modes=60):
    """|<exp(i x)>| for two rhythms a rate s apart held by a grip K with noise D.

    Fourier modes c_n of the stationary density obey
        (D n + i s) c_n + (K/2) (c_{n+1} - c_{n-1}) = 0,  c_0 = 1  (n >= 1).
    """
    if D == 0:
        return 1.0 if s <= K else s / K - np.sqrt((s / K) ** 2 - 1)
    ratio = 0.0
    for n in range(modes, 0, -1):
        ratio = (K / 2) / (D * n + 1j * s + (K / 2) * ratio)
    return abs(ratio)


def min_mass(k):
    """Smallest hole, in suns, whose horizon tide is below k."""
    return C ** 3 / (2 * G * np.sqrt(k)) / M_SUN


def main(quick=False):
    print(f"{'place':34s} {'compactness':>12s} {'pull (g)':>10s} {'tide (1/s^2)':>13s} {'out of step':>12s} {'(L/curvature)^2':>16s}")
    pts = []
    for name, M, r in PLACES:
        phi, g, k = measures(M, r)
        pts.append((name, phi, g, k))
        print(f"{name:34s} {phi:12.3g} {g / 9.80665:10.3g} {k:13.3g} {out_of_step(phi):12.3g} {k * BODY ** 2 / C ** 2:16.2g}")
    print("  The Sun beats Earth on compactness and pull and loses on tide, and the three horizons share one")
    print(f"  compactness while their tides differ {pts[4][3] / pts[6][3]:.0e} times. So 'strong gravity' is not one thing.")

    print("\nWhich of them could make one mind more malleable?")
    print("  compactness: no. Earth already sits deeper in the Sun's well than in its own")
    print(f"    ({G * M_SUN / (AU * C ** 2):.2g} against {pts[0][1]:.2g}), and nobody can feel it, because we fall freely round the Sun.")
    print("  pull: only through the body. Pilots lose consciousness at a few g because blood drains, not because of g itself.")
    print("  tide: yes, and it is the only one a lone mind can meet in free fall. But the brain goes first:")
    k_field = C ** 2 / BODY ** 2
    print(f"    nerves fail at k = {K_FAIL[1]:.0f}; space bends on the scale of a head only at k = {k_field:.1e}, {k_field / K_FAIL[1]:.0e} times more,")
    print(f"    {2 / 3 / np.sqrt(k_field) * 1e9:.2f} ns before the end against {2 / 3 / np.sqrt(K_FAIL[1]) * 1e3:.0f} ms. A gentle dial for a lone mind is never reached alive.")

    print("\nWhere a brain arrives whole")
    lo, mid, hi = (min_mass(k) for k in (K_FAIL[2], K_FAIL[1], K_FAIL[0]))
    print(f"  undamaged at the horizon: hole above {mid:.2g} suns ({lo:.2g} to {hi:.2g} with the spread in tissue stiffness)")
    print(f"  without a tug worth noticing: above {min_mass(K_FELT):.2g} suns; inner ear quiet too: above {min_mass(0.11):.2g} suns")

    print("\nThe version that survives: gravity loosens the bond between places, smoothly")
    phis = np.logspace(-10, np.log10(0.5), 40 if quick else 400)
    for frac in (0.001, 0.01, 0.1, 0.5):
        phi = (1 - (1 - frac) ** 2) / 2
        print(f"  {frac:6.1%} out of step at compactness {phi:.3g}, {1 / phi:.4g} GM/c^2 from the centre")
    K = 0.1
    s = out_of_step(phis)
    sharp = np.array([togetherness(x, K, 0) for x in s])
    soft = np.array([togetherness(x, K, 0.05) for x in s])
    softer = np.array([togetherness(x, K, 0.01) for x in s])
    phi_c = (1 - (1 - K) ** 2) / 2
    print(f"  with a grip of {K:.0%} (illustrative) a noiseless bond lets go at one place, compactness {phi_c:.3f};")
    dl = np.log10(phis)
    for lab, y in (("noise 0.01", softer), ("noise 0.05", soft)):
        n0 = y[0]
        w = dl[np.argmin(abs(y - 0.1 * n0))] - dl[np.argmin(abs(y - 0.9 * n0))]
        print(f"    with {lab} it fades over a factor of {10 ** w:.1f} in compactness, with no special place in it")
    print("  Gravity supplies the smooth part. Whether a mind changes gradually or snaps is set by the bond, not the hole.")

    print("\nWhat already limits a response to compactness")
    ecc = 2 * 0.0167 * G * M_SUN / (AU * C ** 2)
    print(f"  clocks: atoms do not change with depth to {2.2e-7 + 2 * 2.5e-7:.1e} of the potential change (Ashby et al. 2018, two sigma)")
    print(f"  people: the Sun's potential here swings {ecc:.2g} every year. A yearly change under 1 % in how anyone thinks")
    print(f"  limits a direct response only to {0.01 / ecc:.0e} times that swing. Space station against ground: {0.01 / 4.2e-11:.0e}.")
    print("  So daily life excludes almost nothing here. The clock result and free fall do the excluding, not experience.")

    fig, ax = plt.subplots(1, 3, figsize=(16.6, 4.9))
    a = ax[0]
    a.axhspan(K_FAIL[0], 1e12, color="0.9", lw=0)
    a.text(3e-10, 1.5e9, "tide kills the brain", fontsize=9)
    offs = {0: (3, 0.02, "left"), 1: (3, 0.02, "left"), 2: (1.6, 6, "center"), 3: (0.6, 1, "right"),
            4: (0.6, 0.25, "right"), 5: (0.6, 1, "right"), 6: (0.6, 1, "right")}
    for i, (name, phi, _, k) in enumerate(pts):
        a.loglog([phi], [k], "o", color=ORANGE if i > 3 else BLUE, ms=9)
        fx, fy, ha = offs[i]
        a.text(phi * fx if i > 2 else phi, k * (fy if i in (3, 4, 5, 6) else (0.12 if i != 2 else 0.12)), name,
               fontsize=8, ha=ha if i > 2 else "center", va="center")
    a.set(xlim=(1e-11, 2), ylim=(1e-12, 1e11), xlabel="compactness GM / rc²", ylabel="tide k (per second squared)",
          title="Deep is not the same as harsh")
    b = ax[1]
    b.semilogx(phis, 1 - s, color=BLUE, lw=2.5)
    b.fill_between(phis, 1 - s, 1, color=BLUE, alpha=0.08, lw=0)
    for i, short, dx, ha in ((0, "Earth", 1, "center"), (1, "Sun", 1, "center"), (2, "white\ndwarf", 1, "center"), (3, "neutron\nstar", 0.7, "right"), (4, "horizon", 0.75, "right")):
        phi = pts[i][1]
        y = 1 - out_of_step(phi)
        b.plot([phi], [y], "o", color=ORANGE, ms=9, clip_on=False)
        b.text(phi * dx, y - (0.07 if i < 3 else 0.0) - (0.0 if i < 4 else -0.02), short, fontsize=8, ha=ha, va="top" if i < 3 else "center")
    b.set(xlabel="compactness GM / rc²", ylabel="how well two places keep step", ylim=(0, 1.05), xlim=(1e-10, 1),
          title="Gravity loosens the bond smoothly")
    d = ax[2]
    m = phis > 1e-3
    d.semilogx(phis[m], sharp[m], color=ORANGE, lw=2, label="quiet bond: lets go at one place (a transition)")
    d.semilogx(phis[m], softer[m], color=AQUA, lw=2, label="some noise")
    d.semilogx(phis[m], soft[m], color=BLUE, lw=2, label="noisy bond: fades (a gradual change)")
    d.set(xlabel="compactness GM / rc²", ylabel="togetherness of the two halves", ylim=(0, 1.42), xlim=(1e-3, 0.6),
          title="Snap or fade is up to the mind, not the hole")
    d.legend(fontsize=8, frameon=False, loc="upper right")
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
