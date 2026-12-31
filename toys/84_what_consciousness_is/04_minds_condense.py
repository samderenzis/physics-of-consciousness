"""Level 4 - minds condense, like drops.
Status: [Proposed here].

A small drop in cold steam boils away again. A drop past a certain size grows. The gain goes with its
bulk and the cost with its skin. The toy says the same of small minds joining. The skin of a group of
brain regions is the wiring that leaves it, measured here on the human wiring map.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, GREEN, ORANGE, SOFT, faint_grid, finish  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))), "data")
SIZES = {"worm": 302, "fly": 1.4e5, "mouse": 7e7, "person": 8.6e10}   # nerve cells, round figures


def wiring():
    v = np.loadtxt(os.path.join(DATA, "section57_human_wiring.csv"), delimiter=",")
    w = np.where(v > 0, np.exp(v) - 1, 0)
    return (w + w.T) / 2


def skin(w):
    """Wiring that leaves a group of 1, 2, 4 ... regions, each group grown to keep its skin small."""
    n = len(w)
    out = np.empty((n, n // 4))
    for seed in range(n):
        group = [seed]
        for k in range(n // 4):
            inside = np.zeros(n, bool)
            inside[group] = True
            out[seed, k] = w[inside][:, ~inside].sum()
            rest = np.nonzero(~inside)[0]
            group.append(rest[(w[rest][:, inside].sum(1) / w[rest].sum(1)).argmax()])
    return out


def least(ratio, power):
    """Smallest group that grows: gain n, cost ratio * n**power."""
    return (power * ratio) ** (1 / (1 - power))


def grow(start, ratio, power, heat, steps, runs, seed):
    """Share of groups starting at a size that go on to grow, when parts join and leave with these odds."""
    r = rng(seed)
    n = np.full(runs, float(start))
    top = 5 * least(ratio, power)
    for _ in range(steps):
        live = (n > 1) & (n < top)
        slope = 1 - ratio * power * n ** (power - 1)
        n += live * np.where(r.random(runs) < 1 / (1 + np.exp(-slope / heat)), 1, -1)
    return (n >= top).mean()


def main(quick=False):
    print(toy_title(__file__))
    s = skin(wiring())
    k = np.arange(1, s.shape[1] + 1)
    mean = np.exp(np.log(s).mean(0))
    power = np.polyfit(np.log(k), np.log(mean), 1)[0]
    each = [np.polyfit(np.log(k), np.log(row), 1)[0] for row in s]
    print(f"  human wiring: the skin of a group of n regions grows as n to the {power:.3f} (middle half of starts {np.percentile(each, 25):.2f} to {np.percentile(each, 75):.2f})")
    for name, n in SIZES.items():
        print(f"  if the {name} ({n:.3g} cells) were just big enough, skin would cost {n ** (1 - power) / power:.1f} times what bulk brings")
    ratio = 4.0
    n0 = least(ratio, power)
    print(f"  a cost of {ratio:.0f} makes the smallest lasting group {n0:.0f} parts")
    for r in (10, 30, 100):
        print(f"  a cost of {r}: {least(r, power):.3g} parts")
    starts = n0 * np.array([0.25, 0.5, 0.75, 1, 1.25, 1.5, 2, 3])
    odds = np.array([grow(round(a), ratio, power, 0.4, 4000 if quick else 20000, 300 if quick else 3000, i) for i, a in enumerate(starts)])
    for a, o in zip(starts, odds):
        print(f"  starting with {a:.0f} parts: {100 * o:.0f} % grow, the rest fall apart")
    fig, ax = plt.subplots(1, 2, figsize=(11, 5.4))
    x = np.linspace(0.01, 3.2, 300) * n0
    y = ratio * x ** power - x
    ax[0].plot(x, y, color=BLUE)
    ax[0].plot([n0], [ratio * n0 ** power - n0], "o", color=ORANGE, ms=10)
    ax[0].text(n0 * 1.05, y.max() * 1.06, "the smallest that lasts", color=ORANGE, ha="center")
    ax[0].text(n0 * 0.22, y.max() * 0.25, "falls\napart", color=SOFT)
    ax[0].text(n0 * 2.0, y.max() * 0.93, "grows", color=GREEN)
    ax[0].set(xlabel="parts joined", ylabel="cost of joining, less the gain", title="Skin costs, bulk pays", ylim=(0, y.max() * 1.2))
    faint_grid(ax[0])
    ax[1].plot(starts, 100 * odds, "o-", color=GREEN)
    ax[1].axvline(n0, color=ORANGE, lw=1, ls="--")
    ax[1].set(xlabel="parts to start with", ylabel="groups that go on to grow, %", title="Below the size it dissolves", ylim=(-3, 105))
    faint_grid(ax[1])
    finish(fig, __file__, "If joining works like condensing, there is a smallest mind, and it can be started with a seed", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
