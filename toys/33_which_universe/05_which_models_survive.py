"""Level 5 - the ledger of model universes, and the cheapest way to tell them apart.
Status: [Speculative] for every model; [Derived here] for the scoring and the costs.

This toy collects the section's catalogue into one scored table and then asks
the practical question: given that several models are still consistent with
everything measured, what is the cheapest measurement that would separate
them?

Each model is scored on four things.

    features    how many of the package's three parts it delivers. After the
                reduction in toy 33.1 the parts are a mind-channel and a
                world-channel, so the most any model can deliver is 2, and a
                model is credited with the third only if it delivers both.
    bounds      how many of the six held-fixed physical results it has to
                break. The list is in the README's header: no-signalling,
                relativistic causality, energy conservation with Landauer,
                measured decoherence times, Born-rule statistics, field
                fall-off.
    addressing  whether it supplies the 357-bit address or assumes it, from
                toy 33.3.
    test        whether any measurement would tell it from the others, and
                what that measurement costs.

The ranking that comes out is not by plausibility, which nobody can measure,
but by decidability: a model that delivers the package and has a cheap
decisive test ranks above one that delivers the package and has none, because
only the first can be got rid of.

The costs are the study's own, computed elsewhere and collected here:

    the false-memory arm      1,724 trials  (section 32)
    the pool-size curve         245 trials at 64 choices  (section 24)
    the loop-closing test        20 trials  (section 62)
    the sidereal timing arm   priced below, from the 52 microsecond window

For the timing arm the toy works out how many trials are needed to see the
sidereal swing against a channel whose own arrival-time jitter is unknown, for
a range of jitters, using the ordinary two-sided test

    n = (z sigma / A)^2,  z = 2.807 at alpha = 0.005.

That is the one new cost here. It is small only for a receiver with no person
in it: at one millisecond of jitter the arm already costs thousands of trials,
and section 62 prices it with a person answering and says not to run it.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

SWING = 5.243e-5        # s, the antipodal sidereal window from toy 33.4
Z_STRICT = 2.807        # two-sided, alpha = 0.005

# name: (mind-channel, world-channel, bounds broken, addressing, test, trials)
MODELS = {
    "a global now": (True, False, 2, "pointed at", "sidereal timing", None),
    "information-first": (True, True, 2, "indexed", "none yet", None),
    "panpsychist coupling": (True, True, 3, "pointed at", "torsion balance", None),
    "a complete record": (False, True, 3, "indexed", "never-witnessed arm", 1724),
    "nonlocal hidden variables": (True, False, 2, "pointed at", "Born-rule test", None),
    "retrocausal": (True, True, 2, "pointed at", "loop-closing test", 20),
    "a computed universe": (True, True, 1, "indexed", "sidereal timing", None),
    "a world-state coupling": (True, True, 3, "indexed", "false-memory arm", 1724),
}


def timing_trials(jitter, swing=SWING, z=Z_STRICT):
    """Trials to see a swing of this size against arrival-time jitter."""
    return (z * jitter / swing) ** 2


# Every known way to connect two sets of laws, and what the connection couples to.
# The last column is the one that matters here: a connection that couples to a field
# acts the same in a brain and in a rock of the same atoms.
PORTALS = [
    ("kinetic mixing, a dark photon", "eps F F'", "electric charge", "field"),
    ("the Higgs portal", "|H|^2 S^2", "mass", "field"),
    ("the neutrino portal", "L H N", "lepton number", "field"),
    ("the axion portal", "a F Fdual", "electromagnetic fields", "field"),
    ("gravity shared between branes", "stress-energy", "mass and energy", "field"),
    ("a bubble collision in eternal inflation", "the metric, once", "geometry", "geometry"),
    ("nonlinear quantum mechanics", "a state-dependent term", "the state itself", "state"),
    ("many interacting worlds", "mutual repulsion between worlds",
     "the classical configuration", "configuration"),
]

# What the study has ruled out, written as requirements a mechanism has to meet.
REQUIREMENTS = ("no carrier", "no fall-off", "faster than light", "high accuracy",
                "invisible to apparatus", "no usable paradox")

# Which requirements each class of mechanism meets. True means it meets it.
CLASSES = {
    "a travelling carrier": (False, False, False, False, False, True),
    "a preferred-frame signal": (False, True, True, True, False, True),
    "a retrocausal channel": (False, True, True, True, False, False),
    "a hidden-sector portal": (False, True, False, True, False, True),
    "many interacting worlds as published": (True, True, False, False, True, True),
    "shared access to a configuration-coupled layer": (True, True, True, True, True, True),
}


def portal_block():
    print("\nEvery known way to join two sets of laws, and what the join couples to")
    print(f"{'the connection':42s} {'the coupling':34s} {'it couples to':26s} {'kind':>14s}")
    for name, form, to, kind in PORTALS:
        print(f"{name:42s} {form:34s} {to:26s} {kind:>14s}")
    kinds = [k for *_, k in PORTALS]
    assert kinds.count("configuration") == 1, "exactly one of them couples to a configuration"
    print("\nSeven of the eight couple to a field, to geometry or to the quantum state, and a")
    print("coupling of that kind cannot tell a brain from a rock of the same atoms at the same")
    print("density, because the fields are the same fields. Exactly one couples to the arrangement")
    print("itself, and its own account spends that coupling on reproducing quantum mechanics: in")
    print("the limit of many worlds the wave function comes back as a derived object, and the paper")
    print("claims no prediction that differs from standard quantum mechanics. So the one connection")
    print("in the catalogue with the right shape has nothing left over to carry anything else.")


def elimination_block():
    print("\nWhat is left once everything this study rules out is written as a requirement")
    header = "".join(f"{r[:13]:>15s}" for r in REQUIREMENTS)
    print(f"{'class of mechanism':48s}{header}{'met':>6s}")
    best = None
    for name, met in CLASSES.items():
        marks = "".join(f"{('yes' if m else 'no'):>15s}" for m in met)
        print(f"{name:48s}{marks}{sum(met):6d}")
        if best is None or sum(met) > sum(CLASSES[best]):
            best = name
    assert sum(CLASSES[best]) == len(REQUIREMENTS), "one class meets every requirement"
    assert sum(1 for m in CLASSES.values() if all(m)) == 1, "and only one does"
    print(f"\nOnly one class meets all six: {best}. That is not a theory, it is a shape, and the")
    print("shape has four parts, each forced by one of the exclusions. It is access rather than")
    print("transmission, because every carrier reading fails the energy and shielding arms. Its")
    print("coupling is to the arrangement, because a coupling to a field would show up in every")
    print("experiment ever run. It is read-only with respect to matter, because anything that moved")
    print("matter would have been measured. And it needs a second coupling for addressing, because")
    print("section 32 shows the target cannot be found by searching.")
    print("The cost of that shape is severe and worth stating plainly: read-only means no")
    print("instrument without a mind in it can ever register the effect, so the shape explains the")
    print("absence of evidence by construction, which is what an unfalsifiable account does. One")
    print("thing survives as a test. If a second coupling supplies the address, then accuracy has")
    print("to track how well the target is specified rather than what the target physically is, so")
    print("a protocol that varies the addressing while holding the target fixed separates this")
    print("shape from every account on which the target's own properties matter.")
    return best


def ledger_block():
    print("The catalogue, scored")
    print(f"  {'model':28}{'parts':>7}{'bounds':>8}  {'addressing':12} decisive test")
    rows = {}
    for name, (mind, world, bounds, addr, test, _) in MODELS.items():
        parts = int(mind) + int(world)
        print(f"  {name:28}{parts:>5} /2{bounds:>8}  {addr:12} {test}")
        rows[name] = (parts, bounds, addr, test)
    return rows


def timing_block():
    print("\nWhat the timing arm costs, by the channel's own jitter")
    out = {}
    for label, jitter in (("a clock's own limit", 1.0e-8), ("one microsecond", 1.0e-6),
                          ("a tenth of a millisecond", 1.0e-4),
                          ("one millisecond", 1.0e-3), ("a gamma cycle", 0.025)):
        n = timing_trials(jitter)
        print(f"  jitter {label:26} {jitter:.1e} s -> {max(n, 1.0):10.1f} trials")
        out[label] = n
    return out


def ranking_block(rows):
    """Rank by decidability: parts delivered first, then whether a test exists."""
    print("\nRanked by what can be got rid of")

    def key(item):
        name = item[0]
        parts, bounds, addr, test = item[1]
        return (-parts, test == "none yet", bounds, name)

    order = sorted(rows.items(), key=key)
    for i, (name, (parts, bounds, addr, test)) in enumerate(order, 1):
        trials = MODELS[name][5]
        cost = f"{trials:,} trials" if trials else "an instrument, not trials"
        print(f"  {i}. {name:28} {parts}/2 parts, {bounds} bounds, {test} ({cost})")
    return [name for name, _ in order]


def battery_block(timing):
    print("\nThe cheapest battery that separates the survivors")
    arms = (("sidereal timing, at a tenth of a millisecond of jitter",
             timing["a tenth of a millisecond"]),
            ("the loop-closing test", 20.0),
            ("the false-memory arm", 1724.0),
            ("the pool-size curve at 64 choices", 245.0))
    total = 0.0
    for label, n in arms:
        print(f"  {label:54} {n:9.1f} trials")
        total += n
    print(f"  {'the whole battery':54} {total:9.1f} trials")
    print("  Four arms, none of which has been run, and together they separate")
    print("  a mind-channel from a world-channel, a frame-locked channel from a")
    print("  frame-free one, and a closed loop from a merely fast one.")
    return total


# The author's ask: invent universes that keep the microwave background as observed and
# run on different principles. The first thing to price is what keeping it costs, because
# the background is five measured numbers and a shape, and a model either derives them or
# hits them.
CMB_PINS = (
    ("angular acoustic scale, 100 theta*", 1.0411, 0.0003),
    ("scalar tilt n_s", 0.9650, 0.0040),
    ("optical depth tau", 0.0540, 0.0070),
    ("matter density Omega_m", 0.3150, 0.0070),
    ("Hubble constant H0", 67.400, 0.500),
)
THETA_STAR = 1.0411e-2          # radians
CMB_PEAKS = (220.6, 538.1, 809.8)   # measured, Planck 2018 results I, Table 5


def target_size(pins=CMB_PINS):
    """How small a target a model has to hit to match these without deriving them."""
    size = 1.0
    for _name, value, error in pins:
        size *= 2.0 * error / value
    return size


def acoustic_multipole(theta=THETA_STAR):
    """The multipole the sound horizon sets, which is about the spacing of the peaks."""
    return np.pi / theta


def keeping_the_background_block():
    """What a universe pays to keep the background without the physics that makes it."""
    print("\nwhat keeping the microwave background costs a universe with other principles")
    for name, value, error in CMB_PINS:
        print(f"    {name:36s} {value:8.4f} +- {error:<6.4f}"
              f" one part in {value / error:7.0f}")
    size = target_size()
    scale = acoustic_multipole()
    print("    Those five fractional precisions, doubled for two-sided bands, multiply")
    print(f"    to {size:.2e}, so a model that reproduces them without deriving them has")
    print(f"    to hit a target one part in {1.0 / size:,.0f} across five numbers at once.")
    print("    And the shape is harder than the numbers. The sound horizon subtends")
    print(f"    {np.degrees(THETA_STAR):.4f} degrees, which sets an acoustic scale of"
          f" {scale:.0f}. The measured")
    print(f"    peaks stand at {CMB_PEAKS[0]}, {CMB_PEAKS[1]} and {CMB_PEAKS[2]}, about that far"
          f" apart and all shifted down by")
    print("    the matter the sound moves through. That series is what a fluid of photons and")
    print(f"    baryons does, with a sound speed of c over root three,"
          f" {1 / np.sqrt(3):.4f} c.")
    print("    So the dichotomy is sharp. Either a universe contains that fluid, in which")
    print("    case its new principles are decoration on standard cosmology and change no")
    print("    prediction the background tests, or it does not, and then it owes both the")
    print("    five numbers and the harmonic series by coincidence. Keeping the background")
    print("    is not a weak constraint to design around: it is the strongest thing we")
    print("    know about the early universe, and it has already eliminated more models")
    print("    than any argument about consciousness could.")
    return size, scale


def main(quick=False):
    print(f"{toy_title(__file__)}\n")
    rows = ledger_block()
    portal_block()
    elimination_block()
    timing = timing_block()
    order = ranking_block(rows)
    total = battery_block(timing)
    size, scale = keeping_the_background_block()
    print()
    print("[figure] keeping the background means hitting a target one part in"
          f" {1.0 / size:,.0f} across five numbers,")
    print(f"         and reproducing the measured peaks at {CMB_PEAKS[0]}, {CMB_PEAKS[1]} and {CMB_PEAKS[2]} that a photon-baryon fluid makes for free")

    assert timing["a tenth of a millisecond"] < 100.0, \
        "the timing arm must be cheap at a resolvable jitter"
    assert total < 1.0e4, "the whole battery must stay small"
    assert order[0] != "information-first", \
        "a model with no test must not rank first"

    if quick:
        return

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.0))
    names = list(MODELS)
    parts = [int(MODELS[n][0]) + int(MODELS[n][1]) for n in names]
    bounds = [MODELS[n][2] for n in names]
    y = np.arange(len(names))
    ax.barh(y - 0.2, parts, height=0.4, color="0.3", label="parts delivered")
    ax.barh(y + 0.2, bounds, height=0.4, color="0.68", label="bounds broken")
    ax.set_yticks(y)
    ax.set_yticklabels(names, fontsize=8)
    ax.invert_yaxis()
    ax.legend(fontsize=8)
    ax.set_title("What each model delivers and what it costs")

    js = np.logspace(-8.0, -1.2, 200)
    bx.loglog(js, [max(timing_trials(j), 1.0) for j in js], color="0.2")
    bx.axhline(1724.0, color="0.6", ls=":", lw=0.9)
    bx.text(1.2e-8, 2.1e3, "the false-memory arm, 1,724 trials", fontsize=7, color="0.35")
    bx.set_xlabel("arrival-time jitter (s)")
    bx.set_ylabel("trials for the sidereal arm")
    bx.set_title("The timing arm is cheap only below 1 ms of jitter", fontsize=9)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
