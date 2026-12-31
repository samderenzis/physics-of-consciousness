"""Level 3 - what in a star could hold a thought? How much each store holds, against how long it lasts.
Status: [Proposed here] for the comparison; each input is a published value or a round figure marked below.

A pattern can take part in a whole only if it is still there when news of it has crossed the whole.
So each store gets two numbers: how many yes-or-no answers it could hold, and its lifetime counted
in crossings. News means sound in the Sun (2.06 hours, from the spacing of its tones), a 25 ms
signal in a brain, and shaking in a white dwarf. The sums are good to about a power of ten. The
second part prices a picture of oneself: every part's pull on every other part, at 8 bits.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, U, np, plt, quick_flag, savefig  # noqa: E402

YEAR, DAY, MINUTE = 3.156e7, 86400.0, 60.0
SUN_KG, SUN_R, SUN_W, SUN_T = 1.988e30, 6.957e8, 3.828e26, 5772.0
SUN_NEWS, BRAIN_NEWS = 2.06 * 3600, 0.025              # s
PATCH, PATCH_LIFE = 1e5, 10.7 * MINUTE                 # m across; mean life of small magnetic patches
DWARF_NEWS = 2 * 8.8e6 / 4e6                           # s, two radii over a round 4,000 km/s
SEEN, BITS_EACH = 5000, 8                              # magnetic features a telescope sees at once; bits a link
BLUE, ORANGE, GREY = "#257de0", "#f47230", "#8a8a8a"


def stores():
    """Name, answers held, lifetime (s), crossing time (s), kind, label offset."""
    area = 4 * np.pi * SUN_R ** 2
    return [
        ("synapses, human cortex", 1.5e14 * 4.7, YEAR, BRAIN_NEWS, BLUE, (0, 13, "center")),
        ("human firing, one moment", 1.6e10, 0.1, BRAIN_NEWS, BLUE, (11, 5, "left")),
        ("Sun: small magnetic patches", area / PATCH ** 2, PATCH_LIFE, SUN_NEWS, ORANGE, (-9, 0, "right")),
        ("Sun: sunspot groups", 200, 12 * DAY, SUN_NEWS, ORANGE, (14, 14, "right")),
        ("Sun: whole magnetic cycle", 30, 11 * YEAR, SUN_NEWS, ORANGE, (11, 0, "left")),
        ("Sun: ringing tones", 1e7, 20 * DAY, SUN_NEWS, ORANGE, (11, 0, "left")),
        ("white dwarf: frozen core", 0.6 * SUN_KG / (14 * U), 1e9 * YEAR, DWARF_NEWS, ORANGE, (-11, 0, "right")),
        ("bell: its tones", 100, 10, 0.001, GREY, (-4, 14, "left")),
        ("storm: its cells", 10, 1800, 60, GREY, (-9, 0, "right")),
        ("hard disk", 8e12, 5 * YEAR, 0.01, GREY, (11, -2, "left"))]


def main(quick=False):
    if quick:
        print("  (nothing to shorten in this toy)")
    print("  store                          answers held    crossings it lasts")
    for name, bits, life, news, _, _ in stores():
        print(f"  {name:30s} {bits:10.0e}     {life / news:10.2g}")
    print(f"  the Sun's small patches last {PATCH_LIFE / MINUTE:.1f} minutes; its news takes {SUN_NEWS / MINUTE:.0f}")
    print(f"  a picture of a body with 48 parts needs {48 ** 2 * BITS_EACH:,} bits; one of the {SEEN:,} magnetic features seen at once {SEEN ** 2 * BITS_EACH:.0e}")
    print(f"  energy is no limit: sunlight could pay for {SUN_W / (KB * SUN_T * np.log(2)):.0e} erasures a second, a 20 W brain for {20 / (KB * 310 * np.log(2)):.0e}")

    fig, ax = plt.subplots(figsize=(10.5, 6.2))
    ax.axvspan(1e-8, 1, color="0.95", zorder=0)
    ax.text(2e-8, 1e58, "gone before the news\nhas crossed the whole", fontsize=9.5, color="0.35", va="top")
    for name, bits, life, news, c, (dx, dy, ha) in stores():
        ax.scatter(life / news, bits, s=90, color=c, zorder=3)
        ax.annotate(name, (life / news, bits), xytext=(dx, dy), textcoords="offset points", va="center", ha=ha, fontsize=9.5)
    for c, t in ((BLUE, "person"), (ORANGE, "star"), (GREY, "control")):
        ax.scatter([], [], color=c, s=80, label=t)
    ax.legend(loc="upper center", ncol=3, frameon=False)
    ax.set(xscale="log", yscale="log", xlim=(1e-8, 1e18), ylim=(1, 1e61),
           xlabel="how long a pattern lasts, in crossings of the whole by news", ylabel="yes-or-no answers it could hold")
    ax.grid(color="0.9", lw=0.6)
    ax.set_axisbelow(True)
    ax.spines[["top", "right"]].set_visible(False)
    fig.suptitle("[Proposed here] The Sun's many small patterns are gone before the news arrives; its lasting ones are few", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
