"""Level 4 - can gravity entangle two masses? The BMV proposal, checked against the paper.
Status: [Speculative] (labels as in the README's label table).

Bose et al. (2017, arXiv:1707.06050) and Marletto & Vedral (2017) proposed
putting two microdiamonds each in a superposition of two places dx apart,
with the two traps d apart, and letting them fall side by side for a time
tau. Each of the four branch pairs sits at its own separation and picks up
a phase G m1 m2 tau / (hbar r) from Newtonian gravity at that separation r.
The paper's own quantities, in its notation, are the two phases measured
against the common one:

    dphi_RL = k (1/(d - dx) - 1/d)      k = G m^2 tau / hbar
    dphi_LR = k (1/(d + dx) - 1/d)

and it says entanglement grows with dphi_LR + dphi_RL as that sum runs
from 0 to pi. This toy evaluates both phases exactly, compares them with
the two numbers the paper quotes for its own parameters, and shows why
the comparison depends on the mass far more strongly than on anything else.
The concurrence of the paper's state is |sin((dphi_LR + dphi_RL) / 2)|,
which is what the older form of this toy printed as |sin(dphi/2)|.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, G, HBAR  # noqa: E402

# Parameters as Bose et al. state them, each with a "~" in the paper.
D_TRAP = 450e-6          # m, separation of the two traps
DX = 250e-6              # m, size of each superposition
TAU = 2.5                # s, time falling side by side (their step 2)
M_QUOTED = 1e-14         # kg, the mass as the paper's text states it
R_SPHERE = 1e-6          # m, the radius as the paper's text states it
RHO_DIAMOND = 3510.0     # kg/m^3, diamond
PAPER_LR = -0.2          # rad, quoted
PAPER_RL = 0.7           # rad, quoted


def prefactor(m=M_QUOTED, t=TAU):
    """G m^2 t / hbar, in metres: divide by a separation to get radians."""
    return G * m**2 * t / HBAR


def branch_phases(m=M_QUOTED, t=TAU, d=D_TRAP, dx=DX):
    """The paper's dphi_LR and dphi_RL, in radians."""
    k = prefactor(m, t)
    return k * (1 / (d + dx) - 1 / d), k * (1 / (d - dx) - 1 / d)


def dphi(m=M_QUOTED, dx=DX, D=D_TRAP, t=TAU):
    """Kept for the section's formula: the negative of the sum of the two branch phases."""
    return prefactor(m, t) * (2 / D - 1 / (D + dx) - 1 / (D - dx))


def concurrence(m=M_QUOTED, t=TAU, d=D_TRAP, dx=DX):
    lr, rl = branch_phases(m, t, d, dx)
    return abs(np.sin((lr + rl) / 2))


def sphere_mass(r=R_SPHERE, rho=RHO_DIAMOND):
    return 4.0 / 3.0 * np.pi * r**3 * rho


def mass_for_phase(target=PAPER_RL, t=TAU, d=D_TRAP, dx=DX):
    """The mass that makes dphi_RL equal target, since the phase goes as m^2."""
    k_needed = target / (1 / (d - dx) - 1 / d)
    return np.sqrt(k_needed * HBAR / (G * t))


def sphere_radius(m, rho=RHO_DIAMOND):
    return (3.0 * m / (4.0 * np.pi * rho)) ** (1.0 / 3.0)


def main(quick=False):
    lr, rl = branch_phases()
    print("Bose et al. 2017, their own parameters: d = 450 um, dx = 250 um, tau = 2.5 s")
    print(f"  the paper quotes      dphi_LR ~ {PAPER_LR:+.2f} rad, dphi_RL ~ {PAPER_RL:+.2f} rad")
    print(f"  its formula at m = 1e-14 kg gives dphi_LR = {lr:+.3f} rad, dphi_RL = {rl:+.3f} rad")

    # The ratio of the two phases depends only on the geometry, not on m, tau or G:
    # (1/(d-dx) - 1/d) / (1/d - 1/(d+dx)) = (d + dx) / (d - dx).
    geometric_ratio = (D_TRAP + DX) / (D_TRAP - DX)
    computed_ratio = rl / -lr
    quoted_ratio = PAPER_RL / -PAPER_LR
    assert abs(computed_ratio / geometric_ratio - 1.0) < 1e-9
    print(f"  ratio dphi_RL / -dphi_LR: geometry demands {geometric_ratio:.2f}, "
          f"this formula gives {computed_ratio:.2f}, the quoted pair gives {quoted_ratio:.2f}")
    print("  so the quoted pair uses this same geometry; the difference is in G m^2 tau / hbar.")

    # Where that difference comes from: the paper states the mass twice, two ways.
    m_sphere = sphere_mass()
    lr_s, rl_s = branch_phases(m=m_sphere)
    m_fit = mass_for_phase()
    print(f"  the paper also says each sphere is diamond of radius ~1 um, which is "
          f"{m_sphere:.2e} kg, not 1e-14 kg")
    print(f"  at {m_sphere:.2e} kg the formula gives dphi_LR = {lr_s:+.3f}, dphi_RL = {rl_s:+.3f} rad")
    print(f"  the quoted pair is reproduced at m = {m_fit:.2e} kg, a diamond sphere of radius "
          f"{sphere_radius(m_fit)*1e6:.2f} um,")
    print(f"  which lies between the paper's two statements "
          f"({sphere_radius(M_QUOTED)*1e6:.2f} um and {R_SPHERE*1e6:.2f} um).")

    # Why the mass matters so much: phase goes as m^2, and for a sphere m goes as r^3.
    print("\nSensitivity, from the formula alone: dphi scales as m^2, so as r^6 for a sphere.")
    for frac in [0.90, 0.95, 1.00, 1.05, 1.10]:
        r = R_SPHERE * frac
        _, rl_r = branch_phases(m=sphere_mass(r))
        print(f"  radius {r*1e6:.2f} um ({(frac-1)*100:+.0f} %): dphi_RL = {rl_r:.3f} rad "
              f"({(frac**6 - 1)*100:+.0f} % of the 1 um value)")
    print("  A 10 % error in radius is a 77 % error in phase, so the mass has to be")
    print("  known to a few per cent before a measured phase can be read as gravity's.")

    print("\nConcurrence of the paper's state, |sin((dphi_LR + dphi_RL)/2)|:")
    print(f"  at m = 1e-14 kg, tau = 2.5 s: {concurrence():.3f}")
    print(f"  at the quoted phases:        {abs(np.sin((PAPER_LR + PAPER_RL)/2)):.3f}")
    for gamma in [0.01, 0.1, 0.5, 1.0]:
        print(f"  decoherence rate {gamma:4.2f} /s: surviving concurrence ~ "
              f"{np.exp(-gamma*TAU)*concurrence():.3f}")

    ms = np.logspace(-16, -13, 60 if quick else 100)
    ts = np.linspace(0.1, 5, 60 if quick else 100)
    MM, TT = np.meshgrid(ms, ts)
    LR = prefactor(MM, TT) * (1 / (D_TRAP + DX) - 1 / D_TRAP)
    RL = prefactor(MM, TT) * (1 / (D_TRAP - DX) - 1 / D_TRAP)
    Cmap = np.abs(np.sin((LR + RL) / 2)) * np.exp(-0.1 * TT)
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    cs = ax.contourf(MM, TT, Cmap, levels=20)
    plt.colorbar(cs, label="concurrence (gamma = 0.1 /s)")
    ax.plot([M_QUOTED], [TAU], "wo", label="paper's stated mass")
    ax.plot([m_sphere], [TAU], "w^", label="paper's stated 1 um sphere")
    ax.legend(loc="upper left", fontsize=8)
    ax.set(xscale="log", xlabel="mass of each sphere (kg)", ylabel="time falling side by side (s)",
           title="Gravity-mediated entanglement, BMV geometry")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
