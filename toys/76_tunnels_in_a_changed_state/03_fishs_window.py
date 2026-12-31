"""Level 3 - The fish's window: from inside slow stuff, everything outside is squeezed into one round light.
Status: [Proposed here] The window is textbook optics and any diver can see it; the tunnel reading is this study's play.

Light bends where its speed changes. Looking up out of water, the whole sky fits in a disc
about 97 degrees across, and outside the disc the surface is a mirror that shows the
water's own side (Snell's window). The toy supposes a mind sits in stuff where light is n
times slower than in the whole outside. Nothing round is put in: the surface is flat and
endless, and the whole glows evenly. As the difference fades, n falls to 1.
Dull version: no difference in speed, n = 1.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def through(theta, n):
    """Share of light let through the surface at angle theta inside, averaged over both directions of sway (Fresnel)."""
    a = np.radians(np.minimum(theta, 89.999))
    s = n * np.sin(a)
    ok = s < 1
    cb = np.sqrt(np.clip(1 - s ** 2, 0, 1))
    ca = np.cos(a)
    rs = ((n * ca - cb) / (n * ca + cb)) ** 2
    rp = ((n * cb - ca) / (n * cb + ca)) ** 2
    return np.where(ok, 1 - 0.5 * (rs + rp), 0.0)


def look(n, S, own=0.0):
    """The view up. own: how bright the traveller's own world is, seen in the mirror outside the window."""
    t = through(S["theta"], n)
    return (t + (1 - t) * own * (0.6 + 0.4 * np.cos(12 * S["phi"]) * np.cos(S["theta"] / 6))) * S["ok"]


def edge(n):
    return float(np.degrees(np.arcsin(min(1.0, 1 / n))))


def main(quick=False):
    S = sky()
    print("n | radius of the window (degrees) | share of the light let in straight up")
    for n in (12, 6, 3, 2, 1.33, 1.1, 1.0):
        print(f"  {n:5.2f} | {edge(n):5.1f} | {float(through(np.array(0.0), n)):.2f}")
    u = np.linspace(0, 1, 40)
    ns = 1 + 11 * (1 - u) ** 2
    film = np.array([look(n, S, 0.03) for n in ns])
    v = verdict(film, S)
    print(say("the difference fades, n from 12 to 1", v))
    print(say("n held at 3, rising toward the surface", verdict(np.array([look(3.0, S, 0.03)] * 40), S)))
    print("    the window is the same size at every depth, so moving changes nothing until you break the surface")
    print(say("dull: no difference in speed", verdict(np.array([look(1.0, S, 0.03)] * 40), S)))
    print(f"half its final size after {100 * np.interp(45, [edge(n) for n in ns], u):.0f} % of the fading")
    g, m = rng(603), 100 if quick else 400
    c = sky(3.0)
    hit = grow = 0
    for _ in range(m):
        a, b = 10 ** g.uniform(0, 1.5, 2)                # start and end anywhere from 1 to 32, either way round
        own = g.uniform(0, 0.5)
        q = verdict(np.array([look(n, c, own) for n in np.linspace(a, b, 40)]), c)
        hit, grow = hit + q["tunnel"], grow + q["grows"]
    print(f"start, end and mirror brightness by dice: {hit} of {m} make a tunnel, {grow} grow")
    out = np.array([0, 30, 60, 80, 89.0])
    print("where the outside sky lands for n = 3: "
          + ", ".join(f"{o:.0f} -> {np.degrees(np.arcsin(np.sin(np.radians(o)) / 3)):.1f}" for o in out)
          + " degrees. The far horizon piles up at the rim")

    fig = plt.figure(figsize=(11, 9.6))
    gs = fig.add_gridspec(2, 4, height_ratios=[1, 1.25])
    shown = np.array([look(n, S, 0.12) for n in ns])
    strip([fig.add_subplot(gs[0, k]) for k in range(4)], shown, S, [0, 14, 26, 36],
          [f"{ns[k]:.1f} times slower" for k in (0, 14, 26, 36)])
    ax = fig.add_subplot(gs[1, :2])
    for a in np.arange(-85, 86, 10):
        s = np.sin(np.radians(a)) / 3
        x0 = 0.0
        ax.plot([x0, np.tan(np.arcsin(s)) * 4], [0, 4], color=ORANGE, lw=1.4)
        x1 = np.tan(np.arcsin(s)) * 4
        ax.plot([x1, x1 + 3.2 * np.sin(np.radians(a))], [4, 4 + 3.2 * np.cos(np.radians(a))], color=ORANGE, lw=1.4)
    for a in (35, 50, 62):
        for sgn in (-1, 1):
            t = sgn * np.tan(np.radians(a)) * 4
            ax.plot([0, t, 1.9 * t], [0, 4, 0.4], color=BLUE, lw=1.2, ls="--")
    ax.axhspan(-0.6, 4, color=AQUA, alpha=0.18, lw=0)
    ax.axhline(4, color=SOFT, lw=1)
    ax.text(-8.6, 4.25, "the whole", fontsize=12)
    ax.text(-8.6, 3.4, "your side", fontsize=12)
    ax.set(xlim=(-9, 9), ylim=(-0.6, 7.6), title="Orange: the whole sky, in one cone.\nBlue: your own side, in the mirror")
    ax.set_xticks([])
    ax.set_yticks([])
    ax = fig.add_subplot(gs[1, 2:])
    ax.plot(100 * u, [edge(n) for n in ns], color=ORANGE)
    ax.set(xlabel="how far the difference has faded (%)", ylabel="window radius (degrees)",
           title="It grows while you stay still")
    faint_grid(ax)
    finish(fig, __file__, "A flat surface makes a round light with a dark mirror round it. No tube was needed.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
