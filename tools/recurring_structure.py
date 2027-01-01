"""Recurring structure 1: one threshold, seven models.

Seven models in this study switch from "off" to "on" at a threshold:

  * section 4   Kuramoto synchrony: order parameter r against coupling K
  * section 5   workspace ignition: activity x against input I
  * section 7   Ising order (mean field): magnetisation m against temperature T
  * section 14  Swift-Hohenberg stripes: pattern amplitude A against excitation r
  * section 15  tunnel throat (postulate P2): radius b against coupling kappa
  * section 26  local recurrent loop: settling time against loop gain w
  * section 29  form constants: pattern amplitude A against cortical gain g

Each section wrote its own equation. This script puts them on one axis,
mu = signed distance from the threshold, and measures three numbers that
classify a threshold:

  a      order parameter ~ mu^a just past the threshold
  z      time to settle (or to switch) ~ mu^-z  (critical slowing down)
  H      hysteresis width: switch-on point minus switch-off point

A continuous (supercritical) transition gives a = 1/2, z = 1, H = 0.
A discontinuous (saddle-node) transition gives a jump, z = 1/2 and H > 0.
Two more readings are possible, and `other_readings` works them out. A
subcritical onset jumps and has H > 0 like a fold, but slows with z = 1 on the
way in and z = 1/2 on the way back. And a continuous switch that is swept at a
finite speed shows a width too, which shrinks as the sweep slows.
The result shows six sections sharing the first class and the workspace
in the second, which is the disagreement the synthesis page turns into a
test under "Recurring unexplained structure". H is measured for section 5 only;
the other six switch on and off at the same point, so H = 0 is a property of
the equation and is entered by hand.

Run from the repository root:

    python tools/recurring_structure.py           # prints the table, writes the figure
    python tools/recurring_structure.py --quick   # smaller runs, no figure (tests)
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "toys"))
from _common import np, plt, FIG_DIR  # noqa: E402


def fit_exponent(x, y):
    """Slope of log y against log x."""
    x, y = np.asarray(x, float), np.asarray(y, float)
    ok = (x > 0) & (y > 0)
    return float(np.polyfit(np.log(x[ok]), np.log(y[ok]), 1)[0])


# ---------- section 4: Kuramoto ----------
# Infinite-N theory for the Gaussian frequency spread of section 4 (sigma = 1):
# the steady order parameter from Kuramoto's self-consistency condition, and the
# growth rate of the incoherent state from the Strogatz-Mirollo eigenvalue
# condition. A finite simulation near the threshold is dominated by sampling
# noise and very long transients, which is itself the slowing down measured here.
PHI = np.linspace(-np.pi / 2, np.pi / 2, 40001)


def g(w):
    return np.exp(-w**2 / 2) / np.sqrt(2 * np.pi)


def _bisect(f, lo, hi, n=200):
    for _ in range(n):
        mid = 0.5 * (lo + hi)
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return 0.5 * (lo + hi)


def kuramoto(K):
    """(steady r, growth rate lambda of the incoherent state) at coupling K > K_c."""
    sc = lambda r: K * np.trapezoid(np.cos(PHI)**2 * g(K * r * np.sin(PHI)), PHI) - 1
    r = _bisect(sc, 1e-12, 1.0)
    ev = lambda lam: 0.5 * K * np.trapezoid(g(lam * np.tan(PHI)), PHI) - 1
    lam = _bisect(ev, 1e-12, 10.0)
    return float(r), float(lam)


K_C = 2 * np.sqrt(2 * np.pi) / np.pi            # 1.5958 for sigma = 1 (section 4)


# ---------- section 14: Swift-Hohenberg ----------
def swift_hohenberg(r, L=64 * np.pi, n=512, dt=0.05, t_max=None, u0=1e-3):
    """1D Swift-Hohenberg, q0 = 1, pseudo-spectral semi-implicit.

    Returns (steady amplitude = max |u|, time to reach half of it).
    """
    t_max = t_max or 12.0 / r
    x = np.linspace(0, L, n, endpoint=False)
    k = 2 * np.pi * np.fft.rfftfreq(n, d=L / n)
    lin = r - (1 - k**2) ** 2
    u = u0 * np.cos(x)
    steps = int(t_max / dt)
    amp = np.empty(steps)
    for s in range(steps):
        nl = np.fft.rfft(-u**3)
        uh = (np.fft.rfft(u) + dt * nl) / (1 - dt * lin)
        u = np.fft.irfft(uh, n)
        amp[s] = np.abs(u).max()
    a_ss = amp[-steps // 10:].mean()
    hit = np.nonzero(amp >= 0.5 * a_ss)[0]
    return float(a_ss), float(hit[0] * dt) if len(hit) else np.nan


# ---------- section 7: Ising, mean field ----------
def ising_mf(t):
    """Magnetisation m = tanh(m / t), t = T/Tc, by fixed-point iteration from m = 1."""
    m = 1.0
    for _ in range(20000):
        m_new = np.tanh(m / t)
        if abs(m_new - m) < 1e-14:
            break
        m = m_new
    return float(m)


# ---------- section 15: throat postulate ----------
def throat(kappa, b0=1.0, kappa_c=0.6):
    return float(b0 * np.sqrt(max(0.0, 1 - kappa / kappa_c)))


# ---------- section 5: workspace ignition ----------
W, THETA, TEMP, TAU = 1.0, 0.5, 0.08, 0.020    # section 5 values; tau in s


def S(z):
    return 1 / (1 + np.exp(-z / TEMP))


def gnw_sweep(I_values, x0):
    """Quasi-static sweep: follow the stable fixed point from x0."""
    out, x = [], x0
    for I in I_values:
        for _ in range(4000):
            x += 0.05 * (-x + S(W * x + I - THETA))
        out.append(x)
    return np.array(out)


def gnw_switch_points():
    up = np.linspace(-0.4, 0.4, 1601)
    xu = gnw_sweep(up, 0.0)
    xd = gnw_sweep(up[::-1], 1.0)[::-1]
    on = up[np.argmax(xu > 0.5)]
    off = up[::-1][np.argmax(xd[::-1] < 0.5)]
    return float(on), float(off), up, xu, xd


def gnw_ignition_time(I, dt=1e-5, t_max=5.0):
    """Seconds from rest until x crosses 0.5 at input I (just above the switch-on point)."""
    x, t = 0.0, 0.0
    while x < 0.5 and t < t_max:
        x += dt / TAU * (-x + S(W * x + I - THETA))
        t += dt
    return t


def form_constant(r, dt=0.01, a0=1e-3):
    """Section 29: dA/dt = r A - (3/2) A^3 from A = a0; steady amplitude and time to reach 90 %.

    a0 was accepted as `tol` and never read until Dec 2026, which mattered: the
    time, and so the fitted z below, is set by where the amplitude starts.
    """
    a_inf = np.sqrt(2 * r / 3)
    a, t = a0, 0.0
    while a < 0.9 * a_inf:
        a += dt * (r * a - 1.5 * a**3)
        t += dt
    return a_inf, t


def form_constant_exact(r, a0=1e-3):
    """The same time in closed form: u = A^2 obeys du/dt = 2 r u - 3 u^2, so

        t = (1 / 2r) * ln[ (2r / (3 a0^2) - 1) / (1 / 0.81 - 1) ].

    The 1/r sets the scaling; the logarithm is why a power-law fit returns less
    than 1, by 1 / (ln r + C) with C = ln[2 / (3 a0^2 (1/0.81 - 1))].
    """
    return np.log((2 * r / 3 / a0**2 - 1) / (1 / 0.81 - 1)) / (2 * r)


def local_loop(w, tau=0.02, dt=1e-4):
    """Section 26: tau dr/dt = -r + w r + s with s = 1; time to reach 90 % of 1/(1 - w)."""
    r_inf, r, t = 1 / (1 - w), 0.0, 0.0
    while r < 0.9 * r_inf:
        r += dt / tau * (-r + w * r + 1)
        t += dt
    return r_inf, t


def subcritical():
    """dx/dt = mu x + x^3 - x^5: off loses its hold at mu = 0, on lasts down to mu = -1/4.

    Returns z going in, z coming back, the jump and the width, from the rates at the still points.
    """
    d = np.array([1e-4, 2e-4, 4e-4, 8e-4])
    going_in = 1 / d                                    # at x = 0 the rate is mu itself
    mu = -0.25 + d
    x2 = (1 + np.sqrt(1 + 4 * mu)) / 2                  # the lit state, x squared
    coming_back = -1 / (mu + 3 * x2 - 5 * x2**2)
    return -fit_exponent(d, going_in), -fit_exponent(d, coming_back), 1.0, 0.25


def swept_width(span, runs=40, dt=0.05, noise=1e-3, mark=0.3):
    """Apparent hysteresis of a continuous switch, dx/dt = mu x - x^3, when mu goes from -1 to 1 and back
    in `span` settling times each way. The true width is nought."""
    gen = np.random.default_rng(3)
    at = []
    for way in (1, -1):
        mu = np.linspace(-1, 1, int(span / dt))[::way]
        x = np.full(runs, 1e-3 if way > 0 else 1.0)
        hit = np.full(runs, np.nan)
        for m in mu:
            x = x + dt * (m * x - x**3) + noise * np.sqrt(dt) * gen.normal(size=runs)
            new = np.isnan(hit) & ((np.abs(x) > mark) if way > 0 else (np.abs(x) < mark))
            hit[new] = m
        at.append(np.nanmedian(hit))
    return float(at[0] - at[1])


def branching_onset():
    """Onset exponent of a branching process, and of the giant piece of a random graph: both solve
    s = 1 - exp(-(1 + mu) s), with s the chance of never dying out, or the share in the giant piece."""
    mu = np.array([0.001, 0.002, 0.004, 0.008])
    return fit_exponent(mu, [_bisect(lambda s, m=m: s - 1 + np.exp(-(1 + m) * s), 1e-6, 1.0) for m in mu])


def other_readings(quick=False):
    """What a fold and a continuous switch can be mistaken for."""
    z_in, z_back, jump, width = subcritical()
    spans = (100, 500) if quick else (100, 500, 2000)
    swept = {s: swept_width(s) for s in spans}
    out = ["Two readings besides the fold and the continuous switch:",
           f"  a subcritical onset: jump {jump:.0f}, width {width:.2f}, z {z_in:.2f} going in and {z_back:.2f} coming back",
           "  a continuous switch swept in both directions, true width 0: "
           + ", ".join(f"{w:.2f} when a sweep lasts {s:,} settling times" for s, w in swept.items()),
           f"Percolation in a random graph and a branching process start as mu^{branching_onset():.2f}, not as a square root"]
    return "\n".join(out)


def run(quick=False):
    res = {}
    # Kuramoto: time scale is the e-folding time 1/lambda of the growing synchrony
    mu = np.array([0.001, 0.002, 0.004, 0.008, 0.016])
    kur = [kuramoto(K_C * (1 + m)) for m in mu]
    res["4 Kuramoto"] = dict(beta=fit_exponent(mu, [a for a, _ in kur]),
                             z=-fit_exponent(mu, [1 / b for _, b in kur]), H=0.0,
                             mu=mu, op=[a for a, _ in kur], t=[1 / b for _, b in kur])
    far = kuramoto(K_C * 1.08)[0], kuramoto(K_C * 1.4)[0]
    res["4 Kuramoto"]["far_beta"] = fit_exponent([0.08, 0.4], far)
    # Swift-Hohenberg
    rr = np.array([0.02, 0.04, 0.08, 0.16, 0.32])
    sh = [swift_hohenberg(r, n=256 if quick else 512) for r in rr]
    res["14 Swift-Hohenberg"] = dict(beta=fit_exponent(rr, [a for a, _ in sh]),
                                     z=-fit_exponent(rr, [b for _, b in sh]), H=0.0,
                                     mu=rr, op=[a for a, _ in sh], t=[b for _, b in sh])
    # Ising mean field (equilibrium: beta only; z = 1 is the mean-field value, not measured)
    eps = np.array([0.005, 0.01, 0.02, 0.04, 0.08])
    res["7 Ising (mean field)"] = dict(beta=fit_exponent(eps, [ising_mf(1 - e) for e in eps]),
                                       z=np.nan, H=0.0, mu=eps, op=[ising_mf(1 - e) for e in eps])
    # Throat postulate
    dk = np.array([0.005, 0.01, 0.02, 0.04, 0.08])
    res["15 throat (P2)"] = dict(beta=fit_exponent(dk, [throat(0.6 * (1 - d)) for d in dk]),
                                 z=np.nan, H=0.0, mu=dk, op=[throat(0.6 * (1 - d)) for d in dk])
    # Section 29 form constants (continuous class by construction of the normal form)
    rf = np.array([0.01, 0.02, 0.04, 0.08, 0.16])
    fc = [form_constant(r) for r in rf]
    res["29 form constants"] = dict(beta=fit_exponent(rf, [a for a, _ in fc]),
                                    z=-fit_exponent(rf, [t for _, t in fc]), H=0.0,
                                    mu=rf, op=[a for a, _ in fc], t=[t for _, t in fc])
    # Section 26 local loop: linear, so no order parameter exponent; gain diverges as 1/mu
    mw = np.array([0.02, 0.04, 0.08, 0.16, 0.32])
    ll = [local_loop(1 - m) for m in mw]
    res["26 local loop"] = dict(beta=np.nan, z=-fit_exponent(mw, [t for _, t in ll]), H=0.0,
                                mu=mw, op=[g for g, _ in ll], t=[t for _, t in ll],
                                gain=-fit_exponent(mw, [g for g, _ in ll]))
    # Workspace: fold points from dI/dx = 0 on I(x) = theta - w x + T ln(x / (1 - x))
    on, off, up, xu, xd = gnw_switch_points()
    x_f = (1 - np.sqrt(1 - 4 * TEMP / W)) / 2
    I_on = THETA - W * x_f + TEMP * np.log(x_f / (1 - x_f))
    dI = np.array([2e-5, 4e-5, 8e-5, 1.6e-4, 3.2e-4])
    times = [gnw_ignition_time(I_on + d, dt=2e-5) for d in dI]
    res["5 workspace"] = dict(beta=0.0, z=-fit_exponent(dI, times), H=2 * I_on,
                              mu=dI, op=times, t=times, on=I_on, off=-I_on, sweep=(up, xu, xd),
                              sweep_on=on, sweep_off=off)
    return res


def start_amplitude_note(quick=False):
    """Why sections 14 and 29 both read z = 0.91, and what it would take to read 1."""
    rf = np.array([0.01, 0.02, 0.04, 0.08, 0.16])
    rr = np.array([0.02, 0.04, 0.08, 0.16, 0.32])
    out = ["Start amplitude, which both models fix at 1e-3 and neither measures:",
           f"{'A(0)':>8s} {'29 z':>7s} {'29 z exact':>11s} {'14 z':>7s}"]
    for a0 in (1e-2, 1e-3, 1e-4, 1e-5):
        z29 = -fit_exponent(rf, [form_constant(r, a0=a0)[1] for r in rf])
        z29x = -fit_exponent(rf, [form_constant_exact(r, a0) for r in rf])
        z14 = ("      -" if quick else
               f"{-fit_exponent(rr, [b for _, b in [swift_hohenberg(r, u0=a0) for r in rr]]):7.3f}")
        out.append(f"{a0:8.0e} {z29:7.3f} {z29x:11.3f} {z14}")
    out.append("So the 0.91 that sections 14 and 29 report is one number, not two agreeing ones: "
               "both start at 1e-3. The exponent is 1, less a logarithmic correction, and a decade "
               "lower start moves it to 0.94. The workspace fold's 0.45 is about five of those "
               "correction-widths away, so the test that tells a fold from a continuous "
               "switch still holds.")
    return "\n".join(out)


def main():
    quick = "--quick" in sys.argv
    res = run(quick)
    print("Recurring threshold: exponents near the switch point")
    print(f"{'section and model':24s} {'a':>6s} {'z':>6s} {'hysteresis':>11s}")
    for name, r in res.items():
        b = "jump" if name.startswith("5") else ("  n/a" if np.isnan(r["beta"]) else f"{r['beta']:.2f}")
        z = "  n/a" if np.isnan(r["z"]) else f"{r['z']:.2f}"
        print(f"{name:24s} {b:>6s} {z:>6s} {r['H']:11.3f}")
    print("Continuous class: a 0.50, z 1, no hysteresis. Saddle-node: jump, z 0.50, hysteresis > 0.")
    print(start_amplitude_note(quick))
    print(other_readings(quick))
    print(f"Section 26 local loop: amplification grows as mu^-{res['26 local loop']['gain']:.2f} "
          "(a diverging susceptibility, not an order parameter)")
    k, g5 = res["4 Kuramoto"], res["5 workspace"]
    print(f"Kuramoto onset slope a between mu = 0.08 and 0.4: {k['far_beta']:.2f} (the 1/2 law holds only close in)")
    print(f"Workspace fold points: +/-{g5['on']:.4f} (analytic); quasi-static sweep finds "
          f"{g5['sweep_on']:+.4f} and {g5['sweep_off']:+.4f}")
    if quick:
        return res
    fig, ax = plt.subplots(1, 3, figsize=(15, 4.4))
    for name, r in res.items():
        if name.startswith("5") or name.startswith("26"):
            continue
        ax[0].loglog(r["mu"], np.asarray(r["op"]) / np.asarray(r["op"])[-1], "o-",
                     label=f"{name}: a {r['beta']:.2f}")
    m = np.array([0.005, 0.4])
    ax[0].loglog(m, (m / 0.4) ** 0.5 * 1.0, "k--", lw=1, label="slope 1/2")
    ax[0].set_xlabel("distance from threshold mu")
    ax[0].set_ylabel("order parameter (scaled to last point)")
    ax[0].set_title("Same onset law in five sections")
    ax[0].legend(fontsize=7)
    k = res["4 Kuramoto"]
    sh = res["14 Swift-Hohenberg"]
    kur_t, sh_t = k["t"], sh["t"]
    g = res["5 workspace"]
    ax[1].loglog(k["mu"] / k["mu"][-1] * 0.32, np.array(kur_t) / kur_t[-1], "o-", label=f"4 Kuramoto: z {k['z']:.2f}")
    ax[1].loglog(sh["mu"], np.array(sh_t) / sh_t[-1], "s-", label=f"14 Swift-Hohenberg: z {sh['z']:.2f}")
    ax[1].loglog(g["mu"] / g["mu"][-1] * 0.32, np.array(g["t"]) / g["t"][-1], "^-",
                 label=f"5 workspace: z {g['z']:.2f}")
    ax[1].set_xlabel("distance from threshold mu (scaled)")
    ax[1].set_ylabel("time to switch on (scaled)")
    ax[1].set_title("Critical slowing: z = 1 against z = 1/2")
    ax[1].legend(fontsize=7)
    up, xu, xd = g["sweep"]
    ax[2].plot(up, xu, label="input rising")
    ax[2].plot(up, xd, "--", label="input falling")
    ax[2].axvline(g["on"], color="grey", lw=0.6)
    ax[2].axvline(g["off"], color="grey", lw=0.6)
    ax[2].set_xlabel("input I")
    ax[2].set_ylabel("workspace activity x")
    ax[2].set_title(f"Section 5 has hysteresis: width {g['H']:.3f}")
    ax[2].legend(fontsize=7)
    fig.tight_layout()
    out = os.path.join(FIG_DIR, "recurring", "threshold_classes.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.savefig(out, dpi=110)
    print("wrote", os.path.relpath(out, ROOT))
    return res


if __name__ == "__main__":
    main()
