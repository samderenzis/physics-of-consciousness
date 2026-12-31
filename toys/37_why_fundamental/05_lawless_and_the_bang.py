"""Level 5 - A lawless layer, and a Big Bang that came out of it.

Status: [Speculative]. Two questions in one. If the layer underneath has no
laws, what would we see? And could our Big Bang have come out of such a
place without destroying it? Both have arithmetic behind them, and the
arithmetic is more encouraging for the idea than one would guess.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

ALPHA_PRECISION = 6.3e9           # the fine structure constant, 1 part in this (CODATA 2022: 1.6e-10)
RHO_CRIT = 8.5e-27                # kg/m3
R_OBSERVABLE = 4.4e26             # m
BRAIN_MOLECULES = 4.68e25         # a 1.4 kg brain, water equivalent

# Models in which our universe comes out of something prior.
PRIOR_MODELS = (
    ("eternal inflation, bubble nucleation",
     "the parent inflates faster than any bubble can spread",
     "collision marks on the microwave sky"),
    ("universes born inside black holes (Smolin)",
     "the parent only ever sees a black hole form",
     "constants tuned to make black holes, which is checkable"),
    ("conformal cyclic cosmology (Penrose)",
     "the previous aeon ends by rescaling, not by being destroyed",
     "Hawking points, claimed and disputed, in the microwave sky"),
    ("the no-boundary state (Hartle-Hawking)",
     "there is no prior moment for anything to be destroyed in",
     "the spectrum of the earliest ripples"),
)


def averaging_block(quick):
    """How quickly lawless events average into something that looks like law."""
    print("1. A lawless layer still produces law, and quickly")
    print()
    for digits in (3, 5, 10):
        n = 10.0 ** (2 * digits)
        print(f"   a constant steady to 1 part in 1e{digits:<2d}"
              f" needs about {n:.0e} averaged events")
    n_alpha = ALPHA_PRECISION ** 2
    print(f"   the fine structure constant is known to 1 part in {ALPHA_PRECISION:.1e},")
    print(f"   so about {n_alpha:.0e} events would account for its steadiness")
    print()
    print("   This is only the law of large numbers, and that is the point. A")
    print("   layer with no rules at all, averaged over enough of itself, gives")
    print("   a mean that holds to any precision you like. Wheeler called this")
    print("   law without law. So 'lawless underneath' is not ruled out by the")
    print("   fact that our physics is lawful; it is what lawlessness looks like")
    print("   from far enough away.")

    # The sweep stops at a million: the trend is already decided there, and
    # drawing a billion samples twenty-four times over buys nothing but memory.
    counts = np.unique(np.logspace(0, 6, 40 if not quick else 16).astype(int))
    gen = rng(37)
    repeats = 24 if not quick else 8
    spread, settled = [], []
    for n in counts:
        # A Cauchy has no mean, so averaging never settles: the honest
        # contrast with a distribution that does.
        draws = gen.standard_cauchy(size=(repeats, int(n)))
        spread.append(float(np.std(np.mean(draws, axis=1))))
        draws = gen.uniform(-1.0, 1.0, size=(repeats, int(n)))
        settled.append(float(np.std(np.mean(draws, axis=1))))
    print()
    print("   One caveat the toy insists on: averaging settles only if the")
    print("   underlying spread is finite. Drawn from a Cauchy, which has no")
    print(f"   mean, {int(counts[-1]):.0e} samples leave the average scattering by"
          f" {spread[-1]:.3g},")
    print(f"   where a bounded draw has already settled to {settled[-1]:.3g}.")
    print("   So a lawless layer gives law only if it is lawless within bounds.")
    return counts, spread, settled, n_alpha


def brain_block():
    """Whether a lawless layer would produce minds as readily as law."""
    print()
    print("2. But it does not produce minds as readily")
    print()
    print(f"   a 1.4 kg brain holds of order {BRAIN_MOLECULES:.2e} molecules,")
    print(f"   so a chance assembly of one is suppressed by about"
          f" exp(-1e{np.log10(BRAIN_MOLECULES):.0f})")
    print()
    print("   That is the Boltzmann brain problem, and here it cuts in a useful")
    print("   direction. Noise makes regularities cheaply and minds almost never.")
    print("   So if a lawless layer is also where consciousness lives, the")
    print("   consciousness is not an accident of the noise. It has to be a")
    print("   property of the layer, not a fluctuation in it. The idea is")
    print("   forced to be the stronger version of itself.")
    return np.log10(BRAIN_MOLECULES)


def survival_block():
    """Why the parent would not be destroyed by the universe it made."""
    print()
    print("3. Why the place it came from would survive")
    print()
    vol = 4.0 / 3.0 * np.pi * R_OBSERVABLE ** 3
    mass = RHO_CRIT * vol
    density = mass * C * C / vol
    print(f"   First, the scale of what is supposed to have done the destroying:")
    print(f"     the observable universe masses about {mass:.3g} kg,"
          f" or {mass * C * C:.3g} J,")
    print(f"     spread over {vol:.3g} m3, which is {density:.3g} J per cubic metre.")
    print("     The Big Bang is space expanding, not an explosion into a place,")
    print("     and the energy density it left behind is minute.")
    print()
    for e_folds in (1, 10, 60):
        print(f"     after {e_folds:2d} e-folds the inflating parent's volume has grown"
              f" {np.exp(3.0 * e_folds):.3g}-fold,")
    print("     while a bubble inside it grows only as the cube of elapsed time,")
    print("     so the bubble never catches the region that made it.")
    print()
    print("   Second, a parent sharing none of our forces takes none of our energy:")
    for eps in (1e-3, 1e-6, 1e-10):
        print(f"     mixing of {eps:.0e} suppresses any transfer by {eps ** 2:.0e}")
    print()
    for name, why, check in PRIOR_MODELS:
        print(f"   {name}")
        print(f"     survives because: {why}")
        print(f"     would be checked by: {check}")
    print()
    print("   Every one of the four answers the destruction worry, and two of")
    print("   the four predict marks on the microwave sky. The consciousness")
    print("   step is the one with nothing attached to it, which is where the")
    print("   work would have to go.")
    return len(PRIOR_MODELS), density


def main(quick=False):
    print(toy_title(__file__))
    print()
    counts, spread, settled, n_alpha = averaging_block(quick)
    orders = brain_block()
    models, density = survival_block()

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.4, 4.2))
    ax.loglog(counts, settled, lw=1.8, label="bounded draws: settles as 1/sqrt(N)")
    ax.loglog(counts, spread, lw=1.8, ls="--", label="Cauchy draws: never settles")
    ax.set_xlabel("lawless events averaged (N)")
    ax.set_ylabel("spread remaining in the average")
    ax.set_title("Lawlessness within bounds becomes law")
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, which="both")

    folds = np.linspace(0, 60, 200 if not quick else 40)
    bx.semilogy(folds, np.exp(3.0 * folds), lw=1.8, label="the parent's volume")
    bx.semilogy(folds, np.maximum(folds, 1e-9) ** 3, lw=1.8, ls="--",
                label="one bubble's volume")
    bx.set_xlabel("e-folds of inflation")
    bx.set_ylabel("volume, in arbitrary units")
    bx.set_title("A bubble never catches its parent")
    bx.legend(fontsize=8)
    bx.grid(alpha=0.3, which="both")
    savefig(fig, __file__)

    print()
    print(f"[figure] law from noise needs about {n_alpha:.0e} events and bounded"
          f" spread; a mind from noise is suppressed by exp(-1e{orders:.0f});")
    print(f"         all {models} prior-universe models survive making one, at"
          f" {density:.3g} J per cubic metre left behind")
    return n_alpha, orders, models, density


if __name__ == "__main__":
    main(quick=quick_flag())
