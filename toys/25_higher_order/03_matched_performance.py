"""Level 3 - matched performance, different awareness (after Lau & Passingham 2006).
Status: [Contested] (labels as in the README's label table).

Lau & Passingham (2006) used metacontrast masking to find two conditions
where observers discriminated targets equally well but reported seeing them
on different proportions of trials; the difference went with activity in
mid-dorsolateral prefrontal cortex (area 46). A higher-order reading: the
first-order signal is the same, and what changes is the higher-order
evaluation of it. Here two conditions share the same type-1 sensitivity but
differ in (a) the higher-order criterion for calling a stimulus "seen" and
(b) the noise between first-order evidence and the higher-order read-out.
Both give equal d' with different visibility; only (b) also changes meta-d',
so a study that measures meta-d' can tell the two higher-order stories apart.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _sdt import dprime, meta_d, simulate  # noqa: E402


def block(n, d, seen_k, conf_noise, g):
    stim, resp, correct, x, conf = simulate(n, d, conf_noise=conf_noise, rng=g)
    seen = conf > seen_k
    return dprime(stim, resp), meta_d(correct, conf), np.mean(seen), np.mean(correct)


def main(quick=False):
    n = 2000 if quick else 8000
    d = 1.5
    conds = {"A: baseline": (1.0, 0.0), "B: stricter 'seen' criterion": (1.4, 0.0),
             "C: noisier higher-order read-out": (1.0, 1.0)}
    res = {}
    for i, (name, (k, s)) in enumerate(conds.items()):
        res[name] = block(n, d, k, s, rng(2503 + 10 * i))
        dp, md, vis, acc = res[name]
        print(f"{name:34s} d' {dp:.2f}  accuracy {acc:.3f}  'seen' {vis:.2f}  meta-d' {md:.2f}")
    print("A and B: same d', same meta-d', different visibility (criterion story).")
    print("A and C: same d', different meta-d' (read-out story). Both keep performance matched.")
    fig, ax = plt.subplots(figsize=(7, 4))
    names = list(res)
    w = 0.25
    xs = np.arange(len(names))
    ax.bar(xs - w, [res[k][0] for k in names], w, label="d'")
    ax.bar(xs, [res[k][1] for k in names], w, label="meta-d'")
    ax.bar(xs + w, [res[k][2] * 2 for k in names], w, label="P(seen) x 2")
    ax.set_xticks(xs, [k.split(":")[0] for k in names])
    ax.set(title="Equal performance, different awareness", ylabel="value")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
