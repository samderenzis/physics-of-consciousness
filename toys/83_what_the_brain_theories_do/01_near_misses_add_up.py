"""Level 1 - near misses add up, for a third of a second.
Status: [Proposed here].

The workspace catches fire or it does not. This toy asks what happens to the sparks that fail. Each
hidden flash leaves something, which leaks away. The leak is fitted to three published averages
(Pang and Elntib 2021, experiment 1) and then has to predict their experiment 2, unseen by the fit.
Then it asks how much could be kept in a slow pot, for a hunch that turns up hours later.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, quick_flag, toy_title  # noqa: E402
from _weird import BLUE, GREEN, ORANGE, SOFT, faint_grid, finish  # noqa: E402
from _common import plt  # noqa: E402
from scipy.optimize import least_squares  # noqa: E402
from scipy.stats import norm  # noqa: E402

GAPS = np.geomspace(7, 8337, 20)      # ms; the paper gives the ends and the number, equal ratios are assumed
EXP1 = {1: 11.9, 5: 43.1, 10: 48.9}   # % letters named, averaged over the 20 gaps
EXP2 = {1: 15.0, 10: 56.67}           # % letters named, averaged over gaps of 35, 70 and 139 ms


def pile(n, gap, leak, slow=0.0):
    """What n equal sparks leave at the last one: each fades as exp(-gap/leak); a share `slow` never fades."""
    r = np.exp(-np.asarray(gap, float) / leak)
    fast = np.where(r > 1 - 1e-12, n, (1 - r ** n) / (1 - np.minimum(r, 1 - 1e-12)))
    return (1 - slow) * fast + slow * n


def named(evidence, need, gain):
    """% of letters named, with 1 in 26 by luck."""
    return 100 * (1 / 26 + 25 / 26 * norm.cdf(gain * evidence - need))


def fit():
    def miss(p):
        leak, need, gain = np.exp(p[0]), p[1], np.exp(p[2])
        return [named(pile(n, GAPS, leak), need, gain).mean() - v for n, v in EXP1.items()]
    best = min((least_squares(miss, [np.log(t), 2.0, np.log(g)]) for t in (60, 150, 400) for g in (0.3, 1.0)), key=lambda s: s.cost)
    return np.exp(best.x[0]), best.x[1], np.exp(best.x[2]), float(np.sqrt(2 * best.cost))


def main(quick=False):
    print(toy_title(__file__))
    leak, need, gain, off = fit()
    print(f"  fitted to experiment 1: leak {leak:.0f} ms, misfit {off:.2f} points in all")
    # experiment 2 has a stronger mask: only the need is reset, from its own single-flash figure
    need2 = gain - norm.ppf((EXP2[1] / 100 - 1 / 26) * 26 / 25)
    guess = named(pile(10, [35, 70, 139], leak), need2, gain)
    print(f"  predicted for ten flashes in experiment 2: {guess.mean():.1f} %, measured {EXP2[10]} %")
    print(f"  difference {guess.mean() - EXP2[10]:+.1f} points; bar set beforehand 10")
    for g in (700, 2000, 8337):
        print(f"  ten flashes {g} ms apart leave {pile(10, g, leak):.3f} sparks, {named(pile(10, g, leak), need, gain):.1f} % named")
    # the largest slow share that keeps the far end within 5 points of a single flash
    shares = np.linspace(0, 0.3, 3001 if not quick else 301)
    lift = np.array([named(pile(10, 8337, leak, s), need, gain) - EXP1[1] for s in shares])
    cap = shares[np.nonzero(lift <= lift[0] + 5)[0].max()]
    print(f"  a slow pot may hold at most {100 * cap:.1f} % of each spark, or ten flashes 8 s apart would be seen 5 points more often")
    print(f"  at that share, near misses needed to do the work of ten quick ones: {pile(10, 35, leak) / cap:.0f}")

    fig, ax = plt.subplots(1, 2, figsize=(11, 5.4))
    g = np.geomspace(7, 8337, 200)
    for n, c in ((10, BLUE), (5, GREEN), (1, SOFT)):
        ax[0].plot(g, named(pile(n, g, leak), need, gain), color=c, lw=2.5)
        x, up = {10: (7.5, 2), 5: (7.5, -14), 1: (7.5, 2)}[n]
        ax[0].text(x, named(pile(n, 7, leak), need, gain) + up, f"{n} flash{'es' if n > 1 else ''}", color=c, va="bottom")
    ax[0].set_xscale("log")
    ax[0].set_xticks([10, 100, 1000], ["10 ms", "100 ms", "1 second"])
    ax[0].set_ylim(0, 112)
    ax[0].set(xlabel="gap between flashes", ylabel="letters named, %", title="Close together, unseen flashes add up")
    faint_grid(ax[0])
    ax[1].plot(100 * shares, lift, color=ORANGE, lw=2.5)
    ax[1].axhline(lift[0] + 5, color=SOFT, lw=1, ls="--")
    ax[1].text(29, lift[0] + 6, "would have shown in the data", ha="right", color=SOFT)
    ax[1].plot([100 * cap], [lift[0] + 5], "o", color=ORANGE, ms=9)
    ax[1].set(xlabel="share kept for good, %", ylabel="extra letters named, points", title="How much could be kept for a hunch?")
    faint_grid(ax[1])
    finish(fig, __file__, "Sparks that fail to catch are not lost at once. They are nearly all gone in half a second", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
