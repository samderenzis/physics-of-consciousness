"""Level 4 - can intention bias a random number generator? Power, drift and flexibility.
Status: [Established] (labels as in the README's label table).

ESTABLISHED STATISTICS, applied to the Princeton Engineering Anomalies
Research (PEAR) programme and the Global Consciousness Project (GCP).
A random bit generator gives 1 with probability 1/2 + eps. Detecting eps
with one-sided z_a and power (1 - b) needs about
    N = ((z_a + z_b) / (2 eps))^2  bits.
PEAR reported shifts of the order of 1e-4 per bit (Jahn et al. 1997, JSE 11, 345), which needs
some 10^8 to 10^9 bits; a three-lab replication (Jahn et al. 2000) did
not reproduce it, and a meta-analysis of 380 RNG studies (Bosch,
Steinkamp & Boller 2006) found a tiny pooled effect with the small-study
pattern of publication bias.
The toy shows three things with no intention anywhere:
  (a) the bits needed for eps = 1e-3, 1e-4, 1e-5, and a direct detection of
      eps = 1e-3 in simulated data;
  (b) why PEAR's "tri-polar" design (intend high, intend low, baseline,
      interleaved) cancels a constant hardware bias, and why running the
      conditions in blocks lets a slow drift look like an effect;
  (c) GCP-style event analysis: a Stouffer z summed over many events stays
      near zero when every event's window and statistic are fixed in
      advance, and climbs when some events are analysed with the best of
      a few choices.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402

ZA, ZB = 3.0, 0.8416                                    # one-sided alpha ~0.00135, power 0.8


def bits_needed(eps):
    return ((ZA + ZB) / (2 * eps)) ** 2


def z_of(ones, n):
    return (ones - n / 2) / np.sqrt(n / 4)


def bias_after_xor(eps, n):
    """Bias left after combining n independent bits of bias eps with exclusive-or."""
    return 0.5 * (2.0 * eps) ** n


def whitening_block():
    """What a generator's own hygiene does to a steady nudge."""
    print("(d) whitening, which every careful generator does, against a steady nudge:")
    costs = {}
    for eps in (1e-3, 1e-4):
        left = bias_after_xor(eps, 2)
        raw, whitened = bits_needed(eps), bits_needed(left)
        costs[eps] = whitened / raw
        print(f"    a steady bias of {eps:.0e} becomes {left:.1e} after one exclusive-or"
              f" of two bits, cut by {eps / left:,.0f} times,")
        print(f"    so the bits needed for z = 3 go from {raw:.2e} to"
              f" {whitened:.2e}, a factor of {costs[eps]:.2e}")
    print("    and exclusive-or against a regular template cancels a steady bias exactly,")
    print("    because it lands as +eps on half the samples and -eps on the other half.")
    print("    Whitening removes device drift. A steady nudge looks exactly like device")
    print("    drift, so the same step removes that too, and the record cannot say which.")
    return costs[1e-3], costs[1e-4]


def burst_penalty(duty):
    """How much a window matched to the bursts beats a blind average over all of it."""
    return 1.0 / np.sqrt(duty)


def burst_block():
    """What it costs to average over bursts instead of catching them."""
    print("(e) if the effect arrives in bursts filling a fraction of the recording:")
    rows = []
    for duty in (0.1, 0.01, 1e-3):
        gain = burst_penalty(duty)
        rows.append((duty, gain))
        print(f"    a duty of {duty:<6g} the matched window beats the blind average"
              f" {gain:.1f} times over, so blind needs {1.0 / duty:,.0f} times the recording")
    print("    The remedy is free: log raw samples with timestamps and let the condition")
    print("    pick the window, rather than averaging the whole run into one number.")
    return rows


def main(quick=False):
    g = rng(1979)
    print("(a) bits needed for z = 3 at 80 % power:")
    for eps in (1e-3, 1e-4, 1e-5):
        print(f"    eps = {eps:.0e}: {bits_needed(eps):.2e} bits")
    n = int(bits_needed(1e-3))
    ones = g.binomial(n, 0.5 + 1e-3)
    print(f"    simulated {n:.2e} bits with eps = 1e-3: z = {z_of(ones, n):.2f}")
    # (b) tri-polar design vs blocked design with drift
    runs, per = (300, 100000) if quick else (1200, 100000)
    drift = 1e-3 * np.linspace(0, 1, runs)             # slow warm-up drift in hardware bias
    bias = 1e-4 + drift
    inter = g.permutation(np.repeat([0, 1, 2], runs // 3))
    block = np.repeat([0, 1, 2], runs // 3)            # all "baseline" first, then "low", then "high"
    out = {}
    for name, cond in (("interleaved", inter), ("blocked", block)):
        ones = g.binomial(per, 0.5 + bias[: len(cond)])
        hi = ones[cond == 2].sum() - ones[cond == 1].sum()
        nh = per * (cond == 2).sum()
        z = hi / np.sqrt(2 * nh / 4)
        out[name] = z
        print(f"(b) {name:11s} design, constant bias 1e-4 plus a drift of 1e-3, high minus low: z = {z:+.2f}")
    print("    interleaving cancels both; blocks turn the drift into an apparent effect of intention")
    # (c) GCP-style cumulative z
    events, reps = 500, (20 if quick else 100)
    finals = []
    for r in range(reps):
        zs = g.normal(size=(events, 4)) * 0.6 + g.normal(size=(events, 1)) * 0.8   # 4 correlated choices
        zs = zs / np.sqrt(0.6 ** 2 + 0.8 ** 2)
        fixed = zs[:, 0]
        flex = np.where(g.random(events) < 0.3, zs.max(1), zs[:, 0])
        cf = np.cumsum(fixed) / np.sqrt(np.arange(1, events + 1))
        cx = np.cumsum(flex) / np.sqrt(np.arange(1, events + 1))
        finals.append((cf[-1], cx[-1]))
    finals = np.array(finals)
    print(f"(c) {events} null events, Stouffer z (mean over {reps} runs): every analysis fixed in advance "
          f"{finals[:, 0].mean():+.2f}; best of 4 choices in 30 % of events {finals[:, 1].mean():+.2f}")
    fig, ax = plt.subplots(1, 3, figsize=(16, 4))
    e = np.logspace(-5, -3, 30)
    ax[0].loglog(e, bits_needed(e))
    ax[0].set(xlabel="bias per bit eps", ylabel="bits needed", title="How many bits a tiny bias needs")
    ax[1].plot(cf, label="analysis fixed in advance")
    ax[1].plot(cx, label="some events: best of 4")
    ax[1].axhline(0, color="k", lw=0.8)
    ax[1].set(xlabel="events", ylabel="cumulative Stouffer z", title="Null data, flexible event analysis")
    ax[1].legend()

    # drift: the same hardware warm-up, read two ways
    names = ["interleaved\n(conditions shuffled)", "blocked\n(one condition at a time)"]
    zs_drift = [out["interleaved"], out["blocked"]]
    ax[2].bar(names, zs_drift, color=["tab:green", "tab:red"], width=0.55)
    for x, z in enumerate(zs_drift):
        ax[2].text(x, z + (0.5 if z >= 0 else -0.9), f"z = {z:+.2f}", ha="center", fontsize=9)
    ax[2].axhline(0, color="k", lw=0.8)
    for lev in (1.96, -1.96):
        ax[2].axhline(lev, color="0.5", ls=":", lw=0.9)
    ax[2].text(-0.45, 2.1, "p = 0.05", fontsize=7, color="0.4", ha="left")
    ax[2].set(ylabel="high minus low, in sigma",
              title="The same drift, read two ways")
    ax[2].margins(y=0.22)
    ax[2].tick_params(axis="x", labelsize=8)
    savefig(fig, __file__)
    print()
    cost_mild, cost_fine = whitening_block()
    rows = burst_block()
    print()
    print(f"[figure] one exclusive-or raises the bits a 1e-3 nudge needs by"
          f" {cost_mild:.2e} times and a 1e-4 nudge by {cost_fine:.2e};")
    print(f"         and at a duty of {rows[-1][0]:g} a matched window is worth"
          f" {rows[-1][1]:.0f} blind ones")
    return cost_mild, cost_fine, rows


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
