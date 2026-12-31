"""Level 3 - Do hauntings behave like earthquakes? A real 1897 diary, night by night.

Status: [Proposed here] The log is ours, made from a public-domain journal. In May 1897 the earthquake scientist
John Milne wrote, in a letter printed in the same book, that the sounds might come from the ground.
A quake sets off more quakes, thick at first and then fading. So a loud bang should be followed by more than came before it.
"""
import datetime as dt
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.optimize import minimize
from _common import np, plt, quick_flag, rng, toy_title
from _weird import BLUE, ORANGE, SOFT, INK, faint_grid, finish
from _odd import DATA
D0 = dt.date(1897, 2, 3)
day = lambda m, d, h=0: (dt.date(1897, m, d) - D0).days + h / 24
rows = [l.rstrip("\n").split("\t") for l in open(os.path.join(DATA, "haunting_log_1897.tsv"), encoding="utf-8") if l.startswith("1897")]
t = np.array([(dt.date.fromisoformat(q[0]) - D0).days + float(q[1]) / 24 for q in rows])
loud = np.array([q[3] == "1" for q in rows])
loud, t = loud[np.argsort(t, kind="stable")], np.sort(t)
STAYS = [(day(2, 3, 18), day(3, 16, 9)), (day(3, 20, 18), day(4, 9, 9)), (day(4, 28, 19), day(5, 14, 9))]
nights = np.array([k for a, b in STAYS for k in range(int(a), int(b))])
count = lambda x: np.array([((x >= k + .5) & (x < k + 1.5)).sum() for k in nights])
STEP = 1 / 48
g = np.concatenate([np.arange(a, b, STEP) + STEP / 2 for a, b in STAYS])
stay = lambda x: np.searchsorted([day(3, 18), day(4, 20)], x)


def clock(x, ev):
    gap = np.abs((x[:, None] - ev[None]) % 1)
    return np.exp(-(np.minimum(gap, 1 - gap) * 24) ** 2 / 2).sum(1)


def aic_gain(ev):
    """How much better a self-exciting model does than 'each stay has its own rate, and nights are busier'."""
    cg, ct = clock(g, ev), clock(ev, ev)
    m = cg.mean()
    cg, ct = cg / m, ct / m
    lag = ev[:, None] - ev[None]
    lagg = g[:, None] - ev[None]

    def nll(z, shape):
        a, b = np.exp(z[:3])[stay(g)] * cg, np.exp(z[:3])[stay(ev)] * ct
        if shape:
            K, tau = np.exp(z[3:5])
            f = (lambda s: np.where(s > 1e-6, np.exp(-np.maximum(s, 0) / tau), 0)) if shape == "exp" else (lambda s: np.where(s > 1e-6, (np.maximum(s, 0) + tau) ** -1.2, 0))
            a, b = a + K * f(lagg).sum(1), b + K * f(lag).sum(1)
        v = a.sum() * STEP - np.log(b + 1e-12).sum()
        return v if np.isfinite(v) else 1e9
    base = minimize(nll, [.4, .9, -.3], args=(None,), method="Nelder-Mead").fun * 2 + 6
    best = {}
    for shape, starts in (("exp", ((-1, -1.5),)), ("omori", ((-3, -3),))):
        best[shape] = base - min(minimize(nll, [.2, .7, -.5, *s], args=(shape,), method="Nelder-Mead", options=dict(maxiter=900)).fun * 2 + 10 for s in starts)
    return best


r = rng(9103)


def quake_house():
    base = np.array([1.5, 2.5, .8]) * .5
    m = r.poisson(base[stay(g)] * clock(g, t) / clock(g, t).mean() * STEP)
    ev = list(np.repeat(g, m) + (r.random(m.sum()) - .5) * STEP)
    todo = list(ev)
    while todo:
        x = todo.pop()
        for _ in range(r.poisson(.5)):
            y = x + .02 * (r.random() ** (-1 / .3) - 1)
            if any(a < y < b for a, b in STAYS):
                ev.append(y)
                todo.append(y)
    return np.sort(ev)


p_loud = loud.mean()


def loud_house():
    """Quakes where only the loud ones set others off, strongly: the same average as above, all of it given to them."""
    base = np.array([1.5, 2.5, .8]) * .5
    m = r.poisson(base[stay(g)] * clock(g, t) / clock(g, t).mean() * STEP)
    todo = list(np.repeat(g, m) + (r.random(m.sum()) - .5) * STEP)
    ev, big = [], []
    while todo:
        x = todo.pop()
        ev.append(x)
        big.append(r.random() < p_loud)
        for _ in range(r.poisson(.5 / p_loud) if big[-1] else 0):
            y = x + .02 * (r.random() ** (-1 / .3) - 1)
            if any(a < y < b for a, b in STAYS):
                todo.append(y)
    return np.array(ev), np.array(big)


def main(quick=False):
    print(toy_title(__file__))
    c = count(t)
    print(f"{len(t)} episodes in {len(nights)} nights, {c.mean():.2f} a night, spread/mean {c.var(ddof=1)/c.mean():.2f} (1 is pure chance)")
    people = {}
    for l in open(os.path.join(DATA, "haunting_house_1897.tsv"), encoding="utf-8"):
        if l.startswith("1897"):
            a, b, n = l.split("\t")
            for k in range((dt.date.fromisoformat(a) - D0).days, (dt.date.fromisoformat(b) - D0).days + 1):
                people[k] = int(n)
    print("more people, more episodes? correlation %.2f" % np.corrcoef(c, [people[k] for k in nights])[0, 1])
    real = aic_gain(t)
    print("real diary: gain from aftershocks, fading fast %.1f, fading the earthquake way %.1f (pass is 4)" % (real["exp"], real["omori"]))
    fake = [quake_house() for _ in range(30 if quick else 200)]
    tested = [max(aic_gain(q).values()) for q in fake[:2 if quick else 8]]
    print("made-up quake houses: gain", np.round(tested, 1), "so a real one would have shown")
    edges = np.arange(-24, 25, 3)
    around = lambda ev, main: np.mean([np.histogram((ev[(np.abs(ev - x) > .5 / 24)] - x) * 24, edges)[0] for x in main], 0)
    worlds = [w for w in (loud_house() for _ in range(40 if quick else 400)) if w[1].sum() > 3]
    alike = np.array([around(ev, ev[big]) for ev, big in worlds])
    A, B = around(t, t[loud]), alike.mean(0)
    half = len(A) // 2
    lean = lambda v: v[..., half:half+2].sum(-1) - v[..., half-2:half].sum(-1)
    print(f"{loud.sum()} loud ones; made-up houses that lean as little toward afterwards as the real one: {np.mean(lean(alike) <= lean(A)):.3f}")
    print(f"six hours after a loud one {A[half:half+2].sum():.2f}, six hours before {A[half-2:half].sum():.2f}; quake houses {B[half:half+2].sum():.2f} and {B[half-2:half].sum():.2f}")
    shuffled = [max(len(s) for s in "".join("0" if x == 0 else "1" for x in r.permutation(c)).split("1")) for _ in range(5000)]
    print("longest quiet spell: 8 nights, after the blessing; as long by shuffling nights in %.3f of tries" % np.mean(np.array(shuffled) >= 8))
    fig, ax = plt.subplots(2, 1, figsize=(7.2, 8.4), height_ratios=(1, 1.05))
    ax[0].bar(nights, c, width=.72, color=BLUE)
    ax[0].set_ylabel("Episodes a night")
    ticks = [(2, 3, "3 Feb"), (3, 3, "3 Mar"), (4, 3, "3 Apr"), (5, 3, "3 May")]
    ax[0].set_xticks([day(m, d) for m, d, _ in ticks], [s for *_, s in ticks])
    for a, b, w in ((65, 83, "nobody\nkept a diary"),):
        ax[0].text((a + b) / 2, .25, w, ha="center", color=SOFT, fontsize=11)
    ax[0].axvline(day(5, 6), color=ORANGE, lw=2)
    ax[0].text(day(5, 6) - 1, 6.3, "house blessed,\nthen silence", ha="right", va="top", fontsize=12)
    faint_grid(ax[0])
    mid = (edges[:-1] + edges[1:]) / 2
    ax[1].bar(mid - .62, A, width=1.15, color=BLUE, label="the real diary")
    ax[1].bar(mid + .62, B, width=1.15, color=ORANGE, label="made-up house where bangs set off bangs")
    ax[1].axvline(0, ymax=.68, color=INK, lw=1)
    ax[1].set_xticks([-24, -12, 0, 12, 24], ["24 h\nbefore", "12 h", "a loud\nbang", "12 h", "24 h\nafter"])
    ax[1].set_ylabel("Other episodes, per 3 hours")
    ax[1].legend(loc="upper left")
    ax[1].set_ylim(0, max(A.max(), B.max()) * 1.55)
    faint_grid(ax[1])
    finish(fig, __file__, "A haunted house is not an earthquake. A bang isn't followed by more than came before it.")


if __name__ == "__main__":
    main(quick=quick_flag())
