"""Level 1 - the same push twice, its own flare and a hit from outside, in stars with and without a picture of themselves.
Status: [Proposed here].

The body rings like the Sun: 48 linked parts, the Sun's sound speeds, an hour for news to
cross from edge to centre and a ringing that fades in 3.7 days. The mind is invented. Four
stars get one identical push, once as their own flare and once from outside. A star that uses
a picture of itself quiets both, and its own much faster, because it knew what it was about
to do. Extra friction quiets both alike, and a memorised string of pushes only its own.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.interpolate import RBFInterpolator  # noqa: E402

from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _star_mind_tests import WARM, Star, dull_body, hushed, life, ringing, shake  # noqa: E402

OWN, OUT = "#2a78d6", "#d9622b"


def disc(ax, p, val, vmax):
    g = np.linspace(-1.08, 1.08, 140)
    X, Y = np.meshgrid(g, g)
    Z = RBFInterpolator(p, val, smoothing=1e-3, kernel="thin_plate_spline")(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
    Z[X**2 + Y**2 > 1.05**2] = np.nan
    ax.imshow(Z, extent=(-1.08, 1.08, -1.08, 1.08), origin="lower", cmap="RdYlBu_r", vmin=-vmax, vmax=vmax,
              interpolation="bilinear")
    ax.add_patch(plt.Circle((0, 0), 1.05, fill=False, color="#6b6b66", lw=1.2))
    ax.axis("off")


def main(quick=False):
    print(toy_title(__file__), "\n")
    star = Star(0)
    b = star.body
    dull = dull_body(star, shake(b, life(b, star.mind(4), 6, 3000, 401)))
    stars = [("Star 2: reflex\nand memory", b, star.mind(2)), ("Dull star:\nextra friction", dull, None),
             ("Practised habit:\nmemorised pushes", b, star.mind("habit")), ("Star 4: uses a\npicture of itself", b, star.mind(4))]
    site = int(np.argmin(np.abs(b.r - 0.75)))
    when = [2, 20, 60]
    fig, axs = plt.subplots(4, 8, figsize=(15.5, 8.2), gridspec_kw=dict(width_ratios=[1, 1, 1, 0.22, 1, 1, 1, 2.6]))
    kw = dict(hits=False, flares=False, rest=True)
    for i, (lab, bb, m) in enumerate(stars):
        bb = hushed(bb)
        base = life(bb, m, 1, WARM + 70, 5, **kw)["v"]
        axs[i, 3].axis("off")
        for g, ev in enumerate(("hit_at", "own_at")):
            o = life(bb, m, 1, WARM + 70, 5, **kw, **{ev: [(WARM, np.array([site]))]})["v"]
            for j, w in enumerate(when):
                ax = axs[i, j + 4 * g]
                disc(ax, b.p, (o - base)[WARM + w, 0] / b.sv, 1.2)
                if i == 0:
                    ax.set_title(f"{w * b.step_s / 3600:.1f} hours", loc="center", fontsize=11)
        axs[i, 0].text(-1.25, 0, lab, ha="right", va="center", fontsize=11)
    for ax, (lab, bb, m) in zip(axs[:, 7], stars):
        q, p = ringing(bb, m, 0, 12 if quick else 40)
        h = np.arange(p.shape[1]) * b.step_s / 3600
        ax.plot(h, 100 * p[1] / p[1][0], color=OUT, lw=4 if q < 1.01 else 2.6)
        ax.plot(h, 100 * p[0] / p[0][0], color=OWN, lw=1.6 if q < 1.01 else 2.6)
        ax.set_xlim(0, 8)
        ax.set_ylim(0, 108)
        ax.set_ylabel("still ringing, %", fontsize=9)
        name = lab.split(":")[0]
        print(f"{name:16s} ringing after an outside hit / after its own flare = {q:.2f}; "
              f"left after 8 hours: {100 * p[1][np.searchsorted(h, 8)] / p[1][0]:.1f} % (outside), "
              f"{100 * p[0][np.searchsorted(h, 8)] / p[0][0]:.1f} % (own)")
    axs[0, 7].set_title("energy left, first 8 hours", loc="center", fontsize=11)
    axs[3, 7].set_xlabel("hours after the push")
    fig.suptitle("The same push from outside (left, orange line) and as its own flare (right, blue line)", fontsize=12)
    print(f"one step is {b.step_s:.0f} s; late news {b.d} steps = {b.d * b.step_s / 60:.0f} min; ringing time {2 / b.gamma * b.step_s / 86400:.1f} days")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
