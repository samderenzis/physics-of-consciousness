"""Level 3 - who is it now? The winner of the integration contest keeps changing.
Status: [Proposed here].

In integrated information theory the subject is whichever set of cells scores highest at this instant.
The toy runs small noisy networks, scores every set at every step with this study's own measure, and
counts how often the winner changes. Then it tries two cures: a loyalty, so that a rival must win by a
margin, and a memory, so that the score is an average over the recent past. The left panel is an exact formula from Tanabe (2026): too perfect a ring scores nothing.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _phi import cut_probs, node_probs, _kl_bern  # noqa: E402
from _weird import BLUE, GREEN, ORANGE, PINK, SOFT, faint_grid, finish  # noqa: E402


def ring_score(n, sure):
    """System phi of a noisy one-way ring of n cells, each right with chance `sure` (Tanabe 2026)."""
    return np.minimum(2 * sure ** n * np.log2(2 * sure), -n * np.log2(sure))


def scores(net, noise):
    """phi of every set of two or more cells at every state: an array sets x states, and the list of sets."""
    n = len(net)
    gates = [(lambda b, i=i: int(net[i] @ b > net[i].sum() / 2)) for i in range(n)]
    full = node_probs(gates, n, noise)
    sets, out = [], []
    for k in range(2, n + 1):
        for s in itertools.combinations(range(n), k):
            rest = [x for x in range(n) if x not in s]
            p = cut_probs(full, n, rest, list(s)) if rest else full
            best, val = np.full(2 ** n, np.inf), np.zeros(2 ** n)
            for r in range(1, k):
                for a in itertools.combinations(s, r):
                    b = [x for x in s if x not in a]
                    q = cut_probs(p, n, list(a) + rest, b)
                    v = _kl_bern(p[:, b], q[:, b]).sum(1)
                    score = v / min(r, k - r)
                    better = score < best
                    best, val = np.where(better, score, best), np.where(better, v, val)
            sets.append(s)
            out.append(val)
    return np.array(out), sets, full


def reign(table, full, loyalty, steps, seed, memory=0.0):
    """Share of steps at which the winning set changes. A sitting winner must be beaten by `loyalty`; scores are
    averaged over the past, each step keeping a share `memory` of the old average."""
    r = rng(seed)
    n = full.shape[1]
    s, sitting, changes, kept = 0, None, 0, None
    for _ in range(steps):
        s = int(((r.random(n) < full[s]) * (1 << np.arange(n))).sum())
        kept = table[:, s] if kept is None else memory * kept + (1 - memory) * table[:, s]
        top = int(kept.argmax())
        if sitting is None:
            sitting = top
        elif top != sitting and kept[top] > (1 + loyalty) * kept[sitting] + 1e-12:
            sitting, changes = top, changes + 1
    return changes / steps


def main(quick=False):
    print(toy_title(__file__))
    for n in (2, 5, 10):
        e = np.linspace(0.5001, 0.99999, 200001)
        v = ring_score(n, e)
        print(f"  ring of {n}: best when each cell is right {100 * e[v.argmax()]:.1f} % of the time, score {v.max():.2f}; at 99.99 % it scores {ring_score(n, 0.9999):.4f}")
    for e in (0.6, 0.8, 0.9, 0.99):
        k = np.arange(2, 3000)
        v = ring_score(k, e)
        print(f"  cells right {100 * e:.0f} % of the time: best ring has {k[v.argmax()]} cells, score {v.max():.2f}")
    nets, steps, r = (6 if quick else 40), (300 if quick else 3000), rng(7)
    loyal = np.array([0, 0.1, 0.25, 0.5, 1.0, 2.0])
    rate, held = np.empty((nets, len(loyal))), np.empty((nets, 4))
    recall = np.array([0, 3, 10, 30])       # steps the score looks back over
    for i in range(nets):
        net = r.integers(-2, 3, (5, 5)).astype(float)
        np.fill_diagonal(net, 0)
        table, sets, full = scores(net, 0.05)
        rate[i] = [reign(table, full, h, steps, i) for h in loyal]
        held[i] = [reign(table, full, 0, steps, i, 1 - 1 / max(1, m)) for m in recall]
    mid = np.median(rate, 0)
    for h, m, lo, hi in zip(loyal, mid, *np.percentile(rate, (25, 75), 0)):
        print(f"  loyalty {100 * h:.0f} %: the subject changes at {100 * m:.0f} % of steps (middle half of networks {100 * lo:.0f} to {100 * hi:.0f} %)")
    keep = np.median(held, 0)
    for m, v, lo, hi in zip(recall, keep, *np.percentile(held, (25, 75), 0)):
        print(f"  score averaged over {m or 1} steps: it changes at {100 * v:.1f} % of steps (middle half {100 * lo:.1f} to {100 * hi:.1f} %)")
    fig, ax = plt.subplots(1, 2, figsize=(11, 5.4))
    e = np.linspace(0.5, 0.9999, 1000)
    for n, c in ((3, GREEN), (6, BLUE), (13, PINK)):
        v = ring_score(n, e)
        ax[0].plot(100 * e, np.maximum(v, 0), color=c)
        ax[0].text(100 * e[v.argmax()] - 1, v.max() + 0.02, f"{n} cells", color=c, ha="right")
    ax[0].set(xlabel="how reliable each cell is, %", ylabel="integrated information", title="A perfect ring scores nothing", ylim=(0, 1.12))
    faint_grid(ax[0])
    bars = [mid[0], mid[2], mid[4], keep[1], keep[2], keep[3]]
    ax[1].bar(range(6), 100 * np.array(bars), color=[ORANGE, BLUE, BLUE, GREEN, GREEN, GREEN], width=0.65)
    ax[1].set_xticks(range(6), ["now", "25 %", "100 %", "3", "10", "30"])
    for x, v in enumerate(bars):
        ax[1].text(x, 100 * v + 1, f"{100 * v:.0f}", ha="center")
    ax[1].text(1.5, 100 * mid[0] + 7, "a rival must\nwin by", color=BLUE, ha="center")
    ax[1].text(4, 100 * mid[0] + 7, "steps of the past\nthat count", color=GREEN, ha="center")
    ax[1].set(ylabel="steps at which it changes, %", title="Who is it now?")
    ax[1].set_ylim(0, 100 * mid[0] * 1.45)
    ax[1].axhline(0, color=SOFT, lw=0.8)
    faint_grid(ax[1])
    finish(fig, __file__, "The winner keeps changing. Loyalty doesn't cure it. Memory does", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
