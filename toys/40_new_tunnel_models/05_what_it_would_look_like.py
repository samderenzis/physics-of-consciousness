"""Level 5 - what each new tunnel would look like, early, halfway and late.
Status: [Proposed here] (labels as in the README's label table).

A filmstrip. Each row is one model, each column the same share of the episode,
so the rows differ in how the light grows as well as in how it looks. All start
with a light of 5 degrees radius and end with one of 80. The view is a whole
hemisphere: the edge of each frame is 90 degrees from straight ahead. Sizes come
from toy 40.2's curves; the texture (rings, grain, streaks, stars) is drawn from
each model's own rule but its brightness is chosen for legibility.

The toy also works out the outward rule behind N4. In section 17 every tunnel
made by gravity, by speed or by failing sight narrows as it strengthens. Each is
a journey inward. Played outward the same three widen, so the direction of the
light tells which way the traveller is going and not which structure it is. The
outward journey also turns the clocks round: a traveller above a deep well has
more time than the people left in it, by 1/sqrt(1 - 1/r).
"""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
import _brain_map as bm  # noqa: E402


def load(name):
    spec = importlib.util.spec_from_file_location("t" + name[:2], os.path.join(os.path.dirname(os.path.abspath(__file__)), name))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def view(n):
    """Angle from straight ahead (deg), angle round it (rad), and a mask for the hemisphere."""
    y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    r = np.hypot(x, y)
    return 90 * r, np.arctan2(y, x), r <= 1


def edge(e, a, soft):
    return 1 / (1 + np.exp((e - a) / soft))


def smooth_noise(shape, g, k=1):
    z = g.normal(size=shape)
    for _ in range(k):
        z = (z + np.roll(z, 1, 0) + np.roll(z, -1, 0) + np.roll(z, 1, 1) + np.roll(z, -1, 1)) / 5
    return (z - z.mean()) / z.std()


def front_frame(e, f, a, g):
    w = np.log((e + 0.75) / (a + 0.75))
    wave = bm.stripes(e, f, 180 / len(e), phase=-0.05 * np.cos(3 * f) - 0.15 * smooth_noise(e.shape, g, 3))
    return edge(e, a, 0.04 * a + 0.8) * (0.55 + 0.45 * wave) + 0.10 * (1 - edge(e, a, 1)) * (0.5 + 0.5 * wave) * np.exp(-w)


def static_frame(e, f, a, g):
    grain = smooth_noise((90, 120), g, 1)
    i = np.clip((np.log(e + 0.75) - np.log(0.75)) / np.log(91 / 0.75) * 89, 0, 89).astype(int)
    j = ((f + np.pi) / (2 * np.pi) * 119).astype(int)
    level = (a + 0.75) / (e + 0.75)
    return np.clip(np.where(e < a, 0.72, 0.45 * level**2) * (1 + 0.55 * grain[i, j]), 0, 1)


def throat_frame(e, f, a, g, wind=True):
    beyond = 0.92 + 0.05 * smooth_noise(e.shape, g, 6)
    wall = 0.34 * a / np.maximum(e, a)
    if wind:
        streak = smooth_noise((1, 220), g, 0)[0]
        wall = wall * np.clip(0.75 + 0.6 * streak[((f + np.pi) / (2 * np.pi) * 219).astype(int)], 0.05, 2)
    for k in range(1, 4):
        ring = a * (1 + 0.16 * np.exp(-1.6 * (k - 1)))
        wall = wall + 0.35 * np.exp(-1.0 * k) * np.exp(-(((e - ring) / (0.018 * a + 0.25)) ** 2))
    s = edge(e, a, 0.012 * a + 0.3)
    return s * beyond + (1 - s) * wall


def climb_frame(e, f, a, g):
    im = np.zeros_like(e)
    for _ in range(260):
        th, ph, b = a * np.sqrt(g.random()), 2 * np.pi * g.random(), g.random() ** 2
        d2 = e**2 + th**2 - 2 * e * th * np.cos(f - ph)
        im += (0.35 + b) * np.exp(-d2 / 0.9)
    glow = edge(e, a, 0.35) * np.clip(18.0 / a, 0.06, 0.95)
    return np.clip(im + glow, 0, 1)


def neck_frame(e, f, a, g):
    rim = 0.5 * np.exp(-(((e - a * 1.04) / (0.05 * a + 0.6)) ** 2))
    body = 0.20 + 0.05 * np.cos(2 * f)
    s = edge(e, a, 0.02 * a + 0.4)
    return s * (0.88 + 0.03 * smooth_noise(e.shape, g, 8)) + (1 - s) * body + rim


def main(quick=False):
    t2 = load("02_how_late_is_the_rush.py")
    C = t2.raw_curves(1501 if quick else 4001)
    rows = [("N3 throat with a wind", throat_frame, "pulled by a flow,\nlight waits, then rushes"),
            ("N1 one front, many maps (= S8)", front_frame, "a wave across\nthe map of sight"),
            ("N2 lost station", static_frame, "the brain's own static,\nbrightest in the centre"),
            ("N4 climb out of a well", climb_frame, "leaving a horizon,\nstars squeezed ahead\n(does not hold up)"),
            ("N7 merging drops", neck_frame, "a neck that bursts open,\nthen slows\n(does not hold up)")]
    parts = (0.15, 0.5, 0.85)
    n = 161 if quick else 361
    e, f, inside = view(n)
    fig, axes = plt.subplots(len(rows), 3, figsize=(8.6, 13.4))
    print("radius of the light (deg) at 15, 50 and 85 % of the episode:")
    for r, (name, draw, words) in enumerate(rows):
        p, a = t2.windowed(*C[name])
        size = [float(np.interp(q, p, a)) for q in parts]
        print(f"  {name:32s}" + "".join(f"{s:7.1f}" for s in size))
        for c, s in enumerate(size):
            im = np.clip(draw(e, f, s, rng(50 + r)), 0, 1)
            ax = axes[r, c]
            ax.imshow(np.where(inside, im, np.nan), cmap="inferno", vmin=0, vmax=1)
            ax.set_xticks([])
            ax.set_yticks([])
            ax.spines[:].set_visible(False)
            ax.set_title(f"{100 * parts[c]:.0f} % through, {s:.0f} deg", fontsize=8, color="#666666")
        axes[r, 0].set_ylabel(name.split(" (")[0] + "\n" + words, fontsize=8, rotation=0, ha="right", va="center", labelpad=8)

    print("the outward rule: size of the bright region, going in and then coming out (deg)")
    bc = 1.5 * np.sqrt(3)
    for r0 in (1.001, 1.01, 1.1):
        still = np.degrees(np.arcsin(bc * np.sqrt(1 - 1 / r0) / r0))
        print(f"  at {r0:5.3f} r_s: held still {still:5.1f}, leaving at escape speed "
              f"{t2.climb_angle(np.array([r0]))[0]:5.2f}; clocks far above run {1 / np.sqrt(1 - 1 / r0):5.1f} times faster")
    need = (10.0 / (50 * 365.25 * 86400)) ** 2
    print(f"  fifty years above for ten seconds below needs a start {need:.0e} r_s above the horizon")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
