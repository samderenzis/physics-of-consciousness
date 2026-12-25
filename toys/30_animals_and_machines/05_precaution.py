"""Level 5 - a precautionary rule: when does the chance of sentience call for care?
Status: [Proposed here] (labels as in the README's label table).

Birch (2024) argues for precaution toward "sentience candidates": where there
is a realistic possibility of sentience, proportionate steps are owed. A
simple decision version: take a protective step when p x H > C, where p is
the credence that the system can suffer, H the harm prevented if it can and
C the cost of the step. So the threshold is p* = C / H. With p uncertain
(toy 30.4), the toy reports, for each system and several cost-to-harm
ratios, the share of theory weightings under which precaution is called
for. Nobody knows how an indicator score maps to a credence, so it uses two
mappings: lenient (p equals the weighted score) and strict (p equals the
score to the fourth power, so a system needs nearly all of a theory's
indicators). The values are illustrative and describe kinds of system, not
any species or deployed product; the point is the shape of the decision.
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
    g = rng(3005)
    W = g.dirichlet(np.ones(len(ths)), 2000 if quick else 20000)
    ratios = [0.01, 0.1, 0.3, 0.6]
    table = {}
    for name, power in [("lenient", 1), ("strict", 4)]:
        print(f"{name} mapping (p = score^{power}): share of theory weightings that call for care, "
              f"at cost/harm {', '.join(f'{r:g}' for r in ratios)}")
        for s, d in sc.items():
            p = (W @ np.array([d[t] for t in ths])) ** power
            row = [float(np.mean(p > r)) for r in ratios]
            table[(name, s)] = row
            print(f"  {s:34s}: " + ", ".join(f"{x:.0%}" for x in row))
    print("the verdict for the middle rows turns on the mapping and the cost ratio, which no theory supplies")
    fig, ax = plt.subplots(1, 2, figsize=(9, 4), sharey=True)
    for k, name in enumerate(["lenient", "strict"]):
        for s in sc:
            ax[k].plot(ratios, table[(name, s)], "o-", label=s)
        ax[k].set_xscale("log")
        ax[k].set(xlabel="cost of the protective step / harm prevented", title=f"{name} mapping")
    ax[0].set_ylabel("share of weightings that call for care")
    ax[1].legend(fontsize=6)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
