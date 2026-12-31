"""Level 5 - A whole life read from the feet.

Status: [Speculative]
Stores a made-up life in two ways: chapter by chapter, and spread over every part
like a hologram. Then keeps only a piece the size of one foot. The ordinary record
loses whole chapters. The spread one keeps all of them, blurred.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _account_tools import BLUE, INK, ORANGE, clean  # noqa: E402

SIDE = 128                     # the life is SIDE x SIDE marks
ROWS = 8                       # ROWS x ROWS chapters
FOOT = 0.035                   # one foot's share of the body's skin (Lund and Browder chart)
LIFE_GIST, LIFE_REPLAY = 44_000, 1.18e11  # bits, from section 39
GENOME = 2 * 3.1e9             # bits in one copy of the human genome


def make_life():
    """Each chapter is a smooth pattern of its own."""
    draw, cell = rng(39), SIDE // ROWS
    f = np.hypot(np.fft.fftfreq(cell)[:, None], np.fft.fftfreq(cell)[None, :]) * cell
    life = np.zeros((SIDE, SIDE))
    for i in range(ROWS):
        for j in range(ROWS):
            p = np.fft.ifft2(np.fft.fft2(draw.normal(size=(cell, cell))) * np.exp(-(f / 2.2) ** 2)).real
            life[i * cell:(i + 1) * cell, j * cell:(j + 1) * cell] = (p - p.mean()) / p.std()
    return life


def chapters(picture):
    """The picture cut back into its chapters, one per row."""
    cell = SIDE // ROWS
    return picture.reshape(ROWS, cell, ROWS, cell).swapaxes(1, 2).reshape(ROWS * ROWS, -1)


def ordinary(life, share):
    """Keep a compact piece holding this share of the record; the rest is blank."""
    keep = np.zeros(SIDE * SIDE, bool)
    keep[:round(share * SIDE * SIDE)] = True
    cell = SIDE // ROWS
    mask = keep.reshape(ROWS * ROWS, cell, cell).reshape(ROWS, ROWS, cell, cell).swapaxes(1, 2).reshape(SIDE, SIDE)
    return np.where(mask, life, 0)


def spread(life, share):
    """Keep a compact square of this share of the life's hologram (its Fourier transform) and rebuild."""
    wave = np.fft.fftshift(np.fft.fft2(life))
    half = np.sqrt(share) * SIDE / 2
    d = np.abs(np.arange(SIDE) - SIDE // 2)
    keep = (d[:, None] <= half) & (d[None, :] <= half)
    return np.fft.ifft2(np.fft.ifftshift(np.where(keep, wave, 0))).real


def score(life, rebuilt):
    """Share of chapters still picked out correctly, and the average likeness to the original."""
    a, b = chapters(life), chapters(rebuilt)
    b = b - b.mean(1, keepdims=True)
    a = a - a.mean(1, keepdims=True)
    size = np.linalg.norm(b, axis=1)
    like = (b @ a.T) / np.outer(np.where(size > 1e-9, size, 1), np.linalg.norm(a, axis=1))
    right = (like.argmax(1) == np.arange(len(a))) & (size > 1e-9)
    return right.mean(), np.diag(like).mean()


def main(quick=False):
    print(toy_title(__file__))
    life = make_life()
    shares = np.array([0.01, 0.02, FOOT, 0.07, 0.15, 0.3, 0.6, 1.0])
    table = np.array([score(life, ordinary(life, s)) + score(life, spread(life, s)) for s in shares])
    for s, row in zip(shares, table):
        print(f"  piece {100 * s:5.1f} %: ordinary keeps {100 * row[0]:3.0f} % of chapters (likeness {row[1]:.2f}),"
              f" spread keeps {100 * row[2]:3.0f} % (likeness {row[3]:.2f})")
    print(f"  a life as a gist: {LIFE_GIST:,} bits; one cell's genome holds {GENOME / LIFE_GIST:,.0f} such gists")
    print(f"  a full replay needs {LIFE_REPLAY / GENOME:.0f} genomes' worth in every part")
    print(f"  to read all of it from one foot, the body must hold it {1 / FOOT:.0f} times over")
    if quick:
        return
    fig = plt.figure(figsize=(9.6, 6.6))
    gs = fig.add_gridspec(2, 3, height_ratios=(1.25, 1))
    for i, (pic, word) in enumerate(((life, "the whole life, 64 chapters"), (ordinary(life, FOOT), "a foot's share, ordinary record"),
                                     (spread(life, FOOT), "a foot's share, spread record"))):
        ax = fig.add_subplot(gs[0, i])
        ax.imshow(pic, cmap="gray", vmin=-2.4, vmax=2.4)
        ax.set_title(word, fontsize=10, loc="left", color=INK)
        ax.set_xticks([])
        ax.set_yticks([])
    ax = fig.add_subplot(gs[1, :])
    ax.plot(100 * shares, 100 * table[:, 2], "o-", color=BLUE, lw=2, ms=8, label="spread over every part")
    ax.plot(100 * shares, 100 * table[:, 0], "o-", color=ORANGE, lw=2, ms=8, label="chapter by chapter")
    ax.axvline(100 * FOOT, color="#666666", lw=1, ls=":")
    ax.text(100 * FOOT * 1.05, 30, "one foot", fontsize=9, color=INK)
    ax.set_xscale("log")
    ax.set_xticks([1, 3, 10, 30, 100], ["1", "3", "10", "30", "100"])
    ax.minorticks_off()
    ax.set_ylim(0, 105)
    ax.legend(frameon=False, fontsize=9, loc="lower right")
    clean(ax, "size of the piece you can see, percent of the whole", "chapters recognised, %")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
