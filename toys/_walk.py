"""The walk itself, shared by the toys of this section: rulers, rings and the turn on coming home.

A ruler is a function that takes points, N by 2, and gives N matrices. The squared size of a small
step d is d.g.d. A plus sign means the change of colour turned the same way as the walk (ground
curved like a globe), a minus sign that it turned against it (curved like a saddle).
"""
import csv
import os

from _common import ROOT, np


def on_eigen(g, f):
    w, u = np.linalg.eigh(g)
    return np.einsum("...ij,...j,...kj->...ik", u, f(w), u)


def ring(r, n=360):
    t = np.linspace(0, 2 * np.pi, n + 1)
    return r * np.stack([np.cos(t), np.sin(t)], 1)


def turn(ruler, path, e=1e-4):
    """Degrees by which a small change has turned after being carried round a closed path."""
    mid, dq = (path[1:] + path[:-1]) / 2, np.diff(path, axis=0)
    d = np.stack([(ruler(mid + e * u) - ruler(mid - e * u)) / (2 * e) for u in np.eye(2)], 1)
    low = 0.5 * (np.einsum("nijl->nlij", d) + np.einsum("njil->nlij", d) - d)
    step = -np.einsum("nkl,nlij,ni->nkj", np.linalg.inv(ruler(mid)), low, dq)
    root, total = on_eigen(ruler(path), np.sqrt), 0.0
    for k, a in enumerate(step):
        s = root[k + 1] @ (np.eye(2) + a + a @ a / 2) @ np.linalg.inv(root[k])
        total += np.arctan2(s[1, 0] - s[0, 1], s[0, 0] + s[1, 1])
    return np.degrees(total)


def table(name):
    with open(os.path.join(ROOT, "data", "section92_colours", name), encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def smooth(x, y, noise, degree=8):
    """The measured noise as a smooth field. The published fit is a polynomial of degree 8 each way, so this
    gives it back exactly. The ruler is the noise turned upside down."""
    seen = np.stack([noise[:, 0, 0], noise[:, 0, 1], noise[:, 1, 1]], 1)

    def terms(p):
        a, b = (np.polynomial.chebyshev.chebvander(p[:, i], degree) for i in (0, 1))
        return np.einsum("ni,nj->nij", a, b).reshape(len(p), -1)
    fit = np.linalg.lstsq(terms(np.stack([x, y], 1)), seen, rcond=None)[0]

    def ruler(p):
        v = terms(p) @ fit
        return np.linalg.inv(np.stack([v[:, :2], v[:, 1:]], 1))
    return ruler


def eight_people():
    """The eight rulers measured by Hong and others 2025, from their published fits."""
    rows, out = table("eight_people_steps.tsv"), {}
    for who in sorted({r["person"] for r in rows}):
        v = np.array([[float(r[k]) for k in ("x", "y", "sxx", "sxy", "syy")] for r in rows if r["person"] == who])
        out[who] = smooth(v[:, 0], v[:, 1], np.stack([v[:, 2:4], v[:, 3:5]], 1) * 1e-4)
    return out


def formula(year, stretch=True):
    """The industry's rule for how different two colours look, on the everyday colour wheel (a, b), in chroma units."""
    def ruler(q):
        r, (a, b) = np.radians, q.T
        c = np.hypot(a, b)
        g = 1 + 0.5 * (1 - np.sqrt(c ** 7 / (c ** 7 + 25.0 ** 7))) if stretch and year == 2000 else np.ones_like(a)
        c, t = np.hypot(a * g, b), np.degrees(np.arctan2(b, a * g)) % 360
        k, rt = np.ones_like(c), np.zeros_like(c)
        if year == 2000:
            k = 1 - 0.17 * np.cos(r(t - 30)) + 0.24 * np.cos(r(2 * t)) + 0.32 * np.cos(r(3 * t + 6)) - 0.20 * np.cos(r(4 * t - 63))
            dh = np.minimum(abs(t - 275), 360 - abs(t - 275))
            rt = -2 * np.sqrt(c ** 7 / (c ** 7 + 25.0 ** 7)) * np.sin(r(60 * np.exp(-(dh / 25) ** 2)))
        sc, sh = 1 + 0.045 * c, 1 + 0.015 * c * k
        m = np.stack([np.stack([1 / sc ** 2, 0.5 * rt / (sc * sh)], -1), np.stack([0.5 * rt / (sc * sh), 1 / sh ** 2], -1)], -2)
        j = np.stack([np.stack([np.cos(r(t)) * g, np.sin(r(t))], -1), np.stack([-np.sin(r(t)) * g, np.cos(r(t))], -1)], -2)
        return np.einsum("nki,nkl,nlj->nij", j, m, j)
    return ruler
