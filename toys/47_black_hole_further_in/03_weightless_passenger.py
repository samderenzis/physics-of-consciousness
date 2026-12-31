"""Level 3 - what the fall takes first: the sense of down, then the power to choose.
Status: [Proposed here] (labels as in the README's label table).

Two features of ordinary self-experience, worked backwards into physics:
  * a sense of where "down" is needs a pull on the inner ear. A faller has none.
    The only pull left is the tide, k d for an inner ear a distance d from the
    body's centre of mass, and people first notice about 0.077 m/s^2 sideways
    (mean of 28 adults, 0.1 Hz sled; range 0.03 to 0.23).
  * a sense of doing needs actions that change what happens next. Inside, the
    only outcome still open is how long is left. A rocket of acceleration a
    changes the conserved energy per mass e at the rate |de/dr| = a / c^2
    (Lewis & Kwan 2007), so over the whole interior it can change it by at most
        A = a r_s / c^2 = 2 G M a / c^4,
    here called the authority: below 1 the best policy cannot be reached.
    Proper time left: tau = int dr / sqrt(e^2 - f), f = 1 - r_s / r.
Printed: how long "down" is missing, the life an ideal pilot can add, the
mass at which a body-tolerable thrust would matter, and what a horizon-based
theory of mind would have to say about anyone standing on Earth.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, np, plt, quick_flag, savefig  # noqa: E402
from scipy.integrate import quad  # noqa: E402

M_SUN, G0, LY = 1.98847e30, 9.80665, 9.4607e15
HOLES = {"Sgr A*": 4.3e6, "M87*": 6.5e9, "TON 618": 4e10, "largest claimed, 1e11": 1e11}
A_EAR, EAR_ARM = 0.077, 0.7           # m/s^2 (Table 1 of the sled study); m, inner ear to centre of mass
PARABOLA = (20.0, 25.0)               # s of weightlessness in one flight parabola
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"


def ear_pull(tau):
    """Tidal pull on the inner ear with tau seconds left: k d with k = 4 / (9 tau^2)."""
    return 4 / (9 * tau ** 2) * EAR_ARM


def time_when_down_returns(threshold):
    return 2 / 3 * np.sqrt(EAR_ARM / threshold)


def life(authority):
    """Time left at the horizon, in r_s / c, burning toward e = 0 and then coasting."""
    def rate(x):
        e = max(0.0, 1 - authority * (1 - x))
        return 1 / np.sqrt(e * e - (1 - 1 / x))
    stop = max(0.0, 1 - 1 / authority) if authority > 0 else 0.0
    a = quad(rate, 0, stop, limit=300)[0] if stop > 0 else 0.0
    return a + quad(rate, stop, 1, limit=300)[0]


def main(quick=False):
    t_down = time_when_down_returns(A_EAR)
    lo, hi = time_when_down_returns(0.23), time_when_down_returns(0.03)
    print(f"No 'down' until the tide pulls the inner ear at {A_EAR} m/s^2: that is {t_down:.1f} s before the end"
          f" ({lo:.1f} to {hi:.1f} s over the range of people), at any hole.")
    for name, m in HOLES.items():
        tin = 2 / 3 * 2 * G * m * M_SUN / C ** 3
        print(f"  {name:22s} inside for {tin:10.4g} s, weightless for all but the last {t_down:.1f} s"
              f" ({(tin - t_down) / np.mean(PARABOLA):.3g} flight parabolas)")
    m_min = C ** 3 / (2 * G * np.sqrt(A_EAR / EAR_ARM)) / M_SUN
    print(f"  below {m_min:.2g} Msun the tide is already noticeable at the horizon")
    print("  So a hole does nothing to the bodily self that a parabolic flight does not already do,")
    print("  and that is the test: any change in felt location must appear in flight too.")

    print("\nThe passenger: how much of what is left can be chosen")
    print(f"  no thrust {life(0):.4f} r_s/c, ideal pilot {np.pi / 2:.4f} r_s/c, a factor {np.pi / 2 / life(0):.3f}")
    for name, m in HOLES.items():
        rs = 2 * G * m * M_SUN / C ** 2
        A = G0 * rs / C ** 2
        extra = (life(A) - life(0)) * rs / C
        print(f"  {name:22s} 1 g for the whole fall: authority {A:.2e}, adds {extra:.3g} s to {life(0) * rs / C:.4g} s"
              f" ({life(A) / life(0) - 1:.1e} of it)")
    M1 = C ** 4 / (2 * G * G0) / M_SUN
    print(f"  authority reaches 1 at 1 g only for {M1:.2g} Msun, {M1 / 1e11:.0f} times the largest hole claimed")
    print("  Perception is intact for the whole fall and choice is not: awareness outlives agency.")

    d = C ** 2 / G0 / LY
    print("\nThe standing-still test for any theory that gives the horizon itself a mental effect")
    print(f"  a horizon belongs to the watcher's motion: anyone kept accelerating at 1 g has one {d:.2f} light-years behind,")
    print(f"  at 46 g it is {d / 46:.3f} light-years. Nothing mental happens to pilots beyond blood flow, so a theory")
    print("  that says a horizon divides minds has to say it only divides what each can learn of the other.")

    fig, ax = plt.subplots(1, 3, figsize=(16.2, 4.6))
    a = ax[0]
    tau = np.logspace(5, -1.3, 300)
    a.loglog(tau, ear_pull(tau), color=BLUE, lw=2)
    a.axhspan(0.03, 0.23, color="0.9", lw=0)
    a.axhline(A_EAR, color="k", lw=1, ls="--")
    a.text(8e4, 0.27, "people begin to notice a pull", fontsize=8, va="bottom")
    a.axvspan(PARABOLA[1], PARABOLA[0], color=ORANGE, alpha=0.6, lw=0)
    a.text(PARABOLA[1] * 1.3, 1e-9, "one flight\nparabola", fontsize=8, ha="right", va="center")
    a.plot([t_down], [A_EAR], "o", color=BLUE, ms=8)
    a.annotate(f"'down' comes back\n{t_down:.1f} s from the end", (t_down, A_EAR), (0.9, 3e-5), fontsize=8,
               arrowprops=dict(arrowstyle="-", lw=0.6))
    a.invert_xaxis()
    a.set(xlabel="seconds left (any hole)", ylabel="pull on the inner ear (m/s²)", title="No sense of down until the last seconds")
    b = ax[1]
    As = np.logspace(-4, 2, 25 if quick else 90)
    b.semilogx(As, [life(x) for x in As], color=BLUE, lw=2)
    b.axhline(np.pi / 2, color="k", lw=1, ls="--")
    b.text(1.2e-4, np.pi / 2 - 0.02, "longest anyone can last", fontsize=8, va="top")
    for (name, m), dy in zip(HOLES.items(), (0, 0.12, 0.04, 0.12)):
        A = G0 * 2 * G * m * M_SUN / C ** 4
        if A > 1e-4:
            b.plot([A], [life(A)], "o", color=ORANGE, ms=8)
            b.annotate(name, (A, life(A)), (A * 0.8, life(A) + 0.07 + dy), fontsize=8, ha="center",
                       arrowprops=dict(arrowstyle="-", lw=0.6))
    b.set(xlabel="authority of a steady 1 g push (2GMa / c⁴)", ylabel="life left at the horizon (r_s / c)",
          title="Real holes leave no room to choose", ylim=(0.6, 1.65))
    d_ = ax[2]
    x = np.linspace(1e-4, 1, 400)
    for A, lab, col in ((0.0, "drift", AQUA), (0.032, "1 g at the largest hole claimed", ORANGE), (4.0, "enough push: slow, then let go", BLUE)):
        e = np.maximum(0, 1 - A * (1 - x))
        dt = 1 / np.sqrt(e * e - (1 - 1 / x))
        t_left = np.concatenate([[0], np.cumsum((dt[1:] + dt[:-1]) / 2 * np.diff(x))])
        d_.plot(t_left[-1] - t_left, x, color=col, lw=2, label=lab, ls="--" if A == 0.032 else "-")
    d_.set(xlabel="time since crossing (r_s / c, own clock)", ylabel="distance from the centre (r_s)",
           title="Three pilots, one ending")
    d_.legend(fontsize=8, frameon=False)
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
