"""Level 2 - a travelling cortical wave is seen as rushing down a tunnel.
Status: [Contested] (labels as in the README's label table).

A wave front moving across V1 at constant speed v in the x = ln r direction
reaches eccentricity r(t) = r0 exp(v t / lambda) in the visual field
(lambda = cortical length per e-fold of eccentricity). Rings born at the
centre therefore expand ever faster, the optic flow of moving forward
through a tube. The toy computes ring radii, apparent speed and the time a
ring takes to cross the field, for cortical speeds typical of spreading
activity (0.1-0.5 m/s for travelling waves; spreading depolarisation is
much slower, mm per minute), with lambda ~ 15 mm.

The second half of the toy asks what survives when the speed is unknown,
which is the usual case: no account times its own tunnel. Written against
the measured magnification factor of Horton and Hoyt (1991),
M(E) = 17.3/(E + 0.75) mm per degree, a front moving outward at constant
cortical speed gives

    E(t) = (E0 + 0.75) exp(v t / 17.3) - 0.75

and the *shape* of that expansion, plotted against fraction of elapsed time
rather than against seconds, does not depend on v at all. The cortical speed
cancels. That matters because it is the one prediction here that a report
can be tested against without a stopwatch.

A geometric approach is set beside it. For an Ellis throat of radius b0 seen
from proper radial distance s, the throat subtends arctan(b0/s), and an
observer closing at constant speed also sees an accelerating expansion:
d(alpha)/dt and its second derivative are both positive all the way in. So
acceleration alone separates nothing. What separates them is how late the
rush comes, and on that the two differ sharply.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# Horton and Hoyt (1991): linear cortical magnification, mm of V1 per degree
HH_A, HH_E2 = 17.3, 0.75
E_START, E_EDGE = 0.5, 90.0     # degrees, matching the panel on the left


def eccentricity(t, v, e0=E_START):
    """Eccentricity of an outward front at constant cortical speed v (mm/s)."""
    return (e0 + HH_E2) * np.exp(v * t / HH_A) - HH_E2


def crossing_time(v, e0=E_START, e1=E_EDGE):
    """Seconds for that front to go from e0 to e1."""
    return HH_A / v * np.log((e1 + HH_E2) / (e0 + HH_E2))


def time_fraction(e, e0=E_START, e1=E_EDGE):
    """Share of the whole crossing already spent on reaching eccentricity e.

    The speed cancels, so this is a property of the magnification law alone.
    """
    return np.log((e + HH_E2) / (e0 + HH_E2)) / np.log((e1 + HH_E2) / (e0 + HH_E2))


def throat_angle(s, b0=1.0):
    """Angular radius of an Ellis throat of radius b0 at proper distance s."""
    return np.degrees(np.arctan2(b0, s))


def scale_free_block():
    """What the shape of the expansion says when the speed is unknown."""
    first_ten = time_fraction(10.0)
    last_ten = 1.0 - time_fraction(80.0)
    print()
    print("Shape of the expansion, with the cortical speed unknown:")
    print(f"  reaching the first 10 deg takes {100 * first_ten:.1f} % of the whole crossing")
    print(f"  the last 10 deg take {100 * last_ten:.1f} %")
    for v in (2.0, 5.0, 12.0):
        print(f"    at v = {v:4.1f} mm/s the crossing is {crossing_time(v):6.2f} s, "
              f"and those shares are unchanged")
    print("  the speed cancels: the shape is a property of the magnification law")
    return first_ten, last_ten


# other published magnification fits, to see whether the shape depends on the law
OTHER_LAWS = [
    ("Schira 2007, 19.2/(E+0.77)", "log", (0.77,)),
    ("Duncan & Boynton 2003, 9.81 E^-0.83", "power", (0.83,)),
]


def frac_log(e, e2, e0=E_START, e1=E_EDGE):
    """Share of the crossing spent reaching e, for M = a/(E+e2).

    The leading constant cancels in the ratio, so it is not an argument: only the
    offset e2 shapes the curve.
    """
    return np.log((e + e2) / (e0 + e2)) / np.log((e1 + e2) / (e0 + e2))


def frac_power(e, b, e0=E_START, e1=E_EDGE):
    """The same, for M = a E^-b, where x grows as E^(1-b) and so E as t^(1/(1-b))."""
    q = 1.0 - b
    return (e ** q - e0 ** q) / (e1 ** q - e0 ** q)


def robustness_block():
    """Does the shape survive a change of magnification law?"""
    print()
    print("The same shape under other published magnification fits:")
    print(f"  {'law':<38}{'first 10 deg':>14}{'last 10 deg':>13}{'half radius at':>16}")
    rows = [("Horton & Hoyt 1991, 17.3/(E+0.75)", "log", (HH_E2,))] + OTHER_LAWS
    out = []
    for label, kind, args in rows:
        f = frac_log if kind == "log" else frac_power
        first, last, half = f(10.0, *args), 1 - f(80.0, *args), f(E_EDGE / 2, *args)
        out.append((label, kind, args, half))
        print(f"  {label:<38}{100*first:13.1f}%{100*last:12.1f}%{100*half:15.1f}%")
    print("  a power law and two log forms give the same long slow start and late rush,")
    print("  so the prediction does not rest on any one fit")
    return out


def half_radius_block():
    """How late each candidate reaches half its final angular radius."""
    frac = np.linspace(0.0, 1.0, 4001)

    # cortical: eccentricity against fraction of elapsed time
    e_cort = (E_START + HH_E2) * ((E_EDGE + HH_E2) / (E_START + HH_E2)) ** frac - HH_E2
    y_cort = e_cort / E_EDGE

    # Ellis throat: same angular span, constant closing speed, own total time
    b0 = 1.0
    s_start = b0 / np.tan(np.radians(E_START))
    s_end = b0 / np.tan(np.radians(E_EDGE))
    y_worm = throat_angle(s_start + (s_end - s_start) * frac, b0) / E_EDGE

    half_c = frac[np.argmin(np.abs(y_cort - 0.5))]
    half_w = frac[np.argmin(np.abs(y_worm - 0.5))]
    gap = np.max(np.abs(y_cort - y_worm))
    print()
    print("Both candidates accelerate, so acceleration separates nothing:")
    print(f"  the cortical front reaches half its final radius at {100 * half_c:.1f} % of the way through")
    print(f"  the Ellis throat reaches half its final radius at {100 * half_w:.1f} %")
    print(f"  the normalised curves differ by at most {gap:.2f} of the final radius")
    print("  so a report of watching a tunnel widen over much of the episode favours the")
    print("  cortical front, and one of a sudden opening at the end favours the throat")
    return frac, y_cort, y_worm, half_c, half_w


def main(quick=False):
    lam = 0.015                     # m of cortex per e-fold of eccentricity (illustrative)
    r0, r_edge = 0.5, 90.0          # degrees: foveal start, edge of field
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 4.2))
    for v in [0.1, 0.3, 0.5]:
        T = lam / v * np.log(r_edge / r0)
        t = np.linspace(0, T, 300)
        r = r0 * np.exp(v * t / lam)
        speed = np.gradient(r, t)
        print(f"cortical speed {v:.1f} m/s: ring crosses 0.5 -> 90 deg in {T*1000:.0f} ms; "
              f"apparent speed rises from {speed[0]:.0f} to {speed[-1]:.0f} deg/s")
        ax.plot(t * 1000, r, label=f"v = {v} m/s")
    v_sd = 3e-3 / 60
    print(f"spreading depolarisation (~3 mm/min): crossing takes {lam / v_sd * np.log(r_edge / r0) / 60:.0f} min")
    ax.set(xlabel="time (ms)", ylabel="ring eccentricity (deg)", title="Constant cortical speed = accelerating tunnel")
    ax.legend()

    first_ten, last_ten = scale_free_block()
    laws = robustness_block()
    frac, y_cort, y_worm, half_c, half_w = half_radius_block()

    bx.plot(frac, y_cort, lw=2, color="#2b6cb0", label="cortical front (any speed)")
    bx.plot(frac, y_worm, lw=2, color="#c05621", ls="--", label="Ellis throat, constant closing speed")
    q = 1.0 - OTHER_LAWS[1][2][0]
    e_pow = (E_START**q + (E_EDGE**q - E_START**q) * frac) ** (1.0 / q)
    bx.plot(frac, e_pow / E_EDGE, lw=1.2, color="#2b6cb0", alpha=0.45, ls=":",
            label="cortical, Duncan & Boynton fit")
    bx.axhline(0.5, color="0.6", lw=0.8)
    for x, c in ((half_c, "#2b6cb0"), (half_w, "#c05621")):
        bx.plot([x], [0.5], "o", ms=5, color=c, zorder=3)
    bx.annotate(f"half radius at {100*half_c:.0f} %", xy=(half_c, 0.5), xytext=(-104, 24),
                textcoords="offset points", fontsize=8, color="#2b6cb0",
                arrowprops=dict(arrowstyle="-", lw=0.6, color="#2b6cb0"))
    bx.annotate(f"and at {100*half_w:.0f} %", xy=(half_w, 0.5), xytext=(-58, -30),
                textcoords="offset points", fontsize=8, color="#742a2a",
                arrowprops=dict(arrowstyle="-", lw=0.6, color="#c05621"))
    bx.set(xlabel="fraction of the episode elapsed", ylabel="angular radius / final radius",
           title="Shape, with the speed divided out", xlim=(0, 1), ylim=(0, 1.02))
    bx.legend(loc="upper left", fontsize=8)
    bx.grid(alpha=0.3)

    fig.tight_layout()
    savefig(fig, __file__)
    print()
    print(f"[figure] the shape is speed-free: the first 10 deg take {100*first_ten:.1f} % of the")
    print(f"         episode and the last 10 deg {100*last_ten:.1f} %, at every cortical speed")


if __name__ == "__main__":
    main(quick=quick_flag())
