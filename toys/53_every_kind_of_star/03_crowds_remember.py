"""Level 3 - does a crowd of stars remember longer than a small one? A small gravity simulation.
Status: [Contested]; the textbook law is that memory, in crossings, grows as N / ln N.

N equal stars start in the standard smooth cluster (Plummer) with random orbits. Each star's
orbital energy is a record of how it began, and pulls from passing neighbours scramble it. The
toy times how fast, in crossings of the cluster. Every crowd was run once with this same code and
is read from data/section53_crowds.json, because such a cluster is chaotic: a difference in the
last digit between two machines grows until single stars part ways. Crowds of up to 128 are run
again here and must fade alike, which is as much as chaos allows.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import ROOT, np, plt, quick_flag, rng, savefig  # noqa: E402

RUNS = {32: 24, 64: 16, 128: 8, 256: 6, 512: 3, 1024: 2}
STORE = os.path.join(ROOT, "data", "section53_crowds.json")


def plummer(n, r):
    x = (r.random(n) ** (-2 / 3) - 1) ** -0.5
    q = []
    while len(q) < n:
        a, b = r.random(4 * n), r.random(4 * n) * 0.1
        q += list(a[b < a * a * (1 - a * a) ** 3.5])
    v = np.array(q[:n]) * np.sqrt(2) * (1 + x * x) ** -0.25

    def turn(s):
        d = r.standard_normal((n, 3))
        return d / np.linalg.norm(d, axis=1)[:, None] * s[:, None]
    p, u = turn(x), turn(v)
    return p - p.mean(0), u - u.mean(0)


def pull(p, eps2, m):
    d2 = (p * p).sum(1)
    r2 = d2[:, None] + d2[None] - 2 * p @ p.T + eps2
    w = m * r2 ** -1.5
    phi = -(m / np.sqrt(r2)).sum(1) + m / np.sqrt(eps2)
    return w @ p - w.sum(1)[:, None] * p, phi


def one(n, seed, crossings=20):
    r = rng(1000 * n + seed)
    m, eps2 = 1 / n, 0.05 ** 2
    p, v = plummer(n, r)
    tc = 2 * 1.3 / 0.53                                   # twice the half-mass radius over the typical speed
    dt = 0.02
    a, phi = pull(p, eps2, m)
    e0 = 0.5 * (v * v).sum(1) + phi
    out = []
    steps = int(crossings * tc / dt)
    for k in range(1, steps + 1):
        v += 0.5 * dt * a
        p += dt * v
        a, phi = pull(p, eps2, m)
        v += 0.5 * dt * a
        if k % (steps // 10) == 0:
            e = 0.5 * (v * v).sum(1) + phi
            out.append((k * dt / tc, np.corrcoef(e0, e)[0, 1]))
    return out


def fade(t, c):
    """Crossings until 1/e of the likeness is left, from a straight-line fit after the first settling."""
    return 1 / max(-np.polyfit(t[1:], np.log(np.clip(c[1:], 1e-3, 1)), 1)[0], 1e-6)


def main(quick=False):
    stored = {int(k): v for k, v in json.load(open(STORE))["runs"].items()}
    fresh = [32, 64] if quick else [32, 64, 128]
    print("stars   likeness to the start after 20 crossings   crossings until 1/e is left")
    alike, life = [], {}
    for n in RUNS:
        t, c = np.array(stored[n]["t"]), np.array(stored[n]["c"])
        if n in fresh:
            again = np.array([one(n, s) for s in range(RUNS[n])])[:, :, 1].mean(0)
            alike.append(float(np.abs(again - c).max()) < 0.12)
        life[n] = fade(t, c)
        print(f"{n:5d}   {c[-1]:.3f}   {life[n]:.0f}")
    x = np.log(list(RUNS))
    got = np.polyfit(x, np.log([life[n] for n in RUNS]), 1)[0]
    law = np.polyfit(x, np.log([n / np.log(n) for n in RUNS]), 1)[0]
    print(f"crowds run again here: {len(alike)}; fading as the stored ones do, to within 0.12: {sum(alike)}")
    print(f"memory grows as (number of stars) to the power {got:.2f}; the textbook N / ln N gives {law:.2f} over this range")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(10, 5.4))
    for col, (n, r) in zip(["#cfc5ee", "#b5a6e4", "#9a87d9", "#7a5cc9", "#5b3fb0", "#3a2482"], stored.items()):
        ax.plot([0] + r["t"], [1] + r["c"], color=col, lw=2.4)
        ax.text(r["t"][-1] + .3, r["c"][-1], f"{n:,} stars", va="center", fontsize=10.5, color="#191919")
    ax.set(xlim=(0, 23.5), ylim=(0, 1.02))
    ax.grid(color="#dddddd", lw=.7)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xlabel("times a star has crossed the crowd")
    ax.set_ylabel("how much the stars' paths still match their start")
    fig.suptitle("The bigger the crowd of stars, the longer it remembers its start", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
