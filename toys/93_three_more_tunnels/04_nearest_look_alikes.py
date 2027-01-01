"""Level 4 - Nearest look-alikes: each new tunnel beside the old one it is easiest to mistake it for.
Status: [Proposed here] Both sides of every pair are drawn by this study's own programs.

A new tunnel is only worth having if something tells it from the old ones. Three measures are taken from the
views themselves. How the light grows: all start at 5 degrees, stop at 80, and the widest gap between two curves
is noted, with the share of the trip gone at half the final size. Where the rings sit. And what is left over
that a person could say. A small gap means that no account of how the light grew could tell the two apart.
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from _common import np, plt, quick_flag, toy_title  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, VIOLET, faint_grid, finish  # noqa: E402


def load(folder, name):
    path = os.path.join(os.path.dirname(HERE), folder, name)
    spec = importlib.util.spec_from_file_location(name[:2] + folder[:2], path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def window(angle, a0=5.0, a1=80.0):
    """Cut a growing curve (even steps in time) to a0..a1 degrees and give it on 200 even steps of its own time."""
    angle = np.asarray(angle)
    t = np.arange(len(angle), dtype=float)
    lo, hi = np.interp([a0, a1], angle, t)
    return np.interp(np.linspace(lo, hi, 200), t, angle)


def half(c):
    return 100 * np.interp(c[-1] / 2, c, np.linspace(0, 1, len(c)))


def curves(n):
    """How each light grows at an even pace, or falling, each from far enough out to start under 5 degrees."""
    pipe, pool, t2 = load("93_three_more_tunnels", "02_shiny_pipe.py"), load("93_three_more_tunnels", "03_whirlpool.py"), load("40_new_tunnel_models", "02_how_late_is_the_rush.py")
    old = t2.raw_curves(n)

    def even(name):
        t, a = old[next(k for k in old if k.startswith(name + " "))]
        return np.interp(np.linspace(t[0], t[-1], 60 * n), t, a)
    walk = np.linspace(60, 0.05, 40 * n)
    tube = np.degrees(np.arctan(1 / walk))
    long_ = np.linspace(60, 0.05, n)
    glow = np.maximum(np.array([pipe.glow_edge(d, pipe.GLASS) for d in long_]), np.degrees(np.arctan(1 / long_)))
    z = pool.ride(14.0, 10.0, 0.05, 40 * n)
    return {"shiny pipe": window(np.maximum.accumulate(glow)), "matt pipe, or the squeezed link": window(tube),
            "whirlpool": window(np.degrees(np.arctan(1 / (14.0 - z)))), "throat with a wind": window(even("N3")),
            "the brain's wave": window(even("N1"))}


def main(quick=False):
    print(toy_title(__file__))
    C = curves(150 if quick else 400)
    print("share of the trip gone when the light is half its final size, all from 5 to 80 degrees")
    for k, c in C.items():
        print(f"  {k:34s} {half(c):.0f} %")
    pairs = [("shiny pipe", "matt pipe, or the squeezed link"), ("whirlpool", "throat with a wind"),
             ("whirlpool", "matt pipe, or the squeezed link"), ("shiny pipe", "throat with a wind"), ("shiny pipe", "the brain's wave")]
    print("widest gap between two growing lights, in degrees")
    for a, b in pairs:
        print(f"  {a} and {b}: {np.max(np.abs(C[a] - C[b])):.0f}")

    pipe = load("93_three_more_tunnels", "02_shiny_pipe.py")
    n = np.arange(5)
    rings = {"shiny pipe": np.degrees(np.arctan((2 * n + 1) / pipe.LONG)), "squeezed link": np.degrees(np.arctan((2 * n + 1) * 2.0 / 30.0))}
    first = rings["shiny pipe"][0]
    rings["the brain's wave"] = first * np.exp(2 * np.pi / 6) ** n
    print("where the rings sit, in degrees")
    for k, r in rings.items():
        gaps = np.diff(r)
        print(f"  {k:18s} " + ", ".join(f"{x:.1f}" for x in r if x < 90) + f"   second gap over first: {gaps[1] / gaps[0]:.2f}")

    move, noise = load("93_three_more_tunnels", "01_moving_by_itself.py"), load("14_nde_tunnel", "04_noise_bright_centre.py")
    top = move.FULL * move.votes(move.CELLS).real * move.LIFE
    drive = np.array([0.4, 0.6, 0.8, 1.0])
    mine = [move.half_radius(top * d) for d in drive]
    theirs = [noise.bright_radius(x, np.random.default_rng(934), spots_per_unit=20000)[2] for x in (2, 4, 8, 16)]
    print("turn the brain up: bright middle of 'moving by itself' " + ", ".join(f"{a:.0f}" for a in mine)
          + " degrees; of 'static in the middle' " + ", ".join(f"{a:.0f}" for a in theirs))
    print("  one shrinks and the other grows")

    fig, axes = plt.subplots(1, 3, figsize=(13, 5.4), gridspec_kw={"width_ratios": [1.5, 1.2, 1]})
    ax, p = axes[0], np.linspace(0, 100, 200)
    for (k, c), col, ls in zip(C.items(), (ORANGE, BLUE, VIOLET, AQUA, SOFT), ("-", "-", "-", "--", ":")):
        ax.plot(p, c, color=col, ls=ls, label=k)
    ax.set(xlabel="share of the trip gone (%)", ylabel="radius of the light (degrees)", title="How the light grows")
    ax.legend(loc="upper left")
    faint_grid(ax)
    ax = axes[1]
    for y, (k, r), col in zip((2, 1, 0), rings.items(), (ORANGE, BLUE, SOFT)):
        r = r[r < 90]
        ax.plot(r, np.full(len(r), y), "|", ms=34, mew=4, color=col)
        ax.text(1, y + 0.33, k, fontsize=13)
    ax.set(ylim=(-0.5, 2.7), xlim=(0, 90), yticks=[], xlabel="degrees from the middle", title="Where the rings sit")
    ax = axes[2]
    x = np.arange(4)
    ax.plot(x, mine, "o-", color=ORANGE, label="moving by itself")
    ax.plot(x, theirs, "o-", color=BLUE, label="static in the middle")
    ax.set(xticks=[0, 3], xticklabels=["low", "high"], xlabel="how hard the brain fires", ylabel="bright middle (degrees)", title="Turned up, one\nshrinks, one grows")
    ax.legend()
    faint_grid(ax)
    finish(fig, __file__, "What tells the new ones from the old: the timing for the pipe, the turning for the whirlpool, the direction for the cells", 80)


if __name__ == "__main__":
    main(quick=quick_flag())
