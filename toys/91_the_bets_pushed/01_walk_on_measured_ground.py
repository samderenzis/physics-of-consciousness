"""Level 1 - the walk round the colours, on one person's measured eyesight.
Status: [Proposed here].

The study's walk used the industry's formula for colour difference. Here the ground comes from
MacAdam's 25 measured ellipses, one person's smallest visible steps in 1942. A change of colour is
carried round rings of hue over smooth fits to them, beside flat ground with the same errors, and
beside the industry's formula seen through the same 25 places. Minus is a turn against the walk.
"""
import csv
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, rng, toy_title  # noqa: E402
from _walk import formula  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

WHITE = np.array([0.3101, 0.3162])
FITS = {"quadratic": 2, "cubic": 3, "local, narrow": 0.05, "local, middle": 0.08, "local, wide": 0.12}


def on_eigen(g, f):
    w, u = np.linalg.eigh(g)
    return np.einsum("...ij,...j,...kj->...ik", u, f(w), u)


def pack(g):
    m = on_eigen(g, np.log)
    return np.stack([m[..., 0, 0], m[..., 0, 1], m[..., 1, 1]], -1)


def unpack(v):
    return on_eigen(np.stack([v[..., :2], v[..., 1:]], -2), np.exp)


def ruler(a, b, t):
    """The local ruler whose unit circle is an ellipse with half axes a, b turned by t."""
    r = np.stack([np.stack([np.cos(t), -np.sin(t)], -1), np.stack([np.sin(t), np.cos(t)], -1)], -2)
    return np.einsum("...ij,...j,...kj->...ik", r, np.stack([1 / a ** 2, 1 / b ** 2], -1), r)


def weights(q, p, kind):
    """The linear map from values at the measured places p to a smooth fit at the places q."""
    if kind in (2, 3):
        def terms(z):
            x, y = ((z - WHITE) / 0.1).T
            cols = [x ** i * y ** j for i in range(kind + 1) for j in range(kind + 1 - i)]
            return np.stack(cols, 1)
        return terms(q) @ np.linalg.pinv(terms(p))
    rows = []
    for z in q:
        w = np.exp(-((p - z) ** 2).sum(1) / 2 / kind ** 2)
        x = np.c_[np.ones(len(p)), p - z]
        rows.append(np.linalg.solve((x.T * w) @ x + 1e-9 * np.eye(3), x.T * w)[0])
    return np.array(rows)


def white_xyz():
    return np.array([WHITE[0], WHITE[1], 1 - WHITE.sum()]) / WHITE[1]


def ring(chroma, n):
    """A ring of hues at lightness 68, as chromaticities."""
    h = np.linspace(0, 2 * np.pi, 2 * n + 1)
    fy = np.full_like(h, 84 / 116)
    f = np.stack([fy + chroma * np.cos(h) / 500, fy, fy - chroma * np.sin(h) / 200], 1)
    v = f ** 3 * white_xyz()
    return v[:, :2] / v.sum(1, keepdims=True)


def places(chroma, n, e=2e-4):
    q = ring(chroma, n)
    mid = q[1::2]
    near = [mid + s * e * u for u in np.eye(2) for s in (1, -1)]
    return q[2::2] - q[:-2:2], e, np.concatenate([mid] + near + [q[:1]])


def carry(g, dq, e):
    """Carry an arrow along steps dq over rulers g and return the angle it has turned by, in degrees."""
    n = len(dq)
    d = np.stack([(g[(1 + 2 * k) * n:(2 + 2 * k) * n] - g[(2 + 2 * k) * n:(3 + 2 * k) * n]) / (2 * e) for k in (0, 1)], 1)
    low = 0.5 * (np.einsum("njil->nijl", d) + np.einsum("nijl->nijl", d) - np.einsum("nlij->nijl", d))
    step = -np.einsum("nkl,nijl,ni->nkj", np.linalg.inv(g[:n]), low, dq)
    v = v0 = np.array([1, 0]) / np.sqrt(g[-1][0, 0])
    for a in step:
        v = v + a @ (v + 0.5 * a @ v)
    return np.degrees(np.arctan2(np.sqrt(np.linalg.det(g[-1])) * (v0[0] * v[1] - v0[1] * v[0]), v0 @ g[-1] @ v))


def industry(q, stretch):
    """The ruler of the industry's formula (CIEDE2000) at chromaticities q, lightness 68, with or without its stretch of
    pale reds and greens. That one term decides the turn on middling rings (section 58)."""
    y = (84 / 116) ** 3

    def lab(z):
        v = np.stack([z[:, 0] / z[:, 1] * y, np.full(len(z), y), (1 - z.sum(1)) / z[:, 1] * y], 1) / white_xyz()
        f = np.cbrt(v)
        return np.stack([500 * (f[:, 0] - f[:, 1]), 200 * (f[:, 1] - f[:, 2])], 1)
    h = 1e-5
    jac = np.stack([(lab(q + h * u) - lab(q - h * u)) / (2 * h) for u in np.eye(2)], -1)
    return np.einsum("nki,nkl,nlj->nij", jac, formula(2000, stretch)(lab(q)), jac)


def main(quick=False):
    print(toy_title(__file__))
    with open(os.path.join(ROOT, "data", "section91_first_tests", "macadam_1942.tsv"), encoding="utf-8") as f:
        m = np.array([[float(v) for v in r.values()] for r in csv.DictReader(f, delimiter="\t")])
    p, a, b, t = m[:, :2], m[:, 2] * 1e-3, m[:, 3] * 1e-3, np.radians(m[:, 4])
    seen, rings = pack(ruler(a, b, t)), (10, 20, 30, 40)
    w, u = np.linalg.eigh(unpack(seen.mean(0)))
    flat = (1 / np.sqrt(w[0]), 1 / np.sqrt(w[1]), np.arctan2(u[1, 0], u[0, 0]))
    r, tries = rng(0), 60 if quick else 300
    fake = [pack(ruler(flat[0] * np.exp(0.1 * r.normal(size=25)), flat[1] * np.exp(0.1 * r.normal(size=25)),
                       flat[2] + np.radians(5) * r.normal(size=25))) for _ in range(tries)]
    real, luck, copy, whole = [], [], {True: [], False: []}, {True: [], False: []}
    for c in rings:
        dq, e, pts = places(c, 90 if quick else 180)
        maps = [weights(pts, p, k) for k in FITS.values()]
        real.append([carry(unpack(k @ seen), dq, e) for k in maps])
        luck.append([np.percentile([abs(carry(unpack(k @ x), dq, e)) for x in fake], 95) for k in maps])
        dq2, e2, pts2 = places(c, 360)
        for full in (True, False):
            copy[full].append([carry(unpack(k @ pack(industry(p, full))), dq, e) for k in maps])
            whole[full].append(carry(industry(pts2, full), dq2, e2))
    print("  turn on coming home, degrees   " + "  ".join(f"{k:>14s}" for k in FITS))
    for i, (c, x, y) in enumerate(zip(rings, real, luck)):
        print(f"  ring {c}: measured eyes          " + "  ".join(f"{round(v):14d}" for v in x))
        print("           flat ground, 95 % under " + "  ".join(f"{round(v):14d}" for v in y))
        for full, name in ((True, "formula"), (False, "trimmed")):
            print(f"           {name} ({round(whole[full][i]):+d}), same 25 " + "  ".join(f"{round(v):14d}" for v in copy[full][i]))
    print("  The number in brackets is the formula itself. Trimmed means without its stretch of pale reds and greens.")
    real, luck, copy = np.array(real), np.array(luck), np.array(copy[True])
    print(f"  Widest ring: {(np.abs(real[-1]) > luck[-1]).sum()} of {len(FITS)} fits pass flat ground, all turned the same way: {bool((real[-1] < 0).all())}")
    print("  Fixed mark: 20 degrees or more, one direction, past flat ground at every fit. Not met on every ring: undecided.")
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 6), sharey=True)
    for k in range(len(FITS)):
        ax[0].plot(rings, real[:, k], "o-", color=BLUE, alpha=0.35 + 0.13 * k)
        ax[1].plot(rings, copy[:, k], "o-", color=ORANGE, alpha=0.35 + 0.13 * k)
    ax[1].plot(rings, whole[True], "s--", color=SOFT, lw=2.5)
    ax[1].text(21, 51, "the formula itself", color=SOFT, va="center")
    ax[1].text(10, -44, "the formula,\nseen in 25 places", color=ORANGE, va="center")
    ax[0].fill_between(rings, -np.median(luck, 1), np.median(luck, 1), color=SOFT, alpha=0.18, lw=0)
    ax[0].text(40, 31, "flat ground with errors", color=SOFT, ha="right", va="center")
    ax[0].set(xlabel="how colourful the ring is", ylabel="turned on coming home, degrees\n(minus: against the walk)", title="One person's measured eyesight, 5 fits")
    ax[1].set(xlabel="how colourful the ring is", title="What 25 places could show at best")
    for x in ax:
        x.axhline(0, color=SOFT, lw=1)
        x.set_ylim(-85, 60)
        faint_grid(x)
    finish(fig, __file__, "One person's eyes turn the arrow against the walk on the widest ring, but 25 places are too few to settle it", 62)


if __name__ == "__main__":
    main(quick=quick_flag())
