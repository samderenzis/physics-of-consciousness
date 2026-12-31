"""Level 3 - if distance does not weaken it, why is it not everyone at once?
Status: [Proposed here] (channel capacity is Established; applying it to a crowd of minds is proposed here).

Night-sky version of the same puzzle: if the universe were endless and light
never faded, the whole sky would blaze (Olbers' paradox). Fall-off is what
makes a voice private. Remove it, as every "nothing travels" reading does,
and a receiver gets every sender at equal strength. With N equal senders the
wanted one has a signal-to-noise ratio of 1/(N - 1), and Shannon's formula
C = B log2(1 + S/N) turns that into a rate.

The toy prices how selective a distance-free link has to be, for the
published effect and for a shared thought, and then tests four rescues that
sounded promising and do not work:
  sharing entanglement beforehand to boost the brain's own faint signal,
  both brains listening to the same planet-wide hum,
  using the correlations empty space already has,
  hidden variables out of balance (how long the imbalance would last).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, H, C, KB, U  # noqa: E402

BAND = 100.0                      # Hz, one neuron's band, as in toy 13.2
PEOPLE = 8.2e9                    # people alive, rounded
RATE_PUBLISHED = 9.913e-6         # bits/s, section 13: 0.0178 bits per half-hour session
RATE_THOUGHT = 10.0               # bits/s, section 13: speed of a reportable thought
HEAD_CEILING = 1329.0             # bits/s, toy 13.2: everything one distant channel can carry
BODY = 310.0                      # K
FLOOR_FIELD = 0.11                # V/m (= mV/mm), section 4's thermal floor on a neuron, 100 Hz band


def rate_in_crowd(n_people, selectivity=1.0, band=BAND):
    """Bits/s from one wanted sender among n equal ones, the rest turned down by `selectivity`."""
    return band * np.log2(1.0 + selectivity / (n_people - 1.0))


def selectivity_needed(rate, n_people, band=BAND):
    """How much stronger the wanted person must come through than a random stranger."""
    return np.expm1(rate / band * np.log(2)) * (n_people - 1.0)


def g(n):
    """Entropy in bits of a thermal mode holding n quanta on average."""
    return (n + 1) * np.log2(n + 1) - n * np.log2(n)


def assisted_gain(ns):
    """Most that pre-shared entanglement can multiply a signal drowned in noise (Shi et al. 2020)."""
    return (1.0 + ns) * np.log1p(1.0 / ns)


def crowd_block():
    print("1. the crowd")
    c0 = rate_in_crowd(PEOPLE)
    print(f"  one sender among {PEOPLE:.1e} equal ones: {c0:.2e} bits/s, "
          f"{RATE_PUBLISHED / c0:.0f} times too little even for the published effect")
    out = {}
    for name, r in (("published effect", RATE_PUBLISHED), ("a shared thought", RATE_THOUGHT)):
        s = selectivity_needed(r, PEOPLE)
        out[name] = s
        print(f"  {name:17s}: the right person must come through {s:.3g} times stronger than a stranger"
              f" ({10 * np.log10(s):.1f} dB, {np.log2(s):.1f} yes/no questions' worth of tuning)")
        assert abs(rate_in_crowd(PEOPLE, s) / r - 1) < 1e-6
    n_max = 1.0 + 1.0 / np.expm1(RATE_PUBLISHED / BAND * np.log(2))
    print(f"  with no tuning at all the published effect survives only if fewer than {n_max:.2e} people are 'on'")
    print(f"  naming one person among everyone alive takes {np.log2(PEOPLE):.1f} bits")
    fair = HEAD_CEILING / PEOPLE
    print(f"  even a perfect receiver sharing its whole {HEAD_CEILING:.0f} bits/s out fairly gives each sender"
          f" {fair:.1e} bits/s, {RATE_PUBLISHED / fair:.0f} times too little")
    print("  nothing here depends on how strong the link is: turning everyone up together changes nothing")
    return out, fair


def rescue_block():
    print("\n2. four rescues that do not work")
    # a. entanglement-assisted boost of the brain's own signal: 10 Hz, radiated power 1e-9 of thermal (toy 22.3)
    quanta_thermal = KB * BODY / (H * 10.0)
    ns = 1e-9 * quanta_thermal
    gain = assisted_gain(ns)
    # check the limiting formula against the exact capacities at a point where rounding is harmless
    k, nb, n0 = 0.01, 1000.0, 0.01
    n1 = k * n0 + nb
    d = np.sqrt((n0 + n1 + 1) ** 2 - 4 * k * n0 * (n0 + 1))
    exact = (g(n0) + g(n1) - g((d - 1 + n1 - n0) / 2) - g((d - 1 - n1 + n0) / 2)) / (g(n1) - g(nb))
    print(f"  a. entanglement boost: the brain's 10 Hz signal already holds about {ns:.0f} quanta per mode,"
          f" so the most it can gain is a factor of {gain:.3f}")
    print(f"     (the formula gives {assisted_gain(n0):.3f} and the exact capacities {exact:.3f} at a test point);"
          " it needed 9,300")
    assert abs(exact / assisted_gain(n0) - 1) < 0.02
    # b. both heads hear the same Schumann hum: 1 pT at 7.8 Hz, induced field E = omega B r / 2
    lam = C / 7.8
    same = np.sinc(2 * 1.0e6 / lam)
    e_in = 2 * np.pi * 7.8 * 1e-12 * 0.1 / 2
    rate_hum = BAND * np.log2(np.e) * (e_in / FLOOR_FIELD) ** 2
    print(f"  b. shared planetary hum: two heads 1,000 km apart do hear the same hum (agreement {same:.3f}),"
          f" but it reaches a neuron at {e_in:.1e} V/m against a floor of {FLOOR_FIELD} V/m:")
    print(f"     {rate_hum:.1e} bits/s, {RATE_PUBLISHED / rate_hum:.1e} times too little")
    # c. vacuum correlations: zero-point share of the noise a warm body already makes at 40 Hz
    zero = 0.5 * H * 40.0 / (KB * BODY)
    print(f"  c. empty space is already correlated, but at 40 Hz that is {zero:.1e} of the thermal noise in a warm head")
    # d. hidden variables out of balance: relaxation time ~ L sqrt(m / 2E) (Towler, Russell & Valentini 2012)
    print("  d. hidden variables out of balance settle in about one crossing time:")
    worst = 0.0
    for name, mass in (("hydrogen", 1.0), ("carbon", 12.0), ("calcium", 40.0)):
        t = 1e-9 * np.sqrt(mass * U / (KB * BODY))
        worst = max(worst, t)
        print(f"     {name:9s} in a 1 nm space at body heat: {t:.1e} s")
    print(f"     so the imbalance would have to be renewed {1800 / worst:.0e} times in one half-hour session")
    return {"no tuning\n(crowd)": RATE_PUBLISHED / rate_in_crowd(PEOPLE),
            "brain's own field\nplus entanglement": 9303.5 / gain,
            "shared planetary\nhum": RATE_PUBLISHED / rate_hum}


def main(quick=False):
    need, fair = crowd_block()
    short = rescue_block()
    fig, ax = plt.subplots(1, 2, figsize=(12.5, 4.7))
    n = np.logspace(0.31, 11, 60 if quick else 300)
    ax[0].loglog(n, rate_in_crowd(n), color="#1f5fa8", lw=2, label="no tuning")
    ax[0].loglog(n, rate_in_crowd(n, need["published effect"]), "--", color="#1f5fa8",
                 label=f"right person {need['published effect']:.0f} times stronger")
    ax[0].loglog(n, rate_in_crowd(n, need["a shared thought"]), ":", color="#1f5fa8",
                 label="right person 590 million times stronger")
    ax[0].axhline(RATE_PUBLISHED, color="#c2571a", lw=1)
    ax[0].axhline(RATE_THOUGHT, color="#c2571a", lw=1)
    ax[0].text(2.3, RATE_PUBLISHED * 0.22, "published effect", color="#8a3b0e", fontsize=8)
    ax[0].text(3e5, RATE_THOUGHT * 1.7, "a shared thought", color="#8a3b0e", fontsize=8)
    ax[0].axvline(PEOPLE, color="0.6", lw=0.8)
    ax[0].text(PEOPLE * 0.7, 2e-9, "everyone alive", fontsize=8, ha="right", va="bottom")
    ax[0].set(xlabel="people sending at the same strength", ylabel="bits a second from the one you want",
              ylim=(1e-9, 1e8))
    ax[0].legend(fontsize=8, loc="upper right")
    ax[0].set_title("Without fall-off, everybody is next to you", fontsize=10)
    ax[1].barh(range(len(short)), list(short.values()), color=["#1f5fa8", "0.6", "0.6"])
    ax[1].set_yticks(range(len(short)), list(short), fontsize=9)
    ax[1].set_xscale("log")
    ax[1].set_xlim(1, 1e18)
    for i, v in enumerate(short.values()):
        label = f"{v:,.0f}" if v < 1e6 else f"{v:.0e}"
        ax[1].text(v * 1.6, i, label + " times short", va="center", fontsize=8)
    ax[1].invert_yaxis()
    ax[1].set(xlabel="times too weak for the published effect")
    ax[1].set_title("What each idea falls short by", fontsize=10)
    savefig(fig, __file__)
    return fair


if __name__ == "__main__":
    main(quick=quick_flag())
