"""Level 3 - cortex-sparing versus brainstem lesions in a wiring diagram.
Status: [Contested] (labels as in the README's label table).

Merker (2007) and Parvizi and Damasio (2001) argue that arousal and basic
affect depend on upper-brainstem structures (reticular formation, PAG,
superior colliculus), while cortex supplies detailed content. The toy builds
a small rate network: a brainstem hub (B) drives a thalamic relay (T), which
drives four cortical modules (C1 to C4) that excite each other; the hub and
two tectal orienting units (S) also drive behaviour directly. Removing the
cortex leaves the hub's arousal and the orienting response; removing the
upper brainstem (hub and tectum) leaves a cortex with intact wiring but almost
no activity and no orienting. The result follows
from the wiring that was assumed, so the toy shows what the theory says
should happen, not that it does. The real test is lesion data (see the
research programme).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

NAMES = ["B", "T", "C1", "C2", "C3", "C4", "S1", "S2"]


def weights():
    n = len(NAMES)
    W = np.zeros((n, n))
    i = {k: j for j, k in enumerate(NAMES)}
    W[i["T"], i["B"]] = 1.2
    for c in ["C1", "C2", "C3", "C4"]:
        W[i[c], i["T"]] = 0.8
        for d in ["C1", "C2", "C3", "C4"]:
            if c != d:
                W[i[c], i[d]] = 0.15
        W[i["B"], i[c]] = 0.05                     # weak cortical feedback to the hub
    for s in ["S1", "S2"]:
        W[i[s], i["B"]] = 0.9
    W[i["B"], i["S1"]] = W[i["B"], i["S2"]] = 0.1
    return W, i


def run(remove=(), steps=400, g=None, drive=1.0):
    W, i = weights()
    alive = np.ones(len(NAMES))
    for r in remove:
        alive[i[r]] = 0
    x = np.zeros(len(NAMES))
    ext = np.zeros(len(NAMES))
    ext[i["B"]] = drive                          # body and brainstem input to the hub
    hist = []
    for t in range(steps):
        stim = np.zeros(len(NAMES))
        if 200 <= t < 220:
            stim[i["S1"]] = 1.0                      # a sudden stimulus in the visual field
            stim[i["C1"]] = 1.0
        inp = W @ x + ext + stim + g.normal(0, 0.02, len(NAMES))
        x = x + 0.1 * (-x + np.tanh(np.maximum(inp, 0))) 
        x *= alive
        hist.append(x.copy())
    return np.array(hist), i


def main(quick=False):
    g = rng(2803)
    rows = []
    for label, rem in [("intact", ()), ("cortex removed", ("C1", "C2", "C3", "C4")),
                       ("upper brainstem removed", ("B", "S1", "S2"))]:
        h, i = run(rem, g=g)
        arousal = h[150:200, i["B"]].mean()
        cortex = h[150:200, [i[c] for c in ["C1", "C2", "C3", "C4"]]].mean()
        orient = h[200:230, i["S1"]].max() - h[150:200, i["S1"]].mean()
        rows.append((label, arousal, cortex, orient))
        print(f"{label:24s}: hub (arousal) {arousal:.2f}, mean cortex {cortex:.2f}, "
              f"orienting response to the stimulus {orient:.2f}")
    print("these numbers follow from the wiring assumed above; they restate the theory, they do not test it")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    x = np.arange(3)
    for k, (lab, col) in enumerate([("hub (arousal)", "tab:red"), ("cortex", "tab:blue"),
                                    ("orienting", "tab:green")]):
        ax.bar(x + (k - 1) * 0.25, [r[k + 1] for r in rows], 0.25, label=lab, color=col)
    ax.set_xticks(x); ax.set_xticklabels([r[0] for r in rows], fontsize=8)
    ax.set(ylabel="activity", title="What each lesion leaves, under the brainstem-first wiring")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
