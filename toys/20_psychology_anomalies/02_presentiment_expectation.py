"""Level 2 - anticipatory arousal without foresight: the expectation-bias check.
Status: [Established] (labels as in the README's label table).

ESTABLISHED DESIGN ANALYSIS (Dalkvist, Westerlund & Bierman 2002; Wackermann
2002; Mossbridge, Tressoldi & Utts 2012 argue it explains at most a small
part of their meta-analytic effect). In presentiment studies a random
sequence of calm and arousing pictures is shown, and skin conductance or
heart rate is compared in the seconds BEFORE each picture. A higher
pre-stimulus response before arousing pictures looks like sensing the
future.
A person with no foresight but an ordinary "it must be my turn" expectation
grows more aroused the longer a run of calm pictures lasts:
    pre-arousal = b0 + beta * (calm pictures since the last arousing one) + noise.
Two routes turn that into an apparent effect with no foresight:
  * design: when a session holds a FIXED number of each kind (sampling
    without replacement), a long calm run really does make an arousing
    picture more likely next;
  * analysis: averaging within each short session first and then across
    people is biased even when pictures are drawn independently, the same
    finite-sequence selection bias found in "hot hand" data (Miller &
    Sanjurjo 2018).
The toy measures the standardised pre-stimulus difference d for both
designs and both analyses (per-person means, or all trials pooled).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402


def session(g, n_trials, n_arousing, fixed, beta):
    if fixed:
        seq = np.zeros(n_trials, int)
        seq[:n_arousing] = 1
        g.shuffle(seq)
    else:
        seq = (g.random(n_trials) < n_arousing / n_trials).astype(int)
    pre = np.empty(n_trials)
    run = 0
    for i, s in enumerate(seq):
        pre[i] = beta * run + g.normal()
        run = 0 if s else run + 1
    return seq, pre


def effect(g, people, fixed, beta, n_trials=30, n_arousing=10):
    ds, all_s, all_p = [], [], []
    for _ in range(people):
        seq, pre = session(g, n_trials, n_arousing, fixed, beta)
        all_s.append(seq)
        all_p.append(pre)
        if seq.sum() in (0, len(seq)):
            continue
        ds.append(pre[seq == 1].mean() - pre[seq == 0].mean())
    ds = np.array(ds)
    S, P = np.concatenate(all_s), np.concatenate(all_p)
    pooled = (P[S == 1].mean() - P[S == 0].mean()) / P.std()
    se = np.sqrt(1 / (S == 1).sum() + 1 / (S == 0).sum())
    return ds.mean() / ds.std(ddof=1), ds.mean() / (ds.std(ddof=1) / np.sqrt(len(ds))), pooled, pooled / se


def main(quick=False):
    g = rng(2012)
    people = 2000 if quick else 10000
    print(f"{people} simulated participants, 30 trials each, one third arousing; no foresight anywhere")
    print(f"{'design':36s} {'beta':>5s} {'per-person d':>13s} {'z':>6s} {'pooled d':>9s} {'z':>6s}")
    rows = []
    for fixed in (False, True):
        for beta in (0.0, 0.1, 0.3):
            d, z, dp, zp = effect(g, people, fixed, beta)
            name = "fixed 10 of 30, shuffled" if fixed else "each picture drawn independently"
            rows.append((name, beta, d, dp))
            print(f"{name:36s} {beta:5.1f} {d:13.3f} {z:6.1f} {dp:9.3f} {zp:6.1f}")
    print("independent draws + pooled analysis: no effect, as it should be. Fixed counts: an effect under")
    print("either analysis. Per-person averaging: an effect even with independent draws (finite-sequence")
    print("bias). Neither needs foresight; both are removed by independent draws and a pooled or modelled analysis.")
    fig, ax = plt.subplots(figsize=(6, 4))
    for fixed, mk in ((False, "o"), (True, "s")):
        sel = [r for r in rows if ("fixed" in r[0]) == fixed]
        ax.plot([r[1] for r in sel], [r[2] for r in sel], mk + "-", label=sel[0][0] + ", per-person")
        ax.plot([r[1] for r in sel], [r[3] for r in sel], mk + "--", label=sel[0][0] + ", pooled")
    ax.axhline(0, color="k", lw=0.8)
    ax.set(xlabel="strength of 'my turn' expectation (beta)", ylabel="pre-stimulus effect d",
           title="Apparent presentiment from expectation")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
