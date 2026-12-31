"""Level 2 - Poke a universe whose end is already fixed.
Status: [Speculative] a universe tidy at both ends; after an idea of L. S. Schulman (1999).

Walkers wander at random round a ring. All start in one place. In the second universe all of
them must also finish in one place, so only the histories that do so count. The sums are
exact: p(t, x) is proportional to [what the start allows] times [what the end allows].

A poke is one extra shuffle at a chosen moment. The toy compares the whole history with and
without the poke, and asks at which times the two differ.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, finish  # noqa: E402

RING = 60


def stepper(spread):
    """One moment of wandering: a smooth random step round the ring."""
    d = np.arange(RING)
    d = np.minimum(d, RING - d)
    kernel = np.exp(-d ** 2 / (2 * spread ** 2))
    kernel /= kernel.sum()
    return np.array([np.roll(kernel, i) for i in range(RING)])


def history(moments, poke_at, fixed_end, wander, poke):
    """Where the crowd is at every moment, exactly."""
    steps = [wander] * moments
    if poke_at is not None:
        steps[poke_at] = wander @ poke
    ahead = np.zeros((moments + 1, RING))
    ahead[0, RING // 2] = 1
    for t in range(moments):
        ahead[t + 1] = ahead[t] @ steps[t]
    back = np.ones((moments + 1, RING))
    if fixed_end:
        back[moments] = 0
        back[moments, RING // 2] = 1
        for t in range(moments - 1, -1, -1):
            back[t] = steps[t] @ back[t + 1]
            back[t] /= back[t].max()
    p = ahead * back
    return p / p.sum(axis=1, keepdims=True)


def change(before, after):
    """Share of the crowd that is somewhere else, at each moment."""
    return 0.5 * np.abs(before - after).sum(axis=1)


def main(quick=False):
    moments = 200 if quick else 400
    wander = stepper(1.6)
    poke = stepper(9.0)
    pokes = {"early": moments // 8, "middle": moments // 2, "late": moments - moments // 8}
    results = {}
    for fixed_end in (False, True):
        plain = history(moments, None, fixed_end, wander, poke)
        print("Universe with a fixed end" if fixed_end else "\nOrdinary universe, tidy start only")
        print("  poke      changed before the poke   changed after the poke   (most of the crowd moved, %)")
        for name, at in pokes.items():
            d = change(plain, history(moments, at, fixed_end, wander, poke))
            results[(fixed_end, name)] = d
            print(f"  {name:7s}  {100 * d[:at + 1].max():16.2f}   {100 * d[at + 1:].max():22.2f}")
        results[(fixed_end, "plain")] = plain

    fig, axes = plt.subplots(4, 1, figsize=(7, 10), height_ratios=[1.5, 1, 1, 1], sharex=True)
    axes[0].imshow(results[(True, "plain")].T ** 0.5, aspect="auto", cmap="Blues", origin="lower",
                   extent=(0, 100, 0, 1))
    axes[0].set_yticks([])
    axes[0].set_title("A crowd that starts together and must end together")
    for ax, (name, at) in zip(axes[1:], pokes.items()):
        x = 100 * np.arange(moments + 1) / moments
        two = 100 * results[(True, name)]
        one = 100 * results[(False, name)]
        ax.fill_between(x, two, color=ORANGE, alpha=0.9, lw=0, label="end fixed")
        ax.plot(x, one, color=BLUE, label="ordinary universe")
        ax.axvline(100 * at / moments, color=SOFT, ls="--")
        ax.set_ylim(0, 48)
        ax.text(100 * at / moments + (1.5 if name != "late" else -1.5), 40, "poke",
                ha="left" if name != "late" else "right", color=SOFT)
        ax.set_title(f"{name.capitalize()} poke: % of the crowd moved")
    axes[1].legend(loc="center right")
    axes[-1].set_xlabel("Time, % of the universe's life")
    finish(fig, __file__, "If the end of the universe is fixed, a late poke changes the past instead of the future")


if __name__ == "__main__":
    main(quick=quick_flag())
