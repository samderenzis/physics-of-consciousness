"""Level 1 - how far away is the nearest exact copy of a brain, if space is infinite?
Status: [Speculative] (labels as in the README's label table).

Level I of Tegmark's multiverse needs no new physics: an infinite, roughly
uniform universe contains every configuration a finite region can take,
repeated. The toy bounds the number of distinguishable states of a region
by the Bekenstein bound, S <= 2 pi R E / (hbar c ln 2) bits, and by the
holographic bound for a Hubble volume, then puts the nearest copy at
d ~ R * 2^(S/3), the distance at which one region in 2^S is expected to
match. Those are upper bounds; Tegmark's (2003) estimate from the states
actually available at ordinary temperatures is far smaller, about
10^(10^28) m, but every such number is finite. So "the same experience in
more than one place" happens even in a single universe, and the question
section 21 asks (one subject or many copies?) arises before any multiverse.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, HBAR, C, G  # noqa: E402

LP2 = HBAR * G / C**3          # Planck length squared, m^2
R_HUBBLE = 1.37e26             # m, c / H0 for H0 = 67.7 km/s/Mpc


def bekenstein_bits(R, m):
    return 2 * np.pi * R * m * C**2 / (HBAR * C * np.log(2))


def holographic_bits(R):
    return 4 * np.pi * R**2 / (4 * LP2 * np.log(2))


def log10_distance(R, bits):
    """log10 of the distance (m) to the nearest copy: d ~ R * 2^(bits/3)."""
    return np.log10(R) + bits * np.log10(2) / 3


def main(quick=False):
    rows = [
        ("brain (R 0.1 m, 1.4 kg), Bekenstein", 0.1, bekenstein_bits(0.1, 1.4)),
        ("person (R 1 m, 70 kg), Bekenstein", 1.0, bekenstein_bits(1.0, 70.0)),
        ("Hubble volume, holographic", R_HUBBLE, holographic_bits(R_HUBBLE)),
    ]
    print(f"{'region':40s} {'max bits':>10s} {'log10 log10 (distance / m)':>28s}")
    for name, R, bits in rows:
        ld = log10_distance(R, bits)
        print(f"{name:40s} {bits:10.2e} {np.log10(ld):28.1f}")
    print("Tegmark (2003), states available at ordinary temperatures: about 10^(10^28) m for a person")
    print("log10 log10 (distance / m) of the observable universe's radius:", f"{np.log10(np.log10(R_HUBBLE)):.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    names = ["brain", "person", "Hubble vol.", "person (Tegmark)"]
    vals = [np.log10(log10_distance(R, b)) for _, R, b in rows] + [28.0]
    ax.bar(names, vals, color=["C0", "C0", "C0", "C1"])
    ax.axhline(np.log10(np.log10(R_HUBBLE)), color="k", lw=0.8, ls="--")
    ax.text(0, np.log10(np.log10(R_HUBBLE)) + 2, "edge of the observable universe", fontsize=8)
    ax.set(ylabel="log10 log10 (distance to nearest copy / m)",
           title="Copies exist in an infinite universe, absurdly far away")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
