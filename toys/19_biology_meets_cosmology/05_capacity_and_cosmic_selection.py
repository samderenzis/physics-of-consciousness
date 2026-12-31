"""Level 5 - how much a brain and a universe can compute, and selection among universes.
Status: [Speculative] (labels as in the README's label table).

(a) ESTABLISHED BOUNDS. Margolus-Levitin: a system of energy E performs at
    most 2E/(pi hbar) elementary operations per second. Landauer: erasing
    one bit at temperature T costs at least k T ln 2. Lloyd (2002,
    Phys. Rev. Lett. 88, 237901, arXiv:quant-ph/0110141) applied the first
    to the universe within the horizon: about 10^120 operations since the
    Big Bang on about 10^90 bits. The toy recomputes these and sets the
    brain beside them, and counts how many times a signal can cross a
    brain and a cosmic-web filament in their lifetimes: the integration
    a network can achieve is limited by its signal speed, not its size.

(b) SPECULATIVE THEORY, Smolin's cosmological natural selection (1992):
    each black hole makes a new universe with slightly changed constants,
    so universes that make many black holes come to dominate. A toy
    population of universes with two "constants" evolves on a black-hole
    landscape; it climbs to a local maximum, where nearly every small
    change of a constant lowers the black-hole count. That is Smolin's
    falsifiable prediction for our universe; his specific consequence,
    that neutron stars cannot exceed about 1.6 solar masses, is in tension
    with 2-solar-mass pulsars (Demorest et al. 2010; Antoniadis et al.
    2013). Brown, Lee & Rho (2008, PRL 101, 091101), who backed the bound
    with kaon condensation, wrote that a star near 2 solar masses would
    seriously challenge it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, HBAR, KB, np, plt, savefig, rng  # noqa: E402

YR = 3.156e7
MPC = 3.086e22


def capacities():
    H0 = 67.7e3 / MPC
    rho_c = 3 * H0 ** 2 / (8 * np.pi * G)
    t_u = 13.8e9 * YR
    R = C * t_u
    E = rho_c * C ** 2 * 4 / 3 * np.pi * R ** 3
    ops_u = 2 * E * t_u / (np.pi * HBAR)
    s_gamma = 2.89e9                                         # entropy density of the microwave
    #                                                        background and the cosmic neutrinos
    #                                                        together, k_B per m^3; photons alone
    #                                                        are 1.48e9
    bits_u = s_gamma * 4 / 3 * np.pi * R ** 3 / np.log(2)
    m_b, P_b, T_b = 1.35, 20.0, 310.0
    ml_b = 2 * m_b * C ** 2 / (np.pi * HBAR)
    land_b = P_b / (KB * T_b * np.log(2))
    syn_b = 8.6e10 * 4.0 * 7e3                                # neurons x rate (Hz) x synapses
    print("(a) operations and limits")
    print(f"    universe within c t: E = {E:.2e} J; Margolus-Levitin ops since the Big Bang {ops_u:.1e}; "
          f"radiation entropy {bits_u:.1e} bits")
    print(f"    brain: ML limit {ml_b:.1e} ops/s; Landauer limit at 20 W {land_b:.1e} bit erasures/s; "
          f"synaptic events about {syn_b:.1e}/s")
    print(f"    the brain runs {syn_b / land_b:.0e} of its Landauer limit and {syn_b / ml_b:.0e} of its ML limit")
    life = 80 * YR
    cyc_brain = 10.0 * life                                   # ~10 brain-wide cycles per second
    fil = 10 * MPC
    cyc_light = t_u / (fil / C)
    cyc_dyn = t_u / (fil / 3e5)
    print("    signal crossings in a lifetime:")
    print(f"      brain, ~10 brain-wide cycles per second for 80 years: {cyc_brain:.1e}")
    print(f"      10 Mpc filament, at light speed over the age of the universe: {cyc_light:.0f}")
    print(f"      10 Mpc filament, at galaxy speeds (300 km/s): {cyc_dyn:.2f}")
    r_comoving = 4.40e26                                      # m, comoving radius of the
    #                                                         observable universe, as section 32
    print(f"      10 Mpc filament, counted in comoving units, since the filament was smaller"
          f" in the past: {r_comoving / fil:.0f}")
    return {"ops_u": ops_u, "bits_u": bits_u, "ml_b": ml_b, "land_b": land_b,
            "syn_b": syn_b, "life": life, "cyc_brain": cyc_brain,
            "cyc_light": cyc_light, "cyc_dyn": cyc_dyn}


def bh_count(p):
    x, y = p[..., 0], p[..., 1]
    return (40 * np.exp(-((x - 0.3) ** 2 + (y - 0.6) ** 2) / 0.02)
            + 25 * np.exp(-((x - 0.75) ** 2 + (y - 0.25) ** 2) / 0.01) + 0.5)


def evolve(g, gens=60, cap=400, sigma=0.02):
    pop = g.random((cap, 2))
    hist = []
    for _ in range(gens):
        kids = g.poisson(bh_count(pop))
        parents = np.repeat(pop, kids, axis=0)
        if len(parents) > cap:
            parents = parents[g.choice(len(parents), cap, replace=False)]
        pop = np.clip(parents + g.normal(0, sigma, parents.shape), 0, 1)
        hist.append(bh_count(pop).mean())
    return pop, np.array(hist)


def main(quick=False):
    cap = capacities()
    g = rng(1992)
    pop, hist = evolve(g, gens=30 if quick else 60)
    print("(b) cosmological natural selection on a toy black-hole landscape")
    print(f"    mean black holes per universe: generation 1 {hist[0]:.1f}, last {hist[-1]:.1f} (peaks 40.5 and 25.5)")
    best = pop[np.argmax(bh_count(pop))]
    dirs = np.array([[np.cos(a), np.sin(a)] for a in np.linspace(0, 2 * np.pi, 36, endpoint=False)])
    lower = np.mean(bh_count(best + 0.03 * dirs) < bh_count(best))
    print(f"    fittest universe at constants ({best[0]:.3f}, {best[1]:.3f}); "
          f"{lower:.0%} of small changes to its constants lower the count")
    fig, ax = plt.subplots(1, 3, figsize=(16.2, 4))
    bars = [("universe,\nMargolus-Levitin,\nsince the Big Bang", cap["ops_u"], "tab:purple"),
            ("brain ceiling,\nMargolus-Levitin,\nover 80 years", cap["ml_b"] * cap["life"], "0.6"),
            ("brain ceiling,\nLandauer at 20 W,\nover 80 years", cap["land_b"] * cap["life"], "0.6"),
            ("brain actual,\nsynaptic events,\nover 80 years", cap["syn_b"] * cap["life"], "tab:blue")]
    ax[2].barh([b[0] for b in bars], [np.log10(b[1]) for b in bars],
               color=[b[2] for b in bars])
    for y, (_, v, _c) in enumerate(bars):
        ax[2].text(np.log10(v) + 1.5, y, f"{v:.0e}", va="center", fontsize=8)
    ax[2].set(xlabel="log10 operations", xlim=(0, 130),
              title="What a brain and a universe can compute")
    ax[2].tick_params(axis="y", labelsize=6)
    xx, yy = np.meshgrid(np.linspace(0, 1, 200), np.linspace(0, 1, 200))
    ax[0].contourf(xx, yy, bh_count(np.dstack([xx, yy])), 20, cmap="viridis")
    ax[0].plot(pop[:, 0], pop[:, 1], "w.", ms=2)
    ax[0].set(xlabel="constant 1", ylabel="constant 2", title="Universes after selection")
    ax[1].plot(hist)
    ax[1].set(xlabel="generation", ylabel="mean black holes per universe", title="Climbing to a local peak")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
