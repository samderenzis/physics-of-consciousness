"""Level 4 - if a message can reach the past, what keeps the past consistent?
Status: [Speculative] (labels as in the README's label table).

A one-bit telepathic message m arrives from the future; the receiver then
acts, and the action decides what is sent back. With probability q the
receiver "bilks": does the opposite of what the message said (the bilking
test of section 20). Two consistency rules from the physics of closed
time-like curves:

  * Deutsch (1991): the loop bit must be a fixed point of the round trip as a
    probability distribution. For any q > 0 the only fixed point is 50/50,
    so the message carries no information: hits sit at chance.
  * Post-selection (Lloyd et al. 2011): only self-consistent histories occur,
    so the message is always right, but the bilking choice is suppressed:
    its observed rate falls from q to 0, whatever device makes the choice.

The toy prints, for a range of q, the hit rate and the information per
message under each rule, and the observed bilking rate. The two rules
predict opposite things for the same experiment, so a bilking test does not
only rule retrocausal telepathy in or out; it says which rule nature uses.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402


def deutsch_fixed_point(q, a=0.5, iters=10000):
    """Probability the loop bit equals the true target; round trip flips agreement with prob q."""
    p = a
    for _ in range(iters):
        p_new = (1 - q) * p + q * (1 - p)
        if abs(p_new - p) < 1e-15:
            break
        p = p_new
    return p


def binary_entropy(p):
    p = np.clip(p, 1e-15, 1 - 1e-15)
    return -(p * np.log2(p) + (1 - p) * np.log2(1 - p))


def postselected(q, n, gen):
    """Simulate: draw bilk choices; keep only consistent histories (no bilk)."""
    bilk = gen.random(n) < q
    kept = ~bilk
    return float(kept.mean()), 0.0       # fraction of histories that survive; observed bilk rate


EARTH_D = 1.2742e7            # m, Earth's diameter
GEO = 4.2164e7                # m, geostationary orbital radius
LEADS = [("reported urge before the act (Libet et al. 1983)", 0.200),
         ("ramp onset to reported urge (Libet et al. 1983)", 0.350),
         ("ramp onset before the act (Libet et al. 1983)", 0.550),
         ("imaging decodes the choice (Soon et al. 2008)", 7.0)]


def closing_radius(lead, c=None):
    """Largest separation (m) at which an ordinary light-speed reply still beats the lead."""
    from _common import C as _C
    return (c or _C) * lead / 2.0


MOON = 3.844e8                # m, mean Earth-Moon distance (Williams & Boggs 2016)
MARS_CLOSEST = 5.46e10        # m, Mars at its closest approach


def frame_safe_radius(lead, c=None):
    """Largest separation (m) at which "the message came first" means the same in every frame.

    Two events are time-ordered in every inertial frame only if light can get from
    the earlier one to the later one, that is if their separation is at most c
    times the interval between them. So a message that arrives a lead L before the
    sender's thought has an observer-independent order only inside r = c L. Beyond
    that the two events are spacelike separated, their order is a matter of frame,
    and "before the thought formed" stops being a fact about the world.

    Note what this is not: it is not the closing radius. Closing the loop needs a
    reply as well as a message, so it asks for c L / 2, which is half of this. Any
    separation at which the bilking test of this toy can be run therefore has an
    unambiguous ordering with a factor of two to spare, and that factor is exactly
    the return leg.
    """
    from _common import C as _C
    return (c or _C) * lead


def frame_ordering_block():
    print("\nif the arrival beats the thought by a lead L, how far apart can the two people be")
    print("and still have every observer agree which came first? Only inside r = c L.")
    print(f"{'lead time':48s} {'lead':>8s} {'frame-safe radius':>19s} {'Earth diameters':>17s}"
          f" {'loop radius':>14s}")
    for name, lead in LEADS:
        r = frame_safe_radius(lead)
        print(f"{name:48s} {lead * 1e3:6.0f} ms {r / 1e3:16.4g} km {r / EARTH_D:17.1f}"
              f" {closing_radius(lead) / 1e3:11.4g} km")
    for _, lead in LEADS:
        assert abs(frame_safe_radius(lead) / closing_radius(lead) - 2.0) < 1e-12, (
            "the loop-closing condition is exactly twice as strict as frame-safe ordering")
    from _common import C as _C
    earth_light = EARTH_D / _C
    moon_light = MOON / _C
    mars_light = MARS_CLOSEST / _C
    assert frame_safe_radius(min(L for _, L in LEADS)) > EARTH_D, (
        "every lead in the record keeps the ordering frame-safe anywhere on Earth")
    clears_moon = [n for n, L in LEADS if frame_safe_radius(L) > MOON]
    assert len(clears_moon) == 1, "only the imaging lead reaches the Moon"
    assert not [n for n, L in LEADS if frame_safe_radius(L) > MARS_CLOSEST], (
        "no lead in the record reaches Mars")
    print(f"the Earth's own crossing time is {earth_light * 1e3:.1f} ms, so every lead in the record")
    print(f"clears it; the Moon needs a lead of {moon_light:.3f} s and Mars at its closest"
          f" {mars_light:.0f} s.")
    # How far short the record falls of Mars: section 22 stated this ratio and divided it
    # in the prose, which left the one figure in the sentence uncomputed.
    best_lead = max(L for _, L in LEADS)
    shortfall = mars_light / best_lead
    print(f"The best lead in the record is {best_lead:.0f} s, so Mars needs"
          f" {shortfall:.1f} times more lead than anyone has reported.")
    assert shortfall > 26.0, "the record must fall at least 26-fold short of Mars"
    print("Of the leads above only the imaging one reaches the Moon, and nothing in the record reaches")
    print("Mars, which puts the pre-formation claim in tension with the distance-independence claim it")
    print("travels with: at the canonical 550 ms the ordering is a fact about the world out to"
          f" {frame_safe_radius(0.550) / 1e3:.4g} km")
    print("and no further, which is less than half the way to the Moon. The escape is to say the order")
    print("is the one a preferred frame measures, and then the pre-formation version is no longer")
    print("neutral between section 22's frameworks: it needs one that picks a frame out, and those are")
    print("the ones the 2008 optics bound already holds to 10^4 c (toy 22.2)")


def trials_to_separate_rules(q, target=1e-6):
    """Trials needed to separate the two rules, at a planned bilking rate q.

    Post-selection predicts every message right and the bilking rate suppressed to zero;
    Deutsch predicts chance hits and bilking at the planned rate. So two counts decide it,
    and each is a run of one outcome: n straight hits has probability 0.5^n under Deutsch,
    and n trials with no bilk has probability (1 - q)^n if nothing suppresses the choice.
    """
    n_hits = int(np.ceil(np.log(target) / np.log(0.5)))
    n_bilk = int(np.ceil(np.log(target) / np.log(1.0 - q)))
    return n_hits, n_bilk


def sample_size_block():
    print("\nhow many trials separate the two rules, if either is right")
    print(f"{'planned bilk rate q':22s} {'hits run':>10s} {'no-bilk run':>13s} {'trials needed':>15s}")
    for q in (0.2, 0.5, 0.8):
        n_hits, n_bilk = trials_to_separate_rules(q)
        print(f"{q:22.2f} {n_hits:10d} {n_bilk:13d} {max(n_hits, n_bilk):15d}")
    assert max(trials_to_separate_rules(0.5)) <= 20, "at q = 0.5 twenty trials should do it"
    print("at one chance in a million, twenty trials settle it at q = 0.5, because each rule predicts an")
    print("unbroken run of one outcome and a run is the cheapest thing in statistics to rule out. The")
    print("arm costs nothing next to the timing arm's millions (toy 22.5), and what it buys is not")
    print("whether telepathy is real but which consistency rule nature uses, if the loop exists at all")


def lead_block():
    print("\nif the message arrives before the sender's thought has formed, how far apart can they be")
    print("and still close the loop with an ordinary reply, at light speed, no exotic return channel?")
    print(f"{'lead time':48s} {'lead':>8s} {'closing radius':>16s} {'Earth diameters':>17s}")
    for name, lead in LEADS:
        r = closing_radius(lead)
        print(f"{name:48s} {lead * 1e3:6.0f} ms {r / 1e3:13.0f} km {r / EARTH_D:17.1f}")
    assert closing_radius(0.200) > EARTH_D, "even the shortest lead reaches past the Earth"
    assert closing_radius(0.200) < GEO, "but not as far as geostationary orbit"
    print("every lead in the record closes the loop anywhere on Earth, because 42.5 ms there and back is")
    print("well inside 200 ms; the shortest lead stops short of geostationary orbit, so an orbital arm is")
    print("the one place the loop would open again (toy 22.1 for the ordering, section 20 for the ramp,")
    print("whose onset Schurger et al. 2012 reads as an artefact of averaging backwards from a threshold)")


def main(quick=False):
    gen = rng(2204)
    qs = np.array([0.0, 0.01, 0.1, 0.3, 0.5])
    lead_block()
    frame_ordering_block()
    sample_size_block()
    print(f"{'bilk q':>7s} {'Deutsch hits':>13s} {'Deutsch bits':>13s} {'post-sel. hits':>15s} "
          f"{'post-sel. bilk rate':>20s} {'weight kept':>12s}")
    for q in qs:
        h = deutsch_fixed_point(q, a=1.0)
        bits = 1 - binary_entropy(h)
        kept, b = postselected(q, 2000 if quick else 200000, gen)
        print(f"{q:7.2f} {h:13.3f} {bits:13.3f} {1.0:15.3f} {b:20.3f} {kept:12.3f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    qq = np.linspace(0, 0.5, 101)
    ax.plot(qq, [deutsch_fixed_point(q, a=1.0) for q in qq], label="Deutsch: hit rate")
    ax.plot(qq, np.ones_like(qq), label="post-selection: hit rate")
    ax.plot(qq, np.zeros_like(qq), "--", label="post-selection: observed bilking")
    ax.plot(qq, qq, ":", label="bilking intended")
    ax.set(xlabel="intended bilking rate q", ylabel="rate",
           title="Two consistency rules, opposite predictions")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
