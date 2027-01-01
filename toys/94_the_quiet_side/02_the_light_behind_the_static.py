"""Level 2 - The light behind the static: noise falls, and an even glow that it was hiding shows, first in the middle of sight.
Status: [Proposed here] Averaging over many cells beats noise, and the middle of sight has the most cells: both established. The glow is put in.

MEASURED. The brain's map of sight: cells for a square degree thin out as 1 / (E + 0.75)^2 from the middle (Horton & Hoyt 1991).
BORROWED. Averaging n cells lowers noise by the root of n. The best guess from noisy cells is the signal times S / (1 + S).
STRETCHED. Let a faint glow fill everything, the same in every direction, and let the body's noise hide it. Nothing round and nothing in
the middle is put in. Then let the noise fall 25 times. This is the reverse of Blackmore and Troscianko's idea of 1989, where the noise
rises and IS the light. Rival: the same eye and glow with steady noise. Two more are run: a brain whose map is even, and a glow that
brightens while the noise stays.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _sides import FALL, HH, START, edge_of, fall_evenly, film, seen  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def by_cells(quieter, theta, cells, g):
    """A check with real noisy cells: average the ones serving a square degree, then make the best guess."""
    n = np.maximum(1, np.round(cells / (theta + HH) ** 2)).astype(int)
    noise = np.sqrt(cells) / (START + HH) / quieter                  # so that S = 1 at START when nothing has got quieter
    got = 1 + noise * g.standard_normal((4000, len(theta))) / np.sqrt(n)
    s = n / noise ** 2
    return (got * s / (1 + s)).mean(0)


def main(quick=False):
    print(toy_title(__file__))
    S, g = sky(), rng(942)
    q = fall_evenly()
    e = edge_of(q)
    v = verdict(film(q, S), S)
    print(f"the noise falls {FALL:.0f} times and the light grows from {e[0]:.1f} to {e[-1]:.1f} degrees in radius")
    print(say("the body's noise falls", v))
    for looks in (1, 10, 100):
        print(say(f"with its grain, averaged over {looks} look{'s' * (looks > 1)}", verdict(film(q, S, gen=g, looks=looks), S)))
    print(say("the noise comes back", verdict(film(q[::-1], S), S)))
    print(say("dull: the noise stays as it is", verdict(film(np.ones(40), S), S)))
    even = np.array([np.full_like(S["theta"], 1 / (1 + (START + HH) ** 2 / x ** 2)) * S["ok"] for x in q])
    print(say("a brain with an even map", verdict(even, S)))
    print("  a glow that brightens 25 times while the noise stays gives exactly the first film: only the ratio counts")
    t = np.array([0.0, 2, 5, 10, 20, 40, 80])
    print("check, made of noisy cells one by one, against the formula, 10 times quieter: "
          + ", ".join(f"{a:.0f} deg {x:.2f}/{y:.2f}" for a, x, y in zip(t, by_cells(10, t, 4e4, g), seen(t, edge_of(10.0)))))
    print("how much quieter for how large a light: " + ", ".join(f"{a} deg: {(a + HH) / (START + HH):.0f} times" for a in (5, 10, 20, 45, 90)))
    c, m = sky(3.0), 60 if quick else 300
    hit = grow = 0
    for _ in range(m):
        w = verdict(film(fall_evenly(10 ** g.uniform(np.log10(2), 3)), c, start=10 ** g.uniform(-1, 1)), c)
        hit, grow = hit + w["tunnel"], grow + w["grows"]
    print(f"first size and fall by dice: {hit} of {m} make a tunnel, {grow} grow")
    u = np.linspace(0, 1, 400)
    a = edge_of((80.75 / 5.75) ** u, 5.0)
    print(f"from 5 to 80 degrees, half the final size comes after {100 * np.interp(40, a, u):.0f} % of the time. The brain's wave has the same curve, to the last digit")

    fig = plt.figure(figsize=(12.5, 8.4))
    gs = fig.add_gridspec(2, 5, height_ratios=[1, 1.35])
    k = [0, 14, 24, 32, 39]
    grain = film(q, S, gen=rng(9420), looks=6)
    strip([fig.add_subplot(gs[0, i]) for i in range(5)], np.clip(grain, 0, 1.15), S, k,
          [f"{q[i]:.0f} times quieter" if i else "the body's full noise" for i in k])
    ax = fig.add_subplot(gs[1, :3])
    th = np.linspace(0, 90, 300)
    for x, col in ((1, SOFT), (3, "#c9a37f"), (8, ORANGE), (25, BLUE)):
        ax.plot(th, 100 * seen(th, edge_of(x)), color=col)
        level = {1: 9, 3: 30, 8: 48, 25: 60}[x]
        ax.text(np.interp(-level, -100 * seen(th, edge_of(x)), th) + 1.5, level, f"{x} times quieter" if x > 1 else "full noise", color=col, fontsize=13)
    ax.set(xlabel="angle from straight ahead (degrees)", ylabel="how much of the glow you see (%)", ylim=(0, 104), title="The glow is the same everywhere. The middle clears first")
    faint_grid(ax)
    ax = fig.add_subplot(gs[1, 3:])
    x = np.geomspace(1, 60, 100)
    ax.loglog(x, edge_of(x), color=ORANGE)
    ax.axvline(FALL, color=SOFT, ls="--", lw=1)
    ax.text(FALL / 1.08, 1.4, "silent\nrecording", ha="right", color=SOFT, fontsize=12)
    ax.set(xticks=[1, 5, 25], xticklabels=["1", "5", "25"], yticks=[1, 10, 43, 90], yticklabels=["1", "10", "43", "90"], xlabel="how many times quieter", ylabel="radius of the light (degrees)",
           title="Half the noise, twice the light")
    ax.minorticks_off()
    faint_grid(ax)
    finish(fig, __file__, "Take away the static and a light opens straight ahead, though the glow behind it is the same everywhere", 74)


if __name__ == "__main__":
    main(quick=quick_flag())
