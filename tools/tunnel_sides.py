"""What every tunnel in the study would look like from its side, or what stands in for a side where there is none.
Status: [Proposed here].

In every picture you are the white dot and you look to the right. A tunnel that is a shape is cut along its
length and drawn from its own geometry. A view made of bent light has no tube, so its rays are drawn. A tunnel
made in the head has no outside at all: what is drawn is the brain's map of sight, the eye, or whatever the
model says is happening. The inside views are in tunnel_views.py and share their numbers with these.
"""
import textwrap

import tunnel_views as T
from tunnel_views import bm, np, rng, toy

GROUND, PANEL, INK, SOFT = "#0d0a17", "#171226", "#f1edf9", "#b3a9cc"
LIGHT, WALL, FAINT, YOU, COOL = "#ffb648", "#9a7ff0", "#4d4270", "#ffffff", "#7fd6e8"
XW, YH = 8.0, 5.0
SIZE = 19.5


def frame(ax):
    ax.set_xlim(-XW, XW)
    ax.set_ylim(-YH, YH)
    ax.set_aspect("equal")
    ax.set_facecolor(PANEL)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines[:].set_visible(False)


ONLY_YOU = []                                                    # holds something while a picture is drawn that has room for one label


def say(ax, x, y, words, color=INK, ha="center", va="center", size=SIZE):
    if ONLY_YOU:
        if not words.startswith("you") or words == "your sight":
            return
        words, color, size = "you", INK, 20
    ax.text(x, y, words, color=color, ha=ha, va=va, fontsize=size, linespacing=1.15, zorder=9,
            bbox={"facecolor": PANEL, "alpha": 0.62, "lw": 0, "pad": 2.0} if color != GROUND else None)


def you(ax, x, y=0.0, look=1.0, label=True, below=True):
    """The white dot, and which way it faces."""
    ax.plot([x], [y], "o", ms=11, color=YOU, zorder=10, mec=GROUND, mew=1.5)
    ax.annotate("", (x + 1.15 * look, y), (x + 0.25 * look, y), zorder=10,
                arrowprops={"arrowstyle": "-|>", "color": YOU, "lw": 1.8, "shrinkA": 0, "shrinkB": 0})
    if label:
        say(ax, x, y + (-0.75 if below else 0.75), "you", YOU)


def glow(ax, x0, x1, y0, y1, right=True, power=1.5, top=0.85):
    """Light that is brighter toward one side."""
    a = np.linspace(0, 1, 120)[None, :] ** power * top
    img = np.zeros((1, 120, 4))
    img[..., :3] = [1.0, 0.71, 0.28]
    img[..., 3] = a if right else a[:, ::-1]
    ax.imshow(img, extent=(x0, x1, y0, y1), aspect="auto", zorder=1, interpolation="bilinear")


def tube(ax, x, r, lit=None, rings=9, colour=WALL, lean=0.22):
    """A round shape cut along its length, with hoops drawn on it. lit: the light comes in from here on."""
    fine = np.linspace(max(np.min(x), -XW - 0.5), min(np.max(x), XW + 0.5), 1200)
    x, r = fine, np.interp(fine, np.asarray(x, float), np.asarray(r, float))
    ax.fill_between(x, -r, r, color=colour, alpha=0.13, lw=0, zorder=2)
    if lit is not None:
        for k, a in enumerate(np.linspace(0.05, 0.5, 14)):
            q = lit + (XW - lit) * k / 14
            n = (x >= q) & (x <= q + (XW - lit) / 14 + 0.06)
            ax.fill_between(x[n], -r[n], r[n], color=LIGHT, alpha=a, lw=0, zorder=2)
    for s in (-1, 1):
        ax.plot(x, s * r, color=colour, lw=2.6, zorder=4)
    t = np.linspace(0, 2 * np.pi, 80)
    for q in np.linspace(x[0], x[-1], rings + 2)[1:-1]:
        h = float(np.interp(q, x, r))
        ax.plot(q + lean * h * np.cos(t), h * np.sin(t), color=colour, lw=1.0, alpha=0.55, zorder=3)


def small(name, words, width=26):
    return name + "\n" + "\n".join(textwrap.wrap(words, width))


# --- 1. made in the head: the brain's map, the eye, or the model's own workings -----------------------------
SHEET = (-6.6, 6.6, -2.9, 2.9)


def sheet(ax, img, title="the brain's map of sight"):
    ax.imshow(np.clip(img, 0, 1), extent=SHEET, cmap="inferno", vmin=0, vmax=1, aspect="auto", zorder=1, origin="lower")
    ax.plot([SHEET[0], SHEET[1], SHEET[1], SHEET[0], SHEET[0]], [SHEET[2], SHEET[2], SHEET[3], SHEET[3], SHEET[2]], color=FAINT, lw=1.5)
    say(ax, 0, 4.0, title, SOFT)
    say(ax, SHEET[0], -3.7, "middle of\nyour sight", SOFT, ha="left", va="center")
    say(ax, SHEET[1], -3.7, "edge of\nyour sight", SOFT, ha="right", va="center")


def map_grid(rows=240, cols=460):
    """Points on the sheet: x is the place on the map, from 4.5 degrees to the rim of sight, and y the way round."""
    return np.meshgrid(np.linspace(bm.along(4.5), 0, cols), np.linspace(-np.pi, np.pi, rows))


def brain_wave(ax, u):
    w, _ = map_grid()
    front = bm.along(T.wave_edge(u))
    stripes = 0.5 * (1 + np.cos(bm.K * w))
    sheet(ax, (0.30 + 0.62 * stripes) / (1 + np.exp((w - front) / 0.05)) + 0.10 * stripes)
    x = np.interp(front, [bm.along(4.5), 0], SHEET[:2])
    ax.annotate("", (min(x + 2.2, 7.6), 0), (x + 0.2, 0), arrowprops={"arrowstyle": "-|>", "color": YOU, "lw": 2.5})
    say(ax, min(x + 1.4, 5.0), 0.8, "the wave", YOU)


def funnel(ax, u):
    _, f = map_grid(rows=600)
    sheet(ax, 0.08 + 0.62 * (0.5 + 0.5 * np.cos(bm.RAYS * f - 2 * np.pi * u)) ** 1.5)


def spiral(ax, u):
    w, f = map_grid(rows=600)
    arms = 24                                                  # as in tunnel_views.spiral
    sheet(ax, 0.06 + 0.72 * (0.5 + 0.5 * np.cos(np.sqrt(bm.K ** 2 - arms ** 2) * w + arms * f - 4 * np.pi * u)) ** 1.6)


def rising_noise(ax, u):
    g = rng(51)
    n = int(60 * T.noise_level(u))
    img = np.zeros((230, 440))
    np.add.at(img, (g.integers(0, 230, n), g.integers(0, 440, n)), 1.0)
    img = T.ndimage.gaussian_filter(img, 2.2)
    sheet(ax, 0.05 + 0.85 * img / 0.05)


def many_maps(ax, u):
    p = u
    across = bm.K * (bm.along(80) - bm.along(5)) / 13.2        # the map of sight from 5 to 80 degrees; the other two are drawn alike
    names = (("your sight", ("middle", "edge")), ("pitch", ("low", "high")), ("your past", ("this week", "childhood")))
    for k, (name, (lo, hi)) in enumerate(names):
        y = 2.9 - 2.9 * k
        x = np.linspace(-6.6, 6.6, 900)[None, :]
        front = -6.6 + 13.2 * p
        img = (0.25 + 0.55 * (0.5 + 0.5 * np.cos(across * (x - front)))) / (1 + np.exp((x - front) / 0.12)) + 0.05
        ax.imshow(img, extent=(-6.6, 6.6, y - 0.62, y + 0.62), cmap="inferno", vmin=0, vmax=1, aspect="auto", zorder=1)
        say(ax, -6.6, y + 1.0, name, INK, ha="left")
        say(ax, -6.6, y - 1.05, lo, SOFT, ha="left", size=SIZE - 2)
        say(ax, 6.6, y - 1.05, hi, SOFT, ha="right", size=SIZE - 2)
    ax.plot([front, front], [-3.7, 3.7], color=YOU, lw=2.4, ls=(0, (3, 2)), zorder=5)


def lost_station(ax, u):
    t = np.linspace(0, 9, 300)
    s, n = np.exp(-t), 0.01
    gain = 1 / np.sqrt(s ** 2 + n ** 2)
    x = -6.6 + 13.2 * t / 9
    now = 9 * u
    ax.plot(x, -3.2 + 5.6 * s, color=COOL, lw=3)
    ax.plot(x, -3.2 + 5.6 * gain / 100, color=LIGHT, lw=3)
    q = -6.6 + 13.2 * now / 9
    ax.plot([q, q], [-3.2, 3.0], color=YOU, lw=2, ls=(0, (3, 2)))
    ax.plot([-6.6, 6.6], [-3.2, -3.2], color=FAINT, lw=1.5)
    say(ax, -4.3, 0.6, "news from\nthe senses", COOL, ha="left")
    say(ax, 6.5, 3.5, "the brain's own volume", LIGHT, ha="right")
    say(ax, q, -2.6, "now", YOU)
    say(ax, 0, -4.1, "time", SOFT)


def eye(ax, left, words):
    """An eye cut through the middle: the part of its back wall that still works, out to `left` degrees."""
    t = np.linspace(0, 2 * np.pi, 200)
    R = 3.3
    ax.fill(R * np.cos(t) - 0.6, R * np.sin(t), color="#221a3a", zorder=2)
    ax.plot(R * np.cos(t) - 0.6, R * np.sin(t), color=FAINT, lw=3, zorder=3)
    lens = np.linspace(-0.9, 0.9, 40)
    for q in (-1, 1):
        ax.plot(2.35 + q * 0.42 * (1 - (lens / 0.9) ** 2), lens, color=COOL, lw=2, zorder=5)
    back = np.radians(np.linspace(-min(left, 90) * 1.25, min(left, 90) * 1.25, 200))
    ax.plot(-0.6 - R * np.cos(back), R * np.sin(back), color=LIGHT, lw=9, zorder=6, solid_capstyle="butt")
    for a in np.radians([-left, 0, left]):
        a = np.clip(a, -1.35, 1.35)
        ax.plot([7.6, 2.35], [np.tan(a) * 5.25 if abs(np.tan(a)) < 0.95 else np.sign(a) * 4.9, 0], color=LIGHT, lw=1.3, alpha=0.75, zorder=1)
        b = -1.25 * a if abs(a) < 1.2 else -np.sign(a) * 1.55
        ax.plot([2.35, -0.6 - R * np.cos(b)], [0, R * np.sin(b)], color=LIGHT, lw=1.3, alpha=0.75, zorder=4)
    say(ax, -4.4, 4.2, words, SOFT, ha="center")
    say(ax, 5.0, -4.4, "the view in front", SOFT)


def shrinking_sight(ax, u):
    eye(ax, 90 * (1 - 0.95 * u), "still working")


def sight_returning(ax, u):
    eye(ax, T.size40("N5", u), "working again")


def own_wake(ax, u):
    """Toy 11's walking drop: it rides waves it made itself, so its path is written round it."""
    t = np.linspace(0, 1, 240)
    px, py = -6 + 11.5 * t, 1.9 * np.sin(5.2 * t) * (1 - 0.4 * t)
    m = 239 - int(150 * u)
    X, Y = np.meshgrid(np.linspace(-XW, XW, 320), np.linspace(-YH, YH, 200))
    h = np.zeros_like(X)
    from scipy.special import j0
    for i in range(0, m, 4):
        h += j0(3.4 * np.hypot(X - px[i], Y - py[i])) * np.exp(-(m - i) / 70)
    ax.imshow(h, extent=(-XW, XW, -YH, YH), cmap="inferno", origin="lower", aspect="auto", vmin=-2.2, vmax=5.5, zorder=1)
    ax.plot(px[:m], py[:m], color=COOL, lw=2, ls=(0, (2, 2)))
    ax.plot(px[m], py[m], "o", ms=12, color=YOU, mec=GROUND, mew=1.5)
    ax.annotate("", (px[max(m - 16, 0)], py[max(m - 16, 0)] + 0.7), (px[m], py[m] + 0.7), arrowprops={"arrowstyle": "-|>", "color": YOU, "lw": 2})
    say(ax, 0, 4.2, "a drop going back over its path", INK)


def lost_bearings(ax, u):
    """Which way is ahead? A guess that wanders with nothing to correct it."""
    g = rng(52)
    drift = np.radians(3 + 55 * u ** 1.2)
    for a in g.normal(0, drift, 70):
        ax.plot([-4.5, -4.5 + 10.5 * np.cos(a)], [0, 10.5 * np.sin(a)], color=LIGHT, lw=1.2, alpha=0.35, zorder=2, clip_on=True)
    you(ax, -4.5)
    say(ax, 0.2, 4.2, "which way is ahead?", INK)


def two_points(ax, u):
    """Your sense of direction as a ball round you, with one still point ahead and one behind."""
    R, turn = 3.9, 0.35
    t = np.linspace(0, 2 * np.pi, 200)
    ax.fill(R * np.cos(t), R * np.sin(t), color="#221a3a", zorder=1)
    ax.plot(R * np.cos(t), R * np.sin(t), color=FAINT, lw=2, zorder=2)
    for roll in np.linspace(-np.pi / 2, np.pi / 2, 9):
        p = np.linspace(0.12, np.pi - 0.12, 120)
        x, y = R * np.cos(p), R * np.sin(p) * np.sin(roll)
        x = x * np.cos(turn * 0) + 0 * y
        ax.plot(x, y, color=WALL, lw=1.5, alpha=0.8, zorder=3)
        for q in (0.8, 1.5, 2.2):
            q = q + 0.35 * (u - 0.5)
            a, b = (R * np.cos(q), R * np.sin(q) * np.sin(roll)), (R * np.cos(q + 0.16), R * np.sin(q + 0.16) * np.sin(roll))
            ax.annotate("", b, a, arrowprops={"arrowstyle": "-|>", "color": WALL, "lw": 1.4}, zorder=4)
    for s in (-1, 1):
        ax.plot([s * R], [0], "o", ms=15, mfc="none", mec=LIGHT, mew=3, zorder=6)
    say(ax, 6.2, 0, "ahead", LIGHT)
    say(ax, -6.2, 0, "behind", LIGHT)
    you(ax, 0)


# --- 2. a way through ---------------------------------------------------------------------------------------




def throat_picture(ax, b, rho, scale=1.0, lit=0.0):
    z = np.linspace(-6, 6, 900) * b
    r = b * np.cosh(z / b)
    keep = r * scale < 6
    tube(ax, (z * 1.9 * scale)[keep], (r * scale)[keep], lit=lit, rings=11, lean=0.18)
    x = 1.9 * scale * b * np.arcsinh(rho / b)
    return float(np.clip(x, -7.2, 7.2))


def wormhole(ax, u):
    x = throat_picture(ax, 1.0, T.wormhole_at(u), 1.15)
    you(ax, x)
    say(ax, -6.1, 4.3, "here", SOFT)
    say(ax, 6.1, 4.3, "elsewhere", LIGHT)
    say(ax, 0, 2.4, "throat", SOFT)


def throat(ax, u):
    b, rho = T.opening_throat(max(u, 1e-3))
    for q, a in ((0.02, 0.35), (0.3, 0.55)):
        if q < u:
            c, _ = T.opening_throat(q)
            z = np.linspace(-3, 3, 400) * c
            r = 2.6 * c * np.cosh(z / c)
            m = r < 5.5
            for s in (-1, 1):
                ax.plot(4.9 * z[m], s * r[m], color=FAINT, lw=1.6, alpha=a + 0.3, ls="--", zorder=2)
    x = throat_picture(ax, b, rho, 2.6)
    you(ax, x)
    say(ax, 0, 4.3, "it opens as the brain lets go", SOFT)
    say(ax, 6.3, 0, "light", LIGHT)


def kruskal_neck(V):
    """The Einstein-Rosen bridge at one moment V: its size along the bridge, and its shape in ordinary space."""
    from scipy.special import lambertw
    U = np.linspace(-2.6, 2.6, 1601)
    r = 1 + lambertw((U ** 2 - V ** 2) / np.e).real
    dr = np.gradient(r, U)
    dl2 = 4 * np.exp(-r) / r
    z = np.cumsum(np.sqrt(np.maximum(dl2 - dr ** 2, 0))) * (U[1] - U[0])
    return z - z[800], r


def pinched_bridge(ax, u):
    for k, V in enumerate((0.0, 0.8, 0.97, 0.9999)):
        z, r = kruskal_neck(V)
        x0 = -5.7 + 3.8 * k
        m = r < 2.3
        on = abs(u - k / 3) <= 1 / 6 + 1e-9
        for s in (-1, 1):
            ax.plot(x0 + 0.62 * z[m], s * 1.5 * r[m], color=WALL, lw=2.8 if on else 2.0, alpha=1 if on else 0.75)
        ax.fill_between(x0 + 0.62 * z[m], -1.5 * r[m], 1.5 * r[m], color=WALL, alpha=0.13, lw=0)
    ax.annotate("", (6.8, -4.05), (-6.8, -4.05), arrowprops={"arrowstyle": "-|>", "color": SOFT, "lw": 1.5})
    say(ax, 0, -4.55, "one moment after another", SOFT, size=SIZE - 1)
    say(ax, 0, 4.3, "it shuts before light can cross", INK)


def wind(ax, u):
    a = T.size40("N3", u)
    x = throat_picture(ax, 1.0, -1 / np.tan(np.radians(a)), 1.15)
    line = 1.9 * 1.15 * np.arcsinh((1 - np.sqrt(1 - 4 * 0.25 ** 2)) / 0.5)
    for y in (-0.8, 0.0, 0.8):
        for q in np.arange(-4.6, 4.2, 1.45):
            half = 1.15 * np.cosh(q / (1.9 * 1.15))
            speed = 0.45 + 0.9 / half
            ax.annotate("", (q + speed, y * half * 0.75), (q, y * half * 0.75), zorder=3,
                        arrowprops={"arrowstyle": "-|>", "color": COOL, "lw": 1.6, "alpha": 0.8})
    ax.plot([line, line], [-1.9, 1.9], color=LIGHT, lw=2.6, ls=(0, (2, 1.5)), zorder=5)
    say(ax, 0.55, 3.75, "no return\npast here", LIGHT)
    say(ax, 0, -4.2, "a flow carries you", COOL)
    you(ax, x)


def drops(ax, u):
    q = np.tan(np.radians(T.size40("N7", u))) ** 2
    h = min(0.35 * np.sqrt(q), 2.6)
    R = 3.3
    x = np.linspace(-2 * R, 2 * R, 900)
    ball = np.sqrt(np.maximum(R ** 2 - (np.abs(x) - R) ** 2, 0))
    r = (ball ** 5 + (h * np.exp(-(x / 1.6) ** 2)) ** 5) ** 0.2
    tube(ax, x, r, lit=0.4, rings=9, lean=0.16)
    you(ax, -1.4 if u < 0.8 else -0.6)
    say(ax, -3.6, 4.3, "your drop", SOFT)
    say(ax, 3.6, 4.3, "the larger one", LIGHT)


def link_shape(ax, shape, u, words, stretch=1.0, tall=4.1):
    ln, r, start, stop = shape
    here = start + (stop - start) * u
    lo, hi = start - 0.02 * (stop - start), stop + 0.55 * (stop - start)
    m = (ln >= lo) & (ln <= hi)
    x = -7.2 + 14.4 * (ln[m] - lo) / (min(hi, ln[-1]) - lo)
    k = tall / r[m].max()
    tube(ax, x, r[m] * k * stretch, lit=float(np.interp(stop, ln[m], x)), rings=9, lean=0.10)
    you(ax, float(np.interp(here, ln[m], x)))
    say(ax, 0, 4.55, words, INK)


def coming_apart(ax, u):
    link_shape(ax, T.fading_links(), u, "the neck shuts behind you")


def budding(ax, u):
    link_shape(ax, T.bud(), u, "a small world on a thin stalk")


def doorway(ax, u):
    ln, r, start, stop = T.gate()
    link_shape(ax, (ln, r, start, stop), u, "the past leads through a gate")


def last_road(ax, u):
    x, e, D, near, way = T.last_web()
    d = D[-1] / D[-1].max()

    def put(p):
        return -7.2 + 14.4 * p[..., 0] / 36, (p[..., 1] - 12) * 0.36
    for i in np.flatnonzero(d > 0.05):
        a, b = put(x[e[i]])
        ax.plot(a, b, color=WALL, lw=0.6 + 4.0 * d[i], alpha=0.35 + 0.6 * d[i], solid_capstyle="round", zorder=2)
    a, b = put(way)
    ax.plot(a, b, color=LIGHT, lw=1.6, ls=(0, (2, 2)), zorder=5)
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(way, axis=0), axis=1))]
    ax.plot([np.interp(seg[-1] * u, seg, a)], [np.interp(seg[-1] * u, seg, b)], "o", ms=12, color=YOU, mec=GROUND, mew=1.5, zorder=9)
    say(ax, 0, 4.4, "the last roads all bend", INK)


def crack(ax, u):
    a2, spot = T.frozen()
    z = np.argwhere(a2 < 0.2)
    P, _ = toy(76, 1).core_line(a2, spot, 40)
    k = min(39, int(4 + 30 * u))
    way = P[34] - P[4]
    long_, up = int(np.argmax(np.abs(way))), 2 if np.argmax(np.abs(way)) != 2 else 0
    turn = np.sign(way[long_]) or 1.0

    def put(p):
        q = (np.asarray(p, float) - P[19] + 24) % 48 - 24
        return turn * q[..., long_] * 0.33, q[..., up] * 0.19
    a, b = put(z)
    ax.scatter(a, b, s=26, c=WALL, alpha=0.33, lw=0, zorder=2)
    a, b = put(P)
    ax.plot(a, b, color=LIGHT, lw=6, alpha=0.75, zorder=4, solid_capstyle="round")
    you(ax, float(a[k]), float(b[k]))
    say(ax, 0, 4.55, "thin tubes the freeze left behind", INK)


def squeezed_link(ax, u):
    r, z, D, a = T.squeezed()
    E = np.sqrt(np.clip(np.c_[D[::-1].T, D.T].T / 1.2, 0, 1))
    m = (z > -3) & (z < 33)
    ax.imshow(E[:, m], extent=(-XW, XW, -YH, YH), cmap="inferno", aspect="auto", origin="lower", vmin=0, vmax=1.25, zorder=1,
              interpolation="bilinear")
    x = float(min(np.interp(30 * u, [-3, 33], [-XW, XW]), 5.4))
    you(ax, x, label=False)
    say(ax, x, -1.7, "you", YOU)
    assert a > 0
    say(ax, 0, 4.0, "lines squeezed into a tube", INK)
    say(ax, 6.2, -2.6, "the whole", LIGHT)


def open_both_ways(ax, u):
    x = np.linspace(-9, 9, 50)
    tube(ax, x, np.full(50, 1.7), lit=2.5, rings=11, lean=0.25)
    glow(ax, -XW, -5.0, -1.7, 1.7, right=False, top=0.35)
    you(ax, -4.6 + 8.6 * u)
    ax.annotate("", (3.4, 2.7), (-3.4, 2.7), arrowprops={"arrowstyle": "<|-|>", "color": SOFT, "lw": 2})
    say(ax, 0, 3.6, "you could walk back", INK)


# --- 3. bent light --------------------------------------------------------------------------------------------
def orbit(r0, alpha, away=True, far=14.0, n=700):
    """The path of light that reaches someone held still at r0 from the angle alpha off `straight away from the hole`.
    Worked out by stepping d2u/dphi2 = 1.5 u^2 - u, with u = 1/r. Returns x, y with the hole at 0 and the person at (r0, 0)."""
    u = 1 / r0
    b = r0 * np.sin(alpha) / np.sqrt(1 - 1 / r0)
    if b < 1e-6:
        return (np.linspace(r0, far, 50), np.zeros(50)) if away else (np.linspace(1, r0, 20), np.zeros(20))
    v = -np.sqrt(max(1 / b ** 2 - u ** 2 * (1 - u), 0)) * (1 if alpha <= np.pi / 2 else -1)
    return follow(u, v, 0.0, 7.0, far, n)


def follow(u, v, phi, stop, far, n):
    h = stop / n
    X, Y = [], []
    for _ in range(n):
        X.append(np.cos(phi) / u)
        Y.append(np.sin(phi) / u)
        k = lambda q: 1.5 * q * q - q  # noqa: E731
        a1, b1 = v, k(u)
        a2, b2 = v + h / 2 * b1, k(u + h / 2 * a1)
        u, v, phi = u + h * a2, v + h * b2, phi + h
        if u >= 1 or u <= 1 / far:
            break
    return np.array(X), np.array(Y)


def hole(ax, x, R):
    t = np.linspace(0, 2 * np.pi, 160)
    ax.fill(x + R * np.cos(t), R * np.sin(t), color="#000000", zorder=5)
    ax.plot(x + R * np.cos(t), R * np.sin(t), color=WALL, lw=2.4, zorder=6)


def hovering(ax, u):
    r, R, x0 = T.hover_at(u), 2.6, -5.0
    hole(ax, x0, R)
    lim = np.radians(T.hover_edge(u))
    for a in np.linspace(-0.97, 0.97, 9) * lim:
        X, Y = orbit(max(r, 1.01), abs(a), far=9)
        ax.plot(x0 + R * X, np.sign(a) * R * Y, color=LIGHT, lw=1.6, alpha=0.85, zorder=3)
    you(ax, x0 + R * max(r, 1.05), below=False, label=False)
    say(ax, x0 + R * r + 0.4, 1.0, "you, held up", YOU, ha="left")
    say(ax, x0 + 0.2, 0, "black\nhole", SOFT)
    say(ax, 4.6, -4.3, "the whole sky,\nsqueezed ahead", LIGHT)


def free_fall(ax, u):
    r, R, x0 = max(T.falling_at(u), 0.16), 3.6, 1.2
    t = np.linspace(0, 2 * np.pi, 160)
    ax.fill(x0 + R * np.cos(t), R * np.sin(t), color="#07050d", zorder=2)
    ax.plot(x0 + R * np.cos(t), R * np.sin(t), color=WALL, lw=2.4, ls=(0, (3, 2)), zorder=4)
    for b in np.linspace(-0.98, 0.98, 8) * T.BC:
        q = np.linspace(1 / 9, 1 / r, 900)
        d = abs(b) / np.sqrt(np.clip(1 - b * b * q * q * (1 - q), 1e-9, None))
        phi = np.r_[0, np.cumsum((d[1:] + d[:-1]) / 2 * np.diff(q))]
        phi = np.sign(b) * (phi - phi[-1])
        ax.plot(x0 - R * np.cos(phi) / q, R * np.sin(phi) / q, color=LIGHT, lw=1.5, alpha=0.85, zorder=3)
    ax.plot([x0], [0], "x", ms=11, color=INK, mew=2.5, zorder=8)
    you(ax, x0 - R * r, label=False)
    x = x0 - R * r
    ax.plot([x - 0.15, -4.6], [0.25, 3.8], color=YOU, lw=1.2, zorder=9)
    say(ax, -5.4, 4.2, "you, falling", YOU)
    say(ax, x0 + 0.5, -0.7, "the end", SOFT, ha="left")
    say(ax, 6.4, -4.2, "horizon", WALL)


def inner_horizon(ax, u):
    t = np.linspace(0, 2 * np.pi, 160)
    rp, rm = toy(48, 1).radii(0.9)
    k = 4.2 / rp
    ax.fill(k * rp * np.cos(t) + 2, k * rp * np.sin(t), color="#07050d", zorder=1)
    ax.plot(k * rp * np.cos(t) + 2, k * rp * np.sin(t), color=WALL, lw=2.4, ls=(0, (3, 2)), zorder=3)
    ax.plot(k * rm * np.cos(t) + 2, k * rm * np.sin(t), color=LIGHT, lw=3, zorder=4)
    left, _ = T.inner_news()
    share = 1 - u
    x = 2 - k * (rm + (rp - rm) * share)
    crowd = np.sort(2 - k * (rm + (rp - rm) * np.geomspace(0.012, 1.6, 22)))
    for q in crowd[crowd < x + 0.02]:
        ax.plot([q, q], [-1.2, 1.2], color=LIGHT, lw=1.4, alpha=0.75, zorder=3)
    you(ax, x, label=False)
    say(ax, x, -1.8, "you", YOU)
    say(ax, 2, 0, "inner\nhorizon", LIGHT)
    say(ax, -4.9, 4.25, "light from outside\npiles up on you", INK)
    assert left[0] >= 0


def high_speed(ax, u):
    beta = T.speed_at(u)
    for a in np.radians(np.arange(0, 360, 15)):
        c = (np.cos(a) + beta) / (1 + beta * np.cos(a))
        b = np.sign(np.sin(a)) * np.arccos(np.clip(c, -1, 1)) if abs(np.sin(a)) > 1e-9 else np.arccos(np.clip(c, -1, 1))
        ax.plot([-3 + 0.6 * np.cos(b), -3 + 13 * np.cos(b)], [0.6 * np.sin(b), 13 * np.sin(b)], color=LIGHT, lw=1.4, alpha=0.75, zorder=2)
    you(ax, -3)
    say(ax, -4.9, 4.3, "light from everywhere\ncomes from ahead", INK)
    say(ax, -5.0, -4.3, f"{100 * beta:.0f} % of light speed", SOFT)


def photon_ring(ax, u):
    R, x0, far = 1.05, 1.2, 7.4
    hole(ax, x0, R)
    for b in (-5.2, -4.0, -3.1, -2.7, -2.602, 2.602, 2.7, 3.1, 4.0, 5.2, -1.4, 0.0001, 1.4):
        q = 1 / far
        phi = np.pi - np.arcsin(min(1, abs(b) / far))
        v = np.sqrt(max(1 / b ** 2 - q * q * (1 - q), 0))
        X, Y = follow(q, v, 0.0, 12.0, far + 0.05, 2600)
        c, s = np.cos(phi), np.sin(phi)
        x, y = X * c + Y * s, X * s - Y * c
        lost = abs(b) < T.BC
        ax.plot(x0 + R * x, np.sign(b) * R * y, color=WALL if lost else LIGHT, lw=1.5, alpha=0.9, zorder=3)
    you(ax, -7.3 + 1.6 * u, label=False)
    say(ax, -6.0, -4.3, "you, far off", YOU)
    say(ax, 4.6, 4.3, "some light\ngoes round", LIGHT)


def climbing_out(ax, u):
    p, a = T.size40("N4", u), 0.0
    r = np.interp(p, *[q for q in climb_table()])
    R, x0 = 1.7, -5.8
    hole(ax, x0, R)
    x = x0 + R * min(r, 4.4)
    for s in np.linspace(-0.96, 0.96, 9) * np.radians(min(p, 88)):
        ax.plot([x, x + 14 * np.cos(s)], [a, 14 * np.sin(s)], color=LIGHT, lw=1.4, alpha=0.7, zorder=2)
    you(ax, x)
    say(ax, 3.4, 4.35, "the sky opens as you leave", INK)
    say(ax, x0, 0, "black\nhole", SOFT, size=SIZE - 2)


@T.functools.lru_cache(None)
def climb_table():
    r = np.geomspace(1.0005, 60, 1500)
    a = toy(40, 2).climb_angle(r)
    return np.maximum.accumulate(a), r


def through_levels(ax, u):
    """Seen from the side the levels are a half-plane where each step down is half as deep, and light runs in circles."""
    z, k = min(T.level_height(u), 5.5), 1.0
    base = 6.8
    for j in range(-3, 4):
        ax.plot([base - k * 2.0 ** j] * 2, [-4.9, 4.9], color=FAINT, lw=1.3, zorder=1)
    ax.plot([base] * 2, [-1, 1], color=LIGHT, lw=10, zorder=5, solid_capstyle="butt")
    ax.plot([base] * 2, [-4.9, 4.9], color=WALL, lw=2.4, zorder=3)
    z = z * 1.9 if z < 3 else 10.5
    for y in (-1.0, -0.5, 0.0, 0.5, 1.0):
        if abs(y) < 1e-6:
            ax.plot([base - z, base], [0, 0], color=LIGHT, lw=1.5, alpha=0.85)
            continue
        c = (y * y - z * z) / (2 * y)                          # circle centred on the edge, through you and the landing place
        rad = abs(y - c)
        t0, t1 = np.arctan2(0 - c, z), np.arctan2(y - c, 0)
        t = np.linspace(t0, t1, 100)
        ax.plot(base - rad * np.cos(t), c + rad * np.sin(t), color=LIGHT, lw=1.5, alpha=0.85, zorder=4)
    you(ax, base - z)
    say(ax, -2.6, 4.3, "each level is half as deep", INK)
    say(ax, base - 0.35, -1.9, "the lit patch", LIGHT, ha="right")


def stretching_room(ax, u):
    x = min(T.stretch(u), 14.0)
    a, b = x ** (-1 / 3), x ** (2 / 3)
    t = np.linspace(0, 2 * np.pi, 200)
    ax.plot(1.9 * np.cos(t), 1.9 * np.sin(t), color=FAINT, lw=1.8, ls="--")
    ax.fill(1.9 * a * np.cos(t), np.clip(1.9 * b * np.sin(t), -4.9, 4.9), color=WALL, alpha=0.22)
    ax.plot(1.9 * a * np.cos(t), 1.9 * b * np.sin(t), color=WALL, lw=2.6)
    for s in (-1, 1):
        for y in (-0.35, 0, 0.35):
            ax.annotate("", (s * 2.3, y * 1.2), (s * 7.6, y * 3.0), arrowprops={"arrowstyle": "-|>", "color": LIGHT, "lw": 1.8})
    you(ax, 0)
    say(ax, 5.2, 3.9, "the room shrinks\nthis way", LIGHT)
    say(ax, -5.0, 3.9, "and grows\nthat way", WALL)


# --- 4. an edge or a window -------------------------------------------------------------------------------------
def fish_window(ax, u):
    n = T.slowness(u)
    glow(ax, 1.0, XW, -YH, YH, power=0.35, top=0.30)
    ax.fill_betweenx([-YH, YH], -XW, 1.0, color="#1c2f55", alpha=0.55, zorder=1)
    ax.plot([1, 1], [-YH, YH], color=COOL, lw=2.5, zorder=4)
    x = -4.6
    for a in np.radians(np.arange(-80, 81, 20)):
        s = np.arcsin(np.sin(a) / n)
        y = 5.6 * np.tan(s)
        ax.plot([x, 1, 1 + 9 * np.cos(a)], [0, y, y + 9 * np.sin(a)], color=LIGHT, lw=1.6, alpha=0.9, zorder=3)
    if n > 1.15:
        for a in np.radians([np.degrees(np.arcsin(1 / n)) + 9, 52]):
            for s in (-1, 1):
                y = s * 5.6 * np.tan(a)
                ax.plot([x, 1, x], [0, y, 2 * y], color=COOL, lw=1.3, ls="--", alpha=0.8, zorder=2)
    you(ax, x)
    say(ax, -5.2, 4.3, "your side: slow light", COOL)
    say(ax, 5.0, -4.3, "all of the outside", LIGHT)
    say(ax, -4.9, -4.2, "beyond the window,\na mirror", COOL)


def fog(ax, u):
    x = -6.4 + 9.4 * u
    glow(ax, -XW, 4.4, -YH, YH, power=3.2, top=0.8)
    ax.fill_betweenx([-YH, YH], 4.4, XW, color=LIGHT, alpha=0.8, zorder=1)
    ax.plot([4.4, 4.4], [-YH, YH], color=INK, lw=2.2, zorder=3)
    for a in np.radians([-55, -30, 0, 30, 55]):
        d = (4.4 - x) / np.cos(a)
        ax.plot([x, 4.4], [0, d * np.sin(a)], color=YOU, lw=1.6, ls=(0, (3, 2)) if a else "-", alpha=0.9 if a == 0 else 0.55, zorder=4)
    you(ax, x)
    say(ax, -4.4, 4.2, "straight ahead is\nthe shortest way out", INK)
    say(ax, 6.2, 0, "the top", GROUND)


def bubble(ax, u):
    d, x0 = 10.0, -8.6 + 14.6
    ax.plot([x0], [0], "*", ms=12, color=LIGHT)
    t_see = d - 1 + (np.sqrt(d * d - 1) - d + 1) * u
    where = np.sqrt(1 + np.linspace(0, np.sqrt(d * d - 1) * min(0.35 + 0.65 * u, 1), 7) ** 2)
    t = np.linspace(0, 2 * np.pi, 200)
    for k, r in enumerate(where):
        q = 1.24 * r
        ax.plot(x0 + q * np.cos(t), q * np.sin(t), color=LIGHT, lw=1.2 + 0.35 * k, alpha=0.35 + 0.09 * k, zorder=2)
    you(ax, -6.6)
    say(ax, -3.9, 4.0, "the wall arrives with\nits own picture", INK, ha="center", size=SIZE - 1)
    assert t_see > 0


def one_way(ax, u):
    glow(ax, -XW, 4.0, -2.6, 2.6, right=False, power=2.2, top=0.95)
    for y in (-1.9, -0.65, 0.65, 1.9):
        for q in np.arange(-7, 7.2, 2.0):
            ax.annotate("", (q + 1.2, y), (q, y), arrowprops={"arrowstyle": "-|>", "color": COOL, "lw": 1.8, "alpha": 0.8}, zorder=3)
    ax.plot([-XW, XW], [2.6, 2.6], color=FAINT, lw=1.6)
    ax.plot([-XW, XW], [-2.6, -2.6], color=FAINT, lw=1.6)
    you(ax, -3.5 + 8 * u)
    say(ax, 0, 3.7, "the current carries light too", INK)
    say(ax, -6.0, -3.6, "light", LIGHT)
    say(ax, 6.0, -3.6, "dark", SOFT)


def thin_slice(ax, u):
    """The flat version of the same trick: a square lattice cut by a slanting strip, and only what is in the strip is kept."""
    slope = np.arctan(2 / (1 + 5 ** 0.5))
    c, s = np.cos(slope), np.sin(slope)
    half = 1.35 * T.thinness(u)
    k = np.arange(-14, 15)
    i, j = np.meshgrid(k, k)
    x, y = (i * c + j * s).ravel() * 1.05, (-i * s + j * c).ravel() * 1.05
    kept = np.abs(y) <= half
    ax.scatter(x[~kept], y[~kept], s=14, color=FAINT, zorder=2)
    ax.fill_between([-XW, XW], -half, half, color=LIGHT, alpha=0.16, zorder=1)
    ax.scatter(x[kept], y[kept], s=46, color=LIGHT, zorder=3)
    you(ax, 0.35, 0.0, label=False)
    say(ax, 0, 4.35, "your world is only the strip", INK)


# --- three more (section 93) ------------------------------------------------------------------------------------
def own_motion(ax, u):
    """The votes of 57 cells, all firing alike. The bright part of each bar is how hard they fire so far."""
    rows = (("cells for out", 24 + 16, LIGHT), ("cells for turning", 9, SOFT), ("cells for in", 4 + 4, COOL))
    for k, (name, n, colour) in enumerate(rows):
        y = 2.3 - 1.75 * k
        ax.fill_between([-1.2, -1.2 + n * 0.2], y - 0.48, y + 0.48, color=colour, alpha=0.22, lw=0, zorder=2)
        ax.fill_between([-1.2, -1.2 + n * 0.2 * u], y - 0.48, y + 0.48, color=colour, lw=0, zorder=3)
        say(ax, -1.6, y, name, INK, ha="right")
        say(ax, -1.2 + n * 0.2 + 0.25, y, f"{n}", SOFT, ha="left", size=SIZE - 2)
    say(ax, 0, 4.15, "all fire alike, so the most win", SOFT)
    ax.annotate("", (0.4 + 5.6 * u, -3.5), (-1.2, -3.5), arrowprops={"arrowstyle": "-|>", "color": YOU, "lw": 6, "mutation_scale": 28}, zorder=5)
    say(ax, -1.6, -3.5, "you feel", YOU, ha="right")


def shiny_pipe(ax, u):
    """The straight way to the light, and the ways with one and two bounces."""
    r, end = 1.9, 6.0
    x = np.linspace(-9, end, 50)
    tube(ax, x, np.full(50, r), rings=9, lean=0.2)
    glow(ax, end, XW, -r, r, power=0.2, top=0.9)
    me = -6.4 + 9.6 * u
    span = end - me
    for hits, alpha in ((0, 1.0), (1, 0.8), (2, 0.6)):
        for s in (-1, 1):
            if hits == 0:
                ax.plot([me, end], [0, s * 0.8 * r], color=LIGHT, lw=2.2, zorder=6)
                continue
            piece = span / (2 * hits)                          # the wall is met at 1, 3, 5 ... pieces along
            xs = [me] + [me + piece * (2 * k + 1) for k in range(hits)] + [end]
            ys = [0] + [s * r * (-1) ** k for k in range(hits)] + [0]
            ax.plot(xs, ys, color=LIGHT, lw=1.7, alpha=alpha, zorder=6)
    you(ax, me, label=False)
    say(ax, me, -2.75, "you", YOU)
    say(ax, 0, 3.7, "one light, seen by many ways", INK)


def whirlpool(ax, u):
    """The funnel lying on its side: the still surface at the left, the mouth at the right."""
    t = toy(93, 3)
    at = lambda z: -7.0 + 12.4 * z / t.DEEP
    z = np.linspace(t.DEEP / 60, t.DEEP, 600)
    wide = 1.05 * t.funnel(z)
    ax.fill_between(at(z), -wide, wide, color=WALL, alpha=0.13, lw=0, zorder=2)
    glow(ax, at(t.DEEP), XW, -1.05, 1.05, power=0.2, top=0.9)
    turn = np.linspace(0, t.swirl_over_drain() * np.log(10), 1600)
    r = 10 * np.exp(-turn / t.swirl_over_drain())
    y, front = 1.05 * r * np.cos(turn - 6 * u), np.sin(turn - 6 * u) > 0
    for part, a in ((front, 0.95), (~front, 0.3)):
        ax.plot(at(t.DEEP / r ** 2), np.where(part, y, np.nan), color=COOL, lw=2, alpha=a, zorder=3)
    for s in (-1, 1):
        ax.plot(at(z), s * wide, color=WALL, lw=2.6, zorder=4)
    you(ax, at(T.pool_depth(u)), label=False)
    say(ax, max(at(T.pool_depth(u)), -5.6), -2.9, "you", YOU)
    say(ax, 1.6, 3.7, "the water spins as it drains", COOL)
    say(ax, 6.0, -2.4, "the mouth", LIGHT)


# --- noise on one side, and on both (sections 94 and 95) ---------------------------------------------------------
def shaking(x, size, seed, k=3.0):
    """A line that shakes as hard as the noise is strong at each place."""
    z = T.ndimage.gaussian_filter1d(rng(seed).normal(size=len(x)), k)
    return z / z.std() * size


def quiet_side(ax, u):
    """Your noise over the even glow. As the noise shrinks, the glow is no longer hidden."""
    x = np.linspace(-7, 7, 1600)
    level = 25.0 ** -u
    ax.fill_between([-7, 7], -0.5, 0.5, color=LIGHT, alpha=0.9, lw=0, zorder=2)
    for k in range(3):
        ax.plot(x, shaking(x, 2.4 * level, 940 + k + int(40 * u)), color=COOL, lw=1.3, alpha=0.75, zorder=3)
    say(ax, 0, 4.0, "your body's noise", COOL)
    say(ax, 0, -3.7, "an even glow, always there", LIGHT)


def quiet_between(ax, u):
    """Two noises with a calm place between them, and where you are."""
    x = np.linspace(-7, 7, 2200)
    quiet = toy(95, 1).quieter((x + 7) / 14)
    for k in range(3):
        ax.plot(x, shaking(x, 1.35 / quiet, 950 + k + int(40 * u)), color=COOL, lw=1.3, alpha=0.75, zorder=3)
    you(ax, -7 + 14 * u, 0, label=False)
    say(ax, -7 + 14 * u, -1.5 if 0.25 < u < 0.75 else -3.3, "you", YOU)
    say(ax, -4.6, 4.1, "your noise", COOL)
    say(ax, 4.6, 4.1, "its noise", COOL)


def two_halves(ax, u):
    """Two noisy halves, each the other turned over, joined by a neck as wide as the noise is strong."""
    p = T.linked_noise(u)
    x = np.linspace(-7, 7, 700)
    r = np.sqrt((2.6 * p) ** 2 + (0.42 * x) ** 2)
    tube(ax, x, r, rings=8)
    glow(ax, 0.0, XW, -2.6 * p, 2.6 * p, power=0.7, top=0.8)
    s = np.linspace(0.15, 6.8, 900)
    wave = shaking(s, 1.0, 960) * p * 0.75 / np.sqrt(0.35 + s)
    ax.plot(-s, wave, color=COOL, lw=1.5, zorder=6)
    ax.plot(s, -wave, color=YOU, lw=1.5, zorder=6)
    say(ax, -4.4, 4.2, "this side's noise", COOL)
    say(ax, 4.4, 4.2, "the same, turned over", YOU)
    say(ax, 0, -4.2, "the neck: how strongly they're linked", WALL)
