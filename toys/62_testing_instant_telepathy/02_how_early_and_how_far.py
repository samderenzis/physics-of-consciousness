"""Level 2 - if the message beats the thought, how far apart can the two people be?
Status: [Speculative] (labels as in the README's label table).

A thought takes time to form. If a link delivers it a lead L before its sender is
aware of it, one distance follows from L and the speed of light alone. Inside c L the
receiver can tell the sender about it by an ordinary reply before the thought arrives,
so the loop closes with a telephone. Inside the same c L every observer agrees that
the message came first: both ask only whether light can cross the gap within the lead.
A sender who has to read the reply and react to it needs a longer lead, and the toy
prices that too. The leads are the ones on record: the reported urge and the
readiness ramp of Libet et al. (1983), and the imaging of Soon et al. (2008).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C  # noqa: E402

EARTH_D = 1.2742e7            # m, Earth's diameter
REACT = 0.25                  # s, a simple human reaction (round figure, for illustration)
LEADS = [("reported urge before the act (Libet et al. 1983)", 0.200),
         ("ramp onset to reported urge (Libet et al. 1983)", 0.350),
         ("ramp onset before the act (Libet et al. 1983)", 0.550),
         ("imaging decodes the choice (Soon et al. 2008)", 7.0)]
MOON = 3.844e8                # m, mean Earth-Moon distance (Williams & Boggs 2016)
MARS_CLOSEST = 5.46e10        # m, Mars at its closest approach


def closing_radius(lead):
    """Largest separation (m) at which an ordinary light-speed reply still beats the lead.

    The receiver has the message at T - L, where T is when the sender's thought forms.
    The reply sets out then and lands at T - L + r / c, which is before T when r < c L.
    """
    return C * lead


def frame_safe_radius(lead):
    """Largest separation (m) at which "the message came first" means the same in every frame.

    Two events are time-ordered in every inertial frame only if light can get from
    the earlier one to the later one, that is if their separation is at most c
    times the interval between them. So a message that arrives a lead L before the
    sender's thought has an observer-independent order only inside r = c L. Beyond
    that the two events are spacelike separated, their order is a matter of frame,
    and "before the thought formed" stops being a fact about the world.

    This is the closing radius again, and that is no accident: a reply can beat the
    thought exactly when light can cross the gap within the lead. Any separation at
    which the bilking test of toy 62.1 can be run therefore has an unambiguous ordering.
    """
    return C * lead


def lead_block():
    print("\nif the message arrives before the sender's thought has formed, how far apart can they be")
    print("and still close the loop with an ordinary reply, at light speed, no exotic return channel?")
    print(f"{'lead time':48s} {'lead':>8s} {'closing radius':>16s} {'Earth diameters':>17s}")
    for name, lead in LEADS:
        r = closing_radius(lead)
        print(f"{name:48s} {lead * 1e3:6.0f} ms {r / 1e3:13.0f} km {r / EARTH_D:17.1f}")
    assert closing_radius(0.200) > EARTH_D, "even the shortest lead reaches past the Earth"
    assert closing_radius(0.550) < MOON < closing_radius(7.0), "the Moon separates the leads"
    one_way = EARTH_D / C
    left = min(L for _, L in LEADS) - one_way
    print("every lead in the record closes the loop anywhere on Earth, because the reply takes at most"
          f" {one_way * 1e3:.1f} ms;")
    print("the Moon is out of reach of the three short leads and inside the longest, so it separates them")
    print(f"at the shortest lead {left * 1e3:.1f} ms is left for the sender, less than a simple reaction"
          f" of about {REACT * 1e3:.0f} ms,")
    print("so with a person in the loop the test needs one of the longer leads")
    assert left < REACT < 0.350 - one_way, "the shortest lead is too short for a person, the next is not"
    print("(toy 22.1 for the ordering, section 20 for the ramp, whose onset Schurger et al. 2012 reads")
    print("as an artefact of averaging backwards from a threshold)")


def frame_ordering_block():
    print("\nif the arrival beats the thought by a lead L, how far apart can the two people be")
    print("and still have every observer agree which came first? Only inside r = c L.")
    print(f"{'lead time':48s} {'lead':>8s} {'frame-safe radius':>19s} {'Earth diameters':>17s}")
    for name, lead in LEADS:
        r = frame_safe_radius(lead)
        print(f"{name:48s} {lead * 1e3:6.0f} ms {r / 1e3:16.4g} km {r / EARTH_D:17.1f}")
    print("(the same distances as above: a reply can beat the thought exactly when the order is agreed)")
    earth_light = EARTH_D / C
    moon_light = MOON / C
    mars_light = MARS_CLOSEST / C
    assert frame_safe_radius(min(L for _, L in LEADS)) > EARTH_D, (
        "every lead in the record keeps the ordering frame-safe anywhere on Earth")
    clears_moon = [n for n, L in LEADS if frame_safe_radius(L) > MOON]
    assert len(clears_moon) == 1, "only the imaging lead reaches the Moon"
    assert not [n for n, L in LEADS if frame_safe_radius(L) > MARS_CLOSEST], (
        "no lead in the record reaches Mars")
    print(f"the Earth's own crossing time is {earth_light * 1e3:.1f} ms, so every lead in the record")
    print(f"clears it; the Moon needs a lead of {moon_light:.3f} s and Mars at its closest"
          f" {mars_light:.0f} s.")
    # How far short the record falls of Mars: the section stated this ratio and divided it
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


def main(quick=False):
    lead_block()
    frame_ordering_block()
    print(f"\n[figure] a lead of 200 ms closes the loop, and keeps its order, out to {closing_radius(0.200) / 1e3:,.0f} km")
    leads = np.logspace(-2, 1.3, 40 if quick else 120)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.loglog(leads, closing_radius(leads) / 1e3, label="a reply closes the loop, and all agree on the order")
    slow = leads[leads > REACT * 1.01]
    ax.loglog(slow, closing_radius(slow - REACT) / 1e3, label="the same, with 250 ms left for the sender to react")
    for name, d in (("Earth's width", EARTH_D), ("the Moon", MOON), ("Mars, closest", MARS_CLOSEST)):
        ax.axhline(d / 1e3, color="k", lw=0.5, ls="--")
        ax.text(0.011, d / 1e3 * 1.15, name, fontsize=8)
    for _, lead in LEADS:
        ax.axvline(lead, color="grey", lw=0.5)
    ax.set(xlabel="lead of the message over the thought (s)", ylabel="separation (km)",
           title="How far a message can come before its own thought")
    ax.legend(fontsize=8, loc="lower right")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
