"""Level 1 - how hard things burn, against how long they hold a pattern: every kind of star and a brain.
Status: [Contested] inputs of mixed quality; the choice of axes is Proposed here.

Each row of P gives the watts through a kilogram and how long the longest pattern known in the
thing lasts, counted in the times news takes to cross it. Sources and how each was read are in
data/section53_star_kinds.tsv. Crossing times for shining stars use the Sun's 2.06 hours scaled
by the square root of radius cubed over mass.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig  # noqa: E402

LS, MS, YR, DAY = 3.828e26, 1.988e30, 3.156e7, 86400
sun_x = 2.06 * 3600
cross = lambda m, r: sun_x * np.sqrt(r ** 3 / m)
flow = lambda m, l: l * LS / (m * MS)
spin = lambda f, fd: 4 * np.pi ** 2 * 1e38 * f * fd / (1.4 * MS)      # inertia 1e38 kg m2, 1.4 suns: textbook values
NS = 1e-4                                                             # sound across a neutron star, seconds
P = [  # name, kind, watts per kg, pattern life s, crossing s, what the pattern is, label offset
 ("Brain, awake", "life", 14.8, 1e6, .025, "a memory kept for 12 days", (-14, 26)),
 ("Bacterium", "life", 100, 5, .1, "what it met seconds ago", (10, 0)),
 ("Computer", "other", 10, 10 * YR, 1e-2, "a stored file", (8, -14)),
 ("Flame", "other", 3e3, .1, .1, "its shape only", (10, 0)),
 ("Brown dwarf", "star", flow(.032, 2e-5), 1.5 * 5.28 * 3600, cross(.032, .1), "a cloud band", (10, 0)),
 ("Red dwarf", "star", flow(.1221, .001567), 7 * YR, cross(.1221, .1542), "one magnetic cycle", (10, 0)),
 ("Sun", "star", flow(1, 1), 10.96 * YR, sun_x, "one magnetic cycle", (10, 0)),
 ("Hot magnetic star", "star", flow(2.2, 25), 2.5e8 * YR, cross(2.2, 2.), "its frozen-in field", (10, 0)),
 ("Pulsing star", "star", flow(5, 2000), 15 * 4.925 * DAY, 4.925 * DAY, "wobbles in its beat", (10, 0)),
 ("Red giant", "star", flow(1.2, 100), 30 * DAY, 4 * DAY, "a ringing tone", (10, -10)),
 ("Red supergiant", "star", .9, 2 * YR, cross(17.7, 750), "its outburst of 2019", (10, 0)),
 ("White dwarf", "dead", 1.1e-6, 1e9 * YR, 5, "its frozen core", (10, 0)),
 ("Magnetar", "dead", 3.6e-3, 1e4 * YR, NS, "its field", (10, 0)),
 ("Young pulsar (Crab)", "dead", spin(29.946, 3.7e-10), 3 * YR, NS, "the step left by a glitch", (10, 12)),
 ("Old pulsar (J1713+0747)", "dead", None, 160 * DAY, NS, "the change of April 2021", (10, 0)),
 ("Galaxy", "group", 1.5e-4, 1e10 * YR, 2.4e8 * YR, "a merger 10 billion years ago", (10, -12)),
]
HUE = dict(life="#257de0", star="#f47230", dead="#00a583", group="#7a5cc9", other="#8a8a8a")
NAME = dict(life="living", star="shining stars", dead="burnt-out stars", group="a galaxy", other="neither star nor alive")


def main(quick=False):
    f0, f1 = 218.8118, 4.08e-16                                       # PSR J1713+0747, NANOGrav 9-year file
    out = {}
    fig, ax = plt.subplots(figsize=(12.5, 8.6), )
    ax.set_xscale("log"); ax.set_yscale("log"); ax.set(xlim=(2e-1, 1e18), ylim=(3e-8, 3e4))
    ax.fill_between([1e6, 1e18], 1, 3e4, color="#257de0", alpha=.08, lw=0)
    ax.text(3e17, 1.2e4, "burns hard and holds a pattern", ha="right", va="center", fontsize=11, color="#666666", style="italic")
    seen = set()
    for n, k, w, life, c, what, off in P:
        w = spin(f0, f1) if w is None else w
        x = life / c; out[n] = dict(w_per_kg=w, crossings=x, crossing_s=c, pattern=what)
        ax.scatter(x, w, s=110, color=HUE[k], zorder=3, edgecolor="white", lw=1.5, label=NAME[k] if k not in seen else None); seen.add(k)
        ax.annotate(f"{n}\n", (x, w), xytext=off, textcoords="offset points", fontsize=11, color="#191919", va="center", linespacing=.2)
        ax.annotate(f"\n{what}", (x, w), xytext=(off[0], off[1] - 5), textcoords="offset points", fontsize=8.8, color="#666666", va="center", linespacing=1.4)
        print(f"{n:26s} {w:9.2e} W/kg   crossing {c:9.2e} s   pattern lasts {x:9.2e} crossings ({what})")
    ax.set_xlabel("How long it holds a pattern, counted in the times news takes to cross it", fontsize=12, color="#191919")
    ax.set_ylabel("Watts flowing through each kilogram", fontsize=12, color="#191919")
    ax.grid(color="#dddddd", lw=.7); ax.set_axisbelow(True)
    for s in ("top", "right"): ax.spines[s].set_visible(False)
    ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.0), ncol=5, frameon=False, fontsize=10.5, handletextpad=.1)
    fig.suptitle("One kind of star shares the brain's corner, but its power runs past the part that remembers", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
