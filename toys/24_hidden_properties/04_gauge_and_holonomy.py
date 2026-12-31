"""Level 4 - two kinds of "extra" description: pure redundancy and a real hidden property.
Status: [Established] (labels as in the README's label table).

Physics has extra variables of two kinds. Gauge freedom is redundancy: the
electromagnetic potential can be changed by a gradient everywhere without
changing anything measurable, so its local value is not a property of the
world at all. But some features of the potential are real even where no
field acts: the Aharonov-Bohm phase. Electrons passing on either side of a
thin solenoid feel no magnetic field, yet their interference pattern shifts
by the enclosed flux, phase = e Phi / hbar. The property is real, hidden
from every local measurement, and shows only around a closed loop.

The toy puts a random U(1) gauge field on the links of a square lattice,
applies a random gauge transformation, and checks that every link changes
while every plaquette (smallest loop) and every larger loop is unchanged.
It then computes the two-slit pattern with and without enclosed flux and the
fringe shift, read from the computed pattern, in units of the fringe
spacing: it equals the enclosed flux in units of h/e (a full quantum shifts
by one whole fringe, which looks the same as none).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, savefig, quick_flag, rng, HBAR, QE  # noqa: E402

FLUX_QUANTUM = 2 * np.pi * HBAR / QE   # h / e


def plaquettes(ax_, ay_):
    """Phase around each unit square: ax(x,y) + ay(x+1,y) - ax(x,y+1) - ay(x,y)."""
    return (ax_ + np.roll(ay_, -1, 0) - np.roll(ax_, -1, 1) - ay_) % (2 * np.pi)


def gauge(ax_, ay_, chi):
    return ((ax_ + np.roll(chi, -1, 0) - chi) % (2 * np.pi),
            (ay_ + np.roll(chi, -1, 1) - chi) % (2 * np.pi))


def loop_phase(ax_, ay_, x0, y0, w):
    s = ax_[x0:x0 + w, y0].sum() + ay_[x0 + w, y0:y0 + w].sum()
    s -= ax_[x0:x0 + w, y0 + w].sum() + ay_[x0, y0:y0 + w].sum()
    return s % (2 * np.pi)


def two_slit(theta, flux, d=1e-6, lam=5e-11):
    k = 2 * np.pi / lam
    dphi = k * d * np.sin(theta) + QE * flux / HBAR
    return np.cos(dphi / 2) ** 2


def main(quick=False):
    g = rng(2404)
    n = 16 if quick else 32
    ax_ = g.uniform(0, 2 * np.pi, (n, n))
    ay_ = g.uniform(0, 2 * np.pi, (n, n))
    chi = g.uniform(0, 2 * np.pi, (n, n))
    bx, by = gauge(ax_, ay_, chi)

    def circ(a, b):
        return np.abs(np.angle(np.exp(1j * (a - b))))
    changed = np.mean(circ(ax_, bx) > 1e-9)
    dp = circ(plaquettes(ax_, ay_), plaquettes(bx, by)).max()
    dl = circ(loop_phase(ax_, ay_, 2, 3, n // 2), loop_phase(bx, by, 2, 3, n // 2))
    print(f"Random gauge change on a {n}x{n} lattice: {100 * changed:.0f} % of link values change;")
    print(f"  largest change of any plaquette phase: {left_over(dp)}; of a {n // 2}x{n // 2} loop: {left_over(dl)}")
    lam, d = 5e-11, 1e-6
    spacing = lam / d
    for frac in (0.0, 0.25, 0.5, 1.0):
        flux = frac * FLUX_QUANTUM
        th = np.linspace(-5 * spacing, 5 * spacing, 4001)[:-1]
        pattern = two_slit(th, flux, d, lam)
        # fringe position from the phase of the pattern's first Fourier component
        comp = np.sum(pattern * np.exp(-1j * 2 * np.pi * d * np.sin(th) / lam))
        shift = round((np.angle(comp) / (2 * np.pi)) % 1.0, 6) % 1.0
        print(f"  enclosed flux {frac:4.2f} h/e: pattern shifted by {shift:.2f} of a fringe "
              f"({shift * spacing * 1e6:.1f} microradians), field on the paths = 0")

    fig, ax = plt.subplots(figsize=(6, 3.6))
    th = np.linspace(-3 * spacing, 3 * spacing, 600)
    for frac in (0.0, 0.25, 0.5):
        ax.plot(th * 1e6, two_slit(th, frac * FLUX_QUANTUM, d, lam), label=f"flux {frac} h/e")
    ax.set(xlabel="angle (microradians)", ylabel="intensity",
           title="Aharonov-Bohm: hidden flux, visible fringes")
    ax.legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
