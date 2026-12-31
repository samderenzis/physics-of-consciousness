"""Level 4 - what each signature would cost to measure, and what the clocks must do.
Status: [Proposed here] (labels as in the README's label table).

Section 22 leaves three signatures: no fall-off with separation, no effect of a shield,
and a timing offset that swings with the sidereal day. This toy prices the first and the
last. Trials go as one over the squared effect, so an excess that falls as 1 / r^n costs
r^(2n) times as many. A timing offset of amplitude A against a per-trial jitter sigma
costs ((z + z_b) sigma / A)^2, which is millions for a person's button press and one for
a photon detector. The clocks themselves are never the limit.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C  # noqa: E402

# The arrival offset a preferred frame would give, derived rather than copied,
# so this toy cannot drift from toy 22.2, which prints the same two figures.
U_CMB = 3.6982e5              # m/s, the solar system's speed relative to the CMB
#                               (Planck Collaboration 2020, A&A 641, A1: 369.82 +- 0.11 km/s)
EARTH_DIAMETER = 1.2742e7     # m, the antipodal baseline toy 22.2 uses
SALART_BASELINE = 1.8e4       # m, Salart et al. 2008's Geneva baseline


def frame_offset(baseline, u=U_CMB):
    """Arrival offset for a baseline of this length, L * u / c^2.

    This is the same expression toy 22.2 integrates over the sidereal day; its
    amplitude is what a timing arm would have to resolve.
    """
    return baseline * u / C ** 2


SWING_EARTH = frame_offset(EARTH_DIAMETER)      # 52.4 us across the Earth
SWING_18KM = frame_offset(SALART_BASELINE)      # 74.1 ns on Salart's baseline
CHANNELS = [("human button press", 30.0e-3), ("human EEG marker", 5.0e-3),
            ("video frame", 16.7e-3), ("audio hardware", 1.0e-3),
            ("photon detector", 1.0e-9)]


def trials_for_offset(amplitude, jitter, z=3.0, zb=0.8416):
    """Trials needed to resolve a timing offset of this amplitude against this per-trial jitter.

    The offset has to stand 3 standard errors clear, a round bar a little stricter than the
    2.807 used elsewhere, with 80 per cent power.
    """
    return ((z + zb) * jitter / amplitude) ** 2


# What clocks actually deliver. Both figures are the broadcast's own offset from
# UTC(USNO) and not a receiver's end-to-end error, which a laboratory has to measure.
GPS_SPS_STANDARD = 40.0e-9    # s, 95 % global average UTC offset error the standard asserts
#                               (GPS SPS Performance Standard, 5th edition, April 2020, sec. 3.4.4)
GPS_MEASURED_2019 = 2.198e-9  # s, the worst monthly 95th percentile measured in 2019
#                               (ARL:UT TR-SGL-20-02, 14 May 2020, sec. 3.2.8, Jun 2019; Jan was 1.149 ns)
NTP_FAST_LAN = 300.0e-6       # s, "within a few hundred microseconds" for typical secondary
#                               servers and clients on fast LANs (RFC 5905, June 2010, sec. 1).
#                               The same document quotes no figure at all for the public Internet,
#                               which is the network the far condition would actually run on.
SAMPLES_ACROSS_SWING = 10.0   # how many samples it takes to call a swing resolved rather than touched
GANZFELD_SESSION_S = 1800.0   # s, the 30-minute session sections 13 and 32 both use
MOMENT_ARM_ANSWERS = 3.0      # the moment arm of section 32 sorts the instant into this many bins


def clock_requirements():
    """What each arm needs of its clock, in seconds, derived from the arm's own quantity.

    Each entry is (arm, requirement, what sets it). The point of the list is that
    the four requirements span eight orders of magnitude, and only one of them is
    anywhere near what a clock finds difficult.
    """
    earth_light = EARTH_DIAMETER / C
    shortest_lead = 0.200     # s, the shortest lead in the record (toy 62.2's LEADS)
    return [
        ("A, separation and shielding", 1.0,
         "no target is drawn until the last answer is locked, so the unit is the trial"),
        ("C, ordering across the Earth", shortest_lead - earth_light,
         "the lead less the Earth's own crossing time"),
        ("32's moment arm", GANZFELD_SESSION_S / MOMENT_ARM_ANSWERS,
         "one bin of the viewing window"),
        ("B, the sidereal swing", SWING_EARTH / SAMPLES_ACROSS_SWING,
         "ten samples across the swing"),
    ]


def clock_block():
    print("\nwhat each arm asks of its clock, and what a clock gives")
    print(f"a GPS receiver's broadcast is held to {GPS_SPS_STANDARD * 1e9:.0f} ns and measured at"
          f" {GPS_MEASURED_2019 * 1e9:.3f} ns; a fast LAN runs at {NTP_FAST_LAN * 1e6:.0f} us")
    print(f"{'arm':30s} {'needs':>12s} {'GPS clears by':>15s} {'fast LAN by':>13s}  what sets it")
    for name, req, why in clock_requirements():
        gps = req / GPS_SPS_STANDARD
        lan = req / NTP_FAST_LAN
        lan_s = f"{lan:13.3g}" if lan >= 1.0 else f"{'short by ' + format(1.0 / lan, '.3g'):>13s}"
        print(f"{name:30s} {req:12.4g} {gps:15.4g} {lan_s}  {why}")
    reqs = dict((n, r) for n, r, _ in clock_requirements())
    assert reqs["B, the sidereal swing"] < NTP_FAST_LAN, "only the timing arm outruns a fast LAN"
    assert all(r > NTP_FAST_LAN for n, r, _ in clock_requirements()
               if n != "B, the sidereal swing"), "and it is the only one that does"
    assert all(r > GPS_SPS_STANDARD for _, r, _ in clock_requirements()), (
        "a GPS-held clock clears every arm, the timing arm included")
    margin = reqs["B, the sidereal swing"] / GPS_SPS_STANDARD
    print(f"\nso three of the four arms need nothing better than an ordinary network clock, and the one")
    print(f"that does, the timing arm, is still cleared by a GPS-held clock {margin:.0f} times over.")
    print("The clock is therefore never the limiting element in any arm of this experiment. What makes")
    print(f"the timing arm cost {trials_for_offset(SWING_EARTH, 5.0e-3):.3g} trials is the person's own"
          " 5 ms jitter, and no clock fixes that.")
    print("Two cautions the published figures carry on their face. Both GPS numbers are the broadcast's")
    print("offset from UTC and not a receiver's end-to-end error, which a laboratory has to measure for")
    print("itself; and the network time specification quotes no accuracy at all for the public Internet,")
    print("only for a fast LAN, so the far condition cannot cite it and needs a receiver at each end")


def distance_scaling_block():
    print("\nwhat each reading costs as the separation grows, taking the trial count at 1 m as 1")
    print(f"{'separation':18s} {'no fall-off':>13s} {'excess ~ 1/r':>14s} {'excess ~ 1/r^2':>16s}")
    for name, r in (("10 m", 10.0), ("1 km", 1.0e3), ("100 km", 1.0e5), ("Earth antipodes", 1.2742e7)):
        print(f"{name:18s} {1.0:13.0f} {r ** 2:14.3g} {r ** 4:16.3g}")
    print("trials go as 1 / excess^2, so an excess falling as 1/r^n costs r^(2n) times as many trials.")
    print("The hypothesis predicts the same count at every separation, and every fall-off reading predicts")
    print("a count that explodes, so the distance arm is cheap to run and decisive either way: a flat")
    print("series rules the carrier readings out, and one that dies by 10 m rules the hypothesis out")


def sidereal_block():
    print("\nresolving the preferred-frame swing: trials needed against each channel's own jitter")
    print(f"the offset's amplitude is {SWING_EARTH * 1e6:.1f} microseconds across the Earth and"
          f" {SWING_18KM * 1e9:.1f} ns on an 18 km baseline, at {U_CMB / 1e3:.2f} km/s (toy 22.2)")
    print(f"{'channel':22s} {'jitter':>10s} {'trials, Earth':>15s} {'at 1 per 10 s':>15s} "
          f"{'trials, 18 km':>15s}")
    for name, sigma in CHANNELS:
        n_earth = trials_for_offset(SWING_EARTH, sigma)
        n_18 = trials_for_offset(SWING_18KM, sigma)
        years = n_earth * 10.0 / 3.156e7
        span = f"{years:12.1f} yr" if years >= 1.0 else f"{n_earth * 10.0 / 86400:12.2f} d"
        print(f"{name:22s} {sigma * 1e3:7.3f} ms {n_earth:15.3g} {span:>15s} {n_18:15.3g}")
    assert trials_for_offset(SWING_EARTH, 30.0e-3) > 1e6, "a button press cannot resolve the swing"
    assert trials_for_offset(SWING_EARTH, 1.0e-9) < 1.0, "a photon detector resolves it in one trial"
    print("\nthe EEG arm if pairs record in parallel, at one trial per 10 s")
    n_eeg = trials_for_offset(SWING_EARTH, 5.0e-3)
    for pairs in (1, 10, 50):
        days = n_eeg * 10.0 / 86400.0 / pairs
        print(f"{pairs:3d} pair(s): {n_eeg / pairs:12.0f} trials each, {days:8.2f} days of recording each")
    assert n_eeg / 50 * 10.0 / 86400.0 < 1.0, "fifty pairs should bring it inside a day each"
    print("so the arm is reachable only by pooling across pairs, and pooling assumes every pair shows the")
    print("same effect, which the tuning reading of toy 62.5 denies. A pooled null would then be")
    print("ambiguous between no effect and an effect that varies by pair, so the arm cannot be rescued")
    print("this way without first settling whether tuning matters, which the match factor there tests")
    print("the jitter that counts is the whole chain's, and in any protocol where a person reports, the")
    print("person is the slowest element, so 30 ms governs it however good the apparatus. That puts the")
    print("swing at millions of trials for a behavioural design and one trial for a detector, which is why")
    print("the bounds in toy 22.2 come from quantum optics. A millisecond-grade channel with no person in")
    print("it would need only thousands, so the timing arm is worth building only without a human in the")
    print("loop, and a behavioural experiment should test the distance and shielding arms instead")


def main(quick=False):
    distance_scaling_block()
    sidereal_block()
    clock_block()
    print(f"\n[figure] a 30 ms button press needs {trials_for_offset(SWING_EARTH, 30.0e-3):.3g} trials to see the daily swing across the Earth")
    jitter = np.logspace(-9, -1, 40 if quick else 120)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.loglog(jitter * 1e3, np.maximum(1.0, trials_for_offset(SWING_EARTH, jitter)))
    for name, sigma in CHANNELS:
        n = max(1.0, trials_for_offset(SWING_EARTH, sigma))
        ax.plot(sigma * 1e3, n, "o", color="tab:red", ms=4)
        left = sigma > 1.0e-6
        ax.annotate(name, (sigma * 1e3, n), fontsize=7, textcoords="offset points",
                    xytext=(-6, 4) if left else (4, 6), ha="right" if left else "left")
    ax.set(xlabel="timing jitter of the whole chain (ms)", ylabel="trials needed",
           title="Why the timing test cannot have a person in it")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
