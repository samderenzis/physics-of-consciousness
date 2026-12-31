"""Level 2 - how much past a universe can keep, and what that rules out.
Status: [Established] for the holographic bound and the cosmology; the ledger
comparisons are Proposed here.

Several of the model universes in this section host the past by keeping a
record of it: a ledger of what happened, which a mind then consults. This toy
asks what such a ledger would cost, in the only currency a bound exists for.

The holographic bound caps the information inside a region by the area of its
boundary, one bit per four Planck areas:

    S = A / (4 l_p^2)  nats,   l_p = sqrt(hbar G / c^3).

Applied to a sphere of our own Hubble radius, c/H_0, that is the largest
capacity anything inside it can have. The toy computes it, then
compares three kinds of ledger against it.

    complete    every state of the whole universe, at every Planck tick
    coarse      one snapshot of the whole universe per interval, for a choice
                of intervals from a gamma cycle to a day
    human       every square metre of the Earth's surface, once a second, for
                the age of the Earth, at the richness of one seen scene

The first two are the "record of everything" the idea is usually stated as.
The third is everything a person could ever ask to witness.

The answers are not close to each other, and that is the result. A complete
record needs more capacity than the universe has by sixty-one orders, because
each stored instant costs as much as the present state does, so a universe at
its own bound has room for its present and nothing besides. Ours is far below
its bound, so the toy also prices each instant at the entropy it really holds:
over by forty-three orders at every Planck tick, and one snapshot a second just
fits. Neither price touches a universe whose present state already fixes its
past, which needs no ledger. A human-history
ledger costs eighty-five orders less than the bound, so capacity rules nothing
out there at all.

The toy also prices the writing. Landauer's limit sets the least energy to
record one bit at temperature T, k_B T ln 2, and the coldest thing available
is the microwave background at 2.725 K. Writing the human ledger turns out to
be cheap, which matters: it means the obstacle to the idea is not storage and
not energy, so the section must look elsewhere, and it does, to addressing.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, C, G, HBAR, KB  # noqa: E402

H0_KM_S_MPC = 67.4          # Planck 2018 TT,TE,EE+lowE+lensing
MPC = 3.0856775814913673e22  # m
AGE_UNIVERSE = 13.787e9 * 3.15576e7   # s, Planck 2018
AGE_EARTH = 4.54e9 * 3.15576e7        # s
EARTH_SURFACE = 5.100e14              # m^2
SCENE_BITS = 1.0e6                    # bits, a scene as sight delivers one
T_CMB = 2.72548                       # K, Fixsen 2009
ENTROPY_NOW = 3.1e104                 # in units of k_B, Egan and Lineweaver 2010, mostly black holes
WORLD_ENERGY_YEAR = 6.0e20            # J, order of a year of world primary energy


def planck_length():
    return math.sqrt(HBAR * G / C ** 3)


def horizon_bits():
    """The holographic capacity of a sphere of our own Hubble radius, in bits."""
    h0 = H0_KM_S_MPC * 1.0e3 / MPC
    radius = C / h0
    area = 4.0 * math.pi * radius ** 2
    nats = area / (4.0 * planck_length() ** 2)
    return nats / math.log(2.0), radius


# The microwave background as measured, from the Planck 2018 papers' own abstracts.
THETA_STAR_100 = 1.0411          # 100 theta_*, the angular acoustic scale (Planck VI)
THETA_STAR_100_ERR = 0.0003
N_S, N_S_ERR = 0.965, 0.004      # scalar spectral index (Planck VI)
F_NL_LOCAL, F_NL_ERR = -0.9, 5.1  # local non-Gaussianity, 68 % CL statistical (Planck IX)
SOUND_SPEED_FACTOR = np.sqrt(3.0)  # c/c_s deep in the radiation era, an upper bound on the ratio

# What the background actually shows, and what a consciousness-first story would owe for it.
# The last column says whether such a story predicts the fact, borrows it, or runs into it.
CMB_FACTS = [
    ("opposite sides of the sky at one temperature", "predicted"),
    ("a red tilt, 1 - n_s = 0.035 +- 0.004", "sign only"),
    ("Gaussian ripples, f_NL = -0.9 +- 5.1", "shared with inflation"),
    ("acoustic peaks spaced like harmonics", "borrowed from plasma physics"),
    ("the same laws at recombination as now", "constrained"),
    ("large-angle anomalies in temperature", "predicted"),
    ("no matching anomalies in polarization below l = 400", "run into"),
]


def horizon_patches(theta_star_100=THETA_STAR_100, factor=SOUND_SPEED_FACTOR):
    """How many causally disconnected patches the last-scattering surface held.

    The measured quantity is the angular acoustic scale. Deep in the radiation era
    the sound speed is c/sqrt(3), so the particle horizon subtends about sqrt(3)
    times the sound horizon. Baryons slow the sound further near recombination, so
    the true ratio is larger, the true patch is bigger and the count below is an
    upper bound.
    """
    theta_h = np.radians(theta_star_100 / 100.0 * 180.0 / np.pi * factor)
    patch = 2.0 * np.pi * (1.0 - np.cos(theta_h))
    return 4.0 * np.pi / patch, np.degrees(theta_h)


def cmb_block():
    patches, theta_h = horizon_patches()
    tilt = 1.0 - N_S
    sigmas = tilt / N_S_ERR
    print("\nThe oldest record there is, and what a consciousness-first universe owes for it")
    print(f"the angular acoustic scale is {THETA_STAR_100:.4f} +- {THETA_STAR_100_ERR:.4f} in units of"
          " 0.01 radian, which is")
    print(f"{THETA_STAR_100 / 100.0 * 180.0 / np.pi:.4f} degrees, so the particle horizon subtended"
          f" about {theta_h:.3f} degrees and the surface held")
    print(f"at most {patches:.3g} causally disconnected patches, all at one temperature.")
    assert 1.0e4 < patches < 1.4e4, "the patch count should land near ten thousand"
    assert abs(sigmas - 8.75) < 0.1, "the tilt sits 8.75 sigma from scale invariance"
    print(f"\n{'what the background shows':50s} {'what such a story does with it':>32s}")
    for fact, verdict in CMB_FACTS:
        print(f"{fact:50s} {verdict:>32s}")
    predicted = [f for f, v in CMB_FACTS if v == "predicted"]
    assert len(predicted) == 2, "two of the seven are genuinely predicted"
    print(f"\nTwo of the seven are predicted, and the rest are borrowed, shared or awkward. The tilt is")
    print(f"the clearest case. A story in which the splitting of one shared view slows down predicts a")
    print(f"red tilt, which is the sign and nothing more, a one-in-two call; the size is measured at")
    print(f"{tilt:.3f} +- {N_S_ERR:.3f}, which is {sigmas:.2f} sigma from scale invariance, and the story has")
    print("no parameter that sets it. Inflation ties the same number to the slope of a potential, so")
    print("it spends a parameter and buys a number, which is the trade the story does not make.")
    print("Gaussianity is the same shape of problem in reverse: independent splits give it by the")
    print("central limit theorem, and so does inflation, so a measurement this tight discriminates")
    print(f"nothing between them. At two sigma it bounds the local non-Gaussianity to"
          f" {2 * F_NL_ERR:.1f} either way,")
    print("and both accounts predict zero.")
    return patches, sigmas


def capacity_block():
    bits, radius = horizon_bits()
    lp = planck_length()
    tp = lp / C
    print("What our own universe can hold")
    print(f"  Planck length           {lp:.4e} m, Planck time {tp:.4e} s")
    print(f"  horizon radius c/H0     {radius:.4e} m")
    print(f"  holographic capacity    {bits:.4e} bits = 10^{math.log10(bits):.2f}")
    return bits, tp


def ledger_block(cap, tp):
    print("\nWhat each kind of ledger would cost")
    ticks = AGE_UNIVERSE / tp
    rows = [("complete, every Planck tick", ticks)]
    for label, dt in (("one gamma cycle", 0.025), ("one second", 1.0), ("one day", 86400.0)):
        rows.append((f"coarse, a snapshot per {label}", AGE_UNIVERSE / dt))
    out = {}
    for label, n in rows:
        need = cap * n
        over = math.log10(need) - math.log10(cap)
        print(f"  {label:38} {n:.3e} snapshots -> 10^{math.log10(need):.2f} bits,"
              f" over by 10^{over:.2f}")
        out[label] = over
    held = ENTROPY_NOW / math.log(2.0)
    print(f"  priced at what the universe holds, {held:.2e} bits, instead of what it could hold:")
    for label, n in rows:
        gap = math.log10(held * n / cap)
        print(f"  {label:38} {'over' if gap > 0 else 'fits, under'} by 10^{abs(gap):.2f}")
    cells = EARTH_SURFACE * AGE_EARTH
    human = cells * SCENE_BITS
    spare = math.log10(cap) - math.log10(human)
    print(f"  {'human, every m2 of Earth every second':38} {cells:.3e} cells  ->"
          f" 10^{math.log10(human):.2f} bits ({human:.3e}), spare 10^{spare:.2f}")
    out["human"] = spare
    return out, human


def writing_block(human_bits):
    print("\nWhat writing the human ledger would cost")
    per_bit = KB * T_CMB * math.log(2.0)
    energy = human_bits * per_bit
    print(f"  Landauer's limit at {T_CMB} K: {per_bit:.3e} J per bit")
    print(f"  the whole ledger:            {energy:.3e} J")
    print(f"  which is {energy / WORLD_ENERGY_YEAR:.2e} of a year of world energy use,"
          f" so writing is not the obstacle")
    return energy


# Five universes invented to the author's specification: keep the microwave background exactly as
# observed, change the principles underneath. Each row scores what the background shows,
# whether it keeps what any universe needs for an observer, and the measurement that would
# already tell it apart. The scores are judgements, stated so they can be disputed.
# Columns: uniformity, the harmonic peak series, the tilt, Gaussianity, the temperature
# climb with redshift, then observers, then what separates it.
INVENTED = {
    "a readout, not a relic": {
        "gets": ("by construction", "by construction", "by construction", "by construction"),
        "owes": "the climb",
        "observers": "unclear: a readout has no history for memory to sit in",
        "separator": "the measured temperature at redshift, which a relic predicts"
                     " and a readout has to copy",
    },
    "a boundary condition, no early times": {
        "gets": ("free", "free", "free", "free"),
        "owes": "the climb",
        "observers": "kept: late times run normally",
        "separator": "the same climb, since a universe with no early times still has to"
                     " produce the one that is measured",
    },
    "our part is a marginal of a larger state": {
        "gets": ("free", "borrowed", "no", "free"),
        "owes": "the tilt",
        "observers": "kept: the part is an ordinary universe",
        "separator": "departures from Gaussianity at order one over the number of parts,"
                     " which the measured bound already limits",
    },
    "correlation without contact": {
        "gets": ("free", "borrowed", "no", "borrowed"),
        "owes": "the tilt, and an excess it does not want",
        "observers": "kept, but causal locality is the thing it gives up",
        "separator": "the large-angle correlation function, which is measured low where"
                     " a contact-free link predicts high",
    },
    "observation fixes the initial conditions": {
        "gets": ("free", "borrowed", "bought", "free"),
        "owes": "nothing it cannot buy with a parameter",
        "observers": "assumed: the model needs them to exist first",
        "separator": "the large-angle alignments in polarization, already looked for at"
                     " Planck's sensitivity and not found",
    },
}
# What the author's own framework says any universe needs before anyone is there.
NEEDS = ("stable structure", "an energy gradient", "an arrow of time with memory",
         "local causation with connectivity")


def scoring_block(table=INVENTED):
    """Score the invented universes on what the background shows and on observers."""
    print("\nfive universes that keep the background, scored")
    free = borrowed = bought = refused = 0
    for name, row in table.items():
        print(f"    {name}")
        print(f"        uniformity {row['gets'][0]}, peaks {row['gets'][1]},"
              f" tilt {row['gets'][2]}, Gaussianity {row['gets'][3]}")
        print(f"        owes: {row['owes']}")
        print(f"        observers: {row['observers']}")
        print(f"        what separates it: {row['separator']}")
        for got in row["gets"]:
            if got.startswith("free") or got.startswith("by construction"):
                free += 1
            elif got == "borrowed":
                borrowed += 1
            elif got == "bought":
                bought += 1
            else:
                refused += 1
    total = free + borrowed + bought + refused
    print(f"    Across {len(table)} universes and four features each, {total} scores:"
          f" {free} come free,")
    print(f"    {borrowed} are borrowed from the standard picture, {bought} is bought with"
          f" a parameter")
    print(f"    and {refused} are refused outright. Nothing here is a success for the new"
          f" principles:")
    print("    what comes free comes free to inflation too, what is borrowed is borrowed")
    print("    from the photon-baryon fluid, and what is refused is the tilt, which is the")
    print("    one feature that tells a model from scale invariance.")
    print("    For every one of the five the measurement that bears on it already exists.")
    print(f"    And on the author's four requirements ({', '.join(NEEDS)}),")
    print("    the two that change the most, a readout with no history and a link without")
    print("    contact, are the two that put an observer in doubt, which is the pattern")
    print("    worth keeping: a universe loose enough to explain the phenomena may be too")
    print("    loose to hold anyone who could have them.")
    return free, borrowed, bought, refused


def main(quick=False):
    print(f"{toy_title(__file__)}\n")
    cmb_block()
    cap, tp = capacity_block()
    out, human = ledger_block(cap, tp)
    writing_block(human)
    free, borrowed, bought, refused = scoring_block()

    print("\nWhat this settles")
    print("  A complete ledger of full snapshots is impossible inside the universe it records,")
    print(f"  short by {out['complete, every Planck tick']:.0f} orders, because one stored"
          f" instant costs what the present costs.")
    print("  A record of everything a person could ask to witness is not ruled out")
    print(f"  by capacity at all, with {out['human']:.0f} orders to spare, nor by the")
    print("  energy to write it. So the record idea fails only in its strongest")
    print("  form, and in its usable form it is held up by addressing instead.")
    print()
    print(f"[figure] of {free + borrowed + bought + refused} scores across five invented universes, {free} come free to inflation too,")
    print(f"         {borrowed} are borrowed from the photon-baryon fluid, {bought} is bought with a parameter and {refused} refuse the tilt")

    assert out["complete, every Planck tick"] > 50.0, "a complete record must be far over"
    assert out["coarse, a snapshot per one day"] > 5.0, "even daily snapshots must be over"
    assert out["human"] > 50.0, "a human ledger must fit with room to spare"

    if quick:
        return

    fig, ax = plt.subplots(figsize=(7.4, 3.8))
    labels = ["complete\n(Planck tick)", "per gamma\ncycle", "per second", "per day",
              "human\nhistory"]
    values = [out["complete, every Planck tick"],
              out["coarse, a snapshot per one gamma cycle"],
              out["coarse, a snapshot per one second"],
              out["coarse, a snapshot per one day"],
              -out["human"]]
    colours = ["0.25" if v > 0 else "0.6" for v in values]
    ax.bar(labels, values, color=colours)
    ax.axhline(0.0, color="black", lw=1.0)
    ax.set_ylabel("orders of magnitude over the bound")
    ax.set_title("What a universe can and cannot keep a record of")
    for x, v in enumerate(values):
        ax.text(x, v + (2.0 if v > 0 else -6.0), f"{v:+.0f}", ha="center")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
