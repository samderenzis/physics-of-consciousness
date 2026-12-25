"""Level 4 - all-or-none recovery: the three-qutrit holographic code.
Status: [Established] (labels as in the README's label table).

ESTABLISHED QUANTUM INFORMATION (Cleve, Gottesman & Lo 1999; used as the
toy model of bulk reconstruction by Almheiri, Dong & Harlow 2015,
arXiv:1411.7041), used for mechanism M3 of section 18. The mapping to
viewing is PROPOSED HERE.
One logical qutrit is spread over three physical qutrits A, B, C:
    |i~> = (1/sqrt 3) sum_j |j>_A |j+i>_B |j+2i>_C   (mod 3).
A reference R is maximally entangled with the logical qutrit. Then
    I(R:A) = 0                  one share alone holds NOTHING about the message,
    I(R:AB) = 2 log2 3          any two shares hold ALL of it.
The toy computes these mutual informations from reduced density matrices,
then recovers the message from shares A and B with an explicit unitary
and reports the fidelity. It also scores a "partial decoding": how much
a reader learns as it gains access to more of the shares (0, 1, 2, 3).
The analogue for viewing: if a record of a scene were stored this way,
access would be all-or-none, so it would predict either nothing or the
complete scene, with no gradual run of half-right fragments.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig  # noqa: E402

D = 3


def ket(*digits):
    v = np.zeros(D ** len(digits))
    idx = 0
    for d in digits:
        idx = idx * D + (d % D)
    v[idx] = 1
    return v


def logical(i):
    return sum(ket(j, j + i, j + 2 * i) for j in range(D)) / np.sqrt(D)


def entropy(rho):
    ev = np.linalg.eigvalsh(rho)
    ev = ev[ev > 1e-12]
    S = float(-(ev * np.log2(ev)).sum())
    return 0.0 if abs(S) < 1e-10 else S


def reduced(psi, keep, n):
    """Reduced density matrix of qutrits `keep` (indices) from an n-qutrit pure state."""
    t = psi.reshape([D] * n)
    drop = [k for k in range(n) if k not in keep]
    t = np.transpose(t, list(keep) + drop).reshape(D ** len(keep), -1)
    return t @ t.conj().T


def mutual(psi, a, b, n):
    return entropy(reduced(psi, a, n)) + entropy(reduced(psi, b, n)) - entropy(reduced(psi, sorted(a + b), n))


def recovery_unitary():
    """Unitary on A,B with |a, b> -> |b - a, 2b - a>.

    Writing k = j + 2i for C's digit, |i~> = (1/sqrt 3) sum_k |k-2i, k-i, k>, and
    this map sends |k-2i, k-i>_AB -> |i>_A |k>_B, leaving |i>_A (x) a fixed
    Bell pair on B,C: the message is on A and C is decoupled from it."""
    U = np.zeros((D * D, D * D))
    for a in range(D):
        for b in range(D):
            U[((b - a) % D) * D + ((2 * b - a) % D), a * D + b] = 1
    return U


def main(quick=False):
    # R (qutrit 0) maximally entangled with the logical qutrit on A,B,C (qutrits 1,2,3)
    psi = sum(np.kron(ket(i), logical(i)) for i in range(D)) / np.sqrt(D)
    n = 4
    names = {1: "A", 2: "B", 3: "C"}
    full = 2 * np.log2(D)
    print(f"maximum I(R:X) = 2 log2 3 = {full:.4f} bits")
    rows = []
    for shares in ([1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]):
        I = mutual(psi, [0], shares, n)
        I = 0.0 if abs(I) < 1e-10 else I
        rows.append((len(shares), I))
        print(f"  I(R : {''.join(names[s] for s in shares):3s}) = {I:.4f} bits")
    # explicit recovery from A and B alone
    U = recovery_unitary()
    rng_ = rng(1)
    fids = []
    for _ in range(8 if quick else 50):
        a = rng_.normal(size=D) + 1j * rng_.normal(size=D)
        a /= np.linalg.norm(a)
        enc = sum(a[i] * logical(i) for i in range(D))       # on A,B,C
        t = enc.reshape(D * D, D)                            # (AB) x C
        out = (U @ t).reshape(D, D, D)                       # message should now sit on A
        rhoA = np.einsum("ajc,bjc->ab", out, out.conj())
        fids.append(float(np.real(a.conj() @ rhoA @ a)))
    print(f"recovery from shares A and B only: mean fidelity {np.mean(fids):.6f} over {len(fids)} random messages")
    k = np.array([0, 1, 2, 3])
    info = np.array([0] + [np.mean([I for m, I in rows if m == kk]) for kk in (1, 2, 3)])
    print("information against shares read: " + ", ".join(f"{kk}: {v / full:.0%}" for kk, v in zip(k, info)))
    fig, ax = plt.subplots(figsize=(5.5, 4))
    ax.step(k, info / full, where="post", lw=2, label="holographic code")
    ax.plot(k, k / 3, "k:", label="plain copy split in thirds")
    ax.set(xlabel="shares read", ylabel="fraction of the message recovered", xticks=k,
           title="All-or-none: one share tells nothing, two tell all")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
