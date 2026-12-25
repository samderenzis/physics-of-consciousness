"""Level 4 - how much a pooled credence would depend on how the theories are weighted.
Status: [Proposed here] (labels as in the README's label table).

A single "probability of consciousness" for a system would need a weight
for each theory. Nobody knows those weights. The toy draws the weights from
a flat Dirichlet distribution (every weighting equally likely), forms the
weighted average of the per-theory scores of toy 30.1 for each draw, and
reports the 5 % to 95 % range of the result. A wide range is the reason the
study reports a profile per theory and never one pooled number.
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
    g = rng(3004)
    W = g.dirichlet(np.ones(len(ths)), 2000 if quick else 20000)
    ranges = {}
    for s, d in sc.items():
        v = np.array([d[t] for t in ths])
        p = W @ v
        lo, hi = np.percentile(p, [5, 95])
        ranges[s] = (lo, np.median(p), hi)
        print(f"{s:34s}: weighted score 5-95 % range {lo:.2f} to {hi:.2f} (median {np.median(p):.2f}); "
              f"with all weight on one theory it could be anywhere from {v.min():.2f} to {v.max():.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    names = list(ranges)
    for k, n in enumerate(names):
        lo, md, hi = ranges[n]
        ax.plot([lo, hi], [k, k], color="tab:blue", lw=3)
        ax.plot(md, k, "ko", ms=4)
    ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontsize=7)
    ax.set(xlabel="weighted score", xlim=(0, 1), title="A pooled number depends on the weights chosen")
    fig.tight_layout()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
