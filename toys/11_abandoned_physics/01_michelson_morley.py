"""Level 1 - the aether's decisive null: Michelson-Morley (1887).
Status: [Established] for the interferometer, [Derived here] for the correction arithmetic.

If light moved through a stationary aether and Earth moved through it at
v ~ 30 km/s, rotating an interferometer with arm length L by 90 degrees
would shift the fringes by
    dN = 2 L v^2 / (lambda c^2).
With L = 11 m (folded path) and lambda = 500 nm the expected shift is about
0.4 fringe; Michelson and Morley reported less than a twentieth of
that, about 0.02 fringe, which the toy uses as the bound. The toy computes
the expectation, sweeps the assumed aether wind, and shows the bound the
null result puts on v. Some 19th-century writers placed mind or vital force
in the aether; the null result removed the medium they relied on.

A second block takes the other kind of abandoned apparatus: one whose sensitivity
was never what stood in the way. Michelson and Morley's rig settled its question
because the prediction was fixed before the instrument ran. Where the place to look
is chosen afterwards, a more sensitive instrument offers more places and so raises
the bar. The block prices that for the two-site EEG design of Wackermann et al.
(2003), which is the ancestor of the two-site protocols in sections 13, 22 and 32.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C  # noqa: E402


# The other kind of abandoned apparatus: one whose sensitivity was never the problem.
# Wackermann et al. (2003), Neuroscience Letters 336(1), 60-64: six channels of EEG from
# pairs of subjects in two shielded rooms, with two published comments and author replies.
WACKERMANN_CHANNELS = 6
MODERN_CHANNELS = 256
SAMPLE_RATE = 500.0       # Hz, ordinary for a modern cap
Z_POWER = 0.841621        # z for 80 per cent power, the study's convention
WINDOW_S = 0.5            # s of latency searched
ALPHA = 0.05
SMALL_EFFECT = 0.3        # the kind of effect this literature reports


def z_two_sided(alpha):
    """z with P(|Z| > z) = alpha, by bisection on erfc, so no scipy is needed."""
    lo, hi = 0.0, 40.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if math.erfc(mid / math.sqrt(2.0)) > alpha:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def places_to_look(channels, latencies):
    return int(channels * latencies)


def n_for_effect(d, tests, alpha=ALPHA):
    """Subjects needed to find a one-sample effect d at 80 per cent power.

    (z/d)^2 on its own is the size at which the expected statistic lands exactly
    on the threshold, which is 50 per cent power, not 80. The power term is what
    the rest of the study carries, so it is carried here too.
    """
    return math.ceil(((z_two_sided(alpha / tests) + Z_POWER) / d) ** 2)


def apparatus_block():
    """An instrument upgrade that makes a claim harder to establish, not easier."""
    print("An abandoned apparatus whose sensitivity was never the limit")
    print("  Wackermann et al. (2003) recorded six EEG channels from pairs of subjects in")
    print("  two shielded rooms and found departures in most non-stimulated subjects. Their")
    print("  own abstract says no biophysical mechanism is known, and the journal printed")
    print("  two comments with replies. The hardware was ordinary then and is cheap now.")

    latencies = int(SAMPLE_RATE * WINDOW_S)
    designs = [
        ("as published: 6 channels, one latency", WACKERMANN_CHANNELS, 1),
        ("same rig, every latency sample", WACKERMANN_CHANNELS, latencies),
        ("a 256-channel cap, one latency", MODERN_CHANNELS, 1),
        ("a 256-channel cap, every latency sample", MODERN_CHANNELS, latencies),
    ]
    print("\n  design                                      places    threshold z    subjects"
          f" for d = {SMALL_EFFECT}")
    out = []
    for name, ch, lat in designs:
        m = places_to_look(ch, lat)
        z = z_two_sided(ALPHA / m)
        n = n_for_effect(SMALL_EFFECT, m)
        out.append((name, m, z, n))
        print(f"  {name:42s} {m:7d}    {z:9.3f}    {n:6d}")

    first, last = out[0], out[-1]
    print(f"\n  Going from the published rig to a modern cap multiplies the places a departure")
    print(f"  could be found by {last[1] / first[1]:,.0f}, lifts the threshold it must clear from"
          f" {first[2]:.3f} to {last[2]:.3f},")
    print(f"  and raises the subjects needed to hold a {SMALL_EFFECT} effect from {first[3]}"
          f" to {last[3]}, a factor of {last[3] / first[3]:.1f}.")
    print("  So the better instrument costs about three times the subjects, unless the")
    print("  channel and latency are fixed in advance. And if they are fixed in advance,")
    print("  the extra channels were not what the experiment needed.")
    assert last[3] > first[3], "the upgrade must raise, not lower, the sample needed"
    return out


def shift(v, L=11.0, lam=500e-9):
    return 2 * L * v**2 / (lam * C**2)


def main(quick=False):
    apparatus_block()
    print()
    v_orbit = 30e3
    print(f"expected fringe shift for v = 30 km/s: {shift(v_orbit):.3f} fringe")
    observed_max = 0.02
    v_bound = np.sqrt(observed_max * 500e-9 * C**2 / (2 * 11.0))
    print(f"observed < ~{observed_max} fringe -> aether wind v < {v_bound/1e3:.1f} km/s")
    v = np.linspace(0, 40e3, 200)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(v / 1e3, shift(v), label="aether prediction")
    ax.axhline(observed_max, color="r", ls="--", label="observed upper bound")
    ax.axvline(30, color="k", lw=0.8)
    ax.set(xlabel="aether wind speed (km/s)", ylabel="fringe shift", title="Michelson-Morley")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
