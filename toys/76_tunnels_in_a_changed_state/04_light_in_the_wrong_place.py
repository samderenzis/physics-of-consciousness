"""Level 4 - Two worlds that put the light in the wrong place: easier one way, and a slice that gets thinner.
Status: [Proposed here] One-way media and quasicrystals are established; the tunnel readings are this study's play.

First, a chain where a wave hops more easily one way, so that every wave ends up squeezed against the end it
leans to (Hatano and Nelson 1996; built with light by Weidemann and others 2020). The toy checks the lean on a
real chain, then asks what a traveller would see where light that runs with the pull gains exp(2h) a step and
light that runs against it loses as much. Dull version: no lean.
Second, a square lattice with six directions, of which only a thin slice is kept and seen in three: a
quasicrystal. The slice is made thinner while a traveller stands in it, each point blocking a little light and
the whole shining beyond. Dull versions: a plain crystal and points scattered blindly, thinned at the same rate.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy import ndimage  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _view import say, sky, strip, verdict  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

def chain_lean(h, n=60):
    """Shake one link of a one-way chain and see how the wave's strength changes each way, per step."""
    H = np.diag(np.full(n - 1, np.exp(h)), -1) + np.diag(np.full(n - 1, np.exp(-h)), 1)
    G = np.abs(np.linalg.inv((0.3 + 0.6j) * np.eye(n) - H))
    mid = n // 2
    up = np.log(G[mid + 10, mid] / G[mid + 5, mid]) / 5
    down = np.log(G[mid - 10, mid] / G[mid - 5, mid]) / 5
    return up - down                                 # 2h if the lean is all that differs


def look_along(back, ahead, h, fade, S, face):
    """The sky, facing with the pull (+1) or against it (-1). back, ahead: distance to the two ends of the world."""
    c = S["dir"][..., 0] * face                      # +1: looking along the pull
    room = np.where(c > 0, ahead, back) / np.maximum(np.abs(c), 1e-3)
    gain = -2 * h * c - 1 / fade                     # light coming from ahead has to run against the pull
    with np.errstate(over="ignore"):
        out = np.where(np.abs(gain) < 1e-9, room, np.expm1(np.clip(gain * room, -700, 700)) / np.where(gain == 0, 1, gain))
    return out * S["ok"]


def one_way_world(quick, fig, gs):
    S = sky()
    print("does a one-way chain lean? strength gained per step with the pull, less that against it")
    for h in (0.0, 0.1, 0.3):
        print(f"  lean {h:.1f}: measured {chain_lean(h):+.3f}, expected {2 * h:+.3f}")
    h, fade, wide = 0.5, 2.0, 44.0
    x = np.linspace(2, wide - 2, 40)
    ahead = np.array([look_along(a, wide - a, h, fade, S, 1) for a in x])
    behind = np.array([look_along(a, wide - a, h, fade, S, -1) for a in x])
    top = np.maximum(behind.max((1, 2)), ahead.max((1, 2)))[:, None, None]
    A, B = ahead / top, behind / top
    print(f"halfway along, the brightest thing ahead is {A[20].max():.1e} of the brightest thing behind")
    va, vb = verdict(np.maximum(A, 0) + 0.02 * S["ok"], S), verdict(B, S)
    print(say("carried with the pull, looking ahead", va))
    print(say("carried with the pull, looking back", vb))
    back = B[::-1]
    print(say("walking back against the pull, looking ahead", verdict(back, S)))
    D = np.array([look_along(a, wide - a, 0.0, fade, S, 1) for a in x])
    print(say("dull: no lean", verdict(D / D.max((1, 2))[:, None, None], S)))
    g, m = rng(604), 60 if quick else 300
    c = sky(3.0)
    ha = hb = gb = 0
    for _ in range(m):
        hh, ff, ww = 10 ** g.uniform(-2, 0.3), 10 ** g.uniform(0, 1.3), g.uniform(5, 80)
        xs = np.linspace(1, ww - 1, 40)
        f = [look_along(a, ww - a, hh, ff, c, 1) for a in xs]
        ha += verdict(np.array([q / q.max() for q in f]), c)["tunnel"]
        f = [look_along(a, ww - a, hh, ff, c, -1) for a in xs[::-1]]
        v = verdict(np.array([q / q.max() for q in f]), c)
        hb, gb = hb + v["tunnel"], gb + v["grows"]
    print(f"lean, fading and size by dice: going with the pull {ha} of {m} show a tunnel ahead; coming back {hb} do, {gb} with a growing light")
    strip([fig.add_subplot(gs[0, k]) for k in range(4)], np.maximum(A, 0.0) + 0.0, S, [5, 15, 25, 35], ["carried along:", "looking ahead", "nothing", "but dark"])
    strip([fig.add_subplot(gs[1, k]) for k in range(4)], back, S, [2, 20, 32, 37], ["turned round:", "the light was behind", "and grows", "on the way back"])
    ax = fig.add_subplot(gs[2, :])
    H = np.diag(np.full(39, np.exp(0.1)), -1) + np.diag(np.full(39, np.exp(-0.1)), 1)
    V = np.abs(np.linalg.eig(H)[1]) ** 2
    ax.plot(V.sum(1) / V.sum(), color=ORANGE, label="easier one way")
    ax.plot(np.full(40, 1 / 40), color=BLUE, label="dull: equal both ways")
    ax.set(xlabel="place along the chain", ylabel="share of every wave there", title="Everything piles up at one edge: a border by itself")
    ax.legend()
    faint_grid(ax)
    ax.axhline(0, color=SOFT, lw=0.6)


GOLD = (1 + 5 ** 0.5) / 2


def quasi(reach, window):
    """Points of the six-direction lattice within reach here, with their distance off the slice."""
    a = np.array([[1, GOLD, 0], [-1, GOLD, 0], [0, 1, GOLD], [0, -1, GOLD], [GOLD, 0, 1], [GOLD, 0, -1]]) / np.sqrt(2 * (1 + GOLD ** 2))
    b = np.array([[GOLD, -1, 0], [-GOLD, -1, 0], [0, GOLD, -1], [0, -GOLD, -1], [-1, 0, GOLD], [-1, 0, -GOLD]]) / np.sqrt(2 * (1 + GOLD ** 2))
    k = np.arange(-6, 7)
    p3 = np.stack(np.meshgrid(k, k, k, indexing="ij"), -1).reshape(-1, 3)
    x1, y1, x2, y2 = p3 @ a[:3], p3 @ b[:3], p3 @ a[3:], p3 @ b[3:]
    X, Y = [], []
    for i in range(len(p3)):
        x, y = x1[i] + x2, y1[i] + y2
        ok = ((x ** 2).sum(1) < reach ** 2) & ((y ** 2).sum(1) < window ** 2)
        X.append(x[ok])
        Y.append(np.linalg.norm(y[ok], axis=1))
    return np.concatenate(X), np.concatenate(Y)


def axes_for(ahead):
    a = np.asarray(ahead, float) / np.linalg.norm(ahead)
    b = np.cross(a, [0.3, 0.2, 1.0])
    b /= np.linalg.norm(b)
    return np.stack([a, b, np.cross(a, b)])


def look_out(pts, ball, ahead, S):
    """Light beyond, dimmed by a tenth of a unit of dark for each point's ball in the way."""
    d = S["dir"][S["ok"]] @ axes_for(ahead)
    r = np.linalg.norm(pts, axis=1)
    pts, r = pts[r > ball * 1.01], r[r > ball * 1.01]
    dark = np.zeros(len(d))
    tree = cKDTree(d)
    for u, a in zip(pts / r[:, None], np.arcsin(ball / r)):
        dark[tree.query_ball_point(u, 2 * np.sin(a / 2))] += 1
    img = np.zeros(S["ok"].shape)
    img[S["ok"]] = np.exp(-2.0 * dark)
    return img


def windows(img, S):
    """How many separate openings, each at least three degrees across."""
    lab, n = ndimage.label((img > 0.5) & S["ok"])
    om = ndimage.sum(S["w"], lab, np.arange(1, n + 1))
    return int(np.sum(om > np.pi * np.radians(1.5) ** 2))


def thin_slice(quick, fig, gs):
    S = sky(2.0)
    reach, full = (6.0, 0.95) if quick else (8.0, 0.95)
    pts, off = quasi(reach, full)
    g = rng(605)
    n = len(pts)
    side = (4 / 3 * np.pi * reach ** 3 / n) ** (1 / 3)
    k = np.arange(-20, 21) * side
    cub = np.stack(np.meshgrid(k, k, k, indexing="ij"), -1).reshape(-1, 3) + side / 2
    cub = cub[np.linalg.norm(cub, axis=1) < reach]
    ran = g.normal(size=(n, 3))
    ran *= (reach * g.random(n) ** (1 / 3) / np.linalg.norm(ran, axis=1))[:, None]
    here = np.array([0.03, 0.05, 0.02])                  # just off the middle, whose own point is left out
    pts = pts - here
    ball = 0.3 * side
    thick = np.linspace(1, 0.15, 40)
    five = np.array([0, 1, GOLD])
    order = {"slice": off / full, "plain crystal": g.random(len(cub)), "scattered": g.random(n) ** (1 / 3)}
    order["plain crystal"] = order["plain crystal"] ** (1 / 3)
    sets = {"slice": (pts, five), "plain crystal": (cub, np.array([1.0, 0, 0])), "scattered": (ran, np.array([1.0, 0, 0]))}
    print(f"{n} points within reach at full thickness")
    res, films = {}, {}
    for name, (P, ax_) in sets.items():
        F = films[name] = np.array([look_out(P[order[name] < t], ball, ax_, S) for t in thick])
        v = res[name] = verdict(F + 0.02 * S["ok"], S)
        w = [windows(F[i], S) for i in (0, 13, 26, 39)]
        print(say(("" if name == "slice" else "dull: ") + name, v))
        print(f"    separate openings in the half sky as it thins: {', '.join(map(str, w))}")
    hit, m = 0, 8 if quick else 30
    c = sky(4.0)
    for _ in range(m):
        far = g.normal(size=3) * 1.0
        b2 = side * g.uniform(0.15, 0.5)
        F = np.array([look_out((pts - far)[order["slice"] < t], b2, g.normal(size=3), c) for t in thick])
        hit += verdict(F + 0.02 * c["ok"], c)["tunnel"]
    print(f"places, directions and ball sizes by dice: {hit} of {m} make a tunnel")
    for r, (name, F) in enumerate(films.items()):
        strip([fig.add_subplot(gs[r + 3, k]) for k in range(4)], F, S, [0, 13, 26, 39],
              [f"{name}:", f"{100 * thick[13]:.0f} % thick", f"{100 * thick[26]:.0f} %", f"{100 * thick[39]:.0f} %"])


def main(quick=False):
    print(toy_title(__file__))
    fig = plt.figure(figsize=(11, 18.6))
    gs = fig.add_gridspec(6, 4, height_ratios=[1, 1, 1.1, 1, 1, 1])
    one_way_world(quick, fig, gs)
    thin_slice(quick, fig, gs)
    finish(fig, __file__, "In a one-way world the light is behind you. In a thinning slice many windows open, never one", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
