"""Level 4 - where the brain's information goes: Page curve and scrambling.
Status: [Contested] (labels as in the README's label table).

ESTABLISHED QUANTUM INFORMATION (models of an evaporating black hole as
a fast, random scrambler; Page 1993, Hayden & Preskill 2007):
  * Page curve: for a random pure state of N qubits, the entanglement
    entropy of k of them is close to k bits until k = N/2, then falls back
    to N - k (Page's formula S ~ k ln2 - 2^(2k-N)/2 nats for k <= N/2).
    An evaporating black hole that keeps unitarity follows this curve.
  * Hayden-Preskill "mirror": throw a 1-qubit diary (half of a Bell pair
    with reference R) into a black hole B and scramble with a random
    unitary U. If B was already maximally entangled with earlier radiation
    E (an "old" black hole, past its Page time), the diary can be decoded
    from E plus only a few newly emitted qubits H: I(R : E H) -> 2 bits.
    A "young" black hole returns it only after about half has evaporated.
Here the "diary" stands in for any record a falling mind carries. The toy
reports information, not experience: getting the bits back says nothing
yet about whether anything is felt.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, rng, savefig, C, G, HBAR, KB  # noqa: E402

M_SUN = 1.98847e30
M_BRAIN = 1.4              # kg
R_BRAIN = 0.08             # m, radius of a sphere holding a brain
REPORT_BITS = 1.8e4        # bits a half-hour session can carry (section 13's rate)
SCENE_BITS = 1.0e6         # bits in a scene as sight delivers one (section 32)


def haar(d, g):
    z = (g.standard_normal((d, d)) + 1j * g.standard_normal((d, d))) / np.sqrt(2)
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def entropy_bits(mat):
    """Entropy of the reduced state whose amplitudes are the rows of mat (kept x traced)."""
    sv = np.linalg.svd(mat, compute_uv=False) ** 2
    sv = sv[sv > 1e-14]
    return max(0.0, float(-(sv * np.log2(sv)).sum()))


def page_curve(N, g, trials):
    out = []
    for k in range(N + 1):
        vals = []
        for _ in range(trials):
            psi = g.standard_normal(2**N) + 1j * g.standard_normal(2**N)
            psi /= np.linalg.norm(psi)
            vals.append(entropy_bits(psi.reshape(2**k, 2 ** (N - k))))
        out.append(np.mean(vals))
    return np.array(out)


def hayden_preskill(n, old, g, trials):
    """I(R : E H) in bits versus number s of radiated qubits; n = qubits in diary + black hole."""
    dB = 2 ** (n - 1)
    dE = dB if old else 1
    res = np.zeros(n + 1)
    for _ in range(trials):
        psi = np.zeros((2, dE, 2, dB), complex)          # R, E, D, B
        for a in range(2):
            if old:
                for j in range(dB):
                    psi[a, j, a, j] = 1
            else:
                psi[a, 0, a, 0] = 1
        psi /= np.linalg.norm(psi)
        psi = psi.reshape(2, dE, 2 * dB)
        psi = np.einsum("ij,rej->rei", haar(2 * dB, g), psi)
        for s in range(n + 1):
            p = psi.reshape(2, dE, 2**s, 2 ** (n - s))       # R, E, H, B'
            s_b = entropy_bits(p.transpose(3, 0, 1, 2).reshape(2 ** (n - s), -1))
            s_rb = entropy_bits(p.transpose(0, 3, 1, 2).reshape(2 * 2 ** (n - s), -1))
            res[s] += 1 + s_rb - s_b                          # S(R)+S(EH)-S(REH)
    return res / trials


def bekenstein_bits(m=M_BRAIN, R=R_BRAIN):
    """The most information a region of that mass and size can hold (Bekenstein 1981)."""
    return 2.0 * np.pi * (m * C * C) * R / (HBAR * C) / np.log(2.0)


def interior_lifetime(M):
    """Longest proper time inside (from rest just above the horizon) and the fall from infinity."""
    tau_max = np.pi * G * M / C ** 3
    tau_in = (2.0 / 3.0) * (2.0 * G * M / C ** 3)
    return tau_max, tau_in


def hole_numbers(M):
    """Horizon entropy, temperature, scrambling time and the bits a brain's mass adds."""
    S_bits = 4.0 * np.pi * G * M * M / (HBAR * C) / np.log(2.0)
    T = HBAR * C ** 3 / (8.0 * np.pi * G * M * KB)
    added = 8.0 * np.pi * G * M * M_BRAIN / (HBAR * C) / np.log(2.0)
    scramble = (HBAR / (2.0 * np.pi * KB * T)) * np.log(S_bits * np.log(2.0))
    return S_bits, T, added, scramble


def budget_block():
    """Where a mind's information goes, against how much of it there is."""
    bound = bekenstein_bits()
    print("\nHow much information there is to lose")
    print(f"  the most a brain-sized region can hold at all   {bound:.3e} bits")
    for label, b in (("a scene as sight delivers one", SCENE_BITS),
                     ("what a half-hour session can report", REPORT_BITS)):
        print(f"  {label:46s} {b:9.3g} bits = {b / bound:.1e} of it")
    print("  so the physical bound is 38 orders above anything a person can report, and the")
    print("  question of where a mind's information goes is not a question about a lot of it")

    print("\n  what the horizon does with it")
    for label, M in (("10 Msun", 10 * M_SUN), ("Sgr A*, 4.3e6 Msun", 4.3e6 * M_SUN)):
        S_bits, T, added, scramble = hole_numbers(M)
        print(f"  {label:20s} horizon holds {S_bits:.3e} bits, T_H {T:.3e} K")
        print(f"  {'':20s} swallowing 1.4 kg adds {added:.3e} bits,"
              f" {added / bound:.2e} times the brain's own bound")
        print(f"  {'':20s} scrambled in {scramble:.3e} s")
    print("  The horizon gains far more entropy than the brain could have held, so nothing")
    print("  is squeezed: the bits fit with room to spare, and the Page curve above says")
    print("  they come back out. What does not come back is the running of them.")
    print("  One number is a coincidence worth naming so nobody mistakes it for a mechanism:")
    print("  a 10 Msun hole scrambles in about 36 ms and a gamma cycle is about 25 ms. The")
    print("  two come from unrelated constants and the agreement is numerology, not physics.")


def scrambling_block():
    """How the time to scramble a mind compares with the time the mind has left inside."""
    print("\nScrambling against the interior clock")
    print("  t_scr = (beta / 2 pi) ln S is read on the distant clock; tau_max = pi G M / c^3 is")
    print("  the infaller's own longest proper time. Different clocks, so the ratio is not an")
    print("  invariant, but each is the natural clock for its own side of the horizon.")
    worst = 0.0
    for label, m in (("10 Msun", 10.0), ("Sgr A*", 4.3e6), ("M87*", 6.5e9), ("TON 618", 6.6e10)):
        M = m * M_SUN
        S_bits, T, _, scramble = hole_numbers(M)
        tau_max, _ = interior_lifetime(M)
        lnS = np.log(S_bits * np.log(2.0))
        ratio, closed = scramble / tau_max, (4.0 / np.pi) * lnS
        worst = max(worst, abs(ratio - closed) / closed)
        print(f"  {label:9s} ln S {lnS:7.2f}   t_scr {scramble:10.4g} s   tau_max {tau_max:10.4g} s"
              f"   ratio {ratio:7.1f}")
    print(f"  the ratio is (4 / pi) ln S at every mass; difference: {left_over(worst)}")
    print("  In units of the light-crossing time r_s / c the interior lasts pi / 2 = 1.571 and")
    print("  scrambling takes 2 ln S, so the hole never finishes mixing an infaller in before")
    print("  the singularity ends them, by a factor of 232 at 10 Msun rising to 289 at TON 618.")
    print("  The factor only grows with mass, because ln S grows as 2 ln M. So there is no hole,")
    print("  of any size, in which a mind lasts long enough inside to be scrambled while alive.")


def main(quick=False):
    g = rng(3)
    N = 10 if quick else 12
    pc = page_curve(N, g, 3 if quick else 10)
    k = np.arange(N + 1)
    m = np.minimum(k, N - k)
    page = (m * np.log(2) - 2.0 ** (2 * m - N) / 2) / np.log(2)
    print(f"Page curve, N = {N} qubits: S(k) = " + " ".join(f"{v:.2f}" for v in pc))
    print(f"max deviation from Page's formula: {np.max(abs(pc - page)):.3f} bits")
    n, tr = (6, 4) if quick else (7, 12)
    old = hayden_preskill(n, True, g, tr)
    young = hayden_preskill(n, False, g, tr)
    print(f"Hayden-Preskill, diary + black hole = {n} qubits, I(R : radiation) in bits by qubits emitted:")
    print("  old black hole:   " + " ".join(f"{abs(v) if abs(v) < 5e-3 else v:.2f}" for v in old))
    print("  young black hole: " + " ".join(f"{abs(v) if abs(v) < 5e-3 else v:.2f}" for v in young))
    s_old = int(np.argmax(old > 1.9))
    s_young = int(np.argmax(young > 1.9))
    print(f"diary recovered (I > 1.9 bits) after {s_old} new qubits (old) versus {s_young} of {n} (young)")

    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(k, pc, "o", label="random states")
    ax[0].plot(k, page, "-", label="Page formula")
    ax[0].set(xlabel="qubits radiated", ylabel="entropy of radiation (bits)", title="Page curve")
    ax[0].legend()
    s = np.arange(n + 1)
    ax[1].plot(s, old, "o-", label="old black hole (past Page time)")
    ax[1].plot(s, young, "s-", label="young black hole")
    ax[1].axhline(2, color="k", ls=":", lw=0.8)
    ax[1].set(xlabel="qubits emitted after the diary falls in", ylabel="I(R : radiation) (bits)",
              title="Hayden-Preskill: the black hole as a mirror")
    ax[1].legend()
    budget_block()
    scrambling_block()

    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
