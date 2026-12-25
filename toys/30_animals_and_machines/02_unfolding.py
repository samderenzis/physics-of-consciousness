"""Level 2 - the unfolding argument: same behaviour, different Phi.
Status: [Established] (labels as in the README's label table).

Doerig, Schurger, Hess and Herzog (2019) point out that any recurrent network
run for a fixed number of steps can be "unfolded" into a feed-forward network
with exactly the same input-output behaviour. Integrated information theory
gives the recurrent one Phi > 0 and the feed-forward one Phi = 0, so no test
of behaviour or report can ever tell the two verdicts apart. The toy builds
a three-node recurrent loop (node 0 = XOR of nodes 1 and 2, node 1 copies
node 0, node 2 copies node 1), unfolds it for two steps into nine
feed-forward nodes, checks that all eight starting states give the same
state after two steps, and computes Phi for both with the study's small
Phi measure (toys/_phi.py, not the full IIT 4.0 calculus). The mathematics
is established; what it means for IIT is argued over.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402
from _phi import constant, copy_of, phi, xor_of  # noqa: E402

REC = [xor_of(1, 2), copy_of(0), copy_of(1)]


def step(state):
    b = np.array(state)
    return tuple(int(g(b)) for g in REC)


def unfolded_gates(T=2):
    gates = [constant(0)] * 3                      # layer 0 holds the input; nothing feeds back into it
    for t in range(1, T + 1):
        o = 3 * (t - 1)
        gates += [xor_of(o + 1, o + 2), copy_of(o), copy_of(o + 1)]
    return gates


def run_unfolded(state, T=2):
    gates = unfolded_gates(T)
    b = np.zeros(3 * (T + 1), dtype=int)
    b[:3] = state
    for t in range(1, T + 1):
        for i in range(3):
            b[3 * t + i] = int(gates[3 * t + i](b))
    return tuple(int(x) for x in b[3 * T:3 * T + 3])


def main(quick=False):
    same = 0
    for s in range(8):
        st = tuple((s >> k) & 1 for k in range(3))
        a = step(step(st))
        b = run_unfolded(st)
        same += a == b
    print(f"identical state after two steps for {same} of 8 starting states")
    p_rec, _ = phi(REC)
    p_ff, _ = phi(unfolded_gates())
    print(f"Phi (study's measure, bits): recurrent loop {p_rec:.3f}, unfolded feed-forward copy {p_ff:.3f}")
    fig, ax = plt.subplots(figsize=(5.5, 3.5))
    ax.bar(["recurrent", "unfolded"], [p_rec, p_ff], color=["tab:blue", "tab:gray"])
    ax.set(ylabel="Phi (bits)", title="Same behaviour, different integrated information")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
