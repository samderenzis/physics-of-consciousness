"""Level 1 - walk round the colours and see whether you come back the same.
Status: [Proposed here].

On a globe, an arrow carried round a loop comes back turned. The standard formula for how
different two colours look (CIEDE2000) gives colour space a shape too. This toy carries a
small "change of colour" round a ring of hues, keeping it looking like the same change at
every step, and prints how far it has turned when it gets home. It does so twice, with the
whole formula and without the one term that stretches pale reds and greens, because the
answer hangs on that term. A plus is a turn the way the walk goes, as on a globe. A minus is
a turn against it, as on a saddle.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402


def apart(a1, b1, a2, b2, whole=True):
    """CIEDE2000 between two colours of the same lightness. whole=False leaves out the stretch of pale reds and greens."""
    r = np.radians
    mean = (np.hypot(a1, b1) + np.hypot(a2, b2)) / 2
    stretch = 0.5 * (1 - np.sqrt(mean ** 7 / (mean ** 7 + 25.0 ** 7))) if whole else 0.0
    x1, x2 = a1 * (1 + stretch), a2 * (1 + stretch)
    c1, c2 = np.hypot(x1, b1), np.hypot(x2, b2)
    h1, h2 = np.degrees(np.arctan2(b1, x1)) % 360, np.degrees(np.arctan2(b2, x2)) % 360
    turn = (h2 - h1 + 180) % 360 - 180
    h, c = (h1 + turn / 2) % 360, (c1 + c2) / 2
    t = (1 - 0.17 * np.cos(r(h - 30)) + 0.24 * np.cos(r(2 * h)) + 0.32 * np.cos(r(3 * h + 6)) - 0.20 * np.cos(r(4 * h - 63)))
    more = (c2 - c1) / (1 + 0.045 * c)
    hue = 2 * np.sqrt(c1 * c2) * np.sin(r(turn / 2)) / (1 + 0.015 * c * t)
    lean = -2 * np.sqrt(c ** 7 / (c ** 7 + 25.0 ** 7)) * np.sin(r(60 * np.exp(-((h - 275) / 25) ** 2)))
    return np.sqrt(more ** 2 + hue ** 2 + lean * more * hue)


def ruler(a, b, whole=True, e=1e-3):
    """The formula read as a local ruler: the size of a tiny step from each point (a, b), as a 2 by 2 table."""
    def step(u, v):
        return (apart(a - e * u / 2, b - e * v / 2, a + e * u / 2, b + e * v / 2, whole) / e) ** 2
    x, y, both = step(1, 0), step(0, 1), step(1, 1)
    cross = (both - x - y) / 2
    return np.moveaxis(np.array([[x, cross], [cross, y]]), (0, 1), (-2, -1))


def carry(c, start=0.0, steps=1200, whole=True):
    """Carry a small change of colour once round the ring at chroma c. Return how far it has turned, step by step, in degrees."""
    e, dt = 0.02, 2 * np.pi / steps
    t = np.radians(start) + (np.arange(steps) + 0.5) * dt
    a, b = c * np.cos(t), c * np.sin(t)
    d = np.stack([ruler(a + e, b, whole) - ruler(a - e, b, whole), ruler(a, b + e, whole) - ruler(a, b - e, whole)], 1) / (2 * e)
    low = 0.5 * (np.einsum("njil->nijl", d) + np.einsum("nijl->nijl", d) - np.einsum("nlij->nijl", d))
    rule = np.einsum("nkl,nijl->nkij", np.linalg.inv(ruler(a, b, whole)), low)
    way = np.stack([-c * np.sin(t), c * np.cos(t)], 1) * dt
    push = -np.einsum("nkij,nj->nki", rule, way)
    ends = np.radians(start) + np.arange(steps + 1) * dt
    level = np.linalg.cholesky(ruler(c * np.cos(ends), c * np.sin(ends), whole))
    v = np.array([1.0, 0.0])
    seen = [level[0].T @ v]
    for m, g in zip(push, level[1:]):
        k = m @ v
        v = v + m @ (v + 0.5 * k)
        seen.append(g.T @ v)
    seen = np.array(seen)
    angle = np.degrees(np.unwrap(np.arctan2(seen[:, 1], seen[:, 0])))
    return angle - angle[0]


def main(quick=False):
    print(toy_title(__file__), "\n")
    print("  Three pairs from the formula's published test table come out at"
          f" {apart(2.6772, -79.7751, 0, -82.7485):.4f}, {apart(-1.3802, -84.2814, 0, -82.7485):.4f} and"
          f" {apart(2.5, 0, 0, -2.5):.4f} (table: 2.0425, 1.0000, 4.3065).\n")
    n = 360 if quick else 1200
    print("  how colourful the ring is     comes home turned by, in degrees")
    print("  (chroma)                      whole formula     without the stretch of pale reds and greens")
    ring = np.array([5, 10, 20, 30, 40, 60])
    turn, plain = [], []
    for c in ring:
        turn.append(carry(float(c), steps=n)[-1])
        plain.append(carry(float(c), steps=n, whole=False)[-1])
        print(f"  {c:8d} {turn[-1]:+34.0f} {plain[-1]:+17.0f}")
    spots = [carry(30.0, start=s, steps=n)[-1] for s in (0, 90, 180, 270)]
    print(f"\n  Starting the walk at another hue changes the answer at chroma 30 by {max(spots) - min(spots):.1f} degrees at most.")
    print("  One term sets the size and even the direction, so the formula alone cannot say what people would find.")
    print("  This is what the formula implies. Nobody seems to have asked people to walk it.\n")
    if quick:
        return
    fig = plt.figure(figsize=(12, 5.2))
    ax = fig.add_subplot(1, 2, 1)
    a = np.radians(carry(40.0, steps=n))
    hue = np.radians(np.linspace(0, 360, n + 1))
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
        x, y, d = 30 * np.cos(hue[i]), 30 * np.sin(hue[i]), a[i]
        last = i == n - 1
        ax.annotate("", (x + 13 * np.cos(d), y + 13 * np.sin(d)), (x, y),
                    arrowprops=dict(arrowstyle="-|>", lw=2.6 if last or i == 0 else 1.5, color=ORANGE if last else INK), zorder=3)
    ax.text(45, 1, "start", fontsize=9.5, color=INK, va="center")
    ax.text(0, 0, "carry the same\nsmall change of colour\nround the ring", ha="center", va="center", fontsize=9.5, color=MUTED)
    ax.set_xlim(-50, 55)
    ax.set_ylim(-50, 50)
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title(f"It comes home (orange) turned by {abs(turn[4]):.0f} degrees, against the walk", fontsize=10.5, loc="left", color=INK)
    bx = fig.add_subplot(1, 2, 2)
    for y, colour, label in ((plain, MUTED, "without the stretch of pale reds and greens"), (turn, BLUE, "the whole formula")):
        bx.plot(ring, y, "o-", color=colour, lw=2.2, ms=8, mec="white", label=label)
    for c, v in zip(ring, turn):
        bx.text(c + 1.2, v + 6, f"{v:+.0f}", fontsize=9.5, color=INK)
    bx.axhline(0, color=INK, lw=1)
    bx.set_ylim(-110, 90)
    bx.legend(frameon=False, fontsize=9.5, loc="upper right")
    clean(bx, "how colourful the ring is (chroma)", "turned on coming home, degrees", "One term of the formula sets the size and the direction")
    fig.suptitle("Colour experience may have a shape you can measure by walking round it", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
