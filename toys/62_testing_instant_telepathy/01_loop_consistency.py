"""Level 1 - if a message can reach the past, what keeps the past consistent?
Status: [Speculative] (labels as in the README's label table).

A one-bit telepathic message m arrives from the future; the receiver then
acts, and the action decides what is sent back. With probability q the
receiver "bilks": does the opposite of what the message said (the bilking
test of section 20). Two consistency rules from the physics of closed
time-like curves:

  * Deutsch (1991): the loop bit must be a fixed point of the round trip as a
    probability distribution. For any q > 0 the only fixed point is 50/50,
    so the message carries no information: hits sit at chance.
  * Post-selection (Lloyd et al. 2011): only self-consistent histories occur,
    so the message is always right, but the bilking choice is suppressed:
    its observed rate falls from q to 0, whatever device makes the choice.

The toy prints, for a range of q, the hit rate and the information per
message under each rule, and the observed bilking rate. The two rules
predict opposite things for the same experiment, so a bilking test does not
only rule retrocausal telepathy in or out; it says which rule nature uses.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402


def deutsch_fixed_point(q, a=0.5, iters=10000):
    """Probability the loop bit equals the true target; round trip flips agreement with prob q."""
    p = a
    for _ in range(iters):
        p_new = (1 - q) * p + q * (1 - p)
        if abs(p_new - p) < 1e-15:
            break
        p = p_new
    return p


def binary_entropy(p):
    p = np.clip(p, 1e-15, 1 - 1e-15)
    return -(p * np.log2(p) + (1 - p) * np.log2(1 - p))


def postselected(q, n, gen):
    """Simulate: draw bilk choices; keep only consistent histories (no bilk)."""
    bilk = gen.random(n) < q
    kept = ~bilk
    return float(kept.mean()), 0.0       # fraction of histories that survive; observed bilk rate


def trials_to_separate_rules(q, target=1e-6):
    """Trials needed to separate the two rules, at a planned bilking rate q.

    Post-selection predicts every message right and the bilking rate suppressed to zero;
    Deutsch predicts chance hits and bilking at the planned rate. So two counts decide it,
    and each is a run of one outcome: n straight hits has probability 0.5^n under Deutsch,
    and n trials with no bilk has probability (1 - q)^n if nothing suppresses the choice.
    """
    n_hits = int(np.ceil(np.log(target) / np.log(0.5)))
    n_bilk = int(np.ceil(np.log(target) / np.log(1.0 - q)))
    return n_hits, n_bilk


def sample_size_block():
    print("\nhow many trials separate the two rules, if either is right")
    print(f"{'planned bilk rate q':22s} {'hits run':>10s} {'no-bilk run':>13s} {'trials needed':>15s}")
    for q in (0.2, 0.5, 0.8):
        n_hits, n_bilk = trials_to_separate_rules(q)
        print(f"{q:22.2f} {n_hits:10d} {n_bilk:13d} {max(n_hits, n_bilk):15d}")
    assert max(trials_to_separate_rules(0.5)) <= 20, "at q = 0.5 twenty trials should do it"
    print("at one chance in a million, twenty trials settle it at q = 0.5, because each rule predicts an")
    print("unbroken run of one outcome and a run is the cheapest thing in statistics to rule out. The")
    print("arm costs nothing next to the timing arm's millions (toy 62.4), and what it buys is not")
    print("whether telepathy is real but which consistency rule nature uses, if the loop exists at all")


def main(quick=False):
    gen = rng(2204)
    qs = np.array([0.0, 0.01, 0.1, 0.3, 0.5])
    sample_size_block()
    print(f"{'bilk q':>7s} {'Deutsch hits':>13s} {'Deutsch bits':>13s} {'post-sel. hits':>15s} "
          f"{'post-sel. bilk rate':>20s} {'weight kept':>12s}")
    for q in qs:
        h = deutsch_fixed_point(q, a=1.0)
        bits = 1 - binary_entropy(h)
        kept, b = postselected(q, 2000 if quick else 200000, gen)
        print(f"{q:7.2f} {h:13.3f} {bits:13.3f} {1.0:15.3f} {b:20.3f} {kept:12.3f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    qq = np.linspace(0, 0.5, 101)
    ax.plot(qq, [deutsch_fixed_point(q, a=1.0) for q in qq], label="Deutsch: hit rate")
    ax.plot(qq, np.ones_like(qq), label="post-selection: hit rate")
    ax.plot(qq, np.zeros_like(qq), "--", label="post-selection: observed bilking")
    ax.plot(qq, qq, ":", label="bilking intended")
    ax.set(xlabel="intended bilking rate q", ylabel="rate",
           title="Two consistency rules, opposite predictions")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
