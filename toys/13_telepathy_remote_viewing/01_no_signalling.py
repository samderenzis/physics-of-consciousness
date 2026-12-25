"""Level 1 - entanglement cannot carry a message (the no-signalling theorem).
Status: [Established] (labels as in the README's label table).

Alice and Bob share polarisation-entangled photon pairs (singlet state). Alice secretly chooses a measurement
angle (0 or 45 degrees) to "send" a bit. Bob always measures at 22.5 deg.
The toy samples outcomes from quantum mechanics and shows:
  * the joint correlations violate the CHSH bound (S = 2 sqrt 2 > 2), so
    the link is genuinely non-classical;
  * Bob's own outcomes are 50/50 whatever Alice chose: the mutual
    information between Alice's choice and Bob's results is ~0.
Any telepathy that "rides on" entanglement would have to break this theorem,
i.e. quantum mechanics itself.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def sample(a, b, n, gen):
    """Outcomes (+1/-1) for polariser angles a, b (radians): P(same) = sin^2(a - b)."""
    A = gen.choice([-1, 1], size=n)
    p_same = np.sin(a - b)**2
    same = gen.random(n) < p_same
    B = np.where(same, A, -A)
    return A, B


def main(quick=False):
    gen = rng(91)
    n = 20000 if quick else 200000
    deg = np.pi / 180
    def E(a, b):
        A, B = sample(a * deg, b * deg, n, gen)
        return np.mean(A * B)
    a, a2, b, b2 = 0, 45, 22.5, 67.5
    S = abs(E(a, b) - E(a, b2) + E(a2, b) + E(a2, b2))
    print(f"CHSH S = {S:.3f} (classical limit 2, quantum 2.828)")
    bob = {}
    for choice in [0, 45]:
        _, B = sample(choice * deg, 22.5 * deg, n, gen)
        bob[choice] = np.mean(B == 1)
        print(f"Alice uses {choice:2d} deg: Bob sees +1 on {bob[choice]*100:.2f}% of trials")
    p = 0.5 * (bob[0] + bob[45])
    def h(x):
        return -x * np.log2(x) - (1 - x) * np.log2(1 - x)
    mi = h(p) - 0.5 * (h(bob[0]) + h(bob[45]))
    print(f"information Bob gets about Alice's choice: {mi:.2e} bits per pair")
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["Alice 0 deg", "Alice 45 deg"], [bob[0], bob[45]])
    ax.axhline(0.5, color="k", ls=":")
    ax.set(ylim=(0, 1), ylabel="Bob's P(+1)", title="No signalling through entanglement")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
