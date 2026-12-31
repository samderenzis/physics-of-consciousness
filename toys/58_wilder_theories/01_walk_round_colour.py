"""Level 1 - walk round the colours and see whether you come back the same.
Status: [Proposed here].

On a globe, an arrow carried round a loop comes back turned. The standard formula for how
different two colours look (CIEDE2000, in its smooth form) gives colour space a shape too.
This toy carries a small "change of colour" round a ring of hues, keeping it looking like
the same change at every step, and prints how far it has turned when it gets home.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402


def metric(c, h):
    """CIEDE2000 as a local ruler at chroma c, hue h (degrees): lengths squared of a step in c, in hue, and their overlap."""
    r = np.radians
    t = (1 - 0.17 * np.cos(r(h - 30)) + 0.24 * np.cos(r(2 * h)) + 0.32 * np.cos(r(3 * h + 6)) - 0.20 * np.cos(r(4 * h - 63)))
    sc, sh = 1 + 0.045 * c, 1 + 0.015 * c * t
    dh = min(abs(h % 360 - 275), 360 - abs(h % 360 - 275))
    theta = 30 * np.exp(-(dh / 25) ** 2)
    rt = -2 * np.sqrt(c ** 7 / (c ** 7 + 25.0 ** 7)) * np.sin(r(2 * theta))
    return np.array([[1 / sc ** 2, 0.5 * rt * c / (sc * sh)], [0.5 * rt * c / (sc * sh), (c / sh) ** 2]])


def christoffel(c, h):
    """How the ruler changes from place to place, from central differences."""
    e = 1e-3
    g = metric(c, h)
    d = np.array([(metric(c + e, h) - metric(c - e, h)) / (2 * e),
                  (metric(c, h + np.degrees(e)) - metric(c, h - np.degrees(e))) / (2 * e)])
    low = 0.5 * (np.einsum("jil->ijl", d) + np.einsum("ijl->ijl", d) - np.einsum("lij->ijl", d))
    return np.einsum("kl,ijl->kij", np.linalg.inv(g), low)


def carry(c, start=0.0, steps=3600, end=360.0):
    """Carry a change of chroma round the ring of hues at chroma c; return its angle to the local 'more colourful' way."""
    v = np.array([1.0, 0.0])
    step = np.radians(end) / steps
    out = []
    for i in range(steps):
        h = start + end * (i + 0.5) / steps
        gam = christoffel(c, h)[:, 1, :]
        k1 = -gam @ v
        k2 = -gam @ (v + 0.5 * step * k1)
        v = v + step * k2
        g = metric(c, start + end * (i + 1) / steps)
        x, y = np.sqrt(g[0, 0]) * v[0] + g[0, 1] / np.sqrt(g[0, 0]) * v[1], np.sqrt(np.linalg.det(g) / g[0, 0]) * v[1]
        out.append(np.arctan2(y, x))
    return np.degrees(np.unwrap(out))


def main(quick=False):
    print(toy_title(__file__), "\n")
    n = 360 if quick else 1800
    print("  On a flat page the arrow turns -360 degrees against the local direction and so comes home unturned.\n")
    print("  how colourful the ring is (chroma)   comes home turned by")
    ring = np.array([5, 10, 20, 30, 40, 60])
    turn = []
    for c in ring:
        a = carry(float(c), steps=n)
        turn.append(a[-1] + 360)
        print(f"  {c:32d} {turn[-1]:20.0f} degrees")
    spots = [carry(30.0, start=s, steps=n)[-1] + 360 for s in (0, 90, 180, 270)]
    print(f"\n  Starting the walk at another hue changes the answer at chroma 30 by {max(spots) - min(spots):.1f} degrees at most.")
    print("  This is what the formula implies. Nobody seems to have asked people to walk it.\n")
    if quick:
        return
    fig = plt.figure(figsize=(12, 5.2))
    ax = fig.add_subplot(1, 2, 1)
    a = np.radians(carry(30.0, steps=n))
    hue = np.radians(np.linspace(0, 360, n))
    from matplotlib.colors import to_hex
    def rgb(L, A, B):
        fy = (L + 16) / 116
        f = np.array([fy + A / 500, fy, fy - B / 200])
        xyz = np.where(f > 6 / 29, f ** 3, 3 * (6 / 29) ** 2 * (f - 4 / 29)) * np.array([0.9505, 1, 1.089])
        lin = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]]) @ xyz
        lin = np.clip(lin, 0, 1)
        return to_hex(np.where(lin <= 0.0031308, 12.92 * lin, 1.055 * lin ** (1 / 2.4) - 0.055))
    for i in range(0, n, max(n // 90, 1)):
        ax.plot(30 * np.cos(hue[i]), 30 * np.sin(hue[i]), "o", ms=13, color=rgb(68, 30 * np.cos(hue[i]), 30 * np.sin(hue[i])), zorder=1)
    for i in list(range(0, n, n // 12)) + [n - 1]:
        x, y, d = 30 * np.cos(hue[i]), 30 * np.sin(hue[i]), hue[i] + a[i]
        last = i == n - 1
        ax.annotate("", (x + 13 * np.cos(d), y + 13 * np.sin(d)), (x, y),
                    arrowprops=dict(arrowstyle="-|>", lw=2.6 if last or i == 0 else 1.5, color=ORANGE if last else INK), zorder=3)
    ax.text(45, 1, "start", fontsize=9.5, color=INK, va="center")
    ax.text(0, 0, "carry the same\nsmall change of colour\nround the ring", ha="center", va="center", fontsize=9.5, color=MUTED)
    ax.set_xlim(-50, 55)
    ax.set_ylim(-50, 50)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"It comes home (orange) turned by {abs(turn[3]):.0f} degrees", fontsize=10.5, loc="left", color=INK)
    bx = fig.add_subplot(1, 2, 2)
    size = np.abs(turn)
    bx.plot(ring, size, "o-", color=BLUE, lw=2.2, ms=8, mec="white")
    for c, v in zip(ring, size):
        bx.text(c + 1, v - 8, f"{v:.0f}", fontsize=9.5, color=INK)
    bx.axhline(0, color=INK, lw=1)
    bx.text(60, 4, "a flat colour space gives 0", ha="right", fontsize=9.5, color=MUTED)
    bx.set_ylim(-8, size.max() * 1.15)
    clean(bx, "how colourful the ring is (chroma)", "turned on coming home, degrees", "Pale rings turn it a little, colourful rings a lot")
    fig.suptitle("Colour experience may have a shape you can measure by walking round it", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
