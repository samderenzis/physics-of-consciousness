"""Level 3 - when do two subjects fuse into one? A bridge-strength sweep.
Status: [Speculative] (labels as in the README's label table).

Two XOR triads, A = (0, 1, 2) and B = (3, 4, 5). Nodes 0 and 3 are bridged
with strength w in [0, 1]: node 0 computes XOR(1, 2) with probability 1 - w
and XOR(1, 2, 3) with probability w (node 3 symmetrically). For each w the
toy compares Phi of the whole six-node system with Phi of each triad.
Under exclusion there is one subject when the whole wins and two when the
triads win. The switch is sharp: IIT-style panpsychism predicts that
subject boundaries move discontinuously as physical coupling changes, a
version of the "split-brain"/"brain-bridging" thought experiment.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402
from _phi import phi, phi_subsystem  # noqa: E402


def gates(w):
    def mix(i, j, k):
        return lambda b: (1 - w) * ((b[i] + b[j]) % 2) + w * ((b[i] + b[j] + b[k]) % 2)

    def xr(i, j):
        return lambda b: (b[i] + b[j]) % 2

    return [mix(1, 2, 3), xr(0, 2), xr(0, 1), mix(4, 5, 0), xr(3, 5), xr(3, 4)]


def main(quick=False):
    ws = np.linspace(0, 1, 6 if quick else 21)
    whole, part = [], []
    for w in ws:
        g = gates(w)
        whole.append(phi(g)[0])
        part.append(max(phi_subsystem(g, (0, 1, 2)), phi_subsystem(g, (3, 4, 5))))
    switch = None
    for w, a, b in zip(ws, whole, part):
        n_subj = 1 if a > b else 2
        if n_subj == 1 and switch is None:
            switch = w
        print(f"bridge w = {w:.2f}: Phi(whole) = {a:.3f}, Phi(triad) = {b:.3f} -> {n_subj} subject(s)")
    print(f"fusion threshold: w ~ {switch}" if switch is not None else "no fusion in this range")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(ws, whole, "o-", label="whole system")
    ax.plot(ws, part, "s-", label="best single triad")
    ax.set(xlabel="bridge strength w", ylabel="Phi (bits)", title="Two subjects or one?")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
