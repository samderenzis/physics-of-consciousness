"""Level 2 - a quantity that never varies cancels in every difference, however strong.
Status: [Established] for the measurement argument; [Speculative] for what it implies here.

This study's author reports that there is never a moment of not knowing one is
aware. Read as a statement about measurement rather than about metaphysics, that
is a strong claim, and not the one it first looks like.

Almost every instrument measures a difference: between two arms, two moments, two
channels, a signal and a reference. A quantity that is identical in both arms
subtracts out exactly, and the cancellation does not care how large it is. The
vacuum energy, a uniform potential, a global phase and an unbroken gauge freedom
all vanish this way. So does an awareness with no off state to compare against.

This toy makes the point with the cheapest possible model: a constant c plus noise,
read by a differential instrument and by an absolute one. The differential estimate
of c is zero for every c, to the precision of the noise. The absolute estimate works
and needs something the differential one does not have, a calibrated zero.

Then it prices the four ways physics has actually escaped the problem, because that
is the useful part. Each one broke the sameness rather than measuring through it:

    excite it           a uniform field hides, its excitations do not (Higgs, phonons)
    unscreen it         find the regime where the cancellation fails (chameleon fields)
    go around a loop    a closed path can leave a phase a local reading cannot (Berry)
    add it up           a per-unit effect below noise is not below N times the noise

The fourth is the only one that needs no new regime, and it is the one the two-site
protocols of sections 13, 22 and 32 already use.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

NOISE = 1.0              # arbitrary units, the same in both arms
TRIALS = 20000
CONSTANTS = (1.0, 1.0e6, 1.0e20)
ESCAPES = (
    ("excite it", "a uniform field hides; its excitations do not",
     "the 125 GeV boson above the Higgs vacuum"),
    ("unscreen it", "find the regime where the cancellation fails",
     "atom interferometry in a vacuum chamber"),
    ("go around a loop", "a closed path can leave a phase no local reading shows",
     "the Aharonov-Bohm and Berry phases"),
    ("add it up", "a per-unit effect below noise is not below N times the noise",
     "rotation curves for dark matter"),
)


def differential(c, draws):
    """Two arms that both see c. The difference keeps the noise and drops c."""
    return (c + draws[0]) - (c + draws[1])


def absolute(c, draws):
    """One arm against a calibrated zero. The estimate keeps c."""
    return c + draws[0]


def cancellation_block():
    """Show that the differential estimate of c is zero for every c."""
    gen = rng(0)
    draws = (gen.normal(0, NOISE, TRIALS), gen.normal(0, NOISE, TRIALS))
    print("A constant c, read two ways, over "
          f"{TRIALS:,} trials with unit noise in each arm:\n")
    print("  c                 differential estimate     absolute estimate")
    worst = 0.0
    for c in CONSTANTS:
        d = differential(c, draws).mean()
        a = absolute(c, draws).mean()
        print(f"  {c:<18.0e}{d:<26.3f}{a:.4g}")
        worst = max(worst, abs(d))
    print()
    print(f"  The differential estimate stays within {worst:.3f} of zero across twenty")
    print("  orders of magnitude in c, because c never enters it. An instrument built")
    print("  on a difference cannot report the size of something both its arms share,")
    print("  and reporting nothing is not evidence that there is nothing there.\n")
    return worst


def escape_block():
    """The four ways physics has got round a cancellation, and what each needed."""
    print("Four escapes, each of which broke the sameness rather than measuring through it:\n")
    for name, how, case in ESCAPES:
        print(f"  {name:<18}{how}")
        print(f"  {'':<18}worked for: {case}")
    print()
    print("  Read against an always-on awareness, the four become four questions.")
    print("  What would an excitation of it be? Where does the alignment fail, if")
    print("  anaesthesia and sleep do not count because nothing is reported from")
    print("  inside them? What closed loop could leave a residue? And how many")
    print("  observers would the fourth need, which toy 05 prices.\n")
    return len(ESCAPES)


def main(quick=False):
    print(toy_title(__file__))
    print()
    worst = cancellation_block()
    routes = escape_block()
    print(f"Four escapes, {routes} of them named above, and toy 05 prices which are")
    print("available here.\n")
    if quick:
        return
    gen = rng(1)
    draws = (gen.normal(0, NOISE, TRIALS), gen.normal(0, NOISE, TRIALS))
    cs = np.logspace(0, 20, 21)
    diffs = [abs(differential(c, draws).mean()) for c in cs]
    fig, ax = plt.subplots(figsize=(7.2, 4.2))
    ax.loglog(cs, diffs, "o-", label="differential estimate of c")
    ax.loglog(cs, cs, "--", color="grey", label="the true value")
    ax.set_xlabel("the constant c")
    ax.set_ylabel("what the instrument reports")
    ax.set_title(f"A shared quantity cancels: the error stays near {worst:.2f}")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
