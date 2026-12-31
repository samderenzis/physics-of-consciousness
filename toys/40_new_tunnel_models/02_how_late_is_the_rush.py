"""Level 2 - how the light grows in each new model, and when the rush comes.
Status: [Proposed here] (labels as in the README's label table).

Each candidate for the tunnel's origin fixes a curve: the angular radius of the
bright region against time. No witness times a tunnel, so every curve is
compared by shape alone: start all of them at the same radius, stop all of them
at the same radius, and ask what share of the time has gone when the light is
half its final size. An early share means it burst open and then slowed. A late
share means it crept and then rushed. That is a question a witness can answer.

  S1 throat, constant speed        tan a = b / rho,  rho linear in t
  S8 cortical front                E = (E0 + 0.75) exp(vt/17.3) - 0.75
  N1 one front, many maps          the same visual curve as S8
  N2 lost station (gain)           E + 0.75 proportional to g = 1/sqrt(s^2 + n^2), s = exp(-t)
  N3 throat with a wind            tan a = b / rho,  drho/dt = u(rho), a river reaching wave speed at the throat
  N4 climb out of a well           sky disc of an outward escape from a horizon, units r_s = 1
  N5 sight coming back             E linear in t, as pressure rises along a vessel
  N6 rising through fog            sec a = 1 + ln2 / tau, tau optical depth falling to 0
  N7 merging drops                 tan a proportional to sqrt(t), the inertial neck law
  N8 bubble                        silhouette of a wall x^2 - t^2 = R0^2, seen by its own light

N8 is worked out apart from the rest because it surprises: a wall expanding at
nearly light speed never looms. It shows as a dot of radius about R0/d and then
arrives, because its light is beamed into a cone of 1/gamma = R0/d.

The toy also prints three ideas that fail on arithmetic alone, and how many
reports the one-question version of the test needs.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

A_START, A_END = 5.0, 80.0      # degrees: a fist at arm's length, and nearly the whole view
HH_E2 = 0.75                    # Horton and Hoyt (1991) offset, degrees
BC = 1.5 * np.sqrt(3)           # critical impact parameter, units of r_s


def froude(area):
    """Froude number of a river on a surface of relative width `area` (>= 1), approach side."""
    lo, hi = np.full_like(area, 1e-9), np.ones_like(area)
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        ratio = (2.0 / 3.0 * (1 + mid**2 / 2)) ** 1.5 / mid
        lo, hi = np.where(ratio > area, mid, lo), np.where(ratio > area, hi, mid)
    return 0.5 * (lo + hi)


def river(rho):
    """Speed u and wave speed c of the river at distance rho (units b = 1, c = 1 at rest)."""
    fr = froude(np.sqrt(rho**2 + 1))
    c = 1 / np.sqrt(1 + fr**2 / 2)
    return fr * c, c


def climb_angle(r):
    """Angular radius (deg) of the sky disc for a traveller escaping outward at escape speed."""
    s = np.clip(BC * np.sqrt(1 - 1 / r) / r, 0, 1)
    still = np.where(r < 1.5, np.arcsin(s), np.pi - np.arcsin(s))
    v = np.sqrt(1 / r)
    cos_moving = (np.cos(still) + v) / (1 + v * np.cos(still))
    return np.degrees(np.arccos(np.clip(cos_moving, -1, 1)))


def bubble_curve(d, n=400, r0=1.0):
    """Seen angular radius of an expanding wall against the observer's time, until it hits.

    Wall events x^2 + y^2 - te^2 = r0^2 on the observer's past light cone lie in the
    plane d x = t te + (r0^2 + d^2 - t^2)/2; the widest of them is the edge that is seen.
    """
    t = d - r0 + (np.sqrt(d**2 - r0**2) - d + r0) * np.linspace(1e-7, 1 - 1e-7, n)
    te = np.concatenate([[0.0], np.geomspace(1e-4, d, 6000)])[None, :]
    k = (r0**2 + d**2 - t[:, None] ** 2) / 2
    x = (t[:, None] * te + k) / d
    y2 = r0**2 + te**2 - x**2
    seen = (y2 >= 0) & (te < t[:, None])
    ang = np.where(seen, np.degrees(np.arctan2(np.sqrt(np.maximum(y2, 0)), d - x)), 0)
    return t, np.maximum.accumulate(ang.max(1))


def raw_curves(n=4001):
    """Time and angular radius (deg) for each model, on its own clock."""
    t = np.linspace(0, 1, n)
    out = {}
    rho = np.linspace(40, 0.05, n)
    out["S1 throat, no wind"] = (40 - rho, np.degrees(np.arctan(1 / rho)))
    x = np.linspace(0, np.log((90 + HH_E2) / (0.1 + HH_E2)), n)
    front = (0.1 + HH_E2) * np.exp(x) - HH_E2
    out["N1 one front, many maps (= S8)"] = (x, front)
    s = np.linspace(0, 9, n)
    noise = (0.1 + HH_E2) / (88 + HH_E2)
    out["N2 lost station"] = (s, (0.1 + HH_E2) / np.sqrt(np.exp(-2 * s) + noise**2) - HH_E2)
    u, _ = river(rho)
    out["N3 throat with a wind"] = (np.concatenate([[0], np.cumsum(0.5 * (1 / u[1:] + 1 / u[:-1]) * -np.diff(rho))]),
                                    np.degrees(np.arctan(1 / rho)))
    r = np.geomspace(1 + 1e-6, 60, n)
    out["N4 climb out of a well"] = (2 / 3 * r**1.5, climb_angle(r))
    out["N5 sight coming back"] = (t, 90 * t)
    tau = np.linspace(400, 1e-3, n)
    out["N6 rising through fog"] = (400 - tau, np.degrees(np.arccos(tau / (tau + np.log(2)))))
    q = np.linspace(0, 200, 40 * n)
    out["N7 merging drops"] = (q, np.degrees(np.arctan(np.sqrt(q))))
    return out


def windowed(t, a, a0=A_START, a1=A_END):
    """Cut a curve to the window a0..a1 and rescale time to 0..1."""
    i0, i1 = np.interp([a0, a1], a, t)
    keep = (t > i0) & (t < i1)
    p = np.concatenate([[0], (t[keep] - i0) / (i1 - i0), [1]])
    return p, np.concatenate([[a0], a[keep], [a1]])


def half_share(t, a, a0=A_START, a1=A_END):
    """Share of the episode gone when the light reaches half its final radius."""
    i0, ih, i1 = np.interp([a0, a1 / 2, a1], a, t)
    return (ih - i0) / (i1 - i0)


def reports_needed(hit, k=3, bf=30.0):
    """Reports for an expected Bayes factor `bf` when a witness picks the right one of k answers with chance `hit`."""
    miss = (1 - hit) / (k - 1)
    return int(np.ceil(np.log(bf) / ((hit - miss) * np.log(hit / miss))))


def quick_failures():
    """Three ideas that arithmetic alone rules out."""
    emit = np.array([10.0, 1000.0]) * 10.9                  # photons/cm2/s times retina area, cm2
    dark = 0.006 * 9.2e7                                    # rod dark events per second, whole retina
    print("X1 light made by the dying brain or eye itself:")
    print(f"   {emit[0]:.0f} to {emit[1]:.0f} photons/s from the whole retina against {dark:.1e} false events/s "
          f"in the rods' own dark noise: {dark / emit[1]:.0f} to {dark / emit[0]:.0f} times too faint")
    sd = 3.5e-3 / 60
    print("X2 a sonic horizon made by the wave of depolarisation outrunning cortical waves:")
    print(f"   depolarisation {sd * 1000:.3f} mm/s against 100 to 500 mm/s: "
          f"{0.1 / sd:.0f} to {0.5 / sd:.0f} times too slow")
    p = np.linspace(-0.999, 0.999, 2001)
    grow = np.mean(np.diff(np.sqrt(1 - p**2)) > 0)
    print("X3 a four-dimensional ball of light passing through our space:")
    print(f"   it grows for {100 * grow:.0f} % of its visit and must then shrink to nothing, which no account describes")


def main(quick=False):
    C = raw_curves(1501 if quick else 4001)
    starts = (0.5, 2.0, 5.0, 10.0)
    print(f"share of the episode gone when the light is half its final radius ({A_END:.0f} deg), by starting radius")
    print(f"  {'model':<32}" + "".join(f"{s:>8.1f} deg" for s in starts))
    share = {}
    for name, (t, a) in C.items():
        cells = []
        for s in starts:
            ok = a[0] <= s
            cells.append(half_share(t, a, s) if ok else np.nan)
        share[name] = cells[2]
        print(f"  {name:<32}" + "".join(f"{100 * c:>10.1f} %" if np.isfinite(c) else f"{'n/a':>12}" for c in cells))
    names = list(share)
    order = sorted(names, key=share.get)
    print("order from burst-then-slow to creep-then-rush, all starting at 5 deg:")
    print("  " + " < ".join(f"{n.split()[0]} {100 * share[n]:.0f} %" for n in order))
    for decades in (4, 6, 10):
        tau = decades * np.log(10)
        print(f"N6: an eye with {decades:2d} decades of range first sees a disc of "
              f"{np.degrees(np.arccos(tau / (tau + np.log(2)))):.1f} deg, never a pinpoint")
    print("N4: near the horizon the disc opens in proportion to height, radius = "
          f"{climb_angle(np.array([1.001]))[0]:.3f} deg at 1.001 r_s and {climb_angle(np.array([1.01]))[0]:.2f} deg at 1.01 r_s")
    for d in (3.0, 10.0, 50.0):
        _, a = bubble_curve(d)
        print(f"N8: a bubble born {d:.0f} radii away shows {a[len(a) // 2]:.2f} deg halfway through its visible life and "
              f"{a[-1]:.2f} deg when it hits (R0/d is {np.degrees(1 / d):.2f} deg): it does not loom")
    print("one-question test (opened fast then slowed / grew steadily / crept then rushed):")
    for hit in (0.7, 0.5):
        print(f"  if witnesses pick the right answer {100 * hit:.0f} % of the time, about {reports_needed(hit)} reports give a Bayes factor of 30")
    quick_failures()

    fig, axes = plt.subplots(1, 2, figsize=(13, 5.6), gridspec_kw={"width_ratios": [1.25, 1]})
    ax = axes[0]
    show = {"N7 merging drops": "#00b894", "N5 sight coming back": "#8a8a8a", "N4 climb out of a well": "#f47230",
            "N1 one front, many maps (= S8)": "#257de0", "N3 throat with a wind": "#6a4ce2"}
    for name, col in show.items():
        p, a = windowed(*C[name])
        ax.plot(100 * p, a, color=col, lw=2.2, label=name)
    ax.axhline(A_END / 2, color="#c2c2c2", lw=1, ls="--")
    ax.text(95, A_END / 2 - 3.4, "half its final size", fontsize=8, color="#666666", ha="right")
    for x, y, tilt, text in ((14, 76, 0, "N7 merging drops"), (7, 47, 0, "N4 climb out of a well"),
                             (55, 42.5, 34.5, "N5 sight coming back"), (52, 15.5, 0, "N1 one front, many maps"),
                             (52, 2.4, 0, "N3 throat with a wind")):
        ax.text(x, y, text, fontsize=9, color="#191919", rotation=tilt, rotation_mode="anchor")
    ax.set(xlabel="share of the episode gone (%)", ylabel="radius of the light (degrees)",
           title="Same start, same finish, different growth", xlim=(0, 100), ylim=(0, 82))
    ax2 = axes[1]
    y = np.arange(len(order))
    ax2.hlines(y, 0, [100 * share[n] for n in order], color="#e7e7e7", lw=2)
    ax2.scatter([100 * share[n] for n in order], y, s=60, zorder=3,
                color=[show.get(n, "#666666") for n in order])
    for k, n in enumerate(order):
        ax2.text(100 * share[n] + 3, k, f"{100 * share[n]:.0f} %", va="center", fontsize=8)
    ax2.set_yticks(y, order, fontsize=8)
    ax2.set(xlabel="share of the episode gone at half size (%)", xlim=(0, 114), title="When does the rush come?")
    for a in axes:
        a.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
