"""Level 2 - one source received in two universes: correlated, but one subject?
Status: [Speculative] (labels as in the README's label table).

Two "universes" A = (0, 1) and B = (2, 3), each a small recurrent loop that
receives a common source S (node 4, which keeps its own state, standing for a
source outside both). Nothing passes between A and B. The toy measures
(a) the mutual information between the two receivers, from a long run, and
(b) Phi (the toy measure of section 2) of A, of B and of A and B taken
together with the source treated as background.

Result: the receivers are strongly correlated, yet Phi of A and B together
is zero, because no cut between them loses anything. On IIT's exclusion rule
a common source gives two subjects that agree, not one subject in two places.
Then a leak of strength w is added (node 1 also reads node 3, and node 3
reads node 1): the union becomes one subject only above a threshold, as in
the fusion toy 7.3. A single subject spanning universes therefore needs
causal traffic between them, which the multiverse kinds of section 21 lack.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _phi import phi_subsystem  # noqa: E402

EPS = 0.01
R_SRC = 0.4     # weight of the source on each receiver


def gates(w):
    """Nodes: 0, 1 in universe A; 2, 3 in universe B; 4 the source."""
    def recv(src, own):           # receiver: follows its partner, pulled towards the source
        return lambda b: (1 - R_SRC) * b[own] + R_SRC * b[src]

    def partner(i, other):        # partner copies the receiver, plus a leak w from the other universe
        return lambda b: (1 - w) * b[i] + w * ((b[i] + b[other]) % 2)

    return [recv(4, 1), partner(0, 3), recv(4, 3), partner(2, 1), lambda b: b[4]]


def mutual_information(g, steps, gen):
    s = gen.integers(0, 2, 5)
    joint = np.zeros((2, 2))
    for _ in range(steps):
        p = np.array([gi(s) for gi in g], dtype=float)
        p = EPS + (1 - 2 * EPS) * p
        s = (gen.random(5) < p).astype(int)
        joint[s[0], s[2]] += 1
    joint /= joint.sum()
    px, py = joint.sum(1), joint.sum(0)
    nz = joint > 0
    return float((joint[nz] * np.log2(joint[nz] / np.outer(px, py)[nz])).sum())


def main(quick=False):
    gen = rng(2101)
    g0 = gates(0.0)
    mi = mutual_information(g0, 4000 if quick else 40000, gen)
    pa, pb = phi_subsystem(g0, (0, 1)), phi_subsystem(g0, (2, 3))
    pab = phi_subsystem(g0, (0, 1, 2, 3))
    print(f"no leak: I(receiver A; receiver B) = {mi:.3f} bits; Phi(A) = {pa:.3f}, Phi(B) = {pb:.3f}, "
          f"Phi(A and B) = {pab:.3f}")
    ws = np.linspace(0, 1, 6 if quick else 21)
    whole, part = [], []
    for w in ws:
        g = gates(w)
        whole.append(phi_subsystem(g, (0, 1, 2, 3)))
        part.append(max(phi_subsystem(g, (0, 1)), phi_subsystem(g, (2, 3))))
    fuse = next((w for w, a, b in zip(ws, whole, part) if a > b + 1e-9), None)
    for w, a, b in list(zip(ws, whole, part))[:: (1 if quick else 4)]:
        print(f"leak w = {w:.2f}: Phi(A and B) = {a:.3f}, best single universe = {b:.3f}")
    print(f"one subject across both universes from w ~ {fuse:.2f}" if fuse is not None
          else "no single subject in this range")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(ws, whole, "o-", label="A and B together")
    ax.plot(ws, part, "s-", label="best single universe")
    ax.set(xlabel="leak between universes w", ylabel="Phi (bits, toy measure)",
           title=f"Common source: I = {mi:.2f} bits, yet Phi(A and B) = {pab:.2f} at w = 0")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
