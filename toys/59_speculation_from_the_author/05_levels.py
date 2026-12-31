"""Level 5 - what makes a level, what a next one would take, and how it would show.
Status: [Proposed here].

The joining model is standard. Reading people as dots in it is this study's.

This study's author supposes that consciousness could have emergent levels, that today's
may only be the first, and that effects should eventually move through the population.

Block 1 uses the joining model of section 44. A level starts where a
whole appears that its pieces could not be: join dots at random, and near one link per dot
one piece suddenly holds much of the whole. With people as dots and acquaintance as links, that
point was passed long ago. So counting links cannot be the right rule for minds.

Block 2 counts how thick the links are instead. The halves of one brain are held
together by a cable. The block compares it with everything two people can pass each
other, and says how many times too thin the link between people is.

Block 3 asks how a change moving through everyone would show, and how soon, against the
drift that any long-running test has. It also says what a slow enough change could
never show.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

FIBRES = 2.0e8          # corpus callosum, textbook figure
BITS_PER_FIBRE = 1.0    # bits a second per fibre: this study's round figure for slow cortical firing
LEFT_WHOLE = 1 / 8      # about 1 cm of some 8 cm left, two halves still behaved as one (Santander et al. 2025)
SPEECH = 39.0           # bits a second, Coupe et al. 2019
SIGHT = 1.0e7           # bits a second up one optic nerve, section 36


def joined_share(links):
    """Largest joined share S = 1 - exp(-links S) for random joining."""
    s = 1.0
    for _ in range(4000):
        s = 1 - np.exp(-links * s)
    return float(s)


def simulated_share(people, links, generator):
    """The same by joining dots."""
    parent = np.arange(people)

    def root(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i

    for a, b in generator.integers(0, people, (int(people * links / 2), 2)):
        ra, rb = root(a), root(b)
        if ra != rb:
            parent[ra] = rb
    return float(np.bincount([root(i) for i in range(people)]).max() / people)


def joining_block(people, generator):
    """Where a whole appears, and where people already are."""
    print("Largest joined share, by links per person:\n")
    print("  links   formula   by joining dots")
    for links in (0.5, 0.9, 1.1, 1.5, 3.0, 10.0):
        print(f"  {links:<8.1f}{joined_share(links):<10.2f}{simulated_share(people, links, generator):.2f}")
    print("\n  The step is near 1 link each. Anyone who knows two or three people is far past it, so")
    print("  by this rule humanity became one piece long ago. Nobody noticed a new mind, so")
    print("  counting links is the wrong rule.\n")


def thickness_block():
    """How thick the links between people are, against the link inside one head."""
    whole = FIBRES * BITS_PER_FIBRE
    enough = whole * LEFT_WHOLE
    print("Link between the two halves of one brain, bits a second:")
    print(f"  whole cable about {whole:.0e}; the part that still kept two halves acting as one, {enough:.1e}")
    out = {}
    for name, rate in (("talking", SPEECH), ("everything two eyes take in", 2 * SIGHT)):
        out[name] = enough / rate
        print(f"  {name + ':':<30}{rate:<10.0e}{enough / rate:,.0f} times thinner")
    print("\n  Talking has run at about this speed in every language measured, so it is not closing")
    print("  the gap. Eyes are nearly thick enough one way, but nothing in a person sends that much")
    print("  back. A next level built this way needs a new kind of link, not more people.\n")
    return out


def drift_block():
    """Years until a steady change stands clear of the drift of a long-running test."""
    drift = 0.02        # SD a decade: a good, unchanged test, this study's assumption
    noise = 0.01        # SD: one wave of 10,000 people
    print("Years before a steady change in everyone stands out (test drift 0.02 SD a decade,")
    print("10,000 people every 5 years, three standard errors clear):\n")
    print("  change, SD a decade   years   for comparison")
    notes = {0.2: "the rise in IQ scores, about 0.19", 0.05: "", 0.03: "", 0.01: "smaller than the drift"}
    years_for = {}
    for rate, note in notes.items():
        found = None
        for years in range(10, 401, 5):
            t = np.arange(0, years + 1, 5) / 10
            se = noise / np.sqrt(np.sum((t - t.mean()) ** 2))
            if rate - drift > 3 * se:
                found = years
                break
        years_for[rate] = found
        print(f"  {rate:<22.2f}{str(found) if found else 'never':<8}{note}")
    print("\n  A change with no stated speed can always be said to be on its way. The slowest speed")
    print("  that could ever show is just above the drift, so that is the least the idea must claim.\n")
    return years_for


def main(quick=False):
    print(toy_title(__file__))
    print()
    joining_block(2000 if quick else 20000, rng(6))
    thin = thickness_block()
    years_for = drift_block()
    print(f"In one line: links between people are about {thin['talking']:,.0f} times too thin, and a change of "
          f"0.05 SD a decade would show in {years_for[0.05]} years.\n")
    if quick:
        return
    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2))
    c = np.linspace(0, 4, 200)
    axes[0].plot(c, [joined_share(x) for x in c], color="#2a6f97")
    axes[0].axvline(1, color="grey", ls="--")
    axes[0].set_xlabel("links per dot")
    axes[0].set_ylabel("share in the largest piece")
    axes[0].set_title("A whole appears at one link each", fontsize=10)
    names = ["talking", "two eyes", "part of the cable\nthat was enough", "whole cable\nin one brain"]
    vals = [SPEECH, 2 * SIGHT, FIBRES * BITS_PER_FIBRE * LEFT_WHOLE, FIBRES * BITS_PER_FIBRE]
    axes[1].bar(names, vals, color=["#b5482a", "#d9a441", "#7aa6bf", "#2a6f97"])
    axes[1].set_yscale("log")
    axes[1].set_ylabel("bits a second")
    axes[1].tick_params(axis="x", labelsize=8)
    axes[1].set_title("How thick the links are", fontsize=10)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
