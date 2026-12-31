"""Level 5 - going near a star: what would reach a mind first, and how far out?
Status: [Proposed here] for the comparison; the heat, tide, field and dose sums are textbook.

An unshaded 70 kg person drifts toward a star with no cooling. The toy finds the distance at which
each influence first does harm: heat (a rise of 3 C in an hour or a minute), the stretching of
gravity (5 g from head to foot), clocks running 1 % slow, a magnetic field as strong as a 7 T
scanner, a field that deforms atoms, and X-rays that disable within an hour (50 Gy). All of these
work by way of the body. The last lines size the natural experiment: Earth's distance from the Sun
changes through the year, in the same months for both halves of the world.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, np, plt, quick_flag, savefig  # noqa: E402

SIGMA, AU, NEPTUNE = 5.670e-8, 1.496e11, 30.1          # W/m^2/K^4; m; AU
SUN_KG, SUN_R, SUN_W = 1.988e30, 6.957e8, 3.828e26
KG, HEIGHT, HEAT_CAP, SKIN_K, FACE, BLACK, SKIN = 70.0, 1.8, 3500.0, 308.0, 0.7, 0.7, 1.8   # body; m^2; absorbed share; m^2
RISE, OWN_HEAT = 3.0, 100.0                            # C of warming that brings heatstroke; W a resting body makes
ORBIT_E = 0.0167
# power (W), mass (kg), radius (m), field (T)
STARS = {"the Sun": (SUN_W, SUN_KG, SUN_R, 0.3),
         "white dwarf": (4 * np.pi * (0.0127 * SUN_R) ** 2 * SIGMA * 12400 ** 4, 0.6 * SUN_KG, 0.0127 * SUN_R, 1.0),
         "magnetar": (1e28, 1.4 * SUN_KG, 1.2e4, 1e11)}


def light_needed(minutes):
    """Light, W/m^2, that warms an unshaded body by RISE in the given time."""
    warming = KG * HEAT_CAP * RISE / (minutes * 60)
    return (warming + 0.97 * SIGMA * SKIN_K ** 4 * SKIN - OWN_HEAT) / (FACE * BLACK)


def reach(star):
    """Distance from the star's centre at which each influence reaches its harmful level, outside the star only."""
    power, kg, radius, field = STARS[star]
    out = {"heatstroke\nin an hour": np.sqrt(power / (4 * np.pi * light_needed(60))),
           "in a minute": np.sqrt(power / (4 * np.pi * light_needed(1))),
           "gravity pulls\nblood away": (2 * G * kg * HEIGHT / (5 * 9.81)) ** (1 / 3),
           "clocks 1 %\nslow": 100 * G * kg / C ** 2,
           "field as in\na 7 T scanner": radius * (field / 7) ** (1 / 3),
           "atoms deform": radius * (field / 1e5) ** (1 / 3)}
    if star == "magnetar":
        out["X-rays disable\nin an hour"] = np.sqrt(power / (4 * np.pi * 50 * KG / FACE / 3600))
    return {k: v for k, v in out.items() if v > radius}


def main(quick=False):
    if quick:
        print("  (nothing to shorten in this toy)")
    print(f"  light that brings heatstroke in an hour {light_needed(60):,.0f} W/m^2, in a minute {light_needed(1):,.0f}; Earth gets 1,361")
    for name, (_, kg, radius, _) in STARS.items():
        print(f"  {name}: surface at {radius / 1e3:,.0f} km, clocks there slow by {G * kg / (radius * C ** 2):.0e}, "
              f"head-to-foot pull {2 * G * kg * HEIGHT / radius ** 3 / 9.81:.0e} g")
        for what, d in sorted(reach(name).items(), key=lambda kv: -kv[1]):
            print(f"      {what.replace(chr(10), ' '):28s} {d / 1e3:12.3g} km  {d / AU:9.2g} AU")
    swing = ((1 + ORBIT_E) / (1 - ORBIT_E))
    print(f"  Neptune is at {NEPTUNE:.0f} AU. Earth's distance changes by {100 * (swing - 1):.1f} % a year and its sunlight by {100 * (swing ** 2 - 1):.1f} %")

    fig, ax = plt.subplots(figsize=(12, 4.8))
    for i, (name, c) in enumerate(zip(list(STARS)[::-1], ("#257de0", "#00a583", "#f47230"))):
        pts = sorted([(v, k) for k, v in reach(name).items() if not k.startswith("clocks")] + [(STARS[name][2], "surface")])
        ax.plot([pts[0][0] / 1e3, pts[-1][0] / 1e3], [i, i], color=c, lw=2, alpha=0.4)
        for j, (v, k) in enumerate(pts):
            up = j % 2 == 0
            ax.scatter(v / 1e3, i, s=90, color="k" if k == "surface" else c, zorder=3)
            ax.annotate(k, (v / 1e3, i), xytext=(0, 9 if up else -9), textcoords="offset points", ha="center",
                        va="bottom" if up else "top", fontsize=9)
    ax.axvline(AU / 1e3, color="0.5", lw=1, ls="--")
    ax.text(AU / 1e3 * 1.3, 1.5, "as far as Earth\nis from the Sun", fontsize=9, color="0.35", va="center")
    ax.set(xscale="log", xlim=(4, 1.2e11), ylim=(-0.6, 2.6), xlabel="distance from the star's centre (km)")
    ax.set_yticks(range(3), list(STARS)[::-1])
    ax.grid(axis="x", color="0.9", lw=0.6)
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    fig.suptitle("[Proposed here] Every known way a star reaches a mind goes through the body, and near the Sun heat comes first", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
