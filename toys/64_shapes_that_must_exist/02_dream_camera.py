"""Level 2 - dreaming as a camera with no lens: a picture from random patterns and one number.
Status: [Proposed here] (labels as in the README's label table).

Ghost imaging makes a picture without ever recording one. Random patterns of light are thrown at a
scene, a detector with a single pixel notes one number each time, and the patterns are added up, each
weighted by its number (Shapiro 2008). Here the random patterns are dream images and the one number
is how the body feels about each.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, ORANGE, clean  # noqa: E402

NIGHT = 2 * 3600 / 0.1  # two hours of dreams, one image every tenth of a second (both chosen)


def scene(m=32):
    """A made-up scene: a hut with a door, a hill and a moon."""
    y, x = np.mgrid[0:m, 0:m] / m
    s = np.zeros((m, m))
    s[y > 0.80 - 0.12 * np.sin(np.pi * x)] = 0.35
    s[(abs(x - 0.42) < 0.17) & (y > 0.48) & (y < 0.80)] = 0.8
    s[(y > 0.28) & (y < 0.48) & (abs(x - 0.42) < (y - 0.28) * 1.15)] = 1.0
    s[(abs(x - 0.42) < 0.05) & (y > 0.62) & (y < 0.80)] = 0.1
    s[(x - 0.80) ** 2 + (y - 0.22) ** 2 < 0.10**2] = 1.0
    return s


def dream(s, n, noise, seed, batch=2000):
    """Add up n random patterns, each weighted by one noisy number about the scene."""
    r = rng(seed)
    t = (s - s.mean()).ravel()
    out, done = np.zeros(t.size), 0
    while done < n:
        k = min(batch, n - done)
        p = r.normal(size=(k, t.size))
        gut = p @ t
        gut = gut + noise * np.linalg.norm(t) * r.normal(size=k)
        out += gut @ p
        done += k
    return out.reshape(s.shape) / n


def likeness(n, pixels, noise):
    """Expected match between picture and scene."""
    return 1 / np.sqrt(1 + pixels * (1 + noise**2) / n)


def main(quick=False):
    print(toy_title(__file__), "\n")
    s = scene()
    counts = (300, 3000, 30000) if quick else (300, 3000, 30000, 100000)
    print(f"  scene of {s.size} dots; the one number is half noise (noise as strong as signal)")
    pics = []
    for n in counts:
        g = dream(s, n, 1.0, 921)
        pics.append(g)
        print(f"  {n:7d} dream images: match {np.corrcoef(g.ravel(), s.ravel())[0, 1]:.2f}   theory {likeness(n, s.size, 1.0):.2f}")
    side = np.sqrt(NIGHT / 2)
    print(f"\n  One night, {NIGHT:,.0f} images: a match of 0.71 up to {NIGHT / 2:,.0f} dots, about {side:.0f} by {side:.0f}")
    r = rng(922)
    base = scene().ravel() - scene().mean()
    same = r.normal(size=(20, s.size))
    pick = same[r.integers(0, 20, 30000)]
    g = (pick @ base) @ pick
    print(f"  If the dreams only replay the same 20 images, 30,000 of them give a match of {np.corrcoef(g, base)[0, 1]:.2f}\n")
    if quick:
        return
    fig, ax = plt.subplots(1, 5, figsize=(12.5, 3.3), gridspec_kw={"width_ratios": [1, 1, 1, 1, 1.45]})
    ax[0].imshow(s, cmap="gray")
    ax[0].set_title("the scene (never seen)", fontsize=9.5, color=INK)
    for k in range(3):
        ax[k + 1].imshow(pics[k + 1], cmap="gray", vmin=np.percentile(pics[k + 1], 1), vmax=np.percentile(pics[k + 1], 99))
        ax[k + 1].set_title(f"{counts[k + 1]:,} random images", fontsize=9.5, color=INK)
    for q in ax[:4]:
        q.set_xticks([])
        q.set_yticks([])
    n = np.geomspace(100, 1e6, 100)
    ax[4].semilogx(n, likeness(n, s.size, 1.0), color=BLUE, lw=2.4)
    ax[4].axvline(NIGHT, color=ORANGE, lw=1.6)
    ax[4].set_ylim(0, 1.05)
    ax[4].text(NIGHT * 0.7, 0.1, "one\nnight", fontsize=9, color=INK, ha="right")
    clean(ax[4], "dream images", "match with the scene", "Likeness grows")
    fig.suptitle("A picture can be built from random images and a single number about each", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
