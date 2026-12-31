"""Level 4 - afterwards: how fast a mind's record returns, and four ideas that failed.
Status: [Proposed here] (labels as in the README's label table).

If evaporation keeps information, a hole past its half-way point returns what
falls in as part of its glow. Page (1976, 2013): photons and gravitons carry
1.4847 times the entropy the hole loses over t_ev = 8895 G^2 M^3 / (hbar c^4), so
    dS/dt = 1.4847 * 2 S / (3 t_ev),   S = 4 pi G M^2 / (hbar c).
Computed here:
  * the return rate, and how long it takes to spell out a brain's worth;
  * the last hole with room for a brain: S(M) = entropy of 1.4 kg of warm water;
  * the last photon: the frozen image of a falling person is not for ever, since
    a source of N photons a second sends its last one out after about
    2 (r_s/c) ln(N r_s/c);
  * interior-as-code (Akers et al. 2022): the inside is trustworthy only for things
    simpler than about e^S steps; a mind's steps against that;
  * the hole as a watcher that forces choices (Danielson, Satishchandran & Wald
    2022): T_D = eps0 hbar c^6 b^6 / (G^3 M^3 q^2 d^2), against a warm brain;
  * the stretched clock of a hoverer, L / rho; the white-hole return, about M^4 in
    Planck units (Bianchi et al. 2018).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, EPS0, G, HBAR, KB, QE, np, plt, quick_flag, savefig  # noqa: E402

M_SUN, YEAR = 1.98847e30, 3.156e7
T_PLANCK, M_PLANCK = 5.391e-44, 2.176e-8
SPEECH = 39.0                       # bits/s, spoken languages (Coupe et al. 2019)
BRAIN_BITS = 1e15                   # illustrative size of a full connection map
BLUE, ORANGE = "#257de0", "#f47230"


def entropy(M):
    return 4 * np.pi * G * M ** 2 / (HBAR * C)


def t_evap(M):
    return 8895 * G ** 2 * M ** 3 / (HBAR * C ** 4)


def glow_rate(M):
    """Bits per second in the glow of a hole of mass M (coarse-grained entropy)."""
    return 1.4847 * 2 * entropy(M) / (3 * t_evap(M)) / np.log(2)


def main(quick=False):
    print("The slow letter: bits per second leaving in the glow")
    for name, m in (("10 Msun", 10), ("62.7 Msun (GW250114)", 62.7), ("Sgr A*", 4.3e6), ("M87*", 6.5e9)):
        M = m * M_SUN
        r = glow_rate(M)
        print(f"  {name:22s} {r:9.3g} bits/s; {BRAIN_BITS:.0e} bits take {BRAIN_BITS / r / YEAR:.2g} years,"
              f" and it starts only after {0.5381 * t_evap(M) / YEAR:.1e} years")
    m_talk = 10 * glow_rate(10 * M_SUN) / SPEECH
    print(f"  a {m_talk:.1f} Msun hole would leak at the speed of speech ({SPEECH:.0f} bits/s). That is a coincidence, not a clue.")
    print("  None of it can be read until nearly the whole glow is in hand, and reading it is thought to be out of reach.")

    s_brain = 70 / 8.314 * (1400 / 18.015) * 6.022e23
    M_last = np.sqrt(s_brain * HBAR * C / (4 * np.pi * G))
    print(f"\nThe last hole with room for a brain: {M_last / 1e3:.0f} tonnes, {2 * G * M_last / C ** 2:.1e} m in radius,"
          f" about {5120 * np.pi * G ** 2 * M_last ** 3 / (HBAR * C ** 4):.2f} s of life left (photons only, so an upper limit)")

    print("\nThe frozen image ends")
    for name, m in (("10 Msun", 10), ("Sgr A*", 4.3e6), ("M87*", 6.5e9)):
        rc = 2 * G * m * M_SUN / C ** 3
        N = 100 / (0.1 * QE)
        t = 2 * rc * np.log(N * rc)
        print(f"  {name:8s} last photon of a 100 W warm body leaves about {t:.3g} s after the image starts to fade ({t / 86400:.3g} days)")

    S10 = entropy(10 * M_SUN)
    steps = 1e16 * 28.2
    print(f"\nReal only while simple: a mind takes about {steps:.0e} steps inside Sgr A*; the limit is e^S, with S = {entropy(4.3e6 * M_SUN):.1e}")
    print(f"  the mind uses ln(steps) = {np.log(steps):.0f} of an allowed {S10:.0e} even at 10 Msun: a mind is a very simple thing to a hole")

    print("\nFour that failed")
    M, b = 4.3e6 * M_SUN, 3.0        # 6 GM/c^2, where the paper evaluates it
    bb = b * 2 * G * M / C ** 2
    td = EPS0 * HBAR * C ** 6 * bb ** 6 / (G ** 3 * M ** 3 * (QE * 1e-9) ** 2)
    print(f"  hole as watcher: an ion split by 1 nm hovering at 3 r_s from Sgr A* keeps its superposition {td / YEAR:.0e} years as far as the hole")
    print("    cares; warm tissue destroys it in under 1e-13 s (section 8). The hole is the weakest watcher in the room.")
    rho = 0.15 / 0.1
    print(f"  stretched clock: a hoverer's brain runs 10 % out of step top to bottom only {rho:.1f} m above a horizon,")
    print(f"    where holding still takes {C ** 2 / rho / 9.80665:.0e} g. In free fall there is no such effect.")
    m10 = 10 * M_SUN / M_PLANCK
    print(f"  white-hole return: for 10 Msun it opens after about {m10 ** 3 * T_PLANCK / YEAR:.0e} years and releases over"
          f" {m10 ** 4 * T_PLANCK / YEAR:.0e} years, as faint low-frequency glow. A record at best, and not a person.")
    print("  soft-hair imprint: soft photons and gravitons decouple from what fell in (Bousso & Porrati 2017), so no portrait is left.")

    fig, ax = plt.subplots(1, 2, figsize=(12.6, 4.6))
    ms = np.logspace(0, 10, 100)
    a = ax[0]
    a.loglog(ms, glow_rate(ms * M_SUN), color=BLUE, lw=2)
    a.axhline(SPEECH, color="k", lw=1, ls="--")
    a.text(1e10, SPEECH * 1.6, "speed of human speech", fontsize=8, ha="right")
    for name, m in (("10 suns", 10), ("Sgr A*", 4.3e6), ("M87*", 6.5e9)):
        a.plot([m], [glow_rate(m * M_SUN)], "o", color=ORANGE, ms=8)
        a.text(m * 0.6, glow_rate(m * M_SUN) * 0.3, name, fontsize=8, ha="right", va="top")
    a.set(xlabel="mass of the hole (suns)", ylabel="bits a second leaving in the glow", title="The slow letter", ylim=(1e-9, 3e3))
    b_ = ax[1]
    ph = [("last photon of the image", 2 * 2 * G * 10 * M_SUN / C ** 3 * np.log(6.24e21 * 2 * G * 10 * M_SUN / C ** 3)),
          ("mixing finished", 0.036), ("letter can begin", 0.5381 * t_evap(10 * M_SUN)),
          ("hole gone", t_evap(10 * M_SUN)), ("white-hole release ends", m10 ** 4 * T_PLANCK)]
    for i, (lab, t) in enumerate(ph):
        b_.barh(i, np.log10(t) + 4, left=-4, color=BLUE if i < 4 else ORANGE, height=0.55)
        b_.text(max(np.log10(t), 18.5 if i < 2 else -9) + 1.5, i, lab, va="center", fontsize=8)
    b_.axvline(np.log10(4.35e17), color="k", lw=1, ls="--")
    b_.text(np.log10(4.35e17) + 1.5, -0.62, "age of the universe", fontsize=8, va="center")
    b_.invert_yaxis()
    b_.set(yticks=[], xlabel="seconds after the fall into a 10-sun hole (powers of ten)", title="The afterwards is very long", xlim=(-4, 150), ylim=(4.6, -0.95))
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
