"""Level 2 - a travelling cortical wave is seen as rushing down a tunnel.
Status: [Contested] (labels as in the README's label table).

On the measured map of Horton and Hoyt (1991), M(E) = 17.3/(E + 0.75) mm of
brain surface per degree, a front moving outward at constant speed v gives

    E(t) = (E0 + 0.75) exp(v t / 17.3) - 0.75

Rings born at the centre therefore expand ever faster, the optic flow of
moving forward through a tube. The toy computes ring radii, apparent speed and
the time a ring takes to cross the field. One speed has been measured on this
map: grey blobs that healthy people see in flickering light move at 5.6 cm a
second, the same at 6, 8 and 10 degrees from the middle (Pearson et al. 2016,
six people). They went round a ring and not outward, so it is the nearest
measurement and not the thing itself. Travelling waves of 0.1 to 0.5 m/s are
set beside it, a range taken here without a source. Spreading depolarisation is
far slower, mm per minute.

The second half of the toy asks what survives when the speed is unknown,
which is the usual case: no account times its own tunnel. The *shape* of that expansion, plotted against fraction of elapsed time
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
import _brain_map as bm  # noqa: E402

# Horton and Hoyt (1991): linear cortical magnification, mm of V1 per degree
HH_A, HH_E2 = bm.A, bm.E2
BLOBS = 56.0                    # mm/s, the measured speed of flicker's grey blobs (Pearson et al. 2016)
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


def sensitivity_block(half_const):
    """What the shape rests on: three parameters, swept. half_const is the
    constant-speed half-radius fraction computed above, so the closed form
    below is checked against this run rather than against a quoted number."""
    print()
    print("What the shape rests on. Two of the three parameters are assumptions:")
    print()
    print("  (a) the starting eccentricity E0, which nobody has measured")
    print(f"      {'E0 (deg)':<12}{'first 10 deg':>14}{'half radius at':>17}")
    e0_first, e0_half = [], []
    for e0 in (0.1, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0):
        first, half = time_fraction(10.0, e0=e0), time_fraction(E_EDGE / 2, e0=e0)
        e0_first.append(first); e0_half.append(half)
        mark = "   <- used here" if e0 == E_START else ""
        print(f"      {e0:<12.2f}{100*first:13.1f}%{100*half:16.1f}%{mark}")
    print(f"      the first-10 deg figure moves {100*(max(e0_first)-min(e0_first)):.1f} points across that range "
          f"and the half-radius {100*(max(e0_half)-min(e0_half)):.1f}")
    print("      so the half-radius is the figure to quote and the first-10 deg figure is not")
    print()
    print("  (b) the final radius, taken as 90 deg here")
    print(f"      {'E_edge (deg)':<12}{'first 10 deg':>14}{'half radius at':>17}")
    for e1 in (60.0, 75.0, 90.0, 105.0):
        print(f"      {e1:<12.0f}{100*time_fraction(10.0, e1=e1):13.1f}%"
              f"{100*time_fraction(e1 / 2, e1=e1):16.1f}%")
    print("      the half-radius barely moves; the first-10 deg figure moves with it too")
    print()
    print("  (c) a CONSTANT cortical speed, which is the condition the whole result rests on.")
    print("      Only the magnitude of the speed cancels. If the front moves as v(t) ~ t^p the")
    print("      cortical distance goes as t^(p+1), so the half-radius fraction is")
    print(f"      {half_const:.3f} ^ (1/(p+1)), which needs no code to check:")
    print(f"      {'v(t)':<22}{'p':>5}{'half radius at':>17}")
    for pp, lab in ((-0.5, "decelerating"), (0.0, "constant"), (0.5, "accelerating"),
                    (1.0, "strongly accelerating")):
        print(f"      {lab:<22}{pp:5.1f}{100 * half_const ** (1.0 / (pp + 1.0)):16.1f}%")
    print("      a strongly accelerating front reaches 91.7 %, which is most of the way to the")
    print("      throat's figure, so the discrimination weakens as the front accelerates.")
    print("      A power law in time is one family and does not exhaust the possibilities: a")
    print("      front that starts fast and stalls would behave differently again.")
    print()
    print("  Every fraction above is of the interval from the front first being seen to its")
    print("  reaching the final radius. An episode cut short by loss of consciousness ends")
    print("  before 100 %, and its fractions are not these.")


def aura_block():
    """The one measured cortical wave that makes an expanding visual percept.
    Hadjikhani et al. (2001), read in full: three subjects, five attacks."""
    print()
    print("A measured cortical wave, for scale (migraine aura, Hadjikhani 2001):")
    print("  Their figure is an AVERAGE velocity of 3.5 +/- 1.1 mm/min, measured along the")
    print("  cortical surface from its point of origin in V3A, over three subjects and five")
    print("  attacks. It is extrastriate in origin, not measured on the V1 map this section")
    print("  uses, and an average over attacks is not a within-episode constancy measurement.")
    print()
    e_obs = 20.0        # the furthest eccentricity their published time courses reach
    span20 = HH_A * np.log((e_obs + HH_E2) / (E_START + HH_E2))
    span90 = HH_A * np.log((E_EDGE + HH_E2) / (E_START + HH_E2))
    print(f"  On the V1 fit, {E_START} to {e_obs} deg spans {span20:.1f} mm of cortex and "
          f"{E_START} to {E_EDGE} deg spans {span90:.1f} mm.")
    print(f"  At 2.4 to 4.6 mm/min that is {span20/4.6:.0f} to {span20/2.4:.0f} min to reach "
          f"{e_obs} deg, and {span90/4.6:.0f} to {span90/2.4:.0f} min to fill the field.")
    print("  Their three patients' auras ran 22 to 27 min and 25 to 35 min. The paper's 5 to")
    print("  20 min is its own generic statement about auras, not these attacks. And it does")
    print("  not report how far in eccentricity the aura finally reached, so the durations")
    print("  cannot be set against either figure above: the comparison that an earlier version")
    print("  of this toy drew, between a time to fill the field and a 5-to-20-min aura, was")
    print("  wrong in both halves. No plausibility check is claimed here.")
    print()
    print("  What their published data does reach is modest. The retinotopic maps are centred")
    print(f"  at 1.5, 3.8 and 10.3 deg, with one V1 time course at about {e_obs:.0f} deg, so a")
    print("  reanalysis would cover the early and middle curve and could not touch the half-")
    print(f"  radius at {100 * time_fraction(E_EDGE / 2):.0f} % or the late rush.")
    print()
    print("  Over the range it does reach, the shapes still separate. Normalising to an")
    print(f"  endpoint of {e_obs:.0f} deg rather than {E_EDGE:.0f}:")
    f_log = np.log((10.0 + HH_E2) / (E_START + HH_E2)) / np.log((e_obs + HH_E2) / (E_START + HH_E2))
    f_lin = (10.0 - E_START) / (e_obs - E_START)
    print(f"    ln(E + {HH_E2}) linear in t puts 10 deg at {100*f_log:.1f} % of elapsed time")
    print(f"    E linear in t          puts 10 deg at {100*f_lin:.1f} %")
    print(f"    a separation of {100*(f_log - f_lin):.1f} points, which a handful of traces could tell apart")
    print()
    print("  The discriminating quantity is the shape, not the duration. Three rivals, to be fit")
    print("  to each subject's front eccentricity against time, with the rule fixed beforehand:")
    print("    M1  ln(E + 0.75) linear in t          this section's prediction")
    print("    M2  E linear in t                     the percept at constant angular speed")
    print("    M3  ln(E + 0.75) ~ t^(p+1), p free    a wave whose own speed varies")
    print("  Compare by AIC or cross-validated error. M2 winning in most subjects tells against")
    print("  this account; M3 is there so that a failure of M1 can be told apart from a varying")
    print("  speed rather than confounded with it.")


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


def half_throat(e0):
    """Share of a constant-speed approach spent before the throat fills 45 degrees.

    The throat subtends arctan(b0/s), so it starts at s = b0/tan(e0), ends at s = 0 and
    passes 45 degrees at s = b0. The share is then 1 - tan(e0), with no free parameter.
    """
    return 1.0 - np.tan(np.radians(e0))


def starting_size_block():
    """The same half-radius test when the light is not a point to begin with."""
    print()
    print("How much of that split is the assumed starting size:")
    print(f"  {'light starts at':<18}{'cortical front':>16}{'throat':>10}{'gap':>8}")
    rows = {}
    for e0 in (0.5, 2.0, 4.5, 9.5):
        c, w = time_fraction(E_EDGE / 2, e0=e0), half_throat(e0)
        rows[e0] = (c, w)
        print(f"  {e0:4.1f} deg{'':<10}{100 * c:14.1f} %{100 * w:8.1f} %{100 * (w - c):8.1f}")
    print("  with the same starting size known for both, the gap stays near 15 points")
    throat, front = rows[9.5][1], rows[0.5][0]
    print(f"  but a throat that starts at 9.5 deg gives {100 * throat:.1f} %, and a cortical front")
    print(f"  that starts at 0.5 deg gives {100 * front:.1f} %, so without the starting size the")
    print("  two cannot be told apart")
    chart = rows[9.5][1] - rows[4.5][0]
    print("  toy 17.5's chart starts its throat at 9.5 deg and its front at 4.5, which leaves")
    print(f"  {100 * chart:.1f} points between them")
    assert abs(throat - front) < 0.02, "the overlap the prose warns about has to be there"
    return rows


def main(quick=False):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 4.2))
    for v, whose in ((BLOBS, "measured, in flicker"), (100.0, "assumed"), (300.0, "assumed"), (500.0, "assumed")):
        T = crossing_time(v)
        t = np.linspace(0, T, 300)
        r = eccentricity(t, v)
        speed = np.gradient(r, t)
        print(f"cortical speed {v / 1000:.3g} m/s ({whose}): ring crosses 0.5 -> 90 deg in {T*1000:.0f} ms; "
              f"apparent speed rises from {speed[0]:.0f} to {speed[-1]:.0f} deg/s")
        ax.plot(t * 1000, r, label=f"v = {v / 1000:.3g} m/s, {whose}", lw=2.4 if v == BLOBS else 1.3)
    print(f"spreading depolarisation (~3 mm/min): crossing takes {crossing_time(3.0):.0f} min")
    ax.set(xlabel="time (ms)", ylabel="ring eccentricity (deg)", title="Constant cortical speed = accelerating tunnel")
    ax.legend(fontsize=8, loc="upper right", bbox_to_anchor=(0.98, 0.99))

    first_ten, last_ten = scale_free_block()
    laws = robustness_block()
    frac, y_cort, y_worm, half_c, half_w = half_radius_block()
    assert abs(half_w - half_throat(E_START)) < 1e-3, "the closed form must match the curve"
    starting_size_block()
    sensitivity_block(half_c)
    aura_block()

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
    print(f"         episode and the last 10 deg {100*last_ten:.1f} %, at every CONSTANT cortical")
    print("         speed; only the magnitude cancels, and the half-radius is the figure to quote")


if __name__ == "__main__":
    main(quick=quick_flag())
