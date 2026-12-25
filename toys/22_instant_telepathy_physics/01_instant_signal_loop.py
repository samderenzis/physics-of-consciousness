"""Level 1 - an instant signal plus relativity gives a message into one's own past.
Status: [Established] (labels as in the README's label table).

Alice, at rest, sends a message that arrives instantly in her frame to Bob,
a distance L away in her frame, who moves away from her at speed v. Bob takes
a time d on his own clock and answers instantly in his own frame. In Alice's
frame he answers at t = gamma d, by which time he is at x = L + v gamma d, and
his "instant" is the line t = gamma d + v (x - L - v gamma d) / c^2. At Alice,
x = 0, that is

    t = gamma d (1 - v^2 / c^2) - v L / c^2 = d / gamma - v L / c^2.

When v L / c^2 exceeds d / gamma, Alice gets the answer before she sent the
question (Tolman's paradox, the "tachyonic
antitelephone"). The toy prints the arrival time for a range of distances
and speeds. Any telepathy that is instant in each sender's own frame inherits
this loop; section 22 lists the ways out.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C  # noqa: E402

LY = 9.4607e15        # m
DAY = 86400.0


def return_time(L, v, d=0.0):
    """Arrival time at Alice (s, Alice's frame) of Bob's instant reply; question sent at t = 0."""
    g = 1 / np.sqrt(1 - (v / C) ** 2)
    return d / g - v * L / C**2


def return_time_stepwise(L, v, d=0.0):
    """The same arrival, followed event by event instead of from the closed form."""
    g = 1 / np.sqrt(1 - (v / C) ** 2)
    t_reply = g * d                      # Bob's clock reads d
    x_reply = L + v * t_reply            # and he has kept moving meanwhile
    return t_reply - v * x_reply / C**2  # along his line of simultaneity to x = 0


BETA_CMB = 3.6982e5 / C       # solar system through the microwave background
BETA_ORBIT = 3.0e4 / C        # Earth around the Sun
DEC_CMB_COS = np.cos(np.radians(7.0))   # the dipole lies 7 degrees off the equator
EARTH = 1.2742e7              # m


def reversing_beta(speed_over_c):
    """Frame speed, as a fraction of c, at which a link of this speed arrives before it left."""
    return 1.0 / speed_over_c


def reversing_speed(beta):
    """Link speed, in units of c, above which a frame moving at `beta` sees the order reversed."""
    return 1.0 / beta


def reversing_time(baseline, beta):
    """Link time (s) below which a frame moving at `beta` sees the order reversed."""
    return beta * baseline / C


def frame_block():
    print("\nhow fast a link has to be before the order reverses in a frame we already move in")
    print(f"{'frame':42s} {'beta':>10s} {'reverses above':>16s} {'across the Earth':>18s}")
    for name, beta in (("solar system through the microwave background", BETA_CMB),
                       ("Earth around the Sun", BETA_ORBIT)):
        v_min = reversing_speed(beta)
        t_min = reversing_time(EARTH, beta)
        assert abs(reversing_beta(v_min) - beta) / beta < 1e-12, "the two forms must invert each other"
        print(f"{name:42s} {beta:10.3e} {v_min:13.0f} c {t_min * 1e6:15.1f} us")
    swing = reversing_time(EARTH, BETA_CMB) * DEC_CMB_COS
    print(f"projected on the equatorial plane that last figure is {swing * 1e6:.1f} us, which is toy 22.2's")
    print("daily swing across the Earth, as it has to be: the swing and the reversal are the same quantity")
    assert abs(swing * 1e6 - 52.1) < 0.3, "it should agree with toy 22.2's printed swing"
    print("the published bounds on a nonlocal influence, above 1e4 c, are already past the 811 c the")
    print("microwave-background frame reverses, so any speed those experiments still allow is backwards")
    print("in time in the one frame cosmology singles out (toy 22.2 for the bounds)")


# Three figures sections 22 and 33 state and no toy computed: the frame speed in the
# units the prose uses, and the swing measured against the two clocks that matter. They
# were divided in the prose, which is the one place a figure cannot be checked.
MOMENT = 0.300                # s, a conscious moment as section 22 uses it
GPS_TICK = 1e-8               # s, the 10 ns clock of section 22


def frame_speed_kms(beta=BETA_CMB):
    """The frame speed in km/s, which is how the sources and the prose state it."""
    return beta * C / 1e3


def swings_per(interval, baseline=EARTH, beta=BETA_CMB):
    """How many times the reversal window fits inside an interval."""
    return interval / reversing_time(baseline, beta)


def clock_block():
    """The swing against a conscious moment and against a GPS-held clock."""
    speed = frame_speed_kms()
    swing = reversing_time(EARTH, BETA_CMB)
    print(f"\nthe same frame at {speed:.2f} km/s, and the swing against two clocks")
    print(f"    the window itself                      {swing * 1e6:8.2f} us")
    print(f"    a {MOMENT * 1e3:.0f} ms conscious moment holds       "
          f"{swings_per(MOMENT):8.0f} of them")
    print(f"    the window holds, in 10 ns clock ticks  "
          f"{swing / GPS_TICK:8.0f}")
    print("    So the ordering is unmeasurable inside one conscious moment and far above")
    print("    what the clocks can resolve: the timing is not what stands in the way.")
    return speed, swing, swings_per(MOMENT), swing / GPS_TICK


def main(quick=False):
    cases = [("Earth-Moon", 3.844e8), ("Earth-Mars (mean)", 2.25e11), ("1 light-year", LY),
             ("Alpha Centauri", 4.24 * LY)]
    frame_block()
    print(f"{'distance':20s} {'v':>6s} {'answer arrives (Alice frame)':>32s}")
    for name, L in cases:
        for beta in (0.001, 0.1, 0.5):
            t = return_time(L, beta * C, d=1.0)
            check = return_time_stepwise(L, beta * C, d=1.0)
            assert abs(t - check) <= 1e-9 * max(1.0, abs(t)), "the two routes must agree"
            unit, s = ("days", t / DAY) if abs(t) > DAY else ("s", t)
            print(f"{name:20s} {beta:6.3f} {s:+26.3g} {unit:>5s}")
    near = return_time(3.0e8, 0.9 * C, d=1.0)
    print(f"close and fast: 300,000 km at 0.9 c with a one-second reply arrives at {near:+.2f} s, so the")
    print("loop closes there even though Bob waited a whole second before answering")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    vs = np.linspace(0, 0.9, 200) * C
    for name, L in cases:
        ax.plot(vs / C, return_time(L, vs, d=1.0) / DAY, label=name)
    ax.axhline(0, color="k", lw=0.6)
    ax.set_yscale("symlog", linthresh=1e-6)
    ax.set(xlabel="Bob's speed v / c", ylabel="answer arrives (days after question)",
           title="Below zero: the answer comes before the question")
    ax.legend(fontsize=8)
    savefig(fig, __file__)
    speed, swing, moments, ticks = clock_block()
    print()
    print(f"[figure] the frame moves at {speed:.2f} km/s, the window is {swing * 1e6:.2f} us,")
    print(f"         which is {moments:.0f} windows to a conscious moment and"
          f" {ticks:.0f} clock ticks wide")


if __name__ == "__main__":
    main(quick=quick_flag())
