"""Level 5 - does complexity track reported experience across states?
Status: [Contested] (labels as in the README's label table).

Casali et al. (2013) showed that the perturbational complexity index (PCI)
separates conscious from unconscious conditions, and Siclari et al. (2017)
found that dreaming in NREM sleep goes with less slow-wave activity in a
posterior "hot zone". Ketamine anaesthesia keeps complexity high and people
often report dreams afterwards. The toy invents per-trial complexity values
for seven conditions (means and spread chosen to match the direction of
those findings, not their numbers) and asks how well one threshold on
complexity predicts whether experience is reported. It then adds a
psychedelic condition with complexity above waking, which a threshold rule
calls "more conscious than awake": whether that reading is right is the
contested part.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

# condition: (mean complexity, report rate of any experience)
CONDS = {
    "waking": (0.50, 1.00),
    "REM sleep": (0.46, 0.85),
    "NREM, dream reported": (0.40, 1.00),
    "NREM, nothing reported": (0.30, 0.00),
    "ketamine": (0.44, 0.80),
    "propofol": (0.24, 0.05),
    "xenon": (0.25, 0.05),
}
SD = 0.05


def auc(pos, neg):
    allv = np.concatenate([pos, neg])
    ranks = allv.argsort(kind="stable").argsort(kind="stable") + 1.0
    rp = ranks[:pos.size].sum()
    return (rp - pos.size * (pos.size + 1) / 2) / (pos.size * neg.size)


def main(quick=False):
    g = rng(2905)
    n = 200 if quick else 2000
    C, Rep = [], []
    for name, (m, pr) in CONDS.items():
        c = g.normal(m, SD, n)
        rep = g.random(n) < pr
        C.append(c); Rep.append(rep)
    C, Rep = np.concatenate(C), np.concatenate(Rep)
    a = auc(C[Rep], C[~Rep])
    ths = np.linspace(0.2, 0.55, 351)
    acc = [np.mean((C > t) == Rep) for t in ths]
    tbest = ths[int(np.argmax(acc))]
    print(f"area under the ROC curve for complexity predicting a report: {a:.3f}")
    print(f"best single threshold {tbest:.3f}: classifies {max(acc):.1%} of trials correctly")
    for name, (m, pr) in CONDS.items():
        c = g.normal(m, SD, n)
        print(f"  {name:24s}: above threshold {np.mean(c > tbest):5.1%}, experience reported {pr:.0%}")
    psy = g.normal(0.62, SD, n)
    print(f"psychedelic condition (mean 0.62): above threshold {np.mean(psy > tbest):.0%}, and above the waking "
          f"mean on {np.mean(psy > 0.50):.0%} of trials. A threshold rule cannot say whether that means "
          f"more experience, different experience or neither.")
    fig, ax = plt.subplots(figsize=(7, 4))
    for k, (name, (m, pr)) in enumerate(CONDS.items()):
        ax.scatter(m, pr, s=40)
        ax.annotate(name, (m, pr), fontsize=7, xytext=(3, 3), textcoords="offset points")
    ax.axvline(tbest, color="k", lw=0.6)
    ax.set(xlabel="mean complexity (invented values)", ylabel="share of trials with a report",
           title="One complexity threshold sorts the conditions")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
