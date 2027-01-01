"""Level 3 - A whirlpool: a funnel that something drains down, and why its light and a real point of no return can't go together.
Status: [Proposed here] Draining water as a likeness of a black hole is established (Unruh 1981; Visser 1998; Torres et al. 2017); the tunnel reading is this study's play.

Pull the plug, let the water spin, and a funnel opens. The fall is as fast as anything dropped from the surface, so
a rider is carried without feeling a force. The toy rides down the middle and looks at the mouth, where the far
side shines. Then it asks what carries the light. If the light runs through the same stuff that drains away, as
sound does in water, the flow drags it down too. A light ahead then needs a flow slower than light at the mouth, and
a place that nothing at all gets back from needs one that is faster. No whirlpool has both. (A rider who is merely
too slow to swim back is another matter.)
Put in: how long the funnel is (14 times as deep as its mouth is wide from the middle) and that the far side
shines. Dull version: the same water standing still.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.integrate import solve_ivp  # noqa: E402
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

DEEP, WIDE, STOP = 14.0, 10.0, 0.3          # in mouth radii: depth, width of the funnel where the ride starts, where it ends
SPIN = (69.4, 1.34)                         # Torres et al. 2017: fastest turning (1/s) and size (cm) of the core
DRAIN = (4.52, 1.39)                        # the same for the flow inward


def swirl_over_drain():
    """Far out the speeds are (rate x size^2) / r, round and inward. Their ratio is the same everywhere."""
    return SPIN[0] * SPIN[1] ** 2 / (DRAIN[0] * DRAIN[1] ** 2)


def ride(deep=DEEP, wide=WIDE, stop=STOP, frames=40):
    """Depth below the still surface at even moments: speed is sqrt(2 g depth), so the root of the depth grows evenly."""
    return np.linspace(np.sqrt(deep) / wide, np.sqrt(deep - stop), frames) ** 2


def funnel(depth, deep=DEEP):
    """How wide the funnel is at a depth: from h = H (1 - a^2 / r^2), with a = 1 the mouth."""
    return np.sqrt(deep / depth)


def disc(edge, lit, S):
    if not lit:
        return 0.0 * S["ok"]
    return np.where(S["theta"] < edge, float(lit), 0.02) * S["ok"]


def straight(S, deep=DEEP, wide=WIDE):
    """Light that the flow doesn't carry: the mouth, seen down the funnel."""
    edge = np.degrees(np.arctan2(1.0, deep - ride(deep, wide)))
    return np.array([disc(e, 1.0, S) for e in edge]), edge


def tightest(m, r):
    """The widest aim that still gets from the mouth out to r. m: flow over light speed at the mouth, falling as 1/r^2."""
    turn = (3 * m * m) ** 0.25                              # where light can just circle
    at = np.clip(turn, 1.0, np.maximum(r, 1.0))
    slow = 1 - (m / at ** 2) ** 2
    return np.where(slow > 0, at / np.sqrt(np.maximum(slow, 1e-12)), np.inf)


def carried_edge(m, r):
    """Edge of the mouth for a rider who drifts with the flow at r. Aim b = r sin(angle) / (1 - flow cos(angle))."""
    w, b = m / r ** 2, tightest(m, r)
    lo, hi = np.zeros_like(r), np.arccos(np.clip(w, 0, 1))
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        less = r * np.sin(mid) < b * (1 - w * np.cos(mid))
        lo, hi = np.where(less, mid, lo), np.where(less, hi, mid)
    return np.degrees(0.5 * (lo + hi))


def carried(S, m, start=DEEP + 1, stop=1 + STOP, frames=40):
    """Light that the flow carries. The mouth is a ball of radius 1 that everything drains into."""
    if m <= 0:
        r = np.linspace(start, stop, frames)
    else:
        r = np.linspace(start ** 3, stop ** 3, frames) ** (1 / 3)   # drifting in at m / r^2
    edge = carried_edge(m, r)
    return np.array([disc(e, m < 1, S) for e in edge]), edge


def reaches(m, r, angle):
    """Follow one ray backwards in time from the rider: does it come from the mouth? A check on the formula."""
    k = np.array([-np.cos(angle), np.sin(angle)])            # ahead is inward; the light travels the other way
    k = -k

    def back(t, y):
        x, q = y[:2], y[2:]
        d = np.hypot(*x)
        flow = -m * x / d ** 3
        grad = -m * (np.eye(2) / d ** 3 - 3 * np.outer(x, x) / d ** 5)
        return -np.r_[q / np.hypot(*q) + flow, -grad @ q] + 0 * t

    def mouth(t, y):
        return np.hypot(*y[:2]) - 1 + 0 * t

    def far(t, y):
        return np.hypot(*y[:2]) - 3 * r + 0 * t
    mouth.terminal = far.terminal = True
    s = solve_ivp(back, (0, 60 * r), [r, 0, *k], events=(mouth, far), rtol=1e-8, atol=1e-10)
    return len(s.t_events[0]) > 0


def main(quick=False):
    print(toy_title(__file__))
    S = sky()
    ratio = swirl_over_drain()
    print(f"a measured whirlpool goes round {ratio:.1f} times as fast as it goes in, so from 10 mouth radii out to the mouth")
    print(f"  the water circles {ratio * np.log(10) / (2 * np.pi):.1f} times")
    z = ride()
    laps = np.sqrt(2 * DEEP) * (np.sqrt(2 * z[-1]) - np.sqrt(2 * z[0])) / (2 * np.pi)
    print(f"while the rider falls, water passes round the rim of the mouth {laps:.1f} times: once for every {DEEP / laps:.1f} mouth radii of length")
    film, edge = straight(S)
    print(say("light the flow doesn't carry", verdict(film, S)))
    print(say("dull: still water, no funnel", verdict(np.array([np.ones_like(film[0]) * S["ok"]] * 40), S)))
    print(f"  half its final size after {100 * np.interp(edge[-1] / 2, edge, np.linspace(0, 1, 40)):.0f} % of the ride")
    print("light the flow does carry, by flow over light speed at the mouth")
    films = {}
    for m in (0.0, 0.3, 0.6, 0.9, 1.0, 1.5):
        f, e = carried(S, m)
        films[m] = (f, e)
        line = np.sqrt(m) if m >= 1 else 0
        print(say(f"flow {m:g}, {'point of no return at ' + format(line, '.2f') if line else 'no point of no return'}", verdict(f, S)))
        print(f"      the mouth, lit or dark, is {e[0]:.1f} to {e[-1]:.1f} degrees")
    print("check: rays followed step by step at 4 mouth radii out, just inside and just outside the edge")
    for m in (0.3, 0.6, 0.9):
        a = np.radians(carried_edge(m, np.array([4.0]))[0])
        print(f"  flow {m:g}: {'from the mouth' if reaches(m, 4.0, 0.98 * a) else 'from elsewhere'}, "
              f"{'from the mouth' if reaches(m, 4.0, 1.02 * a) else 'from elsewhere'}")
    r = np.linspace(1, 15, 200001)
    print("how long the light needs to come out to 15 mouth radii (14 with no flow): "
          + ", ".join(f"flow {m:g}: {np.trapezoid(1 / (1 - m / r ** 2), r):.1f}" for m in (0.6, 0.9, 0.99, 0.9999)))
    g, n, c = rng(933), 60 if quick else 300, sky(3.0)
    hit = grow = dark = 0
    for _ in range(n):
        deep = g.uniform(5, 60)
        if g.random() < 0.5:
            f, _ = straight(c, deep, g.uniform(3, 30))
        else:
            m = g.uniform(0, 2)
            dark += m >= 1
            f, _ = carried(c, m, start=deep + 1)
        q = verdict(f, c)
        hit, grow = hit + q["tunnel"], grow + q["grows"]
    print(f"length, start, kind of light and flow by dice: {hit} of {n} make a tunnel, {grow} grow; {dark} had a flow faster than its light")

    fig = plt.figure(figsize=(11, 11.6))
    gs = fig.add_gridspec(3, 4, height_ratios=[1.25, 1, 1])
    ax = fig.add_subplot(gs[0, :2])
    d = np.linspace(DEEP / 100, DEEP, 400)
    for s in (-1, 1):
        ax.plot(s * funnel(d), -d, color=BLUE)
    ax.plot([-1, 1], [-DEEP, -DEEP], color=ORANGE, lw=5)
    t = np.linspace(0, ratio * np.log(10), 1500)
    rr = 10 * np.exp(-t / ratio)
    ax.plot(rr * np.cos(t), -DEEP / rr ** 2, color=SOFT, lw=1)
    ax.set(title="The funnel, and the path of the water", xlim=(-10, 10), xticks=[], yticks=[-DEEP, 0], yticklabels=["mouth", "surface"])
    ax = fig.add_subplot(gs[0, 2:])
    ax.axvspan(0, 1, color=ORANGE, alpha=0.18, lw=0)
    ax.axvspan(1, 2, color="#191919", alpha=0.8, lw=0)
    ms = np.linspace(0.01, 1.99, 100)
    ax.plot(ms, [carried_edge(m, np.array([4.0]))[0] for m in ms], color=BLUE, lw=3)
    ax.text(0.5, 30, "a light ahead,\nand a way back", ha="center", fontsize=13)
    ax.text(1.5, 30, "a way of\nno return,\nand no light", ha="center", fontsize=13, color="white")
    ax.set(xlabel="flow at the mouth over speed of light in it", ylabel="size of the mouth (degrees)", xlim=(0, 2), ylim=(0, 40),
           title="Same mouth, lit or dark")
    faint_grid(ax)
    k = [0, 20, 33, 38]
    strip([fig.add_subplot(gs[1, i]) for i in range(4)], film, S, k, ["setting off", "half way", "", "at the mouth"])
    strip([fig.add_subplot(gs[2, i]) for i in range(4)], np.maximum(films[1.5][0], 0) + 0.03, S, k, ["the flow outruns its light", "", "", "still dark"])
    finish(fig, __file__, "If the flow carries the light, a whirlpool can show you a light or keep everything for good, not both", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
