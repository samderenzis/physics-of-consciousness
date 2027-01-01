"""Level 5 - Two sheets of dots: each side pure noise, and a light when you lay them together.
Status: [Proposed here] Splitting a picture into two sheets that say nothing apart is established (Naor & Shamir 1994). Two sides of a tunnel as two sheets is this study's play.

MEASURED. It works with printed sheets, and needs nothing but laying one on the other.
BORROWED. Toss a coin for every spot of the first sheet. Make the second the same where the picture is dark and the opposite where it is light.
STRETCHED. This is the strongest reading of "on the other side it's the opposite": its noise is ours, turned over. Neither side can know it
alone, however long it looks. For two viewers of one hidden target it gives another kind of test: their mistakes should match.
Rival: two sheets with no link, and viewers who only share habits.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.stats import binom  # noqa: E402
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _view import sky, verdict  # noqa: E402
from _weird import ORANGE, blank, faint_grid, finish  # noqa: E402

PICTURES = 16                                     # section 61's sixteen balanced pictures


def sheets(picture, linked, g):
    """Two sheets of black (1) and clear (0) spots. A share `linked` of the spots follows the rule and the rest are tossed afresh."""
    one = g.integers(0, 2, picture.shape)
    other = np.where(picture, 1 - one, one)
    return one, np.where(g.random(picture.shape) < linked, other, g.integers(0, 2, picture.shape))


def bits(a, b):
    """Shared information between two yes/no pictures, in bits a spot."""
    p = np.histogram2d(a.ravel(), b.ravel(), bins=2)[0] / a.size
    q = p.sum(1, keepdims=True) * p.sum(0, keepdims=True)
    return float(np.sum(p[p > 0] * np.log2(p[p > 0] / q[p > 0])))


def sessions(p0, p1, alpha=0.01, power=0.8):
    """Fewest double sessions, and the pass mark, to tell an agreement rate p1 from p0."""
    for n in range(10, 20000, 10):
        mark = int(binom.isf(alpha, n, p0)) + 1
        if binom.sf(mark - 1, n, p1) >= power:
            return n, mark
    return None, None


def main(quick=False):
    print(toy_title(__file__))
    g, size = rng(955), 160 if quick else 400
    y, x = np.mgrid[-1:1:size * 1j, -1:1:size * 1j]
    light = np.hypot(x, y) < 0.42
    a, b = sheets(light, 1.0, g)
    apart = np.mean([bits(a, light), bits(b, light)])
    print(f"black spots: {100 * a.mean():.1f} % of one sheet and {100 * b.mean():.1f} % of the other. What either tells about the picture: {apart:.4f} bits a spot")
    print(f"  what both tell together: {bits((a != b).astype(int), light):.3f} bits a spot, all there is ({bits(light, light):.3f})")
    print("when only a share of the spots is linked, how bright the light is against its surround")
    for share in (1.0, 0.5, 0.2, 0.05, 0.0):
        p, q = sheets(light, share, g)
        d = p != q
        print(f"  {share:4.0%} linked: {d[light].mean() - d[~light].mean():+.2f}")

    S, film, ragged = sky(), [], []
    for r in np.linspace(3, 45, 40):
        p, q = sheets(S["theta"] < r, 1.0, g)
        film.append((p != q) * S["ok"])
        p, q = sheets(S["theta"] < r, 0.0, g)
        ragged.append((p != q) * S["ok"])
    print(f"as a film: linked sheets {'make' if verdict(np.array(film, float), S)['tunnel'] else 'make no'} tunnel, unlinked ones {'make' if verdict(np.array(ragged, float), S)['tunnel'] else 'make no'} tunnel")

    luck = 1 / PICTURES
    print(f"two sealed viewers, {PICTURES} even pictures: by luck they choose the same one in {100 * luck:.2f} % of double sessions")
    for link in (0.3, 0.2, 0.1, 0.05):
        p = luck + link * (1 - luck)
        n, mark = sessions(luck, p)
        print(f"  if {link:.0%} of their choices are linked: the same one {100 * p:.1f} % of the time, {n} double sessions, pass at {mark}")
    print("  their hits on the target can stay at luck all the while: the link is with each other, and no message passes")
    g2, n = rng(9550), 20000
    habit = np.r_[0.16, np.full(15, 0.84 / 15)]
    v, w = g2.choice(16, n, p=habit), g2.choice(16, n, p=habit)
    print(f"habits, if both like one picture ({habit[0]:.0%} instead of {luck:.1%}): the same one in {100 * np.mean(v == w):.1f} % of sessions, "
          f"and in {100 * np.mean(v == np.roll(w, 1)):.1f} % when each is set against the other's NEXT session. A true link shows only in the first")

    fig, axes = plt.subplots(1, 4, figsize=(14, 5.6), gridspec_kw={"width_ratios": [1, 1, 1, 1.15]})
    m = 110
    y, x = np.mgrid[-1:1:m * 1j, -1:1:m * 1j]
    small = np.hypot(x, y) < 0.42
    p, q = sheets(small, 1.0, rng(9551))
    for ax, im, name in zip(axes, (p, q, 1 - (p != q)), ("this side", "the other side", "laid together")):
        ax.imshow(im, cmap="gray_r", vmin=0, vmax=1, interpolation="nearest")
        ax.set_title(name, loc="center", fontsize=16)
        blank(ax)
    ax = axes[3]
    links = np.array([0.05, 0.1, 0.2, 0.3])
    ax.loglog(100 * links, [sessions(luck, luck + s * (1 - luck))[0] for s in links], "o-", color=ORANGE, ms=8)
    ax.set(xticks=[5, 10, 20, 30], xticklabels=["5", "10", "20", "30"], yticks=[30, 100, 300, 1000], yticklabels=["30", "100", "300", "1,000"], ylim=(15, 1500), xlabel="how strongly two viewers\nare linked (%)", ylabel="double sessions needed", title="A fair test")
    ax.minorticks_off()
    ax.set_box_aspect(1)
    faint_grid(ax)
    finish(fig, __file__, "Each sheet is only noise. The light is in how they match", 90)


if __name__ == "__main__":
    main(quick=quick_flag())
