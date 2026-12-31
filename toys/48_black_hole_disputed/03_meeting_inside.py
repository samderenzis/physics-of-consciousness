"""Level 3 - the meeting inside: two minds, two far-apart holes, one interior.
Status: [Speculative] (labels as in the README's label table).

If entangled holes share an interior (ER = EPR, Maldacena & Susskind 2013), two
people light-years apart can each fall into their own hole and meet, and neither
can ever tell anyone outside. Their paper says they must jump early enough.
Computed here in the exact two-sided Schwarzschild solution: both are released
from rest at the same r_0 on the symmetric slice (r_s = c = 1). In Kruskal
coordinates the end is U V = 1 and light runs along constant U or V. The first
word sent on release arrives before the end only if V_end < 1 / X_0, with
    X_0 = sqrt(r_0 - 1) exp(r_0 / 2).
Printed: how long they can hear each other, how many exchanges fit, and how
close to the horizon both have to start. This is general relativity for that
solution; that ordinary entangled matter makes one is the speculation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, np, plt, quick_flag, savefig  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

M_SUN = 1.98847e30
HOLES = {"Sgr A*": 4.3e6, "M87*": 6.5e9, "TON 618": 4e10}
BLUE, ORANGE = "#257de0", "#f47230"


def path(r0, n=6001):
    """Own time, U and V of the right-hand faller released from rest at r0 (r_s = 1)."""
    eta = np.linspace(0, np.pi, n)[:-1]
    eta = np.concatenate([eta, np.pi - np.logspace(np.log10(np.pi / n), -7, 200)[1:]])
    r = r0 / 2 * (1 + np.cos(eta))
    tau = r0 ** 1.5 / 2 * (eta + np.sin(eta))
    q = np.sqrt(r0 - 1)
    half = np.tan(eta / 2)
    smooth = q * (eta + r0 / 2 * (eta + np.sin(eta)))       # t = smooth + ln|(q + half)/(q - half)|
    # V = sqrt|r-1| e^{(r+t)/2}; |r-1| = |q^2 - half^2| / (1 + half^2), so the horizon cancels exactly
    V = np.exp((r + smooth) / 2) * (q + half) / np.sqrt(1 + half ** 2)
    U = -np.exp((r - smooth) / 2) * (q - half) / np.sqrt(1 + half ** 2)
    return tau, U, V, r


def exchanges(r0):
    """Own times at which each hears the other's release word, then replies in turn."""
    tau, U, V, _ = path(r0)
    hear = lambda t_sent: np.interp(np.interp(t_sent, tau, V), U, tau, right=np.nan)  # noqa: E731
    times, t = [], 0.0
    for _ in range(200):
        t = hear(t)
        if not np.isfinite(t) or t >= tau[-1] * (1 - 1e-6):
            break
        times.append(t)
        if len(times) > 1 and times[-1] - times[-2] < 1e-6:
            break
    return times, tau[-1]


def margin(r0):
    _, _, V, _ = path(r0)
    return 1 / V[-1] - np.sqrt(r0 - 1) * np.exp(r0 / 2)


def main(quick=False):
    n = 20 if quick else 80
    r_c = brentq(margin, 1 + 1e-6, 1.27)
    print(f"They can meet only if both let go within {r_c - 1:.4f} r_s of the horizon at matching moments (r_0 < {r_c:.4f} r_s)")
    for name, m in HOLES.items():
        rs = 2 * G * m * M_SUN / C ** 2
        print(f"  {name:8s} that is {(r_c - 1) * rs / 1e3:.3g} km above it")
    for r0 in (1.0001, 1.01, 1.03):
        e, end = exchanges(r0)
        first = e[0] if e else np.nan
        word = "  ".join(f"{name} {(end - first) * 2 * G * m * M_SUN / C ** 3:.3g} s" for name, m in HOLES.items())
        print(f"  released at {r0:.4f} r_s: first word heard after {first:.3f} r_s/c of {end:.3f}; {len(e)} messages pass"
              f" before the end; time in earshot {word}")
    r0s = 1 + np.logspace(-5, np.log10(r_c - 1) - 1e-3, n)
    ear = []
    for x in r0s:
        e, end = exchanges(x)
        ear.append(end - e[0] if e else 0.0)
    print("  Nothing said inside can reach either outside, so F1 and F2 are untouched: contact with no witness.")
    print("  Ordinary holes are not entangled pairs; making one would need every quantum of one hole's radiation.")

    fig, ax = plt.subplots(1, 2, figsize=(12.6, 5))
    a = ax[0]
    s = np.linspace(-1.35, 1.35, 300)
    a.plot(s, np.sqrt(1 + s ** 2), color="k", lw=2)
    a.plot([-1.7, 1.7], [-1.7, 1.7], color="0.6", lw=1, ls="--")
    a.plot([-1.7, 1.7], [1.7, -1.7], color="0.6", lw=1, ls="--")
    r0 = 1.03
    tau, U, V, _ = path(r0)
    T, X = (U + V) / 2, (V - U) / 2
    a.plot(X, T, color=BLUE, lw=2.5)
    a.plot(-X, T, color=ORANGE, lw=2.5)
    ev, _ = exchanges(r0)
    t_prev, side = 0.0, 1
    for t in ev:
        x0, y0 = np.interp(t_prev, tau, X) * side, np.interp(t_prev, tau, T)
        x1, y1 = np.interp(t, tau, X) * -side, np.interp(t, tau, T)
        a.annotate("", (x1, y1), (x0, y0), arrowprops=dict(arrowstyle="->", lw=1.2, color="k"))
        t_prev, side = t, -side
    a.text(0, 1.12, "the end", ha="center", fontsize=9)
    a.text(1.25, 0.1, "one outside\n(one galaxy)", ha="center", fontsize=8)
    a.text(-1.25, 0.1, "the other outside\n(another galaxy)", ha="center", fontsize=8)
    a.set(xlim=(-1.6, 1.6), ylim=(-0.25, 1.5), xticks=[], yticks=[], title="Two falls, one interior, messages passing")
    b = ax[1]
    b.semilogx(r0s - 1, ear, color=BLUE, lw=2)
    b.axvline(r_c - 1, color="k", lw=1, ls="--")
    b.text((r_c - 1) * 1.12, 1.5, "too far\nout to\nmeet", fontsize=8, ha="left", va="top")
    b.set_xlim(7e-6, 0.4)
    b.set(xlabel="how far above the horizon both let go (r_s)", ylabel="time in earshot (r_s / c)",
          title="How long they could talk", ylim=(0, None))
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    a.spines[["left", "bottom"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
