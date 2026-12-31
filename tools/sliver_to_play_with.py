"""Being small is not enough to give a sliver richer moments than the whole.
Status: [Proposed here].

The companion to toy 84.5, "the sliver and the whole". It is a tool because a section holds five toys.
The whole is a light that moves between 120 places. The sliver is a few of those places and has a moment
only when the light lands there. This changes the sliver's size, how its places are arranged, and how the
whole moves, and measures the news in one moment of each. The page docs/sliver-to-play-with.html makes the
same sums in its own code, and tests/test_sliver_page.py holds the two together.
"""
import math
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "toys"))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, PINK, SOFT, VIOLET, faint_grid, finish  # noqa: E402

N = 120


# --- the three sums of toy 84.5, unchanged -------------------------------------
def settled(p):
    """Long-run share of time in each state."""
    n = len(p)
    a = np.vstack([p.T - np.eye(n), np.ones(n)])
    return np.clip(np.linalg.lstsq(a, np.r_[np.zeros(n), 1], rcond=None)[0], 0, None)


def news(p):
    """Entropy rate, bits per step of the chain itself (their equation)."""
    pi = settled(p)
    q = np.where(p > 0, p, 1)
    return float(-(pi[:, None] * p * np.log2(q)).sum())


def part(p, keep):
    """The chain seen only when it is in the states `keep` (their trace chain)."""
    out = [i for i in range(len(p)) if i not in keep]
    a, b = p[np.ix_(keep, keep)], p[np.ix_(keep, out)]
    c, d = p[np.ix_(out, out)], p[np.ix_(out, keep)]
    return a + b @ np.linalg.solve(np.eye(len(out)) - c, d)


# --- the worlds ------------------------------------------------------------------------------------------
def dice(seed):
    """The page's small random generator (mulberry32), so that both draw the same worlds."""
    a = seed & 0xFFFFFFFF
    while True:
        a = (a + 0x6D2B79F5) & 0xFFFFFFFF
        t = ((a ^ (a >> 15)) * (1 | a)) & 0xFFFFFFFF
        t = ((t + ((t ^ (t >> 7)) * (61 | t) & 0xFFFFFFFF)) & 0xFFFFFFFF) ^ t
        yield ((t ^ (t >> 14)) & 0xFFFFFFFF) / 4294967296


def world(kind, leap, seed=3):
    """path: always on to the next place. home: out to any place and back. wild: lopsided random habits.
    With chance `leap` a step goes to any place at all instead."""
    b = np.zeros((N, N))
    if kind == "path":
        b[np.arange(N), (np.arange(N) + 1) % N] = 1
    elif kind == "home":
        b[1:, 0], b[0, 1:] = 1, 1 / (N - 1)
    else:
        r = dice(seed)
        for i in range(N):
            for j in range(N):
                u, v = next(r), next(r)
                b[i, j] = math.exp(5 * math.sqrt(-2 * math.log(1 - u)) * math.cos(2 * math.pi * v))
        b /= b.sum(1, keepdims=True)
    return (1 - leap) * b + leap / N


def places(kind, arrangement, k, seed=1):
    """Which places are the sliver. When the whole keeps coming home, `spread` and `side` leave out the middle."""
    if arrangement == "scatter":
        r, a = dice(seed), list(range(N))
        for i in range(N - 1, 0, -1):
            j = int(next(r) * (i + 1))
            a[i], a[j] = a[j], a[i]
        return a[:k]
    lo = 1 if kind == "home" else 0
    size = N - lo
    return [lo + ((60 + i) % size if arrangement == "side" else i * size // k) for i in range(k)]


def gaps(p, keep, steps, r):
    """Watch from outside: for each pair of the sliver's moments, the move it made and the steps between."""
    cum, s, last, rows, index = p.cumsum(1), keep[0], 0, [], {i: n for n, i in enumerate(keep)}
    before = 0
    for t, u in enumerate(r.random(steps), 1):
        s = min(int(np.searchsorted(cum[s], u)), N - 1)
        if s in index:
            rows.append((last * len(keep) + index[s], t - before))
            last, before = index[s], t
    return np.array(rows)


def main(quick=False):
    print(toy_title(__file__))
    calm = world("path", 0.01)
    h = news(calm)
    print(f"  a whole that follows a path of {N} places and leaps anywhere on 1 step in 100: {h:.3f} bits a moment")
    for name, arr in (("four places far apart", "spread"), ("four places side by side", "side")):
        k = places("path", arr, 4)
        print(f"  {name}: share {100 * settled(calm)[k].sum():.1f} %, {news(part(calm, k)) / h:.2f} times the whole")
    print(f"  one place only: {abs(news(part(calm, [0]))):.2f} bits. It is always the same moment")
    sizes = [1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 25, 30, 40, 50, 60, 80, 100, 119]
    lines = {a: [max(news(part(calm, places("path", a, k))), 0) / h for k in sizes] for a in ("spread", "scatter", "side")}
    leaps = [0.01, 0.03, 0.1, 0.3, 0.5, 0.7, 1]
    print("  leaps    best size far apart    times the whole")
    for w in leaps:
        p, step = world("path", w), 6 if quick else 1
        hw = news(p)
        best = max((news(part(p, places("path", "spread", k))) / hw, k) for k in range(2, N, step))
        print(f"  {100 * w:4.0f} %    {best[1]:3d} places             {best[0]:.2f}" + ("   (no size wins)" if best[0] < 1 else ""))
    p = world("home", 0)
    hh = news(p)
    row = {k: news(part(p, places("home", "spread", k))) / hh for k in (4, 10, 12, 50, 100)}
    print("  a whole that comes home after every step out: " + ", ".join(f"{k} places {v:.2f}" for k, v in row.items()))
    withmiddle = {k: news(part(p, places('home', 'spread', k) + [0])) / hh for k in (50, 100)}
    print("  the same with the middle place taken in: " + ", ".join(f"{k} + 1 places {v:.2f}" for k, v in withmiddle.items()))
    seeds = range(1, 5 if quick else 21)
    wins = []
    for s in seeds:
        q = world("wild", 0, s)
        hq = news(q)
        wins += [(k, news(part(q, places("wild", "scatter", k, 100 + s))) / hq) for k in (4, 12, 40)]
    for k in (4, 12, 40):
        v = np.array([b for a, b in wins if a == k])
        print(f"  wild wholes, {k} scattered places: the sliver is richer in {(v > 1).sum()} of {len(v)}, middle value {np.median(v):.2f}")
    keep = places("path", "spread", 4)
    rows = gaps(calm, keep, 60000 if quick else 600000, rng(11))
    on = np.isin(rows[:, 0], [n * 4 + (n + 1) % 4 for n in range(4)])
    print(f"  gaps: {rows[:, 1].mean():.1f} steps on average, longest {rows[:, 1].max()}, never felt")
    print(f"  but the moves hold a clue for anyone with a map: after a move to its next place the gap was exactly 30 steps {100 * (rows[on, 1] == 30).mean():.0f} % of the time, after any other move {100 * (rows[~on, 1] == 30).mean():.0f} %")

    fig, (a, b) = plt.subplots(1, 2, figsize=(13, 5.8), gridspec_kw={"width_ratios": [1.15, 1]})
    x = np.arange(len(sizes))
    a.plot(x, [N / k for k in sizes], ":", color=PINK)
    a.text(6.2, 23, "the limit", color=PINK)
    for (name, color, label, at) in (("spread", ORANGE, "far apart", (3, 8.6)), ("scatter", VIOLET, "scattered", (3.2, 3.4)), ("side", BLUE, "side by side", (2.2, 0.5))):
        a.plot(x, np.maximum(lines[name], 0.12), "o-", ms=4, color=color)
        a.text(*at, label, color=color)
    a.axhline(1, color=SOFT, ls="--", lw=1)
    a.set_yscale("log")
    a.set_ylim(0.12, 130)
    a.set_yticks([0.12, 0.3, 1, 3, 10, 30, 100], ["none", "1/3", "same", "3 times", "10 times", "30 times", "100 times"])
    a.minorticks_off()
    a.set_xticks(x[::3], [sizes[i] for i in x[::3]])
    a.set(xlabel=f"places in the sliver, out of {N}", ylabel="news in one moment, against the whole's", title="A calm whole: 1 step in 100 is a leap")
    faint_grid(a)
    for w, color in ((0.01, ORANGE), (0.1, AQUA), (0.3, BLUE), (1, SOFT)):
        p = world("path", w)
        hw = news(p)
        y = [max(news(part(p, places("path", "spread", k))) / hw, 0.12) for k in sizes]
        b.plot(x, y, color=color)
        n = int(np.argmax(y)) if w != 0.3 else 11
        n = n if w < 1 else 9
        b.text(x[n], y[n] * ({0.3: 0.78, 1: 0.7}.get(w, 1.13)), f"{100 * w:.0f} % leaps", color=color, ha="center" if w < 1 else "left")
    b.axhline(1, color=SOFT, ls="--", lw=1)
    b.set_yscale("log")
    b.set_ylim(0.12, 13)
    b.set_yticks([0.12, 0.3, 1, 3, 10], ["none", "1/3", "same", "3 times", "10 times"])
    b.minorticks_off()
    b.set_xticks(x[::3], [sizes[i] for i in x[::3]])
    b.set(xlabel="places in the sliver, far apart", title="The wilder the whole, the harder to beat")
    faint_grid(b)
    finish(fig, __file__, "Being small is not enough: where the sliver sits and how calm the whole is decide who has the richer moments", 80)


if __name__ == "__main__":
    main(quick=quick_flag())
