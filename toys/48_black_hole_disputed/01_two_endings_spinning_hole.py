"""Level 1 - two endings inside a spinning hole, and how much future you would see.
Status: [Proposed here] (labels as in the README's label table).

Real holes spin, and a spinning hole has an inner horizon. It is often said that
a faller there sees the whole future of the outside universe go by. Textbook
Kerr paths in the equatorial plane (G = c = M = 1, fall from rest far away, E = 1,
angular momentum L) say that this depends on aim:
    P = r^2 + a^2 - a L,   Delta = r^2 - 2 r + a^2,   R = P^2 - Delta (r^2 + (L - a)^2),
    r^2 dr/dtau = -sqrt R,
    dv/dr = sqrt(N)/Delta - [ (r^2+a^2) P/Delta + a (L-a) ] / sqrt R,   N = (r^2+a^2)^2 - a^2 Delta,
where v labels the light sent in from far away with no angular momentum, so v is
the outside news clock. At the inner horizon r_-, where Delta = 0, v stays
finite if P > 0 and runs to infinity if P < 0, that is if
    L > L_c = (r_-^2 + a^2) / a.
In the second case v grows only as the logarithm of the time left,
    v ~ (1/k) ln(1/tau),   k = (r_+ - r_-) / (2 (r_-^2 + a^2)),
so a mind that needs a moment to see sees a finite stretch of future, not all
of it, and the same speed-up raises the energy of the light that carries it.
Nothing falling back on the hole is included: classical and quantum effects
both make the inner horizon violent, and which wins is unsettled.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, np, plt, quick_flag, savefig  # noqa: E402

M_SUN, DAY = 1.98847e30, 86400.0
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"


def radii(a):
    s = np.sqrt(1 - a * a)
    return 1 + s, 1 - s


def critical_L(a):
    _, rm = radii(a)
    return (rm ** 2 + a * a) / a


def capture_range(a):
    """Angular momenta of equatorial falls from rest that end in the hole."""
    return -2 * (1 + np.sqrt(1 + a)), 2 * (1 + np.sqrt(1 - a))


def fall(a, L, n):
    """Own time left and outside news time received since crossing, down to the inner horizon."""
    rp, rm = radii(a)
    s = np.logspace(-50, 0, n)                     # fraction of the way back up from r_-
    r = rm + (rp - rm) * s * (1 - 1e-9)
    gap = (rp - rm) * s * (1 - 1e-9)               # r - r_- without cancellation
    Delta = -gap * (rp - rm - gap)
    P = r * r + a * a - a * L
    K = r * r + (L - a) ** 2
    sR = np.sqrt(P * P - Delta * K)
    A, N = r * r + a * a, (r * r + a * a) ** 2 - a * a * Delta
    X = np.sqrt(N) * sR
    # (X - A P)/Delta, written without cancellation where P > 0
    with np.errstate(divide="ignore", invalid="ignore"):
        ratio = np.where(P > 0, (-(A * A * K + a * a * P * P) + Delta * a * a * K) / (X + A * abs(P)), (X - A * P) / Delta)
    dv = (ratio - a * (L - a)) / sR                # dv/dr, negative: news keeps arriving on the way in
    dtau = r * r / sR
    mid = lambda y: (y[1:] + y[:-1]) / 2 * np.diff(gap)  # noqa: E731
    tau_left = np.concatenate([[0.0], np.cumsum(mid(dtau))]) + dtau[0] * gap[0]
    v = np.concatenate([np.cumsum((-mid(dv))[::-1])[::-1], [0.0]])
    assert np.all(dv[1:-1] < 0)
    return tau_left, v, -dv / dtau


def main(quick=False):
    n = 4000 if quick else 20000
    a = 0.9
    unit = G * 6.5e9 * M_SUN / C ** 3
    rp, rm = radii(a)
    lo, hi = capture_range(a)
    Lc = critical_L(a)
    print(f"spin a = {a}: inner horizon at {rm:.3f} GM/c^2; falls captured for L from {lo:.2f} to {hi:.2f};"
          f" the future-seeing branch needs L above {Lc:.3f}")
    print(f"  share of equatorial aims that reach it: {(hi - Lc) / (hi - lo):.1%}")
    for s in (0.3, 0.5, 0.7, 0.9, 0.99):
        l0, h0 = capture_range(s)
        print(f"  spin {s:4.2f}: {max(0, h0 - critical_L(s)) / (h0 - l0):6.1%}")
    k = (rp - rm) / (2 * (rm ** 2 + a * a))
    print(f"  inner-horizon rate k = {k:.4f} c^3/GM; 1/k = {unit / k / 3600:.1f} hours at the mass of M87*")
    curves = {}
    for name, L in (("straight in, L = 0", 0.0), ("swept along with the spin, L = 2", 2.0)):
        t, v, rate = fall(a, L, n)
        curves[name] = (t * unit, v * unit, rate)
        print(f"\n  {name}: {t[-1] * unit / 3600:.2f} hours between the horizons (M87* mass, illustrative spin)")
        for d, lab in ((0.3, "one conscious moment"), (1e-3, "one synapse"), (5.39e-44, "one Planck time")):
            seen = np.interp(np.log(d), np.log(t * unit), v * unit)
            print(f"    outside news received by {lab:20s} before the inner horizon: {seen / DAY:8.2f} days")
    t, v, rate = curves["swept along with the spin, L = 2"]
    fever = 310 / 2.725
    i = np.argmin(abs(np.log(rate) - np.log(fever)))
    print(f"\n  the microwave background reaches body heat, {fever:.0f} times faster news, {t[i]:.0f} s before the inner horizon,")
    print(f"  after {v[i] / DAY:.1f} days of outside news; at one conscious moment left the factor is {np.interp(np.log(0.3), np.log(t), rate):.1e}")
    print("  So the light that carries the future arrives as heat before it arrives as a view, and")
    print("  'the whole future of the universe' is days to months of it, even at a Planck time from the end.")

    fig, ax = plt.subplots(1, 2, figsize=(12.6, 4.6))
    A = ax[0]
    for (name, (tt, vv, _)), col in zip(curves.items(), (ORANGE, BLUE)):
        m = tt > 1e-3
        A.semilogx(tt[m], vv[m] / DAY, color=col, lw=2, label=name)
    A.axvline(0.3, color="k", lw=1, ls="--")
    A.text(0.33, 0.3, "one moment left ", fontsize=8, ha="right")
    A.axvline(t[i], color="0.5", lw=1, ls=":")
    A.text(t[i] * 1.15, 11.0, "sky glow reaches\nbody heat ", fontsize=8, ha="right", va="top")
    A.invert_xaxis()
    A.set(xlabel="own seconds left before the inner horizon", ylabel="outside days seen since crossing",
          title="The future arrives as days, not as forever")
    A.legend(fontsize=8, frameon=False, loc="upper left")
    B = ax[1]
    ss = np.linspace(0.1, 0.999, 200)
    share = np.array([max(0, capture_range(s)[1] - critical_L(s)) / (capture_range(s)[1] - capture_range(s)[0]) for s in ss])
    B.plot(ss, 100 * share, color=BLUE, lw=2)
    B.set(xlabel="spin of the hole (1 = fastest possible)", ylabel="share of aims reaching the future branch (%)",
          title="Which ending you get depends on aim", ylim=(0, None), xlim=(0, 1))
    B.plot([0.9], [100 * (hi - Lc) / (hi - lo)], "o", color=ORANGE, ms=8)
    B.annotate("the example at left", (0.9, 100 * (hi - Lc) / (hi - lo)), (0.6, 9), fontsize=8,
               arrowprops=dict(arrowstyle="-", lw=0.6))
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
