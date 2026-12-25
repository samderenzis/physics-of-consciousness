"""Level 5 - Aaronson's "unconscious expander" objection in miniature.
Status: [Contested] (labels as in the README's label table).

IIT assigns Phi from causal structure alone. Here every node is a plain XOR
(parity) of all the other nodes, a densely wired network that does one
trivial computation. Its Phi grows with size, in steps of two nodes, because every balanced
cut severs many links, while a ring of the same XORs stays flat and a
feed-forward XOR chain stays at zero.
Nothing in the expander does anything one would call thinking, and Phi does
not depend on whether it is active or silent (all states are weighted
equally). Scott Aaronson (2014) raised this; Tononi accepted the consequence.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import plt, savefig, quick_flag  # noqa: E402
from _phi import copy_of, phi, xor_of  # noqa: E402


def expander(n):
    """Parity network: node i = XOR of every other node."""
    return [xor_of(*[j for j in range(n) if j != i]) for i in range(n)]


def main(quick=False):
    sizes = list(range(4, 8 if quick else 11))
    exp_, ring, chain = [], [], []
    for n in sizes:
        exp_.append(phi(expander(n))[0])
        ring.append(phi([xor_of((i - 1) % n, (i + 1) % n) for i in range(n)])[0])
        chain.append(phi([copy_of(0)] + [xor_of(0, i - 1) for i in range(1, n)])[0])
        print(f"n = {n:2d}: parity network Phi = {exp_[-1]:6.3f}   XOR ring Phi = {ring[-1]:6.3f}"
              f"   feed-forward XOR chain Phi = {chain[-1]:6.3f}")
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(sizes, exp_, "o-", label="parity network (XOR of all others)")
    ax.plot(sizes, ring, "^-", label="XOR ring")
    ax.plot(sizes, chain, "s-", label="feed-forward XOR chain")
    ax.set(xlabel="nodes", ylabel="Phi (bits)", title="Structure, not behaviour, sets Phi")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
