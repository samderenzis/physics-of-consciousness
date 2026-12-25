"""Level 1 - type-1 and type-2 ROC curves from one signal-detection observer.
Status: [Established] (labels as in the README's label table).

An observer sees evidence x ~ N(+d'/2, 1) on signal trials and N(-d'/2, 1) on
noise trials, says "signal" when x > 0 and rates confidence by |x|.
  * The type-1 ROC plots hits against false alarms as the decision criterion
    moves; its area measures how well the observer sees (d').
  * The type-2 ROC plots P(high confidence | correct) against
    P(high confidence | error) as the confidence criterion moves; its area
    measures how well the observer knows when it is right (meta-d').
When confidence uses the same evidence as the decision, meta-d' equals d' and
the metacognitive efficiency M = meta-d' / d' is 1 (Maniscalco & Lau 2012).
Higher-order theories treat the second level, not the first, as the one that
matters for awareness.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _sdt import dprime, meta_d, simulate, type2_auc  # noqa: E402


def type1_roc(stim, x, crits):
    return ([np.mean(x[stim == 0] > c) for c in crits], [np.mean(x[stim == 1] > c) for c in crits])


def type2_roc(correct, conf, crits):
    return ([np.mean(conf[~correct] > c) for c in crits], [np.mean(conf[correct] > c) for c in crits])


def main(quick=False):
    n = 4000 if quick else 20000
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4))
    for d, col in [(0.5, "tab:gray"), (1.5, "tab:blue"), (2.5, "tab:green")]:
        stim, resp, correct, x, conf = simulate(n, d, rng=rng(2501))
        f1, h1 = type1_roc(stim, x, np.linspace(-4, 4, 81))
        f2, h2 = type2_roc(correct, conf, np.linspace(0, 4, 81))
        a1.plot(f1, h1, color=col, label=f"d' = {d}")
        a2.plot(f2, h2, color=col, label=f"d' = {d}")
        dp, md = dprime(stim, resp), meta_d(correct, conf)
        print(f"true d' {d:.1f}: estimated d' {dp:.2f}, type-2 AUC {type2_auc(correct, conf):.3f}, "
              f"meta-d' {md:.2f}, M = {md / dp:.2f}")
    for a, t in [(a1, "Type 1: hits vs false alarms"), (a2, "Type 2: confident-correct vs confident-error")]:
        a.plot([0, 1], [0, 1], "k:", lw=0.8)
        a.set(xlim=(0, 1), ylim=(0, 1), title=t)
        a.legend(fontsize=8)
    a1.set(xlabel="P(yes | noise)", ylabel="P(yes | signal)")
    a2.set(xlabel="P(high conf | error)", ylabel="P(high conf | correct)")
    print("An observer whose confidence reads the same evidence as its decision has M close to 1.")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
