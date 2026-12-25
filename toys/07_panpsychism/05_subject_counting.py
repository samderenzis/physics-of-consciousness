"""Level 5 - counting subjects in a modular system as coupling grows.
Status: [Speculative] (labels as in the README's label table).

Three modules, each a pair of nodes that copy each other: (0,1), (2,3),
(4,5). Module k is coupled to module k+1 with strength w: its first node
copies its partner with probability 1 - w and computes XOR(partner, first
node of the next module) with probability w. For each w, the toy runs IIT's
exclusion search (largest-Phi subset is a subject; remove it; repeat) and
counts subjects. The count jumps from 3 to 1 as coupling rises, giving a toy "phase diagram" of how many minds a
system holds, the kind of prediction an IIT-based panpsychism must make.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402
from _phi import phi_subsystem  # noqa: E402


def gates(w, M=3):
    g = []
    for k in range(M):
        a, b, nxt = 2 * k, 2 * k + 1, (2 * k + 2) % (2 * M)
        g.append(lambda s, b=b, nxt=nxt: (1 - w) * s[b] + w * ((s[b] + s[nxt]) % 2))
        g.append(lambda s, a=a: s[a])
    return g


def subjects(g, thresh=0.02):
    left = set(range(len(g)))
    found = []
    while len(left) >= 2:
        best, best_set = 0.0, None
        for r in range(2, len(left) + 1):
            for sub in itertools.combinations(sorted(left), r):
                p = phi_subsystem(g, sub)
                if p > best + 1e-9:
                    best, best_set = p, sub
        if best_set is None or best < thresh:
            break
        found.append((best_set, best))
        left -= set(best_set)
    return found


def main(quick=False):
    ws = np.linspace(0, 1, 5 if quick else 11)
    counts = []
    for w in ws:
        f = subjects(gates(w))
        counts.append(len(f))
        print(f"w = {w:.1f}: {len(f)} subject(s): " + "; ".join(f"{s} Phi {p:.2f}" for s, p in f))
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.step(ws, counts, where="mid")
    ax.set(xlabel="inter-module coupling w", ylabel="number of subjects", yticks=[0, 1, 2, 3],
           title="Subjects after exclusion")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
