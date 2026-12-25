"""Level 5 - one blind design that tells the candidate mechanisms apart.
Status: [Proposed here] (labels as in the README's label table).

Four-choice blind trials (chance 25 %) in a factorial design: distance
(same building or opposite sides of the Earth), shielding (none or a
shielded room) and "match" (sender and receiver trained to a shared state,
or not). Each candidate mechanism of section 22 predicts a pattern of hit
rates; the effect size is a placeholder, a hit rate of 32 % in the best
condition, the ganzfeld figure of section 13.

  null              25 % everywhere
  ordinary carrier  falls with distance as received power ~ 1 / r^2 and
                    with shielding (assumed above about 1 MHz, where a
                    shielded room blocks it; toy 22.3); arrives after the
                    light time
  shared mode       no distance or shielding effect; depends on match
  (outside space-   (a resonance of width Gamma: hits fall as detuning grows)
   time, "tuning")
  preferred-frame   no distance effect; a timing offset of tens of
  signal            microseconds that swings with the sidereal day (toy 22.2)

The toy prints each model's predicted hit rates and the number of trials per
cell needed to tell each pair apart at alpha = 0.005, power 0.8, using the
contrast where they differ most. A timing arm at antipodal sites adds the
decisive check between "instant" and "at light speed": 42.5 ms apart, against
an event-related timing jitter of about 30 ms (placeholder).

REMOTE VIEWING THE SUN: "NOW" OR "AS THE LIGHT LEFT"? The Sun is a natural
distant target whose state changes on a scale of minutes: whether a flare
is in progress. Light takes 8.32 min to arrive, while every reasonable frame
agrees on the Sun's "now" to within a second (toy 22.2). A viewer asked at
time t whether a flare is under way can match
  lag 0          the Sun's state now (a link that ignores light speed),
  lag -8.32 min  the state a telescope shows at t (light-bound), or
  lag +F         the state shown in the feedback seen later (section 18).
The Sun's flare state is modelled as a two-state Markov process (mean flare
10 min, mean quiet 90 min: placeholders), whose correlation falls as
exp(-|lag| / tau) with tau = 9 min. If responses correlate with the state
at the true lag with strength rho0, the toy gives the number of sessions
needed to tell lag 0 from lag -8.32 min at z = 3 with 80 % power, from the
standard error of a difference of two dependent correlations, and checks
one case by simulation.
"""
import itertools
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C  # noqa: E402

Z_A, Z_B = 2.807, 0.842      # two-sided alpha 0.005, power 0.8
H0, H1 = 0.25, 0.32
CELLS = list(itertools.product(("near", "far"), ("open", "shielded"), ("matched", "unmatched")))


def predict(model, cell):
    dist, shield, match = cell
    gain = H1 - H0
    if model == "null":
        return H0
    if model == "ordinary carrier":
        g = gain * (1.0 if dist == "near" else 1e-12) * (1.0 if shield == "open" else 0.05)
        return H0 + g
    if model == "shared mode (tuning)":
        return H0 + gain * (1.0 if match == "matched" else 0.2)
    if model == "preferred-frame signal":
        return H0 + gain
    raise ValueError(model)


def n_per_cell(p1, p2):
    if abs(p1 - p2) < 1e-12:
        return np.inf
    pbar = (p1 + p2) / 2
    return ((Z_A * np.sqrt(2 * pbar * (1 - pbar)) + Z_B * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) / (p1 - p2)) ** 2


SUN_LAG = 499.0 / 60.0                   # min, light time Sun to Earth
ON, OFF = 10.0, 90.0                     # min, mean flare and quiet durations (placeholders)
TAU = 1.0 / (1.0 / ON + 1.0 / OFF)       # min, correlation time of the two-state process


def sessions_needed(rho0, lag=SUN_LAG, tau=TAU, z=3.0, zb=0.8416):
    """Sessions to tell the true lag from one `lag` away, via the difference of two correlations."""
    r_xy = np.exp(-lag / tau)
    diff = rho0 * (1 - r_xy)
    se1 = np.sqrt(2 * (1 - r_xy))
    return ((z + zb) * se1 / diff) ** 2


def simulate_power(rho0, n, trials, rng):
    """Fraction of simulated studies in which lag 0 beats lag -8.3 min at z = 3 (truth: lag 0)."""
    p_on = ON / (ON + OFF)
    wins = 0
    for _ in range(trials):
        s0 = rng.random(n) < p_on                                 # state now
        stay = np.exp(-SUN_LAG / TAU)
        s1 = np.where(rng.random(n) < stay, s0, rng.random(n) < p_on)   # state 8.3 min earlier
        z0 = (s0 - p_on) / np.sqrt(p_on * (1 - p_on))
        noise = rng.standard_normal(n)
        resp = rho0 * z0 + np.sqrt(1 - rho0**2) * noise
        c0 = np.corrcoef(resp, s0)[0, 1]
        c1 = np.corrcoef(resp, s1)[0, 1]
        se = np.sqrt(2 * (1 - np.exp(-SUN_LAG / TAU)) / n)
        wins += (c0 - c1) / se > 3.0
    return wins / trials


def solar_arm(quick):
    print(f"\nremote viewing the Sun: light delay {SUN_LAG:.2f} min, flare-state correlation time {TAU:.1f} min "
          f"(placeholder durations); state 8.32 min apart correlates {np.exp(-SUN_LAG / TAU):.2f}")
    for rho0 in (0.05, 0.1, 0.2, 0.3):
        print(f"  response-state correlation {rho0:.2f}: about {sessions_needed(rho0):7.0f} sessions "
              f"to tell 'now' from 'as the light left'")
    rng = np.random.default_rng(22)
    n = int(np.ceil(sessions_needed(0.2)))
    pw = simulate_power(0.2, n, 200 if quick else 1000, rng)
    print(f"  simulation check at correlation 0.20 with {n} sessions: power {pw:.2f} (target 0.80)")
    print("  a feedback-bound link instead matches the state shown in the feedback, at whatever lag that image has")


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
    """Trials needed to resolve a timing offset of this amplitude against this per-trial jitter."""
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


def clock_requirements(earth_light=None):
    """What each arm needs of its clock, in seconds, derived from the arm's own quantity.

    Each entry is (arm, requirement, what sets it). The point of the list is that
    the four requirements span eight orders of magnitude, and only one of them is
    anywhere near what a clock finds difficult.
    """
    if earth_light is None:
        earth_light = EARTH_DIAMETER / C
    shortest_lead = 0.200     # s, the shortest lead in the record (toy 22.4's LEADS)
    return [
        ("A, separation and shielding", 1.0,
         "the target draw must follow the response lock, so the unit is the trial"),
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
    print("series supports it, and a series that dies at 10 m has already killed the carrier readings")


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
    print("same effect, which the tuning reading in the table above denies. A pooled null would then be")
    print("ambiguous between no effect and an effect that varies by pair, so the arm cannot be rescued")
    print("this way without first settling whether tuning matters, which the match factor above tests")
    print("the jitter that counts is the whole chain's, and in any protocol where a person reports, the")
    print("person is the slowest element, so 30 ms governs it however good the apparatus. That puts the")
    print("swing at millions of trials for a behavioural design and one trial for a detector, which is why")
    print("the bounds in toy 22.2 come from quantum optics. A millisecond-grade channel with no person in")
    print("it would need only thousands, so the timing arm is worth building only without a human in the")
    print("loop, and a behavioural experiment should test the distance and shielding arms instead")


def main(quick=False):
    models = ["null", "ordinary carrier", "shared mode (tuning)", "preferred-frame signal"]
    distance_scaling_block()
    sidereal_block()
    clock_block()
    print("predicted hit rate per cell")
    print(f"{'cell':32s} " + " ".join(f"{m:>22s}" for m in models))
    table = {m: [predict(m, c) for c in CELLS] for m in models}
    for i, c in enumerate(CELLS):
        print(f"{' / '.join(c):32s} " + " ".join(f"{table[m][i]:22.3f}" for m in models))
    print("\ntrials per cell to separate two models (largest single-cell contrast)")
    for a, b in itertools.combinations(models, 2):
        best = min(n_per_cell(x, y) for x, y in zip(table[a], table[b]))
        print(f"{a:24s} vs {b:24s}: {best:8.0f}" if np.isfinite(best) else
              f"{a:24s} vs {b:24s}: same pattern; only the timing arm separates them")
    delta, sigma = 0.0425, 0.030
    n_t = ((Z_A + Z_B) * sigma / delta) ** 2 * 2
    print(f"\ntiming arm: instant vs light speed at antipodes ({delta * 1e3:.1f} ms), jitter {sigma * 1e3:.0f} ms: "
          f"about {np.ceil(n_t):.0f} correct trials per arm")
    solar_arm(quick)
    fig, ax = plt.subplots(figsize=(7, 4))
    x = np.arange(len(CELLS))
    for k, m in enumerate(models):
        ax.bar(x + (k - 1.5) * 0.2, table[m], width=0.2, label=m)
    ax.axhline(H0, color="k", lw=0.6)
    ax.set_xticks(x)
    ax.set_xticklabels(["\n".join(c) for c in CELLS], fontsize=7)
    ax.set(ylabel="predicted hit rate", ylim=(0.2, 0.34), title="Each mechanism leaves a different pattern")
    ax.legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
