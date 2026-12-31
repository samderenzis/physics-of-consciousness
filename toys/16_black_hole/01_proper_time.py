"""Level 1 - how long an infalling mind has, and what a distant observer sees.
Status: [Established] (labels as in the README's label table).

ESTABLISHED GENERAL RELATIVITY (Schwarzschild black hole, no rotation):
  * horizon radius            r_s = 2 G M / c^2
  * proper time from horizon to singularity, falling from rest far away
                              tau_in = (2/3) r_s / c
  * the longest anyone can survive inside, by falling from rest at the
    horizon (rockets only shorten that path; someone who fell from far away
    can use them to come closer to it; Lewis & Kwan 2007)
                              tau_max = pi G M / c^3 = (pi/2) r_s / c
  * seen from far away, the infaller's light is redshifted by a factor that
    grows like exp(t / (2 r_s / c)): the image freezes and fades at the
    horizon, but the infaller's own clock and brain do not slow.
The toy prints these for four black holes, counts how many 0.3 s
"moments" of conscious access fit inside, and integrates a radial fall
from 10 r_s to show the outside view freezing while the inside view does not.

ROTATING (KERR) HOLES, ESTABLISHED: with spin a = J c / (G M^2) and
r_g = G M / c^2, the outer and inner horizons are r_pm = r_g (1 +/- sqrt(1 - a^2)).
A fall along the spin axis from rest far away has
    (dr/dtau)^2 = 2 r_g r / (r^2 + a^2 r_g^2),
so the proper time from the outer to the inner horizon is
    tau = int_{r_-}^{r_+} sqrt((r^2 + a^2 r_g^2) / (2 r_g r)) dr / c,
which gives (2/3) r_s / c at a = 0. The inner (Cauchy) horizon is where the
classical description is expected to fail (mass inflation), so tau is the
time for which the classical interior is trusted, not a time to a singularity.

CONTACT ACROSS THE HORIZON, ESTABLISHED GR (used for real-time telepathy and
remote viewing near a hole):
  * A mind hovering at radius r ages sqrt(1 - r_s/r) seconds per distant
    second: at 1.0001 r_s one of its seconds is 100 distant seconds.
  * Inward light still reaches an infaller after it crosses. With advanced
    time v = t + r*, ingoing light has fixed v, and for a fall from rest far
    away dv/dtau = 1 / (1 + sqrt(r_s/r)). From horizon to singularity
        Delta v = 2 (5/6 - ln 2) r_s / c = 0.280 r_s / c,
    so the infaller sees 0.28 r_s/c of outside history during its last
    (2/3) r_s/c of life. Outward light from inside never escapes.
  * "Now" across the horizon depends on the slicing: Schwarzschild time t
    grows without limit as the infaller nears the horizon, while
    Painleve-Gullstrand time equals the infaller's own proper time and stays
    finite. A link "in real time" has to say which.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, np, plt, savefig  # noqa: E402

M_SUN = 1.98847e30
M_EARTH = 5.9722e24
R_EARTH = 6.371e6
R_GPS = 2.6561e7
L_HEAD = 0.2                # m, front to back, the span the horizon sweeps across
L_BODY = 1.8                # m
L_COLUMN = 5.0e-4           # m, one cortical column
NEURAL = (("a synaptic delay", 1.0e-3), ("one gamma cycle", 0.025),
          ("workspace ignition", 0.3))
REPORT_RATE = 10.0          # bits/s, human report (Zheng & Meister 2025, section 13)
HOLES = {"stellar (10 Msun)": 10, "Sgr A* (4.3e6 Msun)": 4.3e6,
         "M87* (6.5e9 Msun)": 6.5e9, "TON 618 (4e10 Msun)": 4e10}


def fmt(t):
    for unit, s in (("d", 86400), ("h", 3600), ("min", 60), ("s", 1), ("ms", 1e-3), ("us", 1e-6)):
        if t >= s:
            return f"{t / s:.3g} {unit}"
    return f"{t:.3g} s"


SPINS = (0.0, 0.5, 0.9, 0.998)


def kerr_axis_tau(a, n=20001):
    """Proper time (units r_g/c) from outer to inner horizon, axial fall from rest at infinity."""
    rp, rm = 1 + np.sqrt(1 - a * a), 1 - np.sqrt(1 - a * a)
    r = np.linspace(max(rm, 1e-12), rp, n)
    f = np.sqrt((r * r + a * a) / (2 * r))
    return float(np.sum(0.5 * (f[1:] + f[:-1]) * np.diff(r)))


def contact(quick=False):
    """Light-cone limits on contact with an infaller (units r_s = c = 1)."""
    print("hovering clocks: one hovering second in distant seconds")
    print("  " + ", ".join(f"r = {r} r_s: {1 / np.sqrt(1 - 1 / r):.3g}" for r in (2.0, 1.1, 1.01, 1.0001)))
    n = 2000 if quick else 200000
    r = np.linspace(1e-9, 1.0, n)
    dv_dr = 1 / (np.sqrt(1 / r) * (1 + np.sqrt(1 / r)))            # |dv/dr| inside, fall from rest at infinity
    dv_num = float(np.sum(0.5 * (dv_dr[1:] + dv_dr[:-1]) * np.diff(r)))
    dv = 2 * (5 / 6 - np.log(2))
    print(f"outside history an infaller still receives after crossing: Delta v = {dv:.4f} r_s/c "
          f"(numerical {dv_num:.4f}), during {2 / 3:.3f} r_s/c of its own remaining life")
    for name, m in HOLES.items():
        rs_c = 2 * G * m * M_SUN / C**3
        print(f"  {name:22s} last {fmt(dv * rs_c):>9s} of outside events seen from inside; "
              f"inside life {fmt(2 / 3 * rs_c)}; nothing sent from inside ever arrives")
    print("'now' at the crossing, Schwarzschild time versus the infaller's own (Painleve-Gullstrand) time:")
    for e in (1e-2, 1e-4, 1e-8, 1e-12):
        rr = 1 + e
        # from rest at infinity: t(r) up to a constant; compare growth near the horizon
        t = -2 / 3 * rr**1.5 - 2 * np.sqrt(rr) + np.log((np.sqrt(rr) + 1) / (np.sqrt(rr) - 1))
        tau = -2 / 3 * rr**1.5
        print(f"  r = 1 + {e:.0e}: Schwarzschild t = {t:8.2f}, proper time = {tau:6.3f} (r_s/c, arbitrary zero)")
    print("Schwarzschild 'now' never reaches the crossing; the infaller's own 'now' does. "
          "A link tied to the first freezes like the image; a link tied to the second carries news out of the hole.")
    return dv


def photon_orbit_decay(h=1e-4):
    """Derive the fading rate of a collapsing star's light from the photon orbit.

    For a Schwarzschild hole the unstable circular null orbit sits at r = 3 G M / c^2
    with impact parameter b = 3 sqrt(3) G M / c^2. Writing the null geodesic in
    coordinate time, (dr/dt)^2 = f(r)^2 (1 - b^2 f(r) / r^2) with f = 1 - 2 G M / (r c^2),
    the right-hand side and its first derivative both vanish at r = 3, so a small radial
    displacement x obeys dx/dt = +/- sqrt(g''(3) / 2) |x| and grows exponentially at the
    rate lambda = sqrt(g''(3) / 2). Photons linger near the orbit and leak away at that
    rate, so the total light of a body collapsing through its horizon fades as
    L ~ exp(-lambda t). The function returns lambda in units of c^3 / (G M), found by
    finite differences and not by quoting a textbook, together with the e-folding time
    and the decay over 12 r_s / c.
    """
    b2 = 27.0  # (3 sqrt 3)^2, the circular null orbit's impact parameter squared

    def g(r):
        f = 1.0 - 2.0 / r
        return f**2 * (1.0 - b2 * f / r**2)

    gpp = (g(3.0 + h) - 2.0 * g(3.0) + g(3.0 - h)) / h**2
    lam = np.sqrt(gpp / 2.0)
    return lam, 1.0 / lam, np.exp(24.0 * lam)


def report_photon_orbit():
    lam, efold, decay = photon_orbit_decay()
    closed = 3.0 * np.sqrt(3.0)
    print("fading of a collapsing body's total light, from the circular photon orbit:")
    print(f"  instability rate lambda = {lam:.6f} c^3/(G M), e-folding time {efold:.4f} G M/c^3")
    print(f"  the closed form 3 sqrt(3) G M/c^3 = {closed:.4f}, agreeing to "
          f"{abs(efold / closed - 1):.1e}")
    print(f"  over 12 r_s/c (= 24 G M/c^3) the light falls by a factor {decay:.1f}, "
          f"so about 100 times")
    assert abs(efold / closed - 1.0) < 1e-6
    for name, m in HOLES.items():
        print(f"  {name:22s} e-folding time {fmt(efold * G * m * 1.98847e30 / C**3)}")


def crossing_block():
    """How long the horizon takes to cross a brain, in the brain's own time.

    The horizon is an outgoing null surface, and a null surface sweeps past at c
    in every frame, so the proper time between one end of a rigid span crossing
    and the other is just its length over c, whatever the hole's mass. That makes
    the crossing the one quantity in this section that does not depend on which
    hole you fall into.
    """
    print("\nHow long the horizon takes to cross you, in your own time")
    for label, L in (("one cortical column", L_COLUMN), ("a head, front to back", L_HEAD),
                     ("a whole body", L_BODY)):
        print(f"  {label:24s} {L:8.4g} m   {L / C:.3e} s")
    print("  a null surface sweeps past at c in every frame, so this is the same for a")
    print("  stellar hole and for TON 618: the crossing has no mass in it at all")
    print("\n  against the fastest things a brain does:")
    for label, dt in NEURAL:
        print(f"    {label:22s} {dt:8.3g} s = {dt / (L_HEAD / C):10.3e} head crossings")
    print("  So no theory of consciousness that runs on neural dynamics can register the")
    print("  crossing as an event: the fastest of them is over a million crossings long.")
    print("  Whatever a horizon does to a mind, it does not do it at the horizon.")


def redshift_rate_block():
    """A propagating carrier redshifts with the sender's depth; a nonlocal one need not."""
    print("\nWhat a sender's report rate does, seen from far away")
    for label, x in (("1.01 r_s", 1.01), ("1.001 r_s", 1.001), ("1 + 1e-6 r_s", 1 + 1e-6)):
        f = np.sqrt(1.0 - 1.0 / x)
        print(f"  hovering at {label:14s} factor {f:.4e} ->"
              f" {REPORT_RATE:.0f} bits/s arrives as {REPORT_RATE * f:.4e} bits/s")
    dphi = G * M_EARTH * (1.0 / R_EARTH - 1.0 / R_GPS) / C ** 2
    print(f"  Earth's surface against a GPS orbit     factor {1 - dphi:.12f} ->"
          f" a difference of {REPORT_RATE * dphi:.2e} bits/s")
    print("  Anything carried through spacetime slows with the sender's depth in the well.")
    print("  A channel with no fall-off has no reason to, so a rate that does not redshift")
    print("  would tell the two apart. The Earth-scale version is 5e-9 bits/s, which is why")
    print("  the test is decisive only beside a compact object and is an argument here")
    print("  rather than an experiment.")


def main(quick=False):
    print(f"{'black hole':22s} {'r_s':>10s} {'tau_in':>10s} {'tau_max':>10s} {'moments':>9s} {'fade e-fold':>11s}")
    for name, m in HOLES.items():
        rs = 2 * G * m * M_SUN / C**2
        tin, tmax = 2 / 3 * rs / C, np.pi / 2 * rs / C
        print(f"{name:22s} {rs:10.3g} {fmt(tin):>10s} {fmt(tmax):>10s} {tmax / 0.3:9.3g} {fmt(2 * rs / C):>11s}")

    report_photon_orbit()
    crossing_block()
    redshift_rate_block()
    print("rotating holes, fall along the spin axis: proper time from outer to inner horizon")
    print(f"{'black hole':22s} " + " ".join(f"{'a=' + str(a):>10s}" for a in SPINS))
    for name, m in HOLES.items():
        rg = G * m * M_SUN / C**2
        print(f"{name:22s} " + " ".join(f"{fmt(kerr_axis_tau(a) * rg / C):>10s}" for a in SPINS))
    print("relative to a=0 the trusted interior time is " + ", ".join(
        f"{kerr_axis_tau(a) / kerr_axis_tau(0.0):.3f} at a={a}" for a in SPINS[1:])
        + ": modest spin lengthens it slightly, near-maximal spin cuts it about tenfold")

    # radial fall from rest at infinity, from 10 r_s, units r_s = c = 1
    n = 400 if quick else 4000
    eps = np.exp(np.linspace(np.log(9.0), np.log(1e-12), n))     # r = 1 + eps
    r = 1 + eps
    tau = 2 / 3 * (10**1.5 - r**1.5)                               # proper time since r = 10
    s = np.log(eps)
    dt_ds = -(r**1.5)                                              # dt/d(ln eps) = -r^1.5/eps * eps
    t = np.concatenate([[0], np.cumsum(0.5 * (dt_ds[1:] + dt_ds[:-1]) * np.diff(s))])
    t_obs = t - r - np.log(eps)                                   # outgoing light: t_arrive = t - r* + const
    t_obs -= t_obs[0]
    z1 = np.gradient(t_obs, tau)
    for target in (1e2, 1e4, 1e6):
        i = np.argmax(z1 > target)
        print(f"redshift factor {target:.0e} reached at r = 1 + {eps[i]:.1e} r_s, after {tau[i]:.2f} r_s/c "
              f"of proper time but {t_obs[i]:.1f} r_s/c of far-observer time")
    print(f"the infaller reaches the horizon after {2 / 3 * (10**1.5 - 1):.2f} r_s/c of proper time; "
          f"the far observer never sees it arrive")
    contact(quick)

    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(tau, t_obs, label="far observer's time")
    ax[0].plot(tau, tau, "k:", label="infaller's own time")
    ax[0].set(xlabel="infaller proper time (r_s/c)", ylabel="time (r_s/c)",
              title="Outside view freezes at the horizon", ylim=(0, 80))
    ax[0].legend()
    ax[1].semilogy(tau, z1)
    ax[1].set(xlabel="infaller proper time (r_s/c)", ylabel="redshift factor 1+z",
              title="Image fades exponentially")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
