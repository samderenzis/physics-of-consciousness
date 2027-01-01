"""Level 1 - Many lives in one thing: most are sealed, and a few are half somebody else.
Status: [Proposed here] That waves in an uneven medium stay put, and that near-equal neighbours share, is established. That a life is such a wave is this study's play.

MEASURED. Waves in an uneven medium stop spreading and stay where they are (Anderson; seen directly in cold atoms by Billy et al. 2008 and Roati et al. 2008).
BORROWED. Two such waves whose tones nearly agree share each other completely, however weak the touch between them (Mott's resonant pairs).
STRETCHED. Each of 900 lives is one place on a sheet, with a tone of its own, touching four others. Nobody tells the program who leaks into whom:
the shares are worked out from the whole sheet at once. Dull twin: the same lives, touching nothing.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, INK, ORANGE, SOFT, blank, faint_grid, finish  # noqa: E402

SIDE = 30
STRONG = 0.25                     # fixed beforehand: a quarter or more from elsewhere


def sheet(width, touch, r, side=SIDE):
    """Tones drawn evenly from a range, and the table of who touches whom (edges joined round)."""
    n = side * side
    tone = r.uniform(-width / 2, width / 2, n)
    table, at = np.diag(tone), np.arange(n).reshape(side, side)
    for axis in (0, 1):
        a, b = at.ravel(), np.roll(at, -1, axis).ravel()
        table[a, b] = table[b, a] = touch
    return tone, table


def shares(table):
    """Row i: where what is in life i came from, averaged over all time."""
    v = np.linalg.eigh(table)[1] ** 2
    return v @ v.T


def look(width, touch, draws, offset):
    """Foreign share, the largest donor's part of it, and how far apart the two tones are, for every life."""
    out = []
    for k in range(draws):
        tone, table = sheet(width, touch, rng(offset + k))
        p = shares(table)
        twoway = float(abs(p - p.T).max())
        np.fill_diagonal(p, 0)
        foreign, donor = p.sum(1), p.argmax(1)
        map_ = tone.reshape(SIDE, SIDE)
        beside = np.sort([abs(map_ - np.roll(map_, d, axis)).ravel() for axis in (0, 1) for d in (1, -1)], 0)
        out.append(np.array([foreign, p.max(1), abs(tone - tone[donor]), beside[1:3].mean(0)]))
    return np.concatenate(out, 1), twoway


def main(quick=False):
    print(toy_title(__file__))
    alone = look(300, 0.0, 1, 9900)[0]
    print(f"dull twin, lives that touch nothing: largest foreign share {left_over(alone[0].max())}")
    widths = (20, 80, 300, 1000) if quick else (10, 20, 40, 80, 150, 300, 600, 1000)
    print("how uneven   middle life   strong leaks   one donor gives half or more   strong, of all above 1 %")
    rows = []
    for w in widths:
        (f, top, apart, near), twoway = look(w, 1.0, 1 if quick else 8, 9901)
        s = f >= STRONG
        rows.append((w, s.mean()))
        print(f"{w:10d} {100 * np.median(f):11.2f} % {100 * s.mean():11.1f} % {100 * (top[s] >= f[s] / 2).mean():25.0f} % {s.sum() / (f > 0.01).sum():22.2f}")
        if w == 300:
            keep = f, top, apart, near, s
    f, top, apart, near, s = keep
    print(f"the pair sum: a share of 1 % needs tones within {np.sqrt(2 / 0.01 - 4):.0f} touches, one of 25 % within {np.sqrt(2 / 0.25 - 4):.0f}. So 1 in {np.sqrt(196) / 2:.0f} of those that leak at all is strong")
    print(f"at 300, a strong donor's tone is {np.median(apart[s]):.1f} away in the middle case, an ordinary neighbour's {np.median(near):.0f}: {np.median(near) / np.median(apart[s]):.0f} times closer")
    print(f"two-way: what A has of B, less what B has of A, is at most {left_over(twoway)}")
    rate = 16.0
    print(f"strong leaks go as {rate:.0f} over the unevenness once it is large: at 1000 that is {100 * rate / 1000:.1f} %, found {100 * rows[-1][1]:.1f} %")
    print(f"one life in 450, as counted in northern India, would take an unevenness of {rate * 450:,.0f} touches. That number is free, so the rarity is no evidence")

    tone, table = sheet(300, 1.0, rng(9990))
    p = shares(table)
    np.fill_diagonal(p, 0)
    foreign = p.sum(1)
    fig, ax = plt.subplots(1, 2, figsize=(13, 6.6), gridspec_kw={"width_ratios": [1, 1.05]})
    y, x = np.divmod(np.arange(SIDE * SIDE), SIDE)
    ax[0].scatter(x, y, s=34, c="#dbe6f3", lw=0)
    strong = foreign >= STRONG
    for i in np.flatnonzero(strong):
        j = p[i].argmax()
        if abs(x[i] - x[j]) < 3 and abs(y[i] - y[j]) < 3:
            ax[0].plot([x[i], x[j]], [y[i], y[j]], color=ORANGE, lw=3, zorder=1)
    ax[0].scatter(x[strong], y[strong], s=70, c=ORANGE, lw=0, zorder=2)
    ax[0].set_aspect("equal")
    blank(ax[0])
    ax[0].set_title(f"900 lives: {strong.sum()} are a quarter or more someone else")
    grid = np.geomspace(0.001, 0.5, 200)
    ax[1].loglog(100 * grid, [100 * (f > g).mean() for g in grid], color=BLUE, lw=3, label="the sheet")
    ax[1].loglog(100 * grid, 100 * 8 / 300 * np.sqrt(np.maximum(2 / grid - 4, 1e-9)), color=SOFT, ls="--", label="the pair sum, by hand")
    ax[1].axvspan(25, 50, color=ORANGE, alpha=0.15, lw=0)
    ax[1].text(24, 1.15, "strong", color=INK, ha="right", fontsize=12)
    ax[1].set(xlim=(0.1, 50), ylim=(1, 100), xlabel="how much of a life came from elsewhere (%)", ylabel="lives with at least that much (%)", title="Mostly faint, sometimes half")
    ax[1].set_xticks([0.1, 1, 10, 50], ["0.1", "1", "10", "50"])
    ax[1].set_yticks([1, 10, 100], ["1", "10", "100"])
    ax[1].minorticks_off()
    ax[1].legend(loc="lower left")
    faint_grid(ax[1])
    finish(fig, __file__, "If lives share one uneven thing, most are sealed and a few pairs are half each other", 78)


if __name__ == "__main__":
    main(quick=quick_flag())
