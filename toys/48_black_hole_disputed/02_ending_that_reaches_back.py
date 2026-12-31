"""Level 2 - the ending that reaches back: a mind whose last state is already fixed.
Status: [Contested] (labels as in the README's label table).

Horowitz & Maldacena (2004) proposed that the singularity allows only one final
quantum state. Then what falls in is carried out by the ending itself, as in
teleportation with the answer chosen in advance. Section 18 calls that kind of
picture two-state (M5). The map from what fell in to what comes out is the
final state read as a matrix T. Computed here, for a mind-sized message reduced
to N quantum levels:
  * no disturbance inside: T is a rotation and everything comes out;
  * full scrambling inside: T is a random matrix with sum s_i^2 = N, and the best
    recovery has fidelity F = (sum s_i / N)^2, near (8 / 3 pi)^2 = 0.72;
  * the price: with the ending fixed, chances inside are no longer exactly the
    Born ones. For a two-way choice facing D interior states the shift is
    about 1 / (2 sqrt(2 D)). D = e^S for a real hole, so it could never be seen.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, HBAR, np, plt, quick_flag, rng, savefig  # noqa: E402

M_SUN = 1.98847e30
BLUE, ORANGE = "#257de0", "#f47230"


def ginibre(n, m, g):
    return g.standard_normal((n, m)) + 1j * g.standard_normal((n, m))


def escape_fidelity(N, trials, g):
    out = []
    for _ in range(trials):
        s = np.linalg.svd(ginibre(N, N, g), compute_uv=False)
        s *= np.sqrt(N / np.sum(s ** 2))
        out.append((s.sum() / N) ** 2)
    return float(np.mean(out))


def lost_bits(N, trials, g):
    """How far the ending falls short of a perfect carrier, in bits of entanglement."""
    out = []
    for _ in range(trials):
        p = np.linalg.svd(ginibre(N, N, g), compute_uv=False) ** 2
        p /= p.sum()
        out.append(np.log2(N) + float((p * np.log2(p)).sum()))
    return float(np.mean(out))


def born_shift(D, trials, g):
    """Root-mean-square shift of a fair two-way choice when a random ending is imposed."""
    dev = []
    for _ in range(trials):
        w = np.sum(abs(ginibre(2, D, g)) ** 2, axis=1)
        dev.append(w[0] / w.sum() - 0.5)
    return float(np.sqrt(np.mean(np.square(dev))))


def main(quick=False):
    g = rng(40)
    tr = 40 if quick else 300
    Ns = [2, 4, 8, 16, 32, 64] + ([] if quick else [128])
    F = [escape_fidelity(N, tr if N < 64 else max(10, tr // 10), g) for N in Ns]
    lost = [lost_bits(N, tr if N < 64 else max(10, tr // 10), g) for N in Ns]
    print("What comes out if the ending is fixed and the inside scrambles completely")
    for N, f, l in zip(Ns, F, lost):
        print(f"  {N:4d} levels: recovery fidelity {f:.3f}, shortfall {l:.2f} bits")
    print(f"  large-N value (8/3pi)^2 = {(8 / (3 * np.pi)) ** 2:.4f}; the shortfall settles near 1/(2 ln 2) = {0.5 / np.log(2):.2f} bits,")
    print("  however large the mind: almost all of it leaves, less than one bit is missing.")
    Ds = [4, 16, 64, 256, 1024]
    shift = [born_shift(D, 400 if quick else 4000, g) for D in Ds]
    print("How far a fixed ending bends chance for someone still inside")
    for D, s in zip(Ds, shift):
        print(f"  {D:5d} interior states: a fair coin shifts by {s:.4f} (rule 1/(2 sqrt(2D)) = {1 / (2 * np.sqrt(2 * D)):.4f})")
    S = 4 * np.pi * G * (10 * M_SUN) ** 2 / (HBAR * C)
    print(f"  a 10 Msun hole has D = e^S with S = {S:.2g}: the shift is about 10^-{S / 2 / np.log(10):.1e}")
    print("  So the ending steers everything and nobody inside could ever notice being steered.")

    fig, ax = plt.subplots(1, 2, figsize=(12.6, 4.4))
    a = ax[0]
    a.semilogx(Ns, F, "o-", color=BLUE, lw=2, ms=8, base=2)
    a.axhline((8 / (3 * np.pi)) ** 2, color="k", lw=1, ls="--")
    a.text(2, 0.695, "limit for a mind of any size: 0.72", fontsize=8, va="top")
    a.axhline(1, color=ORANGE, lw=2)
    a.text(2, 1.012, "if nothing disturbs the inside: all of it", fontsize=8)
    a.set(xlabel="size of what fell in (quantum levels)", ylabel="how much of it comes out (fidelity)",
          title="The ending carries the record out", ylim=(0.5, 1.08))
    b = ax[1]
    b.loglog(Ds, shift, "o", color=BLUE, ms=8, label="simulated")
    x = np.logspace(0.5, 3.3, 50)
    b.loglog(x, 1 / (2 * np.sqrt(2 * x)), color=ORANGE, lw=2, label="1 / (2 √(2D))")
    b.set(xlabel="interior states D", ylabel="shift of a fair coin", title="The steering fades as the hole grows")
    b.legend(fontsize=8, frameon=False)
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
