"""Level 3 - a part of a complete whole looks incomplete, and cannot reach the rest.
Status: [Established] for the quantum mechanics; [Speculative] for the reading.

This study's author puts the idea as: what we experience here may be a sample of
consciousness rather than the whole of it, so whatever consciousness is belongs to
a greater whole.

Quantum mechanics supplies an exact version of that sentence, which is worth having
because it also supplies the bill. Take a pure state of two parts, so the whole is
completely specified and has zero entropy. Trace out one part. What is left, the
reduced density matrix of the other, is mixed: it has entropy, it is missing
information, and no measurement on it alone recovers what was traced away. The whole
is complete; the part, seen from inside, is not.

This toy builds that case for a chain of n qubits in a maximally entangled pure
state, traces out k of them, and prints the entropy of what remains. The pattern is
the one the analogy wants: the more of the whole is outside, the more incomplete the
part looks, while the whole stays complete throughout.

Then it prints the bill, which is the half of the analogy that gets left out. The
same structure that makes the part look like a sample also forbids reaching the
rest through it. The reduced state of a part of a maximally entangled pair is the
identity, the same for every choice of global state in a large family, so local
measurements cannot even tell which whole this is a part of, let alone signal to it.
That is no-signalling (F1), and it is why this analogy supports a sampled whole and
undercuts telepathy through it in the same breath.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

QUBITS = 10
BASES = ("Z", "X", "Y")


def nested_pairs(n_total):
    """A pure state of n_total qubits: the first paired with the last, and so inward.

    Each pair is maximally entangled, so a cut anywhere along the row severs as many
    pairs as the shorter side has qubits.
    """
    psi = np.zeros((2,) * n_total)
    half = n_total // 2
    for bits in np.ndindex(*(2,) * half):
        psi[bits + bits[::-1]] = 2.0 ** (-half / 2.0)
    return psi


def reduced_entropy(n_total, n_traced):
    """Entropy in bits of what remains once the last n_traced qubits are traced out."""
    psi = nested_pairs(n_total).reshape(2 ** (n_total - n_traced), 2 ** n_traced)
    p = np.linalg.svd(psi, compute_uv=False) ** 2
    p = p[p > 1e-15]
    return float(abs(np.sum(p * np.log2(p))))


def whole_and_part_block():
    """Print the entropy of the part against how much of the whole is outside it."""
    print(f"A pure, maximally entangled state of {QUBITS} qubits. The whole has entropy 0:")
    print("it is completely specified. Now hold only part of it.\n")
    print("  traced out   kept   entropy of the part (bits)   the whole")
    peak = 0.0
    for traced in range(0, QUBITS + 1):
        s = reduced_entropy(QUBITS, traced)
        peak = max(peak, s)
        print(f"  {traced:<13}{QUBITS - traced:<7}{s:<29.1f}0.0")
    print()
    print(f"  The part is most incomplete, {peak:.0f} bits missing, when the split is even,")
    print("  and the whole is complete at every row. Nothing was lost; it is outside.\n")
    return peak


def cannot_reach_block():
    """The same structure forbids reaching the rest of the whole through the part."""
    print("The bill, which the analogy usually leaves out.\n")
    pair = nested_pairs(2)
    rho = pair @ pair.T.conj()
    paulis = {"Z": np.diag([1.0, -1.0]), "X": np.array([[0.0, 1.0], [1.0, 0.0]]),
              "Y": np.array([[0.0, -1.0j], [1.0j, 0.0]])}
    halves = []
    for basis in BASES:
        up = float(np.real(np.trace(rho @ (np.eye(2) + paulis[basis]) / 2.0)))
        halves.append((basis, up, 1.0 - up))
    print("  A local measurement on one half of a maximally entangled pair,")
    print("  in each of three bases:\n")
    print("    basis   outcome +1   outcome -1")
    for basis, up, down in halves:
        print(f"    {basis:<8}{up:<13.2f}{down:.2f}")
    print()
    print("  Even odds in every basis, which is what a maximally mixed state gives, and")
    print("  the same for every state in the family the global state could be. So the")
    print("  part cannot tell which whole it belongs to, and cannot send anything to it.")
    print("  That is F1, no-signalling. The quantum version of belonging to a greater")
    print("  whole is therefore evidence for the sampling picture and against reaching")
    print("  the rest of it, which is an awkward pair for any account that wants both.\n")
    return len(halves)


def main(quick=False):
    print(toy_title(__file__))
    print()
    peak = whole_and_part_block()
    bases = cannot_reach_block()
    print(f"Even odds in all {bases} bases, which is the whole of what a part can see.\n")
    if quick:
        return
    traced = np.arange(0, QUBITS + 1)
    entropies = [reduced_entropy(QUBITS, int(t)) for t in traced]
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.plot(traced, entropies, "o-", label="entropy of the part")
    ax.axhline(0, ls="--", color="grey", label="entropy of the whole")
    ax.set_xlabel("qubits traced out of the whole")
    ax.set_ylabel("missing information, bits")
    ax.set_title(f"The part looks up to {peak:.0f} bits short; the whole never does")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
