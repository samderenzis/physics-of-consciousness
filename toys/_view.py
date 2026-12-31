"""Shared pieces of the tunnel toys of sections 75 and 76: the view from inside, the tunnel test, and film strips.

The test was fixed before any toy ran (section 75 gives it in words). It looks only at
the picture a person inside would see. It does not know which toy made it.
"""
from scipy import ndimage

from _common import np

FRAMES = 40


def sky(step=1.0):
    """The front half of the sky as a round picture: angle from straight ahead, direction, solid angle."""
    n = int(round(90 / step))
    y, x = np.mgrid[-n:n + 1, -n:n + 1] * step
    th = np.hypot(x, y)
    phi = np.arctan2(y, x)
    t = np.radians(th)
    d = np.stack([np.cos(t), np.sin(t) * np.cos(phi), np.sin(t) * np.sin(phi)], -1)  # first axis: ahead
    w = np.where(th > 0, np.sin(t) / np.maximum(t, 1e-9), 1.0) * np.radians(step) ** 2
    ok = th <= 90
    return {"theta": th, "phi": phi, "dir": d, "w": np.where(ok, w, 0.0), "ok": ok, "step": step}


def judge(img, S):
    """One picture: is there one round light with dark round it? Returns pass, radius in degrees, and why not."""
    im = np.where(S["ok"], ndimage.gaussian_filter(np.where(S["ok"], img, 0.0), 0.7), 0.0)
    top = im.max()
    if top <= 0:
        return False, 0.0, "no light"
    lab, n = ndimage.label((im >= 0.5 * top) & S["ok"], structure=np.ones((3, 3)))
    om = ndimage.sum(S["w"], lab, np.arange(1, n + 1))
    k = int(np.argmax(om)) + 1
    blob, area = lab == k, float(om[k - 1])
    rad = float(np.degrees(np.arccos(np.clip(1 - area / (2 * np.pi), -1, 1))))
    if area < 0.8 * om.sum():
        return False, rad, "many lights"
    c = (S["dir"] * (S["w"] * blob)[..., None]).sum((0, 1))
    c /= np.linalg.norm(c)
    away = np.degrees(np.arccos(np.clip(S["dir"] @ c, -1, 1)))
    reach = away[blob].max() + 0.5 * S["step"]
    if area / (2 * np.pi * (1 - np.cos(np.radians(reach)))) < 0.6:
        return False, rad, "not round"
    if not 1.0 <= rad <= 45.0:
        return False, rad, "too small" if rad < 1 else "too wide"
    out = S["ok"] & (away > 1.5 * rad)
    inside = np.average(im[blob], weights=S["w"][blob])
    if np.average(im[out], weights=S["w"][out]) > 0.35 * inside:
        return False, rad, "not dark round it"
    return True, rad, ""


def verdict(film, S):
    """A film: does it hold a tunnel for five frames running, and does the light grow?"""
    got = [judge(f, S) for f in film]
    ok = np.array([g[0] for g in got])
    rad = np.array([g[1] for g in got])
    best = run = 0
    for v in ok:
        run = run + 1 if v else 0
        best = max(best, run)
    tunnel = best >= 5
    grows = False
    if tunnel:
        r, t = rad[ok], np.flatnonzero(ok)
        rho = np.corrcoef(np.argsort(np.argsort(r, kind="stable")), t)[0, 1] if np.ptp(r) > 1e-6 else 0.0
        grows = bool(r[-1] >= 2 * r[0] and rho > 0.5)
    why = "" if tunnel else max(set(g[2] for g in got if g[2]), key=[g[2] for g in got].count)
    return {"tunnel": tunnel, "grows": grows, "ok": ok, "rad": rad, "run": best, "why": why}


def say(name, v):
    """One printed line for a verdict."""
    r = v["rad"][v["ok"]]
    if not v["tunnel"]:
        return f"  {name:44s} no tunnel ({v['why']}; {int(v['ok'].sum())} of {len(v['ok'])} frames pass)"
    return (f"  {name:44s} TUNNEL in {int(v['ok'].sum())} of {len(v['ok'])} frames, light radius "
            f"{r[0]:.1f} to {r[-1]:.1f} deg, {'grows' if v['grows'] else 'does not grow'}")


def throat_film(length, radius, start, stop, S, frames=FRAMES):
    """What a traveller sees in a round space whose radius at each length is given.

    Light goes along the shortest lines of that space. A ray keeps L = radius x sin(angle),
    so it gets out ahead only if L is smaller than every radius still to come.
    """
    s = np.linspace(start, stop, frames)
    here = np.interp(s, length, radius)
    film, size = [], []
    for a, r in zip(s, here):
        ahead = np.r_[r, radius[length >= a]]
        k = min(1.0, ahead.min() / r)
        size.append(np.degrees(np.arcsin(k)))
        film.append(np.where(np.sin(np.radians(S["theta"])) < k + 1e-12, 1.0, 0.02) * S["ok"])
    return np.array(film), np.array(size)


def march(field, pos, ahead, S, step=0.5, reach=60.0, glow=None, end=None, periodic=False):
    """Look out from pos through a block of stuff. field: how much each cell blocks per unit length.
    glow: light given off per unit length. end: a function of position, light beyond the block."""
    a = np.asarray(ahead, float) / np.linalg.norm(ahead)
    b = np.cross(a, [0, 0, 1.0] if abs(a[2]) < 0.9 else [0, 1.0, 0])
    b /= np.linalg.norm(b)
    d = S["dir"][S["ok"]] @ np.stack([a, b, np.cross(a, b)])
    mode = "grid-wrap" if periodic else "nearest"
    clear, light = np.ones(len(d)), np.zeros(len(d))
    gone = np.zeros(len(d), bool)
    shape = np.array(field.shape)
    for k in range(int(reach / step)):
        p = np.asarray(pos) + d * (k + 0.5) * step
        if not periodic:
            out = ((p < 0) | (p > shape - 1)).any(1) & ~gone
            if end is not None and out.any():
                light[out] += clear[out] * end(p[out])
            gone |= out
        c = ndimage.map_coordinates(field, p.T, order=1, mode=mode)
        if glow is not None:
            light += np.where(gone, 0, clear * step * ndimage.map_coordinates(glow, p.T, order=1, mode=mode))
        clear = np.where(gone, clear, clear * np.exp(-c * step))
        if gone.all() or (clear[~gone].max() < 1e-3):
            break
    img = np.zeros(S["ok"].shape)
    img[S["ok"]] = light
    return img


def strip(axes, film, S, picks, notes=None, warm=True):
    """Draw chosen frames of a film as round windows."""
    import matplotlib.pyplot as plt
    for i, (ax, k) in enumerate(zip(axes, picks)):
        f = np.where(S["ok"], film[k] / max(film.max(), 0.5), np.nan)
        cm = plt.get_cmap("magma" if warm else "gray").copy()
        cm.set_bad((0, 0, 0, 0))
        ax.imshow(f, cmap=cm, vmin=0, vmax=1, origin="lower")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.spines[:].set_visible(False)
        if notes:
            ax.set_xlabel(notes[i], fontsize=12)
