"""Level 2 - blindsight as seeing without knowing that you see: d' > 0 with meta-d' near 0.
Status: [Contested] (labels as in the README's label table).

Patients with damage to primary visual cortex can point to or discriminate
stimuli in the blind field well above chance while saying they see nothing
and wagering as if guessing (Weiskrantz; Persaud, McLeod & Cowey 2007).
In signal-detection terms the first-order channel still carries information
(d' > 0) but the channel that feeds confidence does not (meta-d' near 0).
Here confidence is read from the evidence plus extra noise of growing size;
d' stays fixed while meta-d' and M fall towards zero. Higher-order theories
read this as a missing higher-order representation; first-order theories
read it as degraded first-order experience, so the label is Contested.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _sdt import dprime, meta_d, simulate  # noqa: E402


def main(quick=False):
    n = 4000 if quick else 20000
    d = 1.5
    noises = [0.0, 0.5, 1.0, 2.0, 4.0, 8.0, 32.0]
    ds, mds = [], []
    for s in noises:
        stim, resp, correct, x, conf = simulate(n, d, conf_noise=s, rng=rng(2502))
        dp, md = dprime(stim, resp), meta_d(correct, conf)
        ds.append(dp)
        mds.append(md)
        print(f"confidence noise sd {s:5.1f}: d' {dp:.2f}, meta-d' {md:.2f}, M {md / dp:.2f}, "
              f"accuracy {np.mean(correct):.2f}")
    print("Accuracy and d' do not change; only the second-order read-out degrades. "
          "At large noise the observer performs at about 77 % correct while its confidence tells it nothing.")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.semilogx([max(s, 0.1) for s in noises], ds, "o-", label="d' (type 1)")
    ax.semilogx([max(s, 0.1) for s in noises], mds, "s-", label="meta-d' (type 2)")
    ax.set(xlabel="noise added to the confidence channel (sd; 0 shown at 0.1)", ylabel="sensitivity",
           title="Blindsight: performance without metacognitive access")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
