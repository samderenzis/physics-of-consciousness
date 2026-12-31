"""Level 1 - relief at the edge: feeling as the change in how far you are from dying.
Status: [Proposed here].

The affect formula says feeling is error falling. Here the error is replaced by the margin left before
the body fails, and feeling is the rate at which its logarithm changes. The same small recovery then
weighs more the closer the edge. The toy runs one ordinary day and one narrow escape through both.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def old_feeling(margin, dt):
    """Section 28: F = half the squared shortfall, feeling = -dF/dt."""
    return -np.gradient(0.5 * (1 - margin) ** 2, dt)


def new_feeling(margin, dt):
    return np.gradient(np.log(margin), dt)


def main(quick=False):
    print(toy_title(__file__))
    dt = 0.01 if quick else 0.001
    t = np.arange(0, 24, dt)
    day = 0.75 + 0.15 * np.cos(2 * np.pi * t / 6)
    fall = 1 / (1 + np.exp((t - 8) / 0.35))
    rise = 1 / (1 + np.exp(-(t - 14) / 0.35))
    escape = 0.01 + 0.89 * np.maximum(fall, rise)
    for name, m in (("ordinary day", day), ("narrow escape", escape)):
        o, n = old_feeling(m, dt), new_feeling(m, dt)
        print(f"  {name}: strongest relief {o.max():.2f} by the old rule at margin {m[o.argmax()]:.2f}, {n.max():.2f} by the new at margin {m[n.argmax()]:.2f}")
    print(f"  escape over day: old rule {old_feeling(escape, dt).max() / old_feeling(day, dt).max():.1f} times, new rule {new_feeling(escape, dt).max() / new_feeling(day, dt).max():.1f} times")
    step = 0.005
    a, b = np.log((0.01 + step) / 0.01), np.log((0.5 + step) / 0.5)
    print(f"  gaining half a point of margin at 1 % feels {a / b:.0f} times as strong as at 50 %")
    a2, b2 = 0.5 * (0.99 ** 2 - (0.99 - step) ** 2), 0.5 * (0.5 ** 2 - (0.5 - step) ** 2)
    print(f"  by the old rule {a2 / b2:.1f} times")
    print(f"  over a life that ends at a margin of 1 in a million the feelings add to {np.log(1e-6):.1f}, whatever the life was")
    fig, ax = plt.subplots(2, 1, figsize=(11, 6.6), sharex=True, height_ratios=[1, 1.4])
    ax[0].plot(t, 100 * escape, color=SOFT)
    ax[0].set(ylabel="margin left, %", ylim=(0, 100))
    faint_grid(ax[0])
    ax[1].plot(t, old_feeling(escape, dt), color=BLUE)
    ax[1].plot(t, new_feeling(escape, dt), color=ORANGE)
    ax[1].axhline(0, color=SOFT, lw=0.8)
    ax[1].text(14.6, 1.7, "new rule: joy starts at the very bottom", color=ORANGE)
    ax[1].text(14.9, 0.55, "old rule: relief comes with recovery", color=BLUE)
    ax[1].set(xlabel="hours", ylabel="feeling")
    faint_grid(ax[1])
    finish(fig, __file__, "If feeling follows the margin you have left, joy is strongest where life is weakest", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
