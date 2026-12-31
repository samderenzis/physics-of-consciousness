"""Level 4 - a world that leans toward being noticed, tested with a promise.
Status: [Speculative].

If outcomes that somebody will notice come up a little more often, a person could tilt chance by
promising to look only at heads and wipe the rest unseen. The toy sizes that test, and asks whether
the idea contradicts itself when the promise is made after the coins have landed.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

Z = 1.645 + 0.842


def share(chi):
    """Chance of heads when only heads will be seen: even odds times e^chi for the noticed side."""
    return np.exp(chi) / (1 + np.exp(chi))


def later_choice(chi, n, rule):
    """n coins lie sealed; `rule(heads)` says whether the box will be opened. Chance of each count of heads.

    Each coin in an opened box counts as noticed if it is heads, so a history weighs e^(chi * heads)."""
    k = np.arange(n + 1)
    logw = np.array([sum(np.log(np.arange(n - j + 1, n + 1))) - sum(np.log(np.arange(1, j + 1))) for j in k])
    logw = logw + chi * k * np.array([rule(j) for j in k])
    w = np.exp(logw - logw.max())
    return k, w / w.sum()


def main(quick=False):
    print(toy_title(__file__))
    tries = 10.0 ** np.arange(4, 11)
    smallest = 4 * Z / (2 * np.sqrt(tries))
    for t, c in zip(tries, smallest):
        print(f"  {t:.0e} coins, heads shown and tails wiped: a pull of {c:.1e} would show")
    old = 12571 * 100
    print(f"  One large test, {old:,} quantum bits with both outcomes on show, says nothing here: both sides were noticed.")
    chi, n = 0.02, 400
    plans = {"never opened": lambda h: 0, "opened whatever": lambda h: 1, "opened only if heads are few": lambda h: int(h <= n / 2),
             "opened only if heads are many": lambda h: int(h > n / 2)}
    mean = {}
    for name, rule in plans.items():
        k, p = later_choice(chi, n, rule)
        mean[name] = (k * p).sum() / n
        print(f"  pull {chi}, box of {n}, {name:30s} heads {100 * mean[name]:.2f} %, chances add to {p.sum():.6f}")
    r = rng(1)
    m = 200000 if quick else 2000000
    print(f"  Checked by throwing {m:,} coins with a pull of {chi}: {100 * (r.random(m) < share(chi)).mean():.2f} % heads against {100 * share(chi):.2f} % by the formula")
    fig, ax = plt.subplots(1, 2, figsize=(12, 5.8), gridspec_kw={"width_ratios": [1, 1.1]})
    ax[0].loglog(tries, smallest, "o-", color=BLUE, ms=8)
    ax[0].text(7e8, 1.45e-4, "one evening with\na quantum chip", color=ORANGE, ha="right", va="center", fontsize=12)
    ax[0].plot(1e9, smallest[5], "o", ms=13, color=ORANGE)
    ax[0].set(xlabel="coins thrown", ylabel="smallest pull that would show", title="How small a pull can be seen")
    faint_grid(ax[0], "both")
    names = list(mean)
    ax[1].barh(range(4), [100 * mean[k] - 50 for k in names], color=[SOFT, BLUE, ORANGE, BLUE], height=0.6)
    ax[1].set_yticks(range(4), [k.replace("only if", "only\nif") for k in names])
    ax[1].axvline(0, color=SOFT, lw=1)
    ax[1].set(xlabel="heads above half, in points", title="Deciding afterwards never makes nonsense")
    faint_grid(ax[1], "x")
    finish(fig, __file__, "Promise to look only at heads. If the world leans toward being seen, the coin knows", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
