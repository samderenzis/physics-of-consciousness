"""Level 1 - Cracks in the freeze: when space freezes out of something older, thin tubes of the old state can be left.
Status: [Proposed here] Defects left by a quick change of state are established physics; space as the thing that froze is this study's play.

A field fills a box. Above its freezing point it is nothing in particular: the old, whole
state. As it cools, every place must pick a direction, and far-apart places pick without
asking each other. Where the choices cannot be made to match, the field stays at zero and
the old state survives. Kibble and Zurek worked this out for the early universe and for
liquid helium, whose vortex cores hold the unfrozen fluid (Zurek 1995).
How many hidden directions there are to pick from decides the shape of the leftovers:
one gives walls, two give tubes, three give points.
Light: the old state glows, the frozen state blocks. No tube is put in.
Dull versions: the same freeze with one hidden direction, and with three.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _view import march, say, sky, strip, verdict  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, faint_grid, finish  # noqa: E402

DT = 0.12


def freeze(size, kinds, slow, wait, g):
    """Cool a box through its freezing point over a time slow, then wait. Returns how frozen each cell is, 0 to 1."""
    f = (0.01 * g.standard_normal((kinds, size, size, size))).astype(np.float32)
    steps, t0 = int((2 * slow + wait) / DT), -slow
    for k in range(steps):
        cold = min(1.0, (t0 + k * DT) / slow)        # -1 warm, 0 freezing point, 1 cold
        sq = (f ** 2).sum(0)
        lap = -6 * f
        for ax in (1, 2, 3):
            lap += np.roll(f, 1, ax) + np.roll(f, -1, ax)
        f += DT * ((cold - sq) * f + lap)
        if cold < 0.5:
            f += np.float32(0.03 * np.sqrt(DT)) * g.standard_normal(f.shape, dtype=np.float32)
    return np.clip((f ** 2).sum(0), 0, 1.2)


def core_line(a2, start, steps):
    """Follow a leftover from cell to cell, keeping to where the field is least frozen."""
    soft = np.clip(1 - a2, 0, 1) ** 4
    n = a2.shape[0]
    r = np.arange(-3, 4)
    D = np.stack(np.meshgrid(r, r, r, indexing="ij"), -1).reshape(-1, 3).astype(float)
    D = D[np.linalg.norm(D, axis=1) <= 3]

    def centre(p):
        q = np.round(p) + D
        w = soft[tuple(q.astype(int).T % n)]
        c = (w[:, None] * q).sum(0) / max(w.sum(), 1e-9)
        m = (w[:, None] * (q - c)).T @ (q - c)
        return c, np.linalg.eigh(m)[1][:, -1]
    p, way = centre(np.asarray(start, float))
    P, W = [p], [way]
    for _ in range(steps - 1):
        q, w = centre(p + way)
        w = w if w @ way > 0 else -w
        way = 0.6 * way + 0.4 * w
        way /= np.linalg.norm(way)
        if np.linalg.norm(q - p) < 0.3:              # stuck: push on along the line
            q = p + way
        p = q
        P.append(p)
        W.append(way)
    return np.array(P), np.array(W)


def walk(a2, start, S, frames=40):
    P, W = core_line(a2, start, frames)
    glow = np.clip(1 - a2, 0, 1) ** 2
    return np.array([march(a2, p, w, S, step=0.7, reach=30, glow=glow, periodic=True) for p, w in zip(P, W)])


def crowd(a2, people, g, S):
    """Drop people into the leftovers at random. Who sees a tunnel?"""
    cells = np.argwhere(a2 < 0.15)
    if len(cells) == 0:
        return None
    pick = cells[g.integers(0, len(cells), people)]
    return [verdict(walk(a2, c, S), S) for c in pick], pick


def main(quick=False):
    S, fine = sky(4.0), sky(1.5)
    g = rng(601)
    size, people, wait = (40, 8, 25) if quick else (64, 40, 40)
    shapes = {1: "walls", 2: "tubes", 3: "points"}
    boxes = {}
    print("hidden directions | what is left | share of space still unfrozen | people inside who see a tunnel")
    for k in (2, 1, 3):
        a2 = boxes[k] = freeze(size, k, 10.0, wait, g)
        c = crowd(a2, people, g, S)
        tag = "" if k == 2 else "dull: "
        if c is None:
            print(f"  {k} | {tag}{shapes[k]:7s} | {100 * np.mean(a2 < 0.15):.2f} % | nobody is inside one")
            continue
        v, at = c
        t, gr = sum(q["tunnel"] for q in v), sum(q["grows"] for q in v)
        print(f"  {k} | {tag}{shapes[k]:7s} | {100 * np.mean(a2 < 0.15):.2f} % | {t} of {people} (light grows for {gr}); "
              f"usual reason for none: {max((q['why'] for q in v if q['why']), key=[q['why'] for q in v].count, default='-')}")
        if k == 2:
            best = max(range(people), key=lambda i: (v[i]["grows"], v[i]["run"]))
            spot = at[best]
            rads = np.concatenate([q["rad"][q["ok"]] for q in v if q["tunnel"]]) if t else np.array([np.nan])
            print(f"      size of the light in those tunnels: middle {np.median(rads):.0f} degrees, "
                  f"{np.percentile(rads, 10):.0f} to {np.percentile(rads, 90):.0f} for most")
    film = walk(boxes[2], spot, fine)
    print(say("the clearest tube", verdict(film, fine)))

    print("how fast the freeze goes | share of space left as tubes")
    speeds = (4, 8, 16) if quick else (2, 4, 8, 16, 32)
    left = []
    for s in speeds:
        left.append(np.mean([np.mean(freeze(40 if quick else 48, 2, float(s), 15, g) < 0.15) for _ in range(2 if quick else 3)]))
        print(f"  over {2 * s:3d} | {100 * left[-1]:.2f} %")
    slope = np.polyfit(np.log(speeds), np.log(np.maximum(left, 1e-6)), 1)[0]
    print(f"  so tubes go as (freezing time)^{slope:.2f}; the textbook rule for this freeze is -0.5")

    fig = plt.figure(figsize=(11, 10.4))
    gs = fig.add_gridspec(3, 12, height_ratios=[1.35, 1, 1])
    for i, k in enumerate((1, 2, 3)):
        ax = fig.add_subplot(gs[0, 4 * i:4 * i + 4], projection="3d")
        z = np.argwhere(boxes[k] < 0.2)
        z = z if len(z) < 6000 else z[g.choice(len(z), 6000, replace=False)]
        ax.scatter(*z.T, s=3 if k > 1 else 1, c=ORANGE if k == 2 else BLUE if k == 1 else AQUA, alpha=0.5, lw=0)
        ax.set(xlim=(0, size), ylim=(0, size), zlim=(0, size), title=f"{k} hidden direction{'s' if k > 1 else ''}: {shapes[k]}")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_zticks([])
    good = np.flatnonzero(verdict(film, fine)["ok"])
    good = good if len(good) else np.arange(40)
    strip([fig.add_subplot(gs[1, 3 * c:3 * c + 3]) for c in range(4)], film, fine,
          [good[0], good[len(good) // 3], good[2 * len(good) // 3], good[-1]], ["inside a tube", "further on", "further", "further"])
    ax = fig.add_subplot(gs[2, :])
    ax.plot([2 * s for s in speeds], 100 * np.array(left), "o-", color=ORANGE)
    ax.set(xscale="log", yscale="log", xlabel="how long the freeze took", ylabel="% of space left as tubes",
           title="A quicker change leaves more tubes")
    faint_grid(ax)
    finish(fig, __file__, "Space that froze out of something older keeps thin tubes of it, but only if it had two hidden directions to pick from.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
