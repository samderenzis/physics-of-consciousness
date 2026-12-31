"""Level 5 - Falling through the levels, and the stretching room: two odd geometries and what a traveller sees.
Status: [Proposed here] Both geometries are published physics; reading them as tunnels is this study's play.

First, a trip through scale instead of distance. In some tensor networks depth is scale: detail at the rim,
the whole at the bottom, and the network has the shape of hyperbolic space (Swingle 2012), where a step costs
dz/z. Seen from height z over a lit patch of radius L the patch has angular radius 2 atan(L/z); in flat space it
is atan(L/z). The patch is given an edge, so a round light is put in, and the toy asks how it grows.
Second, a space that keeps one direction. Carlip (2009) suggested why space may lose dimensions at very short
distances: at each point one direction runs away while the others shrink, as in Kasner's empty space, where
lengths go as t^p with the powers and their squares both adding to 1. The sky starts equally bright, and
brightness goes as the fourth power of the colour shift. Dull versions: flat space, and even growth.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.integrate import solve_ivp  # noqa: E402
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

def landing(theta):
    """Follow one light ray in the space of levels from height 1, theta from straight down. Where does it land?"""
    def rhs(*at):
        x, z, vx, vz = at[1]                           # geodesics of (dx^2 + dz^2) / z^2
        return [vx, vz, 2 * vx * vz / z, (vz ** 2 - vx ** 2) / z]

    def floor(*at):
        return at[1][1] - 1e-4
    floor.terminal = True
    s = solve_ivp(rhs, (0, 40), [0, 1, np.sin(theta), -np.cos(theta)], events=floor, rtol=1e-9, atol=1e-12)
    return s.y[0, -1]


def disc(alpha, S):
    return np.where(S["theta"] <= alpha, 1.0, 0.02) * S["ok"]


def half_time(size):
    """How far through the trip the light reaches half its final radius."""
    u = np.linspace(0, 1, len(size))
    return float(np.interp(size[-1] / 2, size, u))


def through_the_levels(quick, fig, gs):
    S = sky()
    print("check: rays followed step by step against x = z tan(angle / 2)")
    for t in (20, 60, 100):
        print(f"  {t:3d} deg: lands at {landing(np.radians(t)):.4f}, formula {np.tan(np.radians(t / 2)):.4f}")
    levels, m = 7, 40 if quick else 400
    u = np.linspace(0, 1, m)
    z = 2.0 ** (levels * (1 - u))                    # one level is a halving of height; ends at z = L = 1
    deep = np.degrees(2 * np.arctan(1 / z))
    z0 = 1 / np.tan(np.radians(deep[0]))             # the flat trip starts with the same size of light
    flat = np.degrees(np.arctan2(1, z0 * (1 - u)))
    print(f"{levels} levels: the light goes from {deep[0]:.1f} to {deep[-1]:.0f} degrees either way")
    print(f"  half its final size after {100 * half_time(deep):.0f} % of the trip through the levels, "
          f"{100 * half_time(flat):.0f} % through flat space (section 14: a wave on the brain, 84 %; a throat, 99 %)")
    pick = np.linspace(0, m - 1, 40).astype(int)
    A = np.array([disc(a, S) for a in deep[pick]])
    B = np.array([disc(a, S) for a in flat[pick]])
    print(say("through the levels", verdict(A, S)))
    print(say("dull: through flat space", verdict(B, S)))
    g, n = rng(505), 200
    hit = sum(1 for q in g.uniform(1, 12, n) if np.sum((d := np.degrees(2 * np.arctan(2.0 ** (-q * (1 - u[pick]))))) >= 1)
              - np.sum(d > 45) >= 5)
    print(f"trips of 1 to 12 levels by dice: {hit} of {n} hold a tunnel for five frames")
    print("the pull: in this space things fall toward the whole, so the light in the detail is behind a falling traveller")
    for r, (film, name) in enumerate(((A, "levels"), (B, "flat"))):
        axs = [fig.add_subplot(gs[r, c]) for c in range(4)]
        strip(axs, film, S, [0, 20, 32, 39], [f"{name}: {t}" for t in ("start", "half the trip", "80 %", "end")])
    ax = fig.add_subplot(gs[2, :])
    ax.plot(100 * u, deep, color=ORANGE, label="falling through levels at a steady pace")
    ax.plot(100 * u, flat, color=BLUE, label="dull: walking at a steady pace")
    ax.axhline(45, color=SOFT, lw=0.8, ls="--")
    ax.set(xlabel="share of the trip (%)", ylabel="light radius (degrees)", title="Same start, same end, different growth")
    ax.legend(loc="upper left")
    faint_grid(ax)


def kasner(u):
    """The three powers, from one number u of 1 or more."""
    s = 1 + u + u * u
    return np.array([-u / s, (1 + u) / s, u * (1 + u) / s])


def look(p, x, S):
    """The sky when lengths have changed by x^p since it was evenly lit. Facing the brightest direction."""
    s = np.sort(x ** np.asarray(p))                  # brightest where the stretch is least
    d = S["dir"]
    return ((d ** 2 * s ** 2).sum(-1) ** -2) * S["ok"] / s[0] ** -4


def stretching_room(quick, fig, gs):
    S = sky()
    n = 40
    round_ = np.array([-1, 2, 2]) / 3.0
    out = np.geomspace(1, 1000, n)
    films = {
        "away from the beginning (one way shrinks, two grow)": [look(round_, x, S) for x in out],
        "back toward the beginning, sky lit late": [look(round_, 1 / x, S) for x in out],
        "running the first film backwards": [look(round_, x, S) for x in out[::-1]],
        "uneven case, powers -2/7, 3/7, 6/7": [look(kasner(2.0), x, S) for x in out],
        "dull: the same every way": [look(np.ones(3) / 3, x, S) for x in out]}
    res = {k: verdict(np.array(f), S) for k, f in films.items()}
    for k, v in res.items():
        print(say(k, v))
    r = res["away from the beginning (one way shrinks, two grow)"]["rad"]
    print(f"  light radius after stretches of 10, 100 and 1000: {np.interp(1, np.log10(out), r):.1f}, "
          f"{np.interp(2, np.log10(out), r):.1f}, {r[-1]:.1f} degrees, and the same again exactly behind")
    g, m = rng(506), 60 if quick else 300
    hit = grow = 0
    coarse = sky(3.0)
    for _ in range(m):
        p = kasner(1 / g.uniform(1e-3, 1))
        far = 10 ** g.uniform(0.3, 4)
        way = np.geomspace(1, far, n)
        v = verdict(np.array([look(p, x if g_up else 1 / x, coarse) for g_up in [g.random() < 0.5] for x in way]), coarse)
        hit, grow = hit + v["tunnel"], grow + v["grows"]
    print(f"powers, distance and direction of time by dice: {hit} of {m} make a tunnel, {grow} grow")
    F = np.array(films["away from the beginning (one way shrinks, two grow)"])
    strip([fig.add_subplot(gs[3, c]) for c in range(4)], F, S, [0, 7, 14, 30], ["at first", "stretched 3.5 x", "12 x", "200 x"])
    F = np.array(films["back toward the beginning, sky lit late"])
    strip([fig.add_subplot(gs[4, c]) for c in range(4)], F, S, [0, 4, 14, 30],
          ["toward the start", "a band, not a disc", "thinner", "thinner still"])
    ax = fig.add_subplot(gs[5, :])
    for (k, v), c, lab in zip(res.items(), (ORANGE, AQUA, None, None, BLUE), ("away from the beginning", "toward it", 0, 0, "dull: even growth")):
        if lab:
            ax.plot(out, v["rad"], color=c, label=lab)
    ax.set(xscale="log", xlabel="how much time has stretched", ylabel="radius of the bright part (degrees)",
           title="The light only shrinks. Time would have to run backwards for it to grow.")
    ax.legend()
    faint_grid(ax)


def main(quick=False):
    print(toy_title(__file__))
    fig = plt.figure(figsize=(11, 17))
    gs = fig.add_gridspec(6, 4, height_ratios=[1, 1, 1.3, 1, 1, 1.2])
    through_the_levels(quick, fig, gs)
    stretching_room(quick, fig, gs)
    finish(fig, __file__, "Falling through levels opens the light steadily. A room that stretches one way shrinks it", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
