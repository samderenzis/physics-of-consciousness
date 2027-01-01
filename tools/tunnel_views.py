"""What every tunnel in the study would look like from inside, each from its own formula.
Status: [Proposed here].

One picture for every candidate. All of them are drawn the same way: a round window on everything in front
of you, straight ahead in the middle and 90 degrees to the side at the rim. Every function here takes u, how
far through the experience you are (0 to 1), and a window, and gives back how bright each direction is, from
0 to 1. The formulas are those of the toys, and most of them are called from the toys themselves.

Much is chosen and not worked out: most starts, speeds and brightnesses, the faint rings that mark equal steps of
depth on a wall, the pretend sky of stars that the bent-light views all share, and the light at the far end of most
ways through. tools/tunnel_facts.py lists each number and says which kind it is. No witness is being illustrated.
"""
import functools
import importlib.util
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "toys"))
from scipy import ndimage  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402

import _brain_map as bm  # noqa: E402
from _common import np, rng  # noqa: E402
from _view import march, sky  # noqa: E402

BC = 1.5 * np.sqrt(3)            # light that aims closer than this to a black hole is lost (units: its own radius)
HH = bm.E2                       # degrees, from Horton and Hoyt's map of sight on the brain


@functools.lru_cache(None)
def toy(section, level):
    """Load a toy by its number, so that its own formulas are the ones drawn."""
    folder = next(d for d in sorted(os.listdir(os.path.join(ROOT, "toys"))) if d.startswith(f"{section:02d}_"))
    name = next(f for f in sorted(os.listdir(os.path.join(ROOT, "toys", folder))) if f.startswith(f"{level:02d}_"))
    spec = importlib.util.spec_from_file_location(f"toy_{section}_{level}", os.path.join(ROOT, "toys", folder, name))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class Window:
    """The round window: angle from straight ahead (degrees), angle round it (radians), and which dots are in it."""

    def __init__(self, n):
        y, x = np.mgrid[1:-1:n * 1j, -1:1:n * 1j]
        r = np.hypot(x, y)
        self.n, self.e, self.f, self.ok = n, np.minimum(90 * r, 90.0), np.arctan2(y, x), r <= 1.02


# --- shared pieces -------------------------------------------------------------------------------------
def edge(e, a, soft):
    """1 inside a disc of radius a degrees, 0 outside, with a soft rim."""
    return 1 / (1 + np.exp(np.clip((e - a) / soft, -60, 60)))


def disc(W, a, bright=0.95):
    """A plain round light with a little glare round it, as any bright light has."""
    a = max(a, 0.6)
    grain = 0.03 * texture(W, 11, 5)
    return edge(W.e, a, 0.35) * (bright + grain) + (1 - edge(W.e, a, 0.35)) * 0.30 * np.exp(-(W.e - a) / (2.5 + 0.12 * a))


@functools.lru_cache(None)
def soft_noise(rows, cols, seed, k):
    """Smoothed noise that joins up left to right, average 0, spread 1."""
    z = ndimage.gaussian_filter(rng(seed).normal(size=(rows, cols)), k, mode=("nearest", "wrap"))
    return (z - z.mean()) / z.std()


def texture(W, seed, k):
    z = soft_noise(240, 240, seed, k)
    g = np.linspace(0, 239, W.n)
    return ndimage.map_coordinates(z, np.meshgrid(g, g, indexing="ij"), order=1)


def on_the_map(W, z, shift=0.0):
    """Look up a pattern that lies on the brain's map: rows run with the logarithm of angle, columns run round."""
    rows, cols = z.shape
    i = np.log((W.e + HH) / HH) / np.log((90 + HH) / HH) * (rows - 1) - shift
    j = (W.f + np.pi) / (2 * np.pi) * cols
    return ndimage.map_coordinates(z, [i, j], order=1, mode="grid-wrap")


@functools.lru_cache(None)
def stars():
    g = rng(17)
    p = g.normal(size=(1100, 3))
    p /= np.linalg.norm(p, axis=1, keepdims=True)
    return cKDTree(p), 0.25 + 0.75 * g.random(1100) ** 3


def pretend_sky(theta, psi):
    """One made-up sky for all the bent-light views: stars, and a soft pale band. theta is measured from the way you face."""
    d = np.stack([np.cos(theta), np.sin(theta) * np.cos(psi), np.sin(theta) * np.sin(psi)], -1)
    tree, bright = stars()
    far, who = tree.query(d.reshape(-1, 3))
    s = (bright[who] * np.exp(-(far / 0.013) ** 2)).reshape(theta.shape)
    pole = np.array([0.42, 0.55, 0.72]) / np.linalg.norm([0.42, 0.55, 0.72])
    band = np.exp(-((d @ pole) / 0.22) ** 2)
    return 0.13 + 0.16 * band + s


def tone(x, white):
    """Squeeze any brightness into 0 to 1, as an eye or a camera does."""
    return np.log1p(np.maximum(x, 0) * 20 / white) / np.log(21)


def round_space(W, length, radius, here, light=0.95, step=None, streaks=0.0, floor=0.0):
    """The view along a round space whose size at each length is given (toys 75.1 to 75.3, section 15).

    A ray keeps radius x sin(angle) the same all the way, so it gets out ahead only if that is smaller than every
    size still to come. A ray that turns back is drawn as wall, darker the deeper it turned.
    """
    length, radius = np.asarray(length, float), np.asarray(radius, float)
    l = np.linspace(here, length[-1], 700)
    r = np.interp(l, length, radius)
    low = np.minimum.accumulate(r)
    spin = r[0] * np.sin(np.radians(W.e))
    out = float(np.degrees(np.arcsin(min(1.0, low[-1] / r[0]))))
    deep = np.interp(-np.minimum(spin, r[0]), -low, l - here)
    step = step or (length[-1] - length[0]) / 9
    ring = np.exp(-((((here + deep) / step) % 1 - 0.5) / 0.16) ** 2)
    wall = (0.10 + 0.24 * np.exp(-deep / (3 * step))) * (0.55 + 0.75 * ring)
    if streaks:
        z = soft_noise(1, 420, 41, (0, 1.3))[0]
        wall = wall * np.clip(1 + streaks * np.interp(W.f, np.linspace(-np.pi, np.pi, 420), z), 0.15, 2.0)
    s = edge(W.e, out, 0.35)
    lit = disc(W, out, light)
    return np.clip(s * lit + (1 - s) * np.maximum(wall + floor, lit), 0, 1)


def light_through(length, radius, here):
    """Radius in degrees of the light ahead in a round space."""
    l = np.linspace(here, length[-1], 700)
    r = np.interp(l, length, radius)
    return float(np.degrees(np.arcsin(min(1.0, r.min() / r[0]))))


# --- 1. made in the head ---------------------------------------------------------------------------------
def wave_edge(u):
    """Toy 14.2: a front moving out over the brain's map at a steady speed, from where toy 17.5 starts it."""
    return float((90 * np.exp(-3) + HH) * np.exp(-bm.along(90 * np.exp(-3)) * u) - HH)


def brain_wave(u, W):
    """Toys 14.1 and 17.4: stripes on the map are rings to the eye, and the light grows with the front."""
    stripes = 0.5 * (1 + bm.stripes(W.e, W.f, 180 / W.n, phase=-0.12 * on_the_map(W, soft_noise(90, 160, 21, 5))))
    active = 1 / (1 + np.exp((bm.along(W.e) - bm.along(wave_edge(u))) / 0.08))
    speck = on_the_map(W, soft_noise(90, 160, 22, 0.7))
    return np.clip(active * (0.30 + 0.62 * stripes) * (1 + 0.10 * speck) + 0.10 * stripes, 0, 1)


def funnel(u, W):
    """Toy 14.1: stripes that run the other way across the map are rays."""
    rays = 0.5 + 0.5 * bm.stripes(W.e, W.f, 180 / W.n, 0.0, bm.RAYS, 2 * np.pi * u)
    return 0.08 + 0.62 * rays ** 1.5 * (1 - np.exp(-W.e / 4))


def spiral(u, W):
    """Toy 14.1: stripes that run slantwise are a spiral. The slant, 24 arms, is chosen; the width of the stripes isn't."""
    arms = 24
    turn = bm.stripes(W.e, W.f, 180 / W.n, np.sqrt(bm.K ** 2 - arms ** 2), arms, 4 * np.pi * u)
    return 0.06 + 0.72 * (0.5 + 0.5 * turn) ** 1.6


def noise_level(u):
    return 0.5 * 32 ** u                                       # toy 14.4 runs from half the noise to sixteen times


def rising_noise(u, W):
    """Toy 14.4: even noise on the brain's map is crowded in the middle of sight, and saturates there."""
    k = 20000 / np.log(91) / (2 * np.pi)
    spots = np.exp(1.1 * on_the_map(W, soft_noise(110, 170, 24, 0.75)) - 0.6)
    crowd = noise_level(u) * k * 1.0 / (np.maximum(W.e, 0.5) * (W.e + 1))
    return 0.96 * (1 - np.exp(-crowd * spots))


def noise_edge(u):
    a = noise_level(u) * 20000 / np.log(91) / (2 * np.pi) / np.log(2)
    return float(min(90, (np.sqrt(1 + 4 * a) - 1) / 2))


@functools.lru_cache(None)
def grown(name):
    """Section 40's curves: how large each light is at each share of the way, from 5 to 80 degrees (toy 40.2)."""
    t2 = toy(40, 2)
    curves = t2.raw_curves(4001)
    return t2.windowed(*curves[next(k for k in curves if k.startswith(name + " "))])


def size40(name, u):
    p, a = grown(name)
    return float(np.interp(u, p, a))


def many_maps(u, W):
    """Toy 40.5's frame for N1: the same front, seen on the map of sight."""
    a = size40("N1", u)
    w = np.log((W.e + HH) / (a + HH))
    rings = 0.55 + 0.45 * bm.stripes(W.e, W.f, 180 / W.n, phase=-0.10 * on_the_map(W, soft_noise(90, 160, 25, 4)))
    return np.clip(edge(W.e, a, 0.04 * a + 0.8) * rings * 0.95 + 0.07 * np.exp(-np.maximum(w, 0)), 0, 1)


def lost_station(u, W):
    """Toy 40.5's frame for N2: the brain's own static, turned up until it is all there is."""
    a = size40("N2", u)
    grain = on_the_map(W, soft_noise(120, 190, 26, 0.6))
    level = np.where(W.e < a, 0.70, 0.45 * ((a + HH) / (W.e + HH)) ** 2)
    return np.clip(level * (1 + 0.42 * grain), 0.0, 1)


def shrinking_sight(u, W):
    """Toy 17.4: the edge of sight fails first and what is left of the ordinary view narrows."""
    return np.clip((pretend_sky(np.radians(W.e), W.f) * 1.5 + 0.12) * edge(W.e, 90 * (1 - 0.95 * u), 3.0), 0, 1)


def sight_returning(u, W):
    """N5 of section 40: the same thing backwards, at a steady pace."""
    return np.clip((pretend_sky(np.radians(W.e), W.f) * 1.5 + 0.12) * edge(W.e, size40("N5", u), 3.0), 0, 1)


def own_wake(u, W):
    """N9 of section 40 scores 0 for a tunnel and 0 for a light: there is nothing to see."""
    return (0.035 + 0.012 * texture(W, 27, 9)) * (1 - 0.3 * u) * W.ok


def lost_bearings(u, W):
    """N10 of section 40: with no fix on where you are, the view swims, and swims more the further from straight ahead."""
    swim, img, tries = 0.01 + 0.22 * u ** 1.5, 0.0, 90
    th = np.radians(W.e)
    for a, b in rng(28).normal(size=(tries, 2)):
        img = img + pretend_sky(np.clip(th * np.exp(0.5 * swim * a), 0, np.pi), W.f + swim * b)
    return np.clip(tone(img / tries, 1.7), 0, 1)


def two_points(u, W):
    """Toy 64.1: the calmest sense of direction there can be. Everything streams from one still point, and no light is promised."""
    z = soft_noise(1, 150, 29, (0, 0.8))[0]
    phi = np.interp(W.f, np.linspace(-np.pi, np.pi, 150), z)
    run = np.log(np.tan(np.radians(np.clip(W.e, 0.5, 89.9)) / 2))
    dash = 0.5 + 0.5 * np.cos(2.6 * run - 4 * np.pi * u + 5 * phi)
    return np.clip(0.05 + 0.40 * np.clip(phi + 0.35, 0, 1.4) * dash ** 2 * (1 - np.exp(-W.e / 7)), 0, 1)


# --- 2. a way through ------------------------------------------------------------------------------------
def ellis(b, far=8.0):
    l = np.linspace(-far, far, 1601)
    return l, np.sqrt(l ** 2 + b ** 2)


def wormhole_at(u):
    return -6 * (1 - u)                                        # toy 17.5 walks in from six throat sizes away


@functools.lru_cache(None)
def swept(rho0):
    return toy(17, 3).table(rho0, 500)


def wormhole(u, W):
    """Toy 17.3: another universe through the window, and our own sky bent round it."""
    rho = max(-wormhole_at(u), 1e-3)
    alpha, turned, side = swept(round(float(rho), 6))
    a = np.radians(W.e)
    there = edge(W.e, np.degrees(np.arcsin(1 / np.sqrt(rho ** 2 + 1))), 0.3)
    s = pretend_sky(np.interp(a, alpha, turned) % (2 * np.pi), W.f)
    return np.clip(there * (0.55 + 1.1 * s) + (1 - there) * 0.75 * s, 0, 1)


def opening_throat(u):
    """Toy 15.4: the grip of the brain slips, the throat opens at 3.6 s, and you drift in at half a throat a second.
    Gives the throat's radius and your distance, from the opening until you are nearly through."""
    onset = 7 * np.log(1 / 0.6)
    t = onset + 9.8 * u
    return np.sqrt(max(0.0, 1 - np.exp(-t / 7) / 0.6)), -5 + 0.5 * (t - onset)


def throat(u, W):
    b, rho = opening_throat(max(u, 1e-3))
    return round_space(W, *ellis(b), rho, step=0.9)


def pinched_bridge(u, W):
    """S4 of section 17: the bridge shuts before light can cross, so all you see is a dark hole in a bent sky."""
    return hole_ahead(6.0 - 4.4 * u, W)


def wind(u, W):
    """N3 of section 40: a throat with something flowing through it. Its light waits, then rushes."""
    a = size40("N3", u)
    return round_space(W, *ellis(1.0, 14.0), -1 / np.tan(np.radians(a)), step=1.3, streaks=0.45)


def drops(u, W):
    """N7 of section 40: two drops touch, and the neck between them bursts open and then slows."""
    a = size40("N7", u)
    rim = 0.45 * np.exp(-(((W.e - 1.04 * a) / (0.05 * a + 0.6)) ** 2))
    s = edge(W.e, a, 0.02 * a + 0.4)
    return np.clip(s * (0.88 + 0.03 * texture(W, 30, 6)) + (1 - s) * (0.20 + 0.05 * np.cos(2 * W.f)) + rim, 0, 1)


@functools.lru_cache(None)
def fading_links(g=0.01):
    """Toy 75.1: the shape of space round a small ball when one ring of links has faded to g."""
    t = toy(75, 1)
    ln, r, _ = t.space(g, t.shared(1.0, lmax=120), lmax=120)
    return ln, r, float(ln[4]), float(ln[t.BALL] + 1)


@functools.lru_cache(None)
def bud():
    """Toy 75.2: one person's way out of a small world on a surface glued from squares at random."""
    t = toy(75, 2)
    g = rng(502)
    c = t.crowd(t.graph(t.random_surface(6000, g)), 30, g, sky(3.0))
    R = c["best"][1]
    r = R[:, 1] / (2 * np.pi)
    return R[:, 0], r, float(R[0, 0]), float(R[int(np.argmin(r / np.maximum.accumulate(r))), 0])


@functools.lru_cache(None)
def gate():
    """Toy 75.3: the width of a world of causes on the way to one of its gates."""
    t = toy(75, 3)
    U = t.elsewhere_grown(1500, 0.35, rng(503))
    core = np.arange(200, 1100)
    gates = core[U[core] == 0]
    apart = [min(abs(k - q) for q in gates if q != k) for k in gates]
    k = int(gates[int(np.argmax(apart))])                      # the gate that stands most alone
    i = np.arange(k - 60, k + 61)
    return i - float(k), np.sqrt(U[i] + 1.0), -60.0, 0.0


def along(shape, u, share=1.0):
    ln, r, start, stop = shape
    return ln, r, start + (stop - start) * share * u


def coming_apart(u, W):
    ln, r, here = along(fading_links(), u)
    return round_space(W, ln, r, here, step=2.2)


def budding(u, W):
    ln, r, here = along(bud(), u)
    return round_space(W, ln, r, here)


def doorway(u, W):
    ln, r, here = along(gate(), u)
    return round_space(W, ln[ln <= 20], r[ln <= 20], here, step=7)


@functools.lru_cache(None)
def last_web():
    """Toy 75.4: a web of links that keeps only what it uses, early on and at the end, and the strongest way through."""
    t = toy(75, 4)
    x, e, long_, near = t.web(900, rng(504))
    D = t.live(x, e, long_, near, 60)
    return x, e, D, near, t.road(x, e, D[-1], long_, near)


def spread(W, img, S, order=1):
    """Lay a picture made on the toys' own grid over the window."""
    n = S["ok"].shape[0]
    g = np.linspace(0, n - 1, W.n)
    i, j = np.meshgrid(g, g, indexing="ij")
    return np.clip(ndimage.map_coordinates(img, [i, j], order=order), 0, 1)


@functools.lru_cache(None)
def road_walk(frames=9):
    t = toy(75, 4)
    x, e, D, near, way = last_web()
    S = sky(3.0)
    return t.travel(t.block_out(x, e, D[-1], near), way, S, frames), S


@functools.lru_cache(None)
def road_depth(k, frames=9, fine=2):
    """How far off the wall of the pipe is in each direction, at step k of the walk. This draws the bends."""
    t = toy(75, 4)
    x, e, D, near, way = last_web()
    solid = t.block_out(x, e, D[-1], near)
    seg = np.r_[0, np.cumsum(np.linalg.norm(np.diff(way, axis=0), axis=1))]
    p = np.array([np.interp(seg[-1] * k / (frames - 1), seg, way[:, i]) for i in range(3)]) * fine
    d = sky(3.0)["dir"]
    far, clear = np.zeros(d.shape[:2]), np.ones(d.shape[:2])
    for step in np.arange(0.5, 40, 0.5):
        q = p + d * step
        clear *= ndimage.map_coordinates(solid, np.moveaxis(q, -1, 0), order=1, mode="nearest") < 0.5
        far += 0.5 * clear
    return far


def last_road(u, W):
    """Toy 75.4: the last road is one link wide and crooked, so its bends hide the light."""
    film, S = road_walk()
    k = min(len(film) - 1, int(u * len(film)))
    far = road_depth(k)
    return np.clip(np.maximum(spread(W, film[k], S), 0.36 * np.exp(-spread(W, far / 40, S) * 40 / 7)), 0, 1)


@functools.lru_cache(None)
def frozen():
    """Toy 76.1: a box that froze quickly, and the person in its leftover tubes with the clearest view."""
    t = toy(76, 1)
    g = rng(601)
    a2 = t.freeze(48, 2, 10.0, 30, g)
    v, at = t.crowd(a2, 24, g, sky(5.0))
    return a2, at[max(range(len(v)), key=lambda i: v[i]["run"])]


def crack(u, W):
    """Toy 76.1: inside a thin tube of the old state, which still glows."""
    t = toy(76, 1)
    a2, spot = frozen()
    P, D = t.core_line(a2, spot, 40)
    k = min(39, int(4 + 30 * u))
    S = sky(1.5)
    img = march(a2, P[k], D[k], S, step=0.7, reach=30, glow=np.clip(1 - a2, 0, 1) ** 2, periodic=True)
    return spread(W, (img / img.max()) ** 0.8 * 0.95, S)


@functools.lru_cache(None)
def squeezed():
    """Toy 76.2: the cheapest way for lines to run through stuff that dislikes them, and the tube they make."""
    t = toy(76, 2)
    r, z, D = t.cheapest(1.0, 0.25, rounds=2500)
    m = (z > 10) & (z < 20)
    return r, z, D, float(np.median(t.tube(r, z, D)[m])) / np.sqrt(0.9)


def squeezed_link(u, W):
    """Toy 76.2: a straight tube whose walls send back four tenths of the light at each touch."""
    a = squeezed()[3]
    depth = 30 * (1 - u) + 0.3 * a * u
    hits = np.floor((depth * np.tan(np.radians(np.minimum(W.e, 89.5))) + a) / (2 * a))
    view = 0.95 * 0.4 ** (0.72 * hits)                         # drawn a little lighter than it is, so the rings show
    return np.clip(ndimage.gaussian_filter(view, W.n / 500), 0, 1)


def squeezed_edge(u):
    a = squeezed()[3]
    return float(np.degrees(np.arctan(a / (30 * (1 - u) + 0.3 * a * u))))


def open_both_ways(u, W):
    """The two-way passage of section 87. The study gives it no formula, so it is drawn as the plainest tube there is."""
    depth = 14 * (1 - u) + 0.35
    a = float(np.degrees(np.arctan(1 / depth)))
    far = 1 / np.tan(np.radians(np.clip(W.e, 0.5, 89.9)))
    ring = np.exp(-((((far - depth) / 1.8) % 1 - 0.5) / 0.16) ** 2)
    wall = (0.07 + 0.30 * np.exp(-np.abs(depth - far) / 5)) * (0.55 + 0.75 * ring)
    s = edge(W.e, a, 0.35)
    return np.clip(s * disc(W, a) + (1 - s) * np.maximum(wall, disc(W, a)), 0, 1)


# --- 3. bent light -----------------------------------------------------------------------------------------
def turning(b):
    """Closest approach of a ray that misses a black hole, as 1/r."""
    roots = np.roots([-b ** 2, b ** 2, 0, -1])
    roots = roots[(abs(roots.imag) < 1e-9) & (roots.real > 0)].real
    return roots.min()


def angle_round(b, u0, u1, turns=False, n=1500):
    """Angle a ray sweeps round the hole between 1/r = u0 and u1. turns: u1 is where it turns back."""
    s = np.linspace(0, 1, n)
    q = u1 - (u1 - u0) * s ** 2 if turns else u0 + (u1 - u0) * s
    d = 2 * s * (u1 - u0) if turns else np.full(n, u1 - u0)
    g = b * d / np.sqrt(np.clip(1 - b * b * q * q * (1 - q), 1e-13, None))
    if turns:
        g[0] = g[1]
    return float(np.trapezoid(g, s))


@functools.lru_cache(None)
def static_sky(r, n=260):
    """For someone held still at r: which part of the sky each direction shows. Angles from straight up; NaN is the hole."""
    alpha = np.linspace(0, np.pi, n)
    out = np.full(n, np.nan)
    for i, a in enumerate(alpha):
        b = r * np.sin(a) / np.sqrt(1 - 1 / r)
        if a <= np.pi / 2 and (r >= 1.5 or b < BC):            # heading out, and it gets away
            out[i] = angle_round(b, 0.0, 1 / r)
        elif a > np.pi / 2 and b > BC and r > 1.5:             # heading in, but it swings round
            t = turning(b)
            out[i] = angle_round(b, 1 / r, t, True) + angle_round(b, 0.0, t, True)
    return alpha, out


def bent(W, alpha, turned, up=True):
    """Draw a sky through a table of angles. up: you face away from the hole; otherwise you face it."""
    a = np.radians(W.e) if up else np.pi - np.radians(W.e)
    ok = ~np.isnan(turned)
    seen = np.interp(a, alpha, ok.astype(float))
    where = np.interp(a, alpha[ok], turned[ok])
    where = where if up else np.pi - where
    return pretend_sky(where % (2 * np.pi), W.f) * np.clip((seen - 0.5) * 12, 0, 1)


def hole_ahead(r, W):
    """Facing a black hole while held still at r."""
    return np.clip(1.5 * bent(W, *static_sky(round(float(r), 6)), up=False), 0, 1)


def hover_at(u):
    return 1.5 - (1.5 - 1.004) * u


def hovering(u, W):
    """Toys 16.3 and 17.2: held just above a black hole and looking up, the whole sky shrinks to a bright disc."""
    r = hover_at(u)
    img = bent(W, *static_sky(round(r, 6))) * (1 - 1 / r) ** -2
    return np.clip(tone(img, 14.0 * (1 + 60 * u ** 6)) * 1.05, 0, 1)


def hover_edge(u):
    r = hover_at(u)
    return float(np.degrees(np.arcsin(min(1.0, BC * np.sqrt(1 - 1 / r) / r))))


def falling_at(u):
    return 1.5 * 0.03 ** u


@functools.lru_cache(None)
def falling_sky(r, n=400):
    """Toy 16.3: for someone falling freely, where on their sky each piece of the outside sky lands, and its colour shift."""
    b = np.linspace(0, BC * 0.9995, n)
    where, shift, _ = toy(16, 3).freefall(r, b)
    turned = np.array([angle_round(x, 0.0, 1 / r) for x in b])
    return np.radians(where), turned, shift


def free_fall(u, W):
    """Toy 16.3: falling in and looking down. A dark disc in front, the sky squeezed into a band round your sides."""
    where, turned, shift = falling_sky(round(falling_at(u), 6))
    a = np.pi - np.radians(W.e)
    img = pretend_sky((np.pi - np.interp(a, where, turned)) % (2 * np.pi), W.f) * np.interp(a, where, shift) ** 4
    return np.clip(tone(img * (a < where[-1]), 6.0 * max(1.0, np.median(shift[shift > 0]) ** 4)) * 1.05, 0, 1)


@functools.lru_cache(None)
def inner_news():
    """Toy 48.1: how fast outside news arrives, against your own time left before the inner horizon."""
    left, _, rate = toy(48, 1).fall(0.9, 2.6, 4000)
    return left, rate


def flash_power(u):
    """News per second of your own, from the crossing (u = 0) to one ten-thousandth of the way from the inner horizon."""
    left, rate = inner_news()
    keep = (left > 0) & np.isfinite(rate) & (rate > 0)
    return float(np.exp(np.interp(np.log(left[-1] * 1e-4 ** u), np.log(left[keep]), np.log(rate[keep]))))


def inner_horizon(u, W):
    """S5 of section 17: the outside arrives faster and faster, so everything brightens at once.
    A flash, and no frame round it. The brightening is drawn as its square root, or the view would be white from the start."""
    img = pretend_sky(np.radians(W.e), W.f) * (0.35 + 0.65 * np.exp(-(W.e / 55) ** 2))
    return np.clip(tone(img * (flash_power(u) / flash_power(0)) ** 0.5, 2.2) * 1.02, 0, 1)


def speed_at(u):
    return 0.995 * u


def high_speed(u, W):
    """Toy 17.2: near the speed of light the sky crowds into a bright patch ahead."""
    beta, c1 = speed_at(u), np.cos(np.radians(W.e))
    D = 1 / ((1 - beta * c1) / np.sqrt(1 - beta ** 2))
    img = pretend_sky(np.arccos(np.clip((c1 - beta) / (1 - beta * c1), -1, 1)), W.f) * D ** 4
    return np.clip(tone(img, 0.55 * ((1 + beta) / (1 - beta)) ** 1.7 + 0.45), 0, 1)


def speed_edge(u):
    beta = speed_at(u)
    if beta == 0:
        return 180.0
    return float(np.degrees(np.arccos(np.clip((1 - 2 ** 0.25 * (1 - beta)) / beta, -1, 1))))


@functools.lru_cache(None)
def glow_profile():
    _, grid, prof = toy(17, 4).photon_ring_image(5)
    return grid, prof


def ring_angle(u):
    return 9 + 33 * u


def photon_ring(u, W):
    """Toy 17.4: a black hole in thin glowing gas, seen from far off. Bright rim, dark middle."""
    grid, prof = glow_profile()
    img = np.interp(BC * np.maximum(W.e, 0.2) / ring_angle(u), grid, prof, right=prof[-1])
    img = np.where(BC * W.e / ring_angle(u) > grid[-1], prof[-1] * grid[-1] / np.maximum(BC * W.e / ring_angle(u), 1), img)
    s = pretend_sky(np.radians(W.e), W.f)
    return np.clip(0.95 * (img / 3.1) ** 1.25 + 0.35 * np.clip(s - 0.3, 0, 1) * (W.e > 1.3 * ring_angle(u)), 0, 1)


def climbing_out(u, W):
    """N4 of section 40: leaving a horizon at escape speed, with the stars squeezed ahead."""
    a = size40("N4", u)
    s = edge(W.e, a, 0.35)
    sky_ = pretend_sky(np.pi * np.clip(W.e / a, 0, 1), W.f)
    return np.clip(s * (sky_ * 1.2 + np.clip(12 / a, 0.05, 0.75)), 0, 1)


def level_height(u):
    return 2.0 ** (7 * (1 - u))                                # toy 75.5: seven halvings


def levels_edge(u):
    return float(np.degrees(2 * np.arctan(1 / level_height(u))))


def through_levels(u, W):
    """Toy 75.5: falling through scale instead of distance. The rings are the levels you have still to pass."""
    z = level_height(u)
    a = levels_edge(u)
    down = z * np.tan(np.radians(W.e) / 2)                     # where each ray lands
    ring = np.exp(-(((np.log2(np.maximum(down, 1e-6)) + 0.5) % 1 - 0.5) / 0.13) ** 2)
    s = edge(W.e, a, 0.35)
    wall = (0.06 + 0.13 * ring) * (down > 1)
    return np.clip(s * disc(W, a) + (1 - s) * np.maximum(wall, disc(W, a)), 0, 1)


def stretch(u):
    return 1000.0 ** u


def stretching_room(u, W):
    """Toy 75.5: a room that shrinks along one line and grows across it. One light ahead, one behind, both getting smaller."""
    x, c = stretch(u), np.cos(np.radians(W.e))
    along_, across = x ** (-1 / 3), x ** (2 / 3)
    bright = (c ** 2 * along_ ** 2 + (1 - c ** 2) * across ** 2) ** -2 * along_ ** 4
    return np.clip(bright * (0.86 + 0.04 * texture(W, 31, 4)), 0, 1)


# --- 4. an edge or a window --------------------------------------------------------------------------------
def slowness(u):
    return 1 + 11 * (1 - u) ** 2                               # toy 76.3


def window_edge(u):
    return toy(76, 3).edge(slowness(u))


def fish_window(u, W):
    """Toys 76.3 and 87.4: the whole outside in one round light, and a mirror of your own side round it."""
    S = {"theta": W.e, "phi": W.f, "ok": W.ok}
    n = slowness(u)
    img = toy(76, 3).look(n, S, 0.0)
    through = toy(76, 3).through(W.e, n)
    own = 0.13 * pretend_sky(np.pi - np.radians(W.e), W.f) / 0.29
    rim = np.clip(np.sin(np.radians(W.e)) * n, 0, 1)
    busy = 0.10 * np.cos(24 * W.f) * np.cos(9 * np.arcsin(rim)) * (rim < 1)
    return np.clip(img / through.max() * (0.88 + busy) + (1 - through) * own, 0, 1)


def fog(u, W):
    """N6 of section 40: rising to the top of something that dims light. Straight up is the shortest way out."""
    a = size40("N6", u)
    tau = np.log(2) / (1 / np.cos(np.radians(a)) - 1)
    return np.clip(0.95 * np.exp(-tau * (1 / np.maximum(np.cos(np.radians(W.e)), 1e-3) - 1)), 0, 1)


@functools.lru_cache(None)
def bubble_seen():
    return toy(40, 2).bubble_curve(50.0)


def bubble_edge(u):
    t, a = bubble_seen()
    return float(np.interp(u, (t - t[0]) / (t[-1] - t[0]), a))


def bubble(u, W):
    """N8 of section 40: a wall of new space coming at almost the speed of light shows as a dot until it hits."""
    return np.clip(disc(W, bubble_edge(u)) + 0.35 * pretend_sky(np.radians(W.e), W.f) * (W.e > 9), 0, 1)


def one_way(u, W):
    """Toy 76.4: a current that carries you carries the light as well, so ahead is dark."""
    S = {"dir": np.stack([np.cos(np.radians(W.e))] * 3, -1), "ok": W.ok}
    t = toy(76, 4)
    x = 2 + 40 * u
    ahead = t.look_along(x, 44 - x, 0.5, 2.0, S, 1)
    behind = t.look_along(x, 44 - x, 0.5, 2.0, S, -1)
    return np.clip(ahead / max(behind.max(), ahead.max()) + 0.03, 0, 1)


@functools.lru_cache(None)
def slice_points():
    t = toy(76, 4)
    pts, off = t.quasi(6.0, 0.95)
    return pts - np.array([0.03, 0.05, 0.02]), off / 0.95


def thinness(u):
    return 1 - 0.85 * u


def thin_slice(u, W):
    """Toy 76.4: standing in a slice of a six-direction lattice while it thins. Many openings, never one."""
    t = toy(76, 4)
    pts, off = slice_points()
    side = (4 / 3 * np.pi * 6.0 ** 3 / len(pts)) ** (1 / 3)
    S = sky(1.5)
    return 0.9 * spread(W, t.look_out(pts[off < thinness(u)], 0.3 * side, np.array([0, 1, t.GOLD]), S), S)


# --- three more (section 93) -------------------------------------------------------------------------------
@functools.lru_cache(None)
def crowd(n=5200):
    """Specks for toy 93.1: where each was born on the ball of directions, and its age in lives of a speck."""
    g = rng(93)
    return np.arccos(g.uniform(-1, 1, n)), g.uniform(-np.pi, np.pi, n), g.exponential(1.0, n), g.uniform(0.5, 1.0, n)


def seeming_speed(u):
    """How far you seem to go in one life of a speck, as the firing rises."""
    t = toy(93, 1)
    return t.FULL * t.votes(t.CELLS).real * t.LIFE * u


def own_motion(u, W):
    """Toy 93.1: specks that a false feeling of going forward carries outward. Nobody put a light in the middle."""
    x, (e0, f, age, bright) = seeming_speed(u), crowd()
    img = np.zeros((W.n, W.n))
    for back in np.linspace(0, 0.09, 14):                      # each speck leaves a short streak where it has just been
        old = np.maximum(age - back, 0)
        e = np.degrees(np.arctan2(1.0, 1 / np.tan(e0) - x * old))
        m = e < 90
        i = ((e[m] / 90 * np.sin(f[m]) + 1) / 2 * (W.n - 1)).astype(int)
        j = ((e[m] / 90 * np.cos(f[m]) + 1) / 2 * (W.n - 1)).astype(int)
        np.add.at(img, (i, j), bright[m] * (1 - 5 * back))
    img = ndimage.gaussian_filter(img, W.n / 300) * (W.n / 300) ** 2
    even = toy(93, 1).specks(np.linspace(0.05, 90, 180), x)
    return np.clip(0.30 * np.interp(W.e, np.linspace(0.05, 90, 180), even) + 0.42 * img, 0, 1)


def pipe_left(u):
    t = toy(93, 2)
    return t.LONG + (t.NEAR - t.LONG) * u


def shiny_pipe(u, W):
    """Toy 93.2: one light, and the same light again after one bounce, two bounces, and so on."""
    t = toy(93, 2)
    img = t.pipe(pipe_left(u), t.GLASS, {"theta": W.e, "phi": W.f, "ok": W.ok})
    return np.clip(ndimage.gaussian_filter(0.95 * img, W.n / 600), 0, 1)


def shiny_edge(u):
    t = toy(93, 2)
    return max(t.glow_edge(pipe_left(u), t.GLASS), float(np.degrees(np.arctan(1 / pipe_left(u)))))


def pool_depth(u):
    return float(np.interp(u, np.linspace(0, 1, 40), toy(93, 3).ride()))


def pool_edge(u):
    return float(np.degrees(np.arctan(1 / (toy(93, 3).DEEP - pool_depth(u)))))


def whirlpool(u, W):
    """Toy 93.3: down the middle of the funnel. Two streams of water wind down the wall, and patches are carried along them.
    How many streams are drawn, and how bright, is chosen. How they wind and how fast they go is worked out."""
    t = toy(93, 3)
    z0, a = pool_depth(u), pool_edge(u)
    z = z0 + np.geomspace(1e-3, t.DEEP - z0, 900)
    wide = t.funnel(z)
    seen = np.degrees(np.arctan2(wide, z - z0))                # how far off the middle each piece of wall is, nearest first
    r = np.interp(-W.e, -seen, wide)
    down = np.interp(-W.e, -seen, z) - z0
    clock = np.sqrt(2 * z0) - np.sqrt(2 * t.ride()[0])         # time since setting off, with g = 1 and the mouth's radius = 1
    ratio, swirl = t.swirl_over_drain(), np.sqrt(2 * t.DEEP)
    path = W.f + ratio * np.log(np.maximum(r, 1)) - swirl / t.WIDE ** 2 * clock     # the same all along one stream of water
    beat = np.cos(2 * np.pi * (clock + ratio * np.maximum(r, 1) ** 2 / (2 * swirl)) / 1.2)   # patches carried down that stream
    arms = 0.5 + 0.5 * np.cos(2 * path)
    wall = (0.08 + 0.34 * np.exp(-down / 6)) * (0.35 + 0.95 * arms ** 2) * (1 + 0.28 * beat * (r < 3.5))
    s = edge(W.e, a, 0.35)
    return np.clip(s * disc(W, a) + (1 - s) * np.maximum(wall, disc(W, a)), 0, 1)


# --- noise on one side, and on both (sections 94 and 95) ----------------------------------------------------
def behind_the_static(W, quieter):
    """What is seen of an even glow behind the brain's own noise (toys/_sides.py), with the grain that is left over drawn in."""
    import _sides as s
    w = s.seen(W.e, float(s.edge_of(quieter)))
    grain = on_the_map(W, soft_noise(150, 240, 94, 0.55))
    return np.clip(0.95 * w + 0.55 * np.sqrt(w * (1 - w)) * grain, 0, 1)


def quiet_side(u, W):
    """Toy 94.2: the body's noise falls 25 times, evenly on a log scale. The glow behind it never changes."""
    import _sides as s
    return behind_the_static(W, s.FALL ** u)


def quiet_side_edge(u):
    import _sides as s
    return float(s.edge_of(s.FALL ** u))


def quiet_between(u, W):
    """Toy 95.1: the noise falls to half way and rises again, because the far side has a noise of its own."""
    return behind_the_static(W, float(toy(95, 1).quieter(u)))


def quiet_between_edge(u):
    import _sides as s
    return float(s.edge_of(float(toy(95, 1).quieter(u))))


def linked_noise(u):
    return 0.05 + 0.90 * u                                     # toy 95.4: from faint to nearly the most the place allows


def two_halves_edge(u):
    return float(np.degrees(np.arcsin(linked_noise(u))))


def two_halves(u, W):
    """Toy 95.4: a neck as wide as the linked noise is strong. The wall's shimmer is the noise of this half, and is chosen."""
    a = two_halves_edge(u)
    grain = on_the_map(W, soft_noise(120, 190, 95, 0.6))
    near = np.exp(-np.maximum(W.e - a, 0) / (6 + 0.35 * a))      # hottest at the edge, as the toy finds
    s = edge(W.e, a, 0.35)
    return np.clip(s * disc(W, a) + (1 - s) * np.maximum((0.05 + 0.40 * near * linked_noise(u)) * (1 + 0.35 * grain), 0), 0, 1)
