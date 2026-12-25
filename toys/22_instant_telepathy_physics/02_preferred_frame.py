"""Level 2 - a preferred frame removes the loop and leaves a daily signature.
Status: [Speculative] (labels as in the README's label table).

If every telepathic signal is instant in one frame (the natural candidate is
the rest frame of the cosmic microwave background, which the solar system
crosses at about 369.82 km/s), then any chain of relays takes non-negative time
in that frame and no loop closes. The price is that relativity's equivalence
of frames fails for this channel, and the frame becomes measurable: in a lab
on Earth, a signal instant in the CMB frame arrives with an offset
-gamma (u . dx) / c^2 relative to Einstein-synchronised clocks. For a
baseline across the Earth the offset swings with the sidereal day. The toy
prints the loop time with and without a preferred frame and the predicted
daily swing for three baselines, idealised as lying in the equatorial plane. Quantum correlations already put the speed of
any such hidden influence above about 10^4 c in a preferred frame (Salart
et al. 2008), and Bancal et al. (2012) showed a finite-speed hidden influence
would itself allow signalling.

DERIVED HERE, two prices on those bounds. First, both are stated under the
condition that the Earth's speed in the privileged frame is below 10^-3 c,
and the frame this toy names, the CMB rest frame, puts it at 1.23 x 10^-3 c,
above that condition all year, which weakens the worst-case bound by about a
fifth; a frame at rest with respect to the Galaxy would satisfy the condition.
Second, what a two-site human experiment could measure: EEG at 1 kHz settles
light speed against instant 43 times over, but bounds the speed only at about
43 c, hundreds of times weaker than the optical experiments, and is 19 times
too coarse to see the 52.4 microsecond daily swing a preferred frame predicts
across the Earth.

LIGHT DELAY AND "NOW" AT REAL DISTANCES (ESTABLISHED SPECIAL RELATIVITY):
the toy also prints, for targets from the Moon to Andromeda, the light
travel time L/c (how old the light is when it arrives) and how far apart
two reasonable meanings of "now" at that distance are, Delta t = v L / c^2,
for two observers moving at v relative to each other. On solar-system
scales (out to Mars) every frame agrees on "now" to within about 2 s, so the
only live question there is "now" versus "as the light left". Across
interstellar distances the frames themselves disagree by hours to
millennia, so "real time" has no meaning until a frame is named.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C  # noqa: E402

U_CMB = 3.6982e5                    # m/s, the solar system's speed relative to the CMB
#                                     (Planck Collaboration 2020, A&A 641, A1: 369.82 +- 0.11 km/s;
#                                      section 33's toy 4 uses the same value)
DEC_CMB = np.radians(-7.0)          # declination of the CMB dipole direction
SIDEREAL = 86164.1                  # s
V_ORBIT = 2.979e4                   # m/s, Earth's orbital speed about the Sun
BETA_PAPERS = 1.0e-3                # the condition both speed bounds are stated under
PUBLISHED_BOUND = 1.0e4             # c, the lower bound both papers report
EEG_RATE = 1.0e3                    # Hz, a common EEG sampling rate, so 1 ms per sample
EARTH_DIAMETER = 1.2742e7           # m, the antipodal baseline section 22 uses


def lab_offset(baseline, t, dec_baseline=0.0):
    """Offset (s) for a baseline of length `baseline` (m) in the equatorial plane rotating with Earth."""
    phase = 2 * np.pi * t / SIDEREAL
    proj = np.cos(DEC_CMB) * np.cos(dec_baseline) * np.cos(phase)
    return -U_CMB * baseline * proj / C**2


def loop_time_preferred(delays):
    """Total loop time in the preferred frame: signals take zero, each relay adds its delay."""
    return float(np.sum(delays))


AU, LY = 1.495978707e11, 9.4607e15
TARGETS = [("across the Earth (12,742 km)", 1.2742e7), ("the Moon", 3.844e8), ("the Sun", AU),
           ("Mars, closest (0.37 AU)", 0.372 * AU), ("Mars, farthest (2.67 AU)", 2.67 * AU),
           ("Voyager 1 (about 170 AU)", 170 * AU), ("Proxima Centauri (4.24 ly)", 4.24 * LY),
           ("Galactic centre (26,700 ly)", 2.67e4 * LY), ("Andromeda (2.5 million ly)", 2.5e6 * LY)]


def human(t):
    for unit, s in (("yr", 3.156e7), ("d", 86400), ("h", 3600), ("min", 60), ("s", 1), ("ms", 1e-3), ("us", 1e-6)):
        if abs(t) >= s:
            return f"{t / s:.3g} {unit}"
    return f"{t:.2g} s"


def now_spread(L, v):
    """Difference in 'now' at distance L between two frames moving at relative speed v."""
    return v * L / C**2


REAL_BASELINES = [("Salart et al. 2008, Geneva", 1.8e4, 1.0e-9),
                  ("Yin et al. 2013, Delingha", 1.53e4, 1.0e-9)]


def speed_bound(baseline, dt, beta):
    """Lower bound on the influence speed, in units of c, from a timing resolution dt.

    Two measurement events a distance `baseline` apart and simultaneous in the lab to
    within `dt` are separated in a frame moving at `beta` by at most
    gamma * (dt + beta * baseline / c). An influence crossing the baseline in that
    time needs speed at least baseline / that time, so

        V / c >= 1 / (c * dt / baseline + beta * proj)

    where proj is the projection of the frame's velocity on the baseline. The worst
    case over a day is proj = 1; twice a day proj passes through zero, and there the
    bound is set by the timing alone.
    """
    gamma = 1.0 / np.sqrt(1.0 - beta ** 2)
    return 1.0 / (gamma * (C * dt / baseline + beta))


def real_experiment_block():
    print("\nwhat a real experiment would have to resolve, and what it bounds")
    print(f"{'experiment':30s} {'baseline':>10s} {'swing':>10s} {'V/c, worst':>12s} {'V/c, best':>12s}")
    for name, L, dt in REAL_BASELINES:
        swing = np.abs(lab_offset(L, np.linspace(0, SIDEREAL, 2000))).max()
        worst = speed_bound(L, dt, 1.0e-3)
        best = speed_bound(L, dt, 0.0)
        assert best > worst, "the bound is weakest when the frame's velocity lies along the baseline"
        assert abs(best - L / (C * dt)) / best < 1e-9, "with no projection the bound is baseline over light time"
        print(f"{name:30s} {L / 1e3:7.1f} km {swing * 1e9:7.1f} ns {worst:12.0f} {best:12.0f}")
    print("swing is the daily swing in arrival offset a preferred frame would produce at that baseline")
    print("worst case takes the frame's velocity along the baseline at beta = 1e-3; best is the moment the")
    print("projection passes through zero, twice a day, where only the timing resolution limits the bound")
    print("both columns assume a 1 ns coincidence window; the published bounds are >1e4 c (Salart) and")
    print("1.38e4 c (Yin), which sit between these two columns, as a full analysis over a day should")


def assumption_block():
    """DERIVED HERE: the frame this toy names does not satisfy the bounds' own condition."""
    beta_cmb = U_CMB / C
    print("\nthe condition the published bounds are stated under, against this toy's own frame")
    print(f"    both papers bound the influence speed at >{PUBLISHED_BOUND:.0e} c provided the Earth's "
          f"speed in the privileged frame is below {BETA_PAPERS:.0e} c, that is {BETA_PAPERS * C / 1e3:.2f} km/s")
    print(f"    the solar system crosses the CMB rest frame at {U_CMB / 1e3:.2f} km/s, which is "
          f"{beta_cmb:.4e} c, {beta_cmb / BETA_PAPERS:.3f} times that condition")
    lo, hi = (U_CMB - V_ORBIT) / C, (U_CMB + V_ORBIT) / C
    print(f"    adding or subtracting the Earth's orbit, {V_ORBIT / 1e3:.2f} km/s, keeps it between "
          f"{lo:.4e} c and {hi:.4e} c, so it is above the condition all year")
    print("    a frame at rest with respect to the Galaxy does satisfy it, since the Sun orbits at "
          "about 220 km/s; the CMB rest frame does not")
    for name, L, dt in REAL_BASELINES:
        at_papers = speed_bound(L, dt, BETA_PAPERS)
        at_cmb = speed_bound(L, dt, beta_cmb)
        print(f"    {name}: worst case {at_papers:.0f} c at the stated condition, {at_cmb:.0f} c at the "
              f"CMB frame's own speed, {100 * (1 - at_cmb / at_papers):.0f} % weaker")
    return beta_cmb


def eeg_resolution_block():
    """DERIVED HERE: what timing a two-site human experiment would need, and what EEG gives."""
    beta_cmb = U_CMB / C
    L, dt = EARTH_DIAMETER, 1.0 / EEG_RATE
    light = L / C
    swing = U_CMB * L / C ** 2                      # the frame disagreement, velocity fully along
    projected = np.abs(lab_offset(L, np.linspace(0, SIDEREAL, 4000))).max()
    best = speed_bound(L, dt, 0.0)
    worst = speed_bound(L, dt, beta_cmb)
    print("\nwhat a two-site human experiment at the antipodes could and could not measure")
    print(f"    baseline {L / 1e3:.0f} km, light delay {1e3 * light:.1f} ms, EEG at "
          f"{EEG_RATE / 1e3:.0f} kHz so {1e3 * dt:.0f} ms a sample")
    print(f"    light delay is {light / dt:.0f} times the sample, so EEG settles light speed against "
          f"instant easily")
    print(f"    but the speed bound it could set is only {best:.1f} c at best and {worst:.1f} c with the "
          f"frame along the baseline, against the published {PUBLISHED_BOUND:.0e} c, which is "
          f"{PUBLISHED_BOUND / best:.0f} times stronger")
    print(f"    and the frame disagreement across this baseline is u L / c^2 = {1e6 * swing:.1f} "
          f"microseconds, {dt / swing:.1f} times finer than one EEG sample")
    print(f"    the daily swing the table above prints, {1e6 * projected:.1f} microseconds, is that "
          f"figure cut by cos({abs(np.degrees(DEC_CMB)):.0f} deg), the CMB dipole's declination, since the "
          f"baseline is idealised into the equatorial plane")
    need = swing / 10.0
    print(f"    ten samples across that swing needs {1e6 * need:.2f} microseconds, that is "
          f"{1e-3 / need:.0f} kHz, so the signature needs event timestamps, not EEG sampling")
    return best, swing, need


def main(quick=False):
    print(f"{'target':30s} {'light delay':>12s} {'now differs (30 km/s)':>22s} {'now differs (369.82 km/s)':>26s}")
    for name, L in TARGETS:
        print(f"{name:30s} {human(L / C):>12s} {human(now_spread(L, 3.0e4)):>22s} {human(now_spread(L, U_CMB)):>23s}")
    print("30 km/s is Earth's orbital speed; 369.82 km/s is the solar system's speed"
          " through the microwave background (Planck Collaboration 2020)")
    print("loop of 4 relays, each taking 1 s, in the preferred frame:", loop_time_preferred([1, 1, 1, 1]), "s (never negative)")
    real_experiment_block()
    assumption_block()
    eeg_resolution_block()
    t = np.linspace(0, SIDEREAL, 400 if quick else 2000)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for name, L in [("12,742 km (antipodes, idealised)", 1.2742e7), ("6,000 km", 6.0e6), ("1,000 km", 1.0e6)]:
        off = lab_offset(L, t)
        print(f"{name:40s} daily swing +/- {np.abs(off).max() * 1e6:8.1f} microseconds; "
              f"light time {L / C * 1e3:8.1f} ms")
        ax.plot(t / 3600, off * 1e6, label=name)
    ax.set(xlabel="sidereal time (h)", ylabel="arrival offset (microseconds)",
           title="Preferred-frame telepathy: a daily timing swing")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
