"""Level 3 - Wigner's friend: where the two stories make different predictions.
Status: [Contested] (labels as in the README's label table).

The friend measures a qubit in (|0> + |1>)/sqrt2 inside a sealed lab. If the
friend's measurement is unitary, the lab ends in (|0,F0> + |1,F1>)/sqrt2 and
Wigner, measuring the whole lab in the basis containing that state, gets the
"+" outcome every time. If the friend's consciousness collapsed the state,
the lab is in a 50/50 mixture and Wigner gets "+" only half the time. The
difference is real in principle; it is untestable in practice because the
"friend" would need full quantum control. Bong et al. (2020) ran a version
with a photon as the "friend".
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(7)
    n = 1000 if quick else 10000
    plus = np.array([1, 0, 0, 1]) / np.sqrt(2)          # |0,F0> + |1,F1>
    unitary_state = plus
    p_unitary = abs(np.vdot(plus, unitary_state))**2
    rho_collapse = 0.5 * (np.outer([1, 0, 0, 0], [1, 0, 0, 0]) + np.outer([0, 0, 0, 1], [0, 0, 0, 1]))
    p_collapse = float(plus @ rho_collapse @ plus)
    hits_u = (gen.random(n) < p_unitary).mean()
    hits_c = (gen.random(n) < p_collapse).mean()
    print(f"Wigner's '+' rate, friend unitary : {hits_u:.3f} (theory {p_unitary:.2f})")
    print(f"Wigner's '+' rate, friend collapses: {hits_c:.3f} (theory {p_collapse:.2f})")
    print("The unitary rate is an identity, not a measurement: the unitary lab state IS the '+'")
    print("state, so p = |<+|+>|^2 = 1 for any normalised state, and sampling against 1 cannot")
    print("return anything else. The collapse arm is a real draw: p = <+|rho|+> = 0.50 and the")
    print("sampled rate differs from it. Only the second arm shows the toy computing anything.")
    fig, ax = plt.subplots(figsize=(5, 3.5))
    ax.bar(["friend unitary", "friend collapses"], [hits_u, hits_c], color=["tab:blue", "tab:red"])
    ax.set(ylabel="P(Wigner sees '+')", ylim=(0, 1.05), title="Wigner's friend")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
