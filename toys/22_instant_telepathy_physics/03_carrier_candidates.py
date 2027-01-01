"""Level 3 - one candidate, an ordinary carrier at some frequency: what it would imply.
Status: [Speculative] (labels as in the README's label table).

One description reported for telepathy is "a frequency someone taps into".
The mechanism is unknown, so this toy takes that reading literally, as one
candidate among several in section 22, and asks what any ordinary carrier
would bring with it at five frequencies: the alpha and gamma rhythms, a
radio band, microwaves and visible light.

For each it prints the wavelength; the delay over three distances (a carrier
cannot be instant); the power radiated by a typical cortical current dipole
of 10 nA m (MEG source strength), P = mu0 w^2 Q^2 / (12 pi c), against the
thermal noise k_B T B in the carrier's own bandwidth B = f; the skin depth in
copper, delta = sqrt(2 / (w mu0 sigma)), which says whether a Faraday cage
would block it; and the most a channel of that bandwidth could carry at a
signal-to-noise ratio of one, C = B bits/s. At brain rhythms the radiated
power is about nine orders of magnitude below thermal noise at the source,
and a thin copper cage does not block 10 Hz magnetic fields, so "shielding
stops it" is not a test of a literal brain-rhythm carrier either.

A second block takes the distance-independence assumption on its own and
asks whether a field of the ordinary kind could satisfy it. Ordinary means
four things: local, free (quadratic in the field, with two derivatives), still,
and spreading through open space in 3+1 dimensions. Such a field
has the Yukawa Green's function, so a static source of finite size gives
V(r) = (g^2/4 pi) exp(-m r) / r for mass m, and the massless limit is the
most slowly falling case there is. The toy shows that the ratio between
1 m and 10,000 km is at best 1e-7 in potential and 1e-14 in intensity, for
every mass and every coupling, and that holding the received intensity
fixed across that range would need 1e14 times the emitted power, which for
a 20 W brain is 2e15 W. Distance independence therefore rules out every
mediator of that kind, not merely the electromagnetic one, and it
does so without any appeal to shielding or to the strength of the coupling.
It doesn't rule out a field that breaks one of the four conditions, and a third
block shows what that does. Until version 1.17.1 this page said "every local field".

The other carriers and the receiving end are in toy 22.4, what the published bounds
leave is in toy 22.5, and what a shield removes is in toy 62.3.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C, KB  # noqa: E402
from _carriers import (BANDS, G_NEWTON, MU0, P_BRAIN, T_BODY, bit_cost,  # noqa: E402
                       compton_range, skin_depth)

Q = 1e-8                  # A m, cortical current dipole
DIST = {"10 m": 10.0, "Earth antipodes": 1.2742e7, "Mars": 2.25e11}
R_NEAR, R_FAR = 1.0, 1.2742e7   # m, a room and the Earth's diameter
MEDIATORS = [("photon (electromagnetism)", 0.0), ("W boson (weak)", 80.3692e9),
             ("Z boson (weak)", 91.1880e9), ("pion (residual strong)", 0.13957e9)]


def radiated_power(f, q=Q):
    w = 2 * np.pi * f
    return MU0 * w**2 * q**2 / (12 * np.pi * C)


def yukawa(r, m_inv):
    """Static potential of a local field in 3+1 D, up to the coupling.

    m_inv is the field's Compton wavelength 1/m in metres; None means massless.
    This is the Green's function of (nabla^2 - m^2), so it is what any local
    quadratic Lagrangian with two derivatives gives, whatever the coupling strength.
    """
    return np.exp(0.0 if m_inv is None else -r / m_inv) / r


def falloff_block():
    print("Can any local field be distance independent? Ratio of the static potential at "
          f"{R_FAR / 1e3:.0f} km to its value at {R_NEAR:.0f} m:")
    ranges = [("massless (infinite range)", None), ("Compton wavelength 1e9 m", 1e9),
              ("Compton wavelength 1e7 m", 1e7), ("Compton wavelength 1e3 m", 1e3)]
    best = 0.0
    for name, m_inv in ranges:
        ratio = yukawa(R_FAR, m_inv) / yukawa(R_NEAR, m_inv)
        best = max(best, ratio)
        print(f"  {name:28s} {ratio:11.3e}   (intensity ratio {ratio ** 2:.3e})")
    assert best == yukawa(R_FAR, None) / yukawa(R_NEAR, None), \
        "the massless case must be the slowest fall-off available"
    assert abs(best - R_NEAR / R_FAR) < 1e-12, "the massless case is exactly 1/r"
    print(f"The best any mass can do is {best:.3e}, which is 1/r. No coupling strength changes a "
          f"ratio, so no free, still field that spreads through open space is distance independent.")
    need = (R_FAR / R_NEAR) ** 2
    print(f"To hold the received intensity fixed from {R_NEAR:.0f} m out to {R_FAR / 1e3:.0f} km, the "
          f"emitted power has to rise by {need:.2e}. From a {P_BRAIN:.0f} W brain that is "
          f"{need * P_BRAIN:.2e} W, so energy conservation alone (F3) excludes a carrier at that "
          f"range before shielding or noise is considered.")
    print("Only a mechanism in which nothing propagates through space is left, which is what makes "
          "separation the sharpest experimental handle on the hypothesis: a field mediator predicts "
          f"{need:.0e} times less signal power across the Earth than across a room, and a shared mode "
          "predicts exactly none.")
    return best, need


def exceptions_block():
    """Local fields that break one condition, and how their force changes from 1 m to the far side of the Earth."""
    ratio = R_FAR / R_NEAR
    print("\nwhat the argument needs: the same span, for local fields that break one of its conditions")
    for name, force in (("free, in open space (the case above)", ratio ** -2.0),
                        ("held in a sheet, two dimensions", ratio ** -1.0),
                        ("held in a tube or along a wire", ratio ** 0.0),
                        ("acts on itself, as the strong force does between quarks", ratio ** 0.0),
                        ("ruled by four derivatives and not two", ratio ** 0.0)):
        print(f"  {name:56s} force falls to {force:.1e} of itself")
    print("so a field needn't fade if something guides it or if it pulls on itself. Nobody has found either")
    print("between two heads, and a guide could be cut. That is a gap in evidence and not a theorem")


def force_block():
    print("\nwhat the known forces could reach, from their carriers' masses alone")
    print(f"{'carrier':30s} {'rest energy':>14s} {'range':>14s}")
    for name, m in MEDIATORS:
        r = compton_range(m)
        shown = "unlimited" if np.isinf(r) else f"{r:.3g} m"
        print(f"{name:30s} {m / 1e9:11.4f} GeV {shown:>14s}")
    assert compton_range(80.3692e9) < 1e-17, "the weak force cannot reach beyond a nucleus"
    print("only electromagnetism and gravity reach past a nucleus at all, and both fall off")
    dm, g_earth = 1.0e-3, 9.80665
    for label, r in (("1 m", 1.0), ("Earth antipodes", 1.2742e7)):
        a = G_NEWTON * dm / r ** 2
        print(f"shifting 1 g of fluid inside a head changes the gravitational pull at {label} by "
              f"{a:.3e} m/s^2,")
        print(f"which is {a / g_earth:.3e} of the receiver's own weight")
    assert G_NEWTON * dm / 1.0 ** 2 / g_earth < 1e-14, "a gram at a metre is far below any body's own weight"
    print("gravity is the only force besides electromagnetism that reaches, and a receiver would have to")
    print("resolve that fraction of its own weight to read it, which no tissue does")
    print("\nextra dimensions make the fall-off steeper, not flatter")
    print(f"{'extra dimensions':20s} {'short-range potential':>24s} {'ratio, 1 m to 12,742 km':>26s}")
    for n_extra in range(0, 4):
        power = 1 + n_extra
        ratio = (1.0 / 1.2742e7) ** power
        print(f"{n_extra:17d}   {'1/r^' + str(power):>22s} {ratio:26.3e}")
    print("so a force leaking into a bulk is worse for distance independence than one that does not")
    print("(section 23 for the dimensions themselves)")


def landauer_block():
    cost = bit_cost()
    ceiling = P_BRAIN / cost
    print(f"\nerasing one bit at body temperature costs {cost:.3e} J, so a 20 W brain could in principle")
    print(f"clear {ceiling:.3e} bits per second, against the 0.0178 bits per trial section 13 reports.")
    print("energy is not what rules the hypothesis out; the fall-off and the causal structure are")
    assert ceiling > 1e20, "the thermodynamic ceiling should be enormous next to the reported effect"


def main(quick=False):
    print(f"{'carrier':16s} {'wavelength':>11s} {'P_rad/noise':>12s} {'Cu skin depth':>14s} {'max bit/s':>10s} "
          + " ".join(f"{'delay ' + k:>20s}" for k in DIST))
    snr = []
    for name, f in BANDS.items():
        lam = C / f
        ratio = radiated_power(f) / (KB * T_BODY * f)
        snr.append(ratio)
        d = skin_depth(f)
        delays = " ".join(f"{L / C:20.3g}" for L in DIST.values())
        print(f"{name:16s} {lam:11.3g} {ratio:12.2e} {d:14.3g} {f:10.3g} {delays}")
    falloff_block()
    exceptions_block()
    force_block()
    landauer_block()
    print("Same dipole at 40 Hz radiates", f"{radiated_power(40):.2e} W; thermal noise in 40 Hz is {KB * T_BODY * 40:.2e} W")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    fs = np.logspace(0, 15, 300)
    ax.loglog(fs, radiated_power(fs) / (KB * T_BODY * fs), label="dipole power / thermal noise")
    ax.loglog(fs, skin_depth(fs), label="copper skin depth (m)")
    ax.axhline(1, color="k", lw=0.6, ls="--")
    for name, f in BANDS.items():
        ax.axvline(f, color="grey", lw=0.4)
    ax.set(xlabel="carrier frequency (Hz)", title="A literal carrier: weak, delayed, shieldable only at high f")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
