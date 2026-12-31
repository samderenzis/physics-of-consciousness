"""Level 4 - Your own touch, half a second late, feels like someone else.
Status: [Contested] that this is how a felt presence arises; the delay effects are measured.

A hand strokes; a moment later the touch arrives. The mind learns to expect the touch from the
stroke and takes it away. What it cannot explain is felt as somebody else. The toy delays the
touch by half a second: all at once, creeping in slowly, or by a different random amount every
second. Then it takes the delay away again.

Real people find their own touch more ticklish when it is delayed (Blakemore, Frith and Wolpert
1999), can feel a presence behind them in a similar set-up (Blanke and others 2014), and after getting
used to a delay may feel the effect came before the act (Stetson and others 2006).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

TICK = 0.05          # seconds
LAGS = 24            # the mind looks back 1.2 seconds
LEARN = 0.004


def run(stroke, delay, generator):
    """Learn to expect the touch. Returns the unexplained share and the delay the mind expects."""
    n = len(stroke)
    expect = np.zeros(LAGS)
    expect[0] = 1.0
    late = np.arange(n) - delay
    low = np.clip(np.floor(late).astype(int), 0, n - 1)
    high = np.clip(low + 1, 0, n - 1)
    part = late - np.floor(late)
    touch = (1 - part) * stroke[low] + part * stroke[high] + generator.normal(0, 0.1, n)
    odd, believed = np.zeros(n), np.zeros(n)
    for t in range(LAGS, n):
        recent = stroke[t - LAGS + 1:t + 1][::-1]
        error = touch[t] - expect @ recent
        expect += LEARN * error * recent
        odd[t] = error ** 2
        believed[t] = np.argmax(np.abs(expect))
    window = np.ones(100) / 100
    share = np.convolve(odd, window, "same") / np.maximum(np.convolve(touch ** 2, window, "same"), 1e-9)
    return share, believed * TICK


def main(quick=False):
    g = rng(9204)
    phase = 2400 if quick else 4800
    n = 3 * phase
    minutes = np.arange(n) * TICK / 60
    on, off = phase, 2 * phase
    half = 0.5 / TICK
    free = g.normal(0, 1, n)
    beat = np.sqrt(2) * np.sin(2 * np.pi * np.arange(n) * TICK / 0.5 + np.repeat(g.uniform(0, 6.28, n // 1200 + 1), 1200)[:n])

    sudden = np.where((np.arange(n) >= on) & (np.arange(n) < off), half, 0.0)
    creep = np.interp(np.arange(n), [on, off], [0, half])
    jitter = np.where((np.arange(n) >= on) & (np.arange(n) < off),
                      np.repeat(g.uniform(0, 1.0 / TICK, n // 20 + 1), 20)[:n], 0.0)
    cases = {"All at once": (free, sudden), "Creeping in": (free, creep),
             "Random every second": (free, jitter), "All at once, but stroking twice a second": (beat, sudden)}
    out = {}
    print("Share of the touch the mind cannot explain (0 = all mine, 1 or more = someone else)\n")
    print("  delay                                      before   worst   end of the delay   worst after it is removed")
    for name, (stroke, delay) in cases.items():
        share, believed = run(stroke, delay, g)
        out[name] = share, believed
        print(f"  {name:41s}  {share[on - 600:on - 200].mean():5.2f}   {share[on:off - 60].max():5.2f}   "
              f"{share[off - 600:off - 200].mean():10.2f}   {share[off + 60:off + 900].max():16.2f}")
    share, believed = out["All at once"]
    print(f"\n  just after the delay is removed the mind still expects the touch {believed[off + 20]:.2f} s after")
    print(f"  the stroke, so a touch that is on time feels {believed[off + 20]:.2f} s too early")
    lonely = share[on:off] > 0.5
    print(f"  the sudden ghost lasts about {lonely.sum() * TICK:.0f} seconds")

    print("\nA steady rhythm and a sudden half-second delay: worst share, by the time between strokes")
    for period in (0.25, 0.4, 0.5, 0.6, 0.75, 1.0):
        wave = np.sqrt(2) * np.sin(2 * np.pi * np.arange(n) * TICK / period + 0.4)
        s, _ = run(wave, sudden, g)
        print(f"  {period:.2f} s: {s[on:off - 60].max():.2f}")

    fig, axes = plt.subplots(4, 1, figsize=(7, 10), sharex=True, sharey=True)
    for ax, (name, (share, _)), colour in zip(axes, out.items(), (ORANGE, BLUE, ORANGE, AQUA)):
        faint_grid(ax)
        ax.axvspan(minutes[on], minutes[off], color="#f3f3f3", lw=0)
        ax.fill_between(minutes[60:-60], share[60:-60], color=colour, lw=0, alpha=0.9)
        ax.set_ylim(0, 2.2)
        ax.set_yticks([0, 1, 2])
        ax.set_title(name)
    axes[0].text((minutes[on] + minutes[off]) / 2, 1.8, "touch arrives late", ha="center", color=SOFT)
    axes[0].text(minutes[off] + 0.1, 1.8, "on time again", color=SOFT)
    axes[-1].set_xlabel("Minutes")
    fig.supylabel("How much feels like someone else", fontsize=13)
    finish(fig, __file__, "Delay your own touch and a ghost appears. It comes back when the delay is taken away")


if __name__ == "__main__":
    main(quick=quick_flag())
