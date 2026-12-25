"""Level 3 - how far the theories' verdicts diverge for each kind of system.
Status: [Proposed here] (labels as in the README's label table).

Using the illustrative indicator scores of toy 30.1, each theory gives a
verdict "candidate" when at least half of its indicators are present. For
each system the toy counts how many of the eight theories call it a
candidate and the spread between the highest and lowest score. A system all
theories agree on (an adult human, a feed-forward classifier) is easy; a
system they split on is where the theories, not the system, need testing.
The toy also reports how often each pair of theories agrees across the six
systems.
"""
import os
import sys
import importlib.util

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "indicators", os.path.join(os.path.dirname(os.path.abspath(__file__)), "01_indicator_matrix.py"))
_ind = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ind)


def main(quick=False):
    sc = _ind.theory_scores()
    ths = list(_ind.THEORIES)
    short = [t.split(" (")[0] for t in ths]
    counts = []
    for s, d in sc.items():
        v = np.array([d[t] for t in ths])
        yes = int((v >= 0.5).sum())
        counts.append(yes)
        print(f"{s:34s}: candidate for {yes} of {len(ths)} theories; scores range {v.min():.2f} to {v.max():.2f}")
    V = np.array([[sc[s][t] >= 0.5 for t in ths] for s in sc])
    agree = (V[:, :, None] == V[:, None, :]).mean(0)
    i, j = np.unravel_index(np.argmin(agree + np.eye(len(ths))), agree.shape)
    print(f"least-agreeing pair: {short[i]} and {short[j]}, same verdict on {agree[i, j]:.0%} of systems")
    print(f"mean pairwise agreement {agree[np.triu_indices(len(ths), 1)].mean():.0%}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.barh(list(sc), counts, color="tab:blue")
    ax.set(xlabel="theories that call it a candidate (of 8)", title="Where the theories split")
    ax.tick_params(axis="y", labelsize=7)
    fig.tight_layout()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
