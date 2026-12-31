"""Level 3 - sixteen example targets that no guessing habit can beat.
Status: [Proposed here].

Each card is one mix of four yes/no qualities (light or dark, tall or flat, wet
or dry, moving or still), so all 16 mixes are drawn equally often. A viewer who
always says "light" is then right exactly half the time. In a pool where 70 % of
pictures are light, the same habit scores 0.7 h + 0.3 (1 - h) with no ability.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

QUAL = (("light", "dark"), ("tall", "flat"), ("wet", "dry"), ("moving", "still"))
CARDS = [tuple((k >> (3 - j)) & 1 for j in range(4)) for k in range(16)]  # 0 = first word, 1 = second


def draw(ax, bits, num, g):
    dark, flat, dry, still = bits
    x = np.linspace(0, 10, 200)
    sky, land = ("#16233f", "#0c1424") if dark else ("#cfe6fb", "#7c8794")
    ax.set_facecolor(sky)
    ax.plot(7.9, 8.4, "o", ms=11, color="#e8e6d8" if dark else "#f7c948")
    if flat:
        ax.fill_between(x, 0, 3.4, color=land, alpha=0.9)
    else:
        for c, h, w in ((2.6, 7.4, 1.7), (5.6, 5.9, 1.5), (3.9, 6.5, 1.2)):
            ax.fill_between(x, 0, np.clip(h - np.abs(x - c) * h / w / 1.5, 0, None), color=land, alpha=0.9)
    if dry:
        ax.fill_between(x, 0, 2.6, color="#6b5637" if dark else "#dcbd86")
        ax.plot(g.uniform(0.4, 9.6, 26), g.uniform(0.2, 2.3, 26), ".", ms=3, color="#3f3220" if dark else "#a98a55")
    else:
        ax.fill_between(x, 0, 2.6, color="#1f4b73" if dark else "#4a9bd8")
        for y in (0.6, 1.3, 2.0):
            amp = 0.05 if still else 0.24
            ax.plot(x, y + amp * np.sin(2.6 * x + 3 * y), color="#8fb7da" if dark else "white", lw=1.1)
    if not still:
        for y, a in ((6.9, 1.0), (5.6, 1.6), (4.5, 2.2)):
            ax.plot(x[20:150] + a, y + 0.28 * np.sin(1.8 * x[20:150] + a), color="0.75" if dark else "0.35", lw=1.3)
        for bx in (6.2, 7.0, 7.7):
            ax.plot([bx - 0.3, bx, bx + 0.3], [7.4, 7.1, 7.4], color="0.8" if dark else "0.2", lw=1.3)
    ax.set(xlim=(0, 10), ylim=(0, 9.6), xticks=[], yticks=[])
    ax.set_title(f"{num}: " + ", ".join(q[b] for q, b in zip(QUAL, bits)), fontsize=8.6, pad=3)


def main(quick=False):
    g = rng(3)
    M = np.array(CARDS)
    print("SIXTEEN TARGETS, EVERY MIX OF FOUR QUALITIES")
    print(f"  each quality shows its first side on {(M == 0).sum(0).tolist()} of 16 cards; every pair of qualities is even too: {all(((M[:, a] == M[:, b]).sum() == 8) for a in range(4) for b in range(a))}")
    fig = plt.figure(figsize=(15.5, 8.4))
    grid = fig.add_gridspec(4, 7)
    for k in range(16):
        draw(fig.add_subplot(grid[k // 4, k % 4]), CARDS[k], k, g)
    habit = np.linspace(0, 1, 11)
    n = 4000 if quick else 200000
    ax = fig.add_subplot(grid[1:3, 4:])
    out = {}
    for pool, col, lab in ((0.7, "#c0392b", "ordinary picture pool\n(70 % are light)"), (0.5, "#257de0", "our 16 cards")):
        score = [np.mean((g.random(n) < h) == (g.random(n) < pool)) for h in habit]
        out[pool] = score
        ax.plot(100 * habit, 100 * np.array(score), "o-", color=col, lw=2)
        ax.text(101, 100 * score[-1], lab, color=col, va="center", fontsize=11)
        print(f"  pool {pool:.0%} light: always saying 'light' scores {score[-1]:.1%}, saying it 70 % of the time {score[7]:.1%}")
    ax.set(xlabel="how often the viewer says 'light', by habit (%)", ylabel="right, with no ability (%)", xlim=(0, 134), xticks=range(0, 101, 20))
    ax.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)
    return out


if __name__ == "__main__":
    main(quick=quick_flag())
