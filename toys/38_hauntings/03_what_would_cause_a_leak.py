"""Level 3 - What would make a leak more likely, and when.

Status: [Speculative] throughout. If something leaks in, three questions
follow: where, when, and why in bursts. Physics has worked answers for weakly
coupled systems, and each answer carries a signature a logged case could be
tested against. This toy works out those signatures.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

# Each cause, its physics precedent, and the pattern it predicts in reports.
CAUSES = (
    ("a thin spot", "tunnelling falls off exponentially with barrier width",
     "a few fixed places, with sharp edges: a step across a threshold should "
     "change everything"),
    ("resonance", "hidden-photon conversion peaks where the plasma frequency "
     "matches the hidden mass",
     "particular conditions rather than particular places: humidity, "
     "temperature or time of day should select"),
    ("an anchor", "a strong pattern on our side acting as an antenna",
     "clustering around deaths, people and specific objects, and following "
     "a person when they move"),
    ("a quiet noise floor", "a weak signal shows when the background drops",
     "night, stillness and empty houses, with no dependence on place at all"),
    ("build and release", "stick-slip, capacitors, avalanches near a critical "
     "point",
     "quiet between events, size growing with the wait, and a heavy tail"),
)


def tunnelling_block():
    """How sharply a thin spot would have to be a place rather than a region."""
    print("Where: how sharp a thin spot would be")
    print()
    # Tunnelling amplitude falls as exp(-2 k d). Take a decay length of 1 cm
    # purely to show the shape; the point is the exponent, not the scale.
    decay = 0.01
    for d_cm in (0, 1, 2, 5, 10):
        rate = np.exp(-2.0 * (d_cm / 100.0) / decay)
        print(f"  {d_cm:3d} cm further from the thin spot: rate x {rate:10.3e}")
    print()
    at_20 = np.exp(-2.0 * 0.20 / decay)
    at_100 = np.exp(-2.0 * 1.00 / decay)
    print("  An exponential has no middle. On a 1 cm decay length, 20 cm is")
    print(f"  already a factor of {1.0 / at_20:.1e} and a metre is {1.0 / at_100:.1e},")
    print("  so a tunnelling leak predicts a few hard-edged places and not a")
    print("  haunted house. That is checkable: map")
    print("  where reports happen to the nearest 10 cm and see whether the edges")
    print("  are sharp. Nobody has published such a map.")
    return np.exp(-2.0 * 0.2 / decay)


def resonance_block():
    """Why a resonant leak would select conditions rather than places."""
    print()
    print("When: how narrow a resonance would be")
    print()
    # A resonance of quality Q passes a band of width f/Q.
    for q in (10, 100, 1000):
        print(f"  a resonance of quality {q:5d} passes {100.0 / q:6.2f} per cent"
              f" of its centre frequency")
    print()
    print("  The real precedent is hidden-photon conversion, which peaks where")
    print("  the plasma frequency of the medium matches the hidden mass. In a")
    print("  room that plasma frequency depends on the free-charge density, so")
    print("  humidity and ionisation would tune it. A resonant leak therefore")
    print("  predicts that the SAME room works on some days and not others, and")
    print("  that the days correlate with a measurable: humidity, temperature,")
    print("  or the mains being on. A logger would settle it in a month.")
    return 100.0 / 100


def burst_block(quick):
    """What build and release would look like in a log of events."""
    print()
    print("Why in bursts: what stored-then-released looks like")
    print()
    gen = rng(38)
    n = 4000 if not quick else 800
    # A simple loading model: stress accumulates at a steady rate and releases
    # when it crosses a threshold that is itself jittered. Event size tracks
    # the stress released, so size and waiting time are coupled.
    stress, last, sizes, waits = 0.0, 0, [], []
    for t in range(n):
        # The loading rate itself varies, so size and wait are coupled but
        # not identical. A model where they are identical proves nothing.
        stress += gen.uniform(0.2, 1.8)
        if stress > gen.uniform(5.0, 200.0):
            sizes.append(stress)
            waits.append(t - last)
            last = t
            stress = 0.0
    sizes = np.array(sizes)
    waits = np.array(waits)
    corr = float(np.corrcoef(waits, sizes)[0, 1]) if len(sizes) > 2 else 0.0
    print(f"  {len(sizes)} events over {n} time steps")
    print(f"  mean wait {waits.mean():.1f}, mean size {sizes.mean():.1f}")
    print(f"  correlation between the wait and the next event's size:"
          f" {corr:+.3f}")
    print(f"  largest event {sizes.max():.0f}, median {np.median(sizes):.0f},"
          f" so a ratio of {sizes.max() / np.median(sizes):.1f}")

    # A plain store gives no heavy tail. Only a system poised at its own
    # critical point does, and the difference matters, because the heavy tail
    # is the signature people quote. The canonical model for that is a
    # critical branching process: one nudge, each active element waking on
    # average one more. It is also section 19's model for neuronal avalanches,
    # so the two sections share a mechanism here and not merely a word.
    av = []
    for _ in range(3000 if not quick else 600):
        active, total = 1, 1
        while active and total < 100000:
            active = int(gen.poisson(1.0 * active))
            total += active
        av.append(total)
    av = np.array(av)
    print()
    print(f"  A plain store gives sizes between {sizes.min():.0f} and"
          f" {sizes.max():.0f}, a ratio of {sizes.max() / np.median(sizes):.1f},")
    print("  which is NOT a heavy tail: a store with a threshold has a typical")
    print("  event size. Running a critical branching process beside it, where")
    print("  one nudge wakes on average one more element, gives"
          f" {len(av)} cascades")
    print(f"  between {av.min():.0f} and {av.max():.0f}, a ratio of"
          f" {av.max() / np.median(av):.0f} to the median, with"
          f" {100.0 * (av == 1).mean():.0f} per cent of them")
    print("  stopping at the first step. That is the heavy tail.")
    print()
    print("  So build-and-release splits in two, and the split is testable:")
    print("    a plain store predicts a typical event size and a strong")
    print("      wait-to-size coupling, which here is r = %+.2f" % corr)
    print("    a near-critical system predicts a heavy tail and a weak coupling")
    print("  The heavy tail that gets quoted belongs to the second, not the")
    print("  first, and a log of event sizes would say which, if one existed.")
    print()
    print("  Three signatures, all testable in a log with timestamps:")
    print("    1. the size of an event grows with the time since the last")
    print("    2. whether sizes have a typical scale or a heavy tail")
    print("    3. quiet stretches between clusters, not a steady rate")
    print()
    print("  One published case has the timestamps for the third, the 1897 house")
    print("  diary of toy 69.3: it comes in bursts, but nights and stays explain")
    print("  them. None was found that records sizes, which the first two need.")
    return sizes, waits, corr


def pattern_block():
    """Each cause against the pattern it predicts."""
    print()
    print("Each cause, and the pattern it would leave in the reports")
    print()
    for name, precedent, pattern in CAUSES:
        print(f"  {name}")
        print(f"    precedent: {precedent}")
        print(f"    predicts:  {pattern}")
    print()
    print("  These are not variations of one claim. A thin spot says place and")
    print("  not time; a quiet floor says time and not place; an anchor says")
    print("  person and not either. A hundred logged cases with locations and")
    print("  timestamps would separate them, and a hundred such cases exist in")
    print("  the popular literature without the locations or the timestamps.")
    return len(CAUSES)


# If something reaches in, what would our own reaching out look like from the other
# side? Reciprocity is the natural answer and it is weaker than it sounds, so this block
# separates what reciprocity actually fixes from what it leaves open.
KT_BODY = 1.380649e-23 * 310.0     # J, the thermal quantum at body temperature
TORCH_WORK = 2.5e-9                # J, closing a barely-open torch contact (profile page)
CUP_WORK = 1.031                   # J, throwing a cup across a room (profile page)
NOISE_RATIOS = (1e-6, 1e-3, 1.0, 1e3, 1e6)   # their noise floor over ours, unknown
WHOLE_SIZES = (1.0, 1e3, 1e6, 1e9, 1e12)     # how many times larger their whole is


def visibility(coupling_work, noise, share=1.0):
    """How far one touch stands above the receiver's own noise, after dilution."""
    return coupling_work * share / noise


def reciprocity_block():
    """What a shared coupling constant does and does not settle about what each side sees."""
    print()
    print("if they reach us, what would our reaching out look like to them?")
    print("  Reciprocity is real but narrow. A coupling written in a Lagrangian is the")
    print("  same both ways, as Newton's third law, detailed balance and Kirchhoff's")
    print("  law all are, so one number is fixed. What each side SEES is that number")
    print("  divided by its own noise, and nothing fixes the noise.")
    ours = visibility(TORCH_WORK, KT_BODY)
    print(f"  the smallest reported effect, a torch contact, is {TORCH_WORK:.1e} J,")
    print(f"  which stands {ours:.2e} times above our own thermal quantum of"
          f" {KT_BODY:.2e} J")
    print("  the same work, seen against a noise floor unlike ours:")
    for ratio in NOISE_RATIOS:
        theirs = visibility(TORCH_WORK, KT_BODY * ratio)
        print(f"    their floor {ratio:8.0e} times ours -> they see it"
              f" {theirs / ours:8.0e} times as strongly as we do")
    print("  and if our part is a sample of a larger whole, each touch is spread thin:")
    for size in WHOLE_SIZES:
        print(f"    a whole {size:8.0e} times ours -> each touch reaches"
              f" {1.0 / size:8.0e} of it")
    span = (NOISE_RATIOS[-1] / NOISE_RATIOS[0]) * WHOLE_SIZES[-1]
    print(f"  Those two unknowns alone span {span:.0e}, before any difference in where")
    print("  their tipping points sit or how fast their time runs. So the symmetric")
    print("  picture needs three unpinned ratios all to be near one, and reciprocity")
    print("  pins none of them: it fixes the coupling and says nothing about visibility.")
    print("  One case is settled, and it is this study's own. Section 33 concluded the")
    print("  coupling must be read-only with respect to matter, because anything that")
    print("  moved matter enough to see would have been measured. Read one way, our touches are not")
    print("  events there at all: we are continuously legible to them, which is the")
    print("  opposite of haunting rather than its mirror. Read the other way, section")
    print("  38's own torch and thrown cup move matter, so these two sections do not")
    print(f"  agree about the coupling, and the {CUP_WORK / TORCH_WORK:.1e} span between")
    print("  the two reported effects is where the disagreement shows.")
    return ours, span, CUP_WORK / TORCH_WORK


def main(quick=False):
    print(toy_title(__file__))
    print()
    falloff = tunnelling_block()
    band = resonance_block()
    sizes, waits, corr = burst_block(quick)
    causes = pattern_block()
    _seen, span, _reach = reciprocity_block()

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    ax.scatter(waits, sizes, s=10, alpha=0.4, color="0.35")
    ax.set_xlabel("time since the previous event")
    ax.set_ylabel("size of the event")
    ax.set_title(f"Build and release couples the two (r = {corr:+.2f})")
    ax.grid(alpha=0.3)

    bx.hist(sizes, bins=40, color="0.45")
    bx.set_yscale("log")
    bx.set_xlabel("event size")
    bx.set_ylabel("how many")
    bx.set_title("Many small, few large")
    bx.grid(alpha=0.3, axis="y")
    savefig(fig, __file__)

    print()
    print(f"[figure] a thin spot falls off by {falloff:.1e} over 20 cm, a resonance")
    print(f"         passes {band:.2f} per cent of its band, and build-and-release")
    print(f"         couples wait to size at r = {corr:+.2f}; {causes} causes, {causes} patterns")
    return falloff, band, corr, causes


if __name__ == "__main__":
    main(quick=quick_flag())
