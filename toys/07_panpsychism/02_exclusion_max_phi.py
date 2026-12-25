"""Level 2 - IIT's exclusion postulate as a way to count subjects.
Status: [Speculative] (labels as in the README's label table).

Six binary nodes: an XOR triad (0, 1, 2), a copy pair (3, 4) and a node 5
that is only driven by node 0 (a feed-forward hanger-on). For every subset
of two or more nodes the toy computes Phi with the outside treated as noise,
then applies exclusion: the subset with maximal Phi is a subject (a
"complex"); its nodes are removed and the search repeats. Panpsychists who
lean on IIT use this to say which aggregates are subjects and which, like a
rock or a crowd, are not.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402
from _phi import copy_of, phi_subsystem, xor_of  # noqa: E402

GATES = [xor_of(1, 2), xor_of(0, 2), xor_of(0, 1), copy_of(4), copy_of(3), copy_of(0)]


def complexes(gates, thresh=1e-3):
    left = set(range(len(gates)))
    found = []
    while len(left) >= 2:
        best, best_set = 0.0, None
        for r in range(2, len(left) + 1):
            for sub in itertools.combinations(sorted(left), r):
                p = phi_subsystem(gates, sub)
                if p > best + 1e-9 or (abs(p - best) <= 1e-9 and best_set is not None and len(sub) < len(best_set)):
                    best, best_set = p, sub
        if best_set is None or best < thresh:
            break
        found.append((best_set, best))
        left -= set(best_set)
    return found


def main(quick=False):
    table = []
    for r in range(2, 7):
        for sub in itertools.combinations(range(6), r):
            table.append((phi_subsystem(GATES, sub), sub))
    table.sort(reverse=True)
    print("highest-Phi subsets:")
    for p, sub in table[:6]:
        print(f"  {sub}: Phi = {p:.3f}")
    found = complexes(GATES)
    print("subjects after exclusion: " + "; ".join(f"{s} (Phi {p:.3f})" for s, p in found))
    fig, ax = plt.subplots(figsize=(7, 4))
    ps = [p for p, _ in table[:15]]
    ax.barh(range(len(ps)), ps)
    ax.set_yticks(range(len(ps)), [str(s) for _, s in table[:15]], fontsize=7)
    ax.invert_yaxis()
    ax.set(xlabel="Phi (bits)", title="Candidate subjects ranked by Phi")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
