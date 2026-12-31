"""Level 2 - What may stop, and what may not: a pause, a scrambling, and a candle run backwards.
Status: [Proposed here] (labels as in the README's label table).

People have come back from a stopped heart and a silent brain with the same memories. The first half stops
a memory network completely, thins it out, and scrambles it, and looks at who is there when it restarts. It
then uses the usual rule for chemistry in the cold to ask how long a brain without blood could wait. The
second half shows what "physics never destroys information" is worth: a picture runs under a rule that can
be run exactly backwards, turns to noise, and comes back only if every cell is right.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

WARM_LIMIT = 5.0      # minutes without blood at 37 C before lasting harm, a round textbook figure
Q10 = (2.0, 3.0)      # how many times slower chemistry runs for each 10 C, usual range
POINTS = [("surgery with the\nblood stopped", 18.0), ("coldest adult\naccident", 13.7), ("coldest child\naccident", 11.8),
          ("coldest planned\ncooling", 4.2)]


def back(kind, share, n, seed):
    """Match with the stored memory after a full stop and a restart from a quarter-wrong hint."""
    r = rng(seed)
    pats = r.choice([-1.0, 1.0], (8, n))
    w = pats.T @ pats                     # whole numbers, so a cell pulled equally both ways is exactly level
    np.fill_diagonal(w, 0)
    hit = r.random(w.shape) < share
    if kind == "thinned":
        w = np.where(hit, 0, w)
    elif kind == "scrambled":
        flat = w[hit]
        r.shuffle(flat)
        w[hit] = flat * 1.0
        w = np.where(hit, r.choice([-1.0, 1.0], w.shape) * np.abs(w) * 3, w)
    s = np.where(r.random(pats.shape) < 0.25, -pats, pats)
    for _ in range(15):
        s = np.where(s @ w >= 0, 1.0, -1.0)
    return (s * pats).mean()


def wait(temp, q):
    """Minutes a brain without blood could wait at this temperature."""
    return WARM_LIMIT * q ** ((37 - temp) / 10)


def paused_or_ended(quick, ax):
    """Stop, thin or scramble a memory network, and wait in the cold."""
    n, runs = (300, 3) if quick else (700, 8)
    share = np.linspace(0, 1, 6 if quick else 21)
    res = {k: np.array([np.mean([back(k, x, n, 50 + s) for s in range(runs)]) for x in share]) for k in ("thinned", "scrambled")}
    print(f"  Every cell stopped, links untouched, then restarted: match {res['thinned'][0]:.2f}")
    for x in (0.2, 0.4, 0.6, 0.8):
        i = np.argmin(abs(share - x))
        print(f"  {share[i]:.0%} of links: thinned {res['thinned'][i]:.2f}, scrambled {round(res['scrambled'][i], 2) + 0.0:.2f}")
    print("\n  Minutes without any blood flow before harm, by the usual rule for cold:")
    for name, t in POINTS:
        print(f"    {name.replace(chr(10), ' '):32s} {t:5.1f} C: {wait(t, Q10[0]):.0f} to {wait(t, Q10[1]):.0f} minutes")
    print("    (Turned to glass, chemistry stops and the wait has no limit by this rule.)\n")
    if quick:
        return
    ax[0].plot(share * 100, res["thinned"], color=BLUE, lw=2.6, label="links thinned out")
    ax[0].plot(share * 100, res["scrambled"], color=ORANGE, lw=2.6, label="links scrambled")
    ax[0].plot([0], [res["thinned"][0]], "o", color=INK, ms=8, zorder=5)
    ax[0].annotate("everything stopped,\nnothing scrambled", (0, 1), (6, 0.72), fontsize=9.5, color=INK, arrowprops={"arrowstyle": "-", "color": MUTED})
    ax[0].set_ylim(-0.05, 1.08)
    ax[0].legend(frameon=False, loc="lower left")
    clean(ax[0], "links affected (%)", "match with the person before", "Stopping loses nothing. Scrambling does")
    t = np.linspace(2, 37, 100)
    ax[1].fill_between(t, wait(t, Q10[0]), wait(t, Q10[1]), color=BLUE, alpha=0.22, lw=0)
    for name, x in POINTS:
        ax[1].plot([x], [wait(x, 2.5)], "o", color=ORANGE, ms=7)
        low = "child" in name
        ax[1].text(x + (-0.8 if low else 0.8), wait(x, 2.5) * (0.93 if low else 1.07), name, fontsize=8.5, color=INK,
                   va="top" if low else "bottom", ha="right" if low else "left")
    ax[1].set_yscale("log")
    ax[1].set_yticks([5, 10, 30, 60, 120, 240])
    ax[1].set_yticklabels([5, 10, 30, 60, 120, 240])
    ax[1].set_ylim(4, 300)
    clean(ax[1], "body temperature (C)", "minutes a brain can wait without blood", "The colder, the longer the pause")


def candle(n):
    """A small picture of a candle, as cells that are on or off."""
    y, x = np.mgrid[0:n, 0:n] / n
    body = (abs(x - 0.5) < 0.13) & (y > 0.45) & (y < 0.85)
    dish = (abs(x - 0.5) < 0.28) & (y >= 0.85) & (y < 0.9)
    flame = ((x - 0.5) / 0.075) ** 2 + ((y - 0.3) / 0.12) ** 2 < 1
    return (body | dish | flame).astype(np.uint8)


def push(s):
    """A rule on a cell and its eight neighbours that is not a simple sum, so errors grow."""
    k = sum(np.roll(np.roll(s, a, 0), b, 1) for a in (-1, 0, 1) for b in (-1, 0, 1))
    return ((k == 1) | (k == 3) | (k == 4) | (k == 8)).astype(np.uint8)


def run(a, b, steps):
    """Two successive moments in, two out. The same rule run on (b, a) goes backwards."""
    for _ in range(steps):
        a, b = b, push(b) ^ a
    return a, b


def match(s, t):
    """How far the picture agrees with the original: 1 is perfect, 0 is no better than noise."""
    return max(0.0, 1 - 2 * float(np.mean(s != t)))


def candle_and_back(quick, ax):
    """Run a picture forwards to noise, then back, exactly and with one cell wrong."""
    n, steps = (64, 60) if quick else (128, 120)
    start = candle(n)
    a, b = run(start, start, steps)
    c, d = run(b, a, steps)
    e = b.copy()
    e[3, 5] ^= 1
    f, g = run(e, a, steps)
    print(f"  After {steps} steps the picture matches the candle: {match(b, start):.2f}")
    print(f"  Run back exactly: {match(d, start):.2f}. Every one of {n * n * 2:,} cells right: {bool((c == start).all() and (d == start).all())}")
    print(f"  Run back with 1 cell wrong out of {n * n * 2:,}: {match(g, start):.2f} (moment before: {match(f, start):.2f})")
    print("  Nothing was destroyed at any step. For anyone who can't put every cell right, the candle is gone.\n")
    if quick:
        return
    for x, (img, t) in zip(ax, ((start, "the candle"), (b, "later: noise,\nwith nothing lost"), (d, "run back exactly:\nit returns"),
                               (g, "run back with 1 cell\nwrong: it doesn't"))):
        x.imshow(img, cmap="gray_r", interpolation="nearest")
        clean(x)
        x.set_xticks([])
        x.set_yticks([])
        x.set_title(t, fontsize=10.5, color=INK)


def main(quick=False):
    print(toy_title(__file__), "\n")
    fig = None if quick else plt.figure(figsize=(12, 9))
    g = None if quick else fig.add_gridspec(2, 4, height_ratios=[1.2, 1])
    paused_or_ended(quick, None if quick else [fig.add_subplot(g[0, :2]), fig.add_subplot(g[0, 2:])])
    candle_and_back(quick, None if quick else [fig.add_subplot(g[1, 0]), fig.add_subplot(g[1, 1]), fig.add_subplot(g[1, 2]), fig.add_subplot(g[1, 3])])
    if quick:
        return
    fig.suptitle("A stop is not an end while the pattern is still there. Lose the pattern and nothing brings it back", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
