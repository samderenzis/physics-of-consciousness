"""Level 4 - which measurement would shrink the hiding place most?
Status: [Proposed here] (labels as in the README's label table).

Two routes, scored on one scale: of 100 near ties, how many could still follow an
unseen push? Now 81. No push at all gives 50.
  route 1  explain more of the wobble the deciding cells share:
           follow = 1/2 + asin(sqrt(1 - explained)) / pi
  route 2  silence the network around one cell in an awake animal while it decides
           (0.21 mV of wobble left, Fernandez 2018) and ask whether that cell still
           leans with the choice. A push with correlation r to the choice leaves a
           difference 2 r s sqrt(2/pi) between the two choices, with s = r S and S the
           whole shared wobble in mV.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

BLUE, ORANGE, INK, MUTED, GRID = "#257de0", "#f47230", "#191919", "#666666", "#dddddd"
K = (2.5758 + 0.8416) ** 2
QUIET = 0.21                    # mV, awake mouse, network silenced
LOOKS = 50                      # independent looks in one second: one per 20 ms (assumed)
WOBBLE = {0.008: 0.141, 0.12: 0.518}    # whole shared wobble in mV, from toy 51.1's formula


def follow(r):
    return 0.5 + np.arcsin(np.clip(r, 0, 1)) / np.pi


def smallest_r(trials, wobble):
    """Smallest push-to-choice correlation seen in this many one-second trials (push's own spread included)."""
    k = 4 * K / trials
    a, b, c = 8 / np.pi * wobble ** 2, -k * wobble ** 2, -k * QUIET ** 2 / LOOKS
    return np.sqrt(np.minimum(1, (-b + np.sqrt(b * b - 4 * a * c)) / (2 * a)))


def lean(trials, wobble):
    """The mV difference between the two choices that such a push leaves in the quiet cell."""
    return 2 * np.sqrt(2 / np.pi) * smallest_r(trials, wobble) ** 2 * wobble


def left_after(trials, wobble):
    return follow(smallest_r(trials, wobble))


def check(trials, wobble, gen, runs=2000):
    """Simulated: is the lean at the limit caught about 80 % of the time?"""
    r = smallest_r(trials, wobble)
    choice = gen.normal(size=(runs, trials))
    push = r * wobble * (r * choice + np.sqrt(1 - r ** 2) * gen.normal(size=choice.shape))
    v = push + QUIET / np.sqrt(LOOKS) * gen.normal(size=choice.shape)
    yes = choice > 0
    a, b = np.where(yes, v, np.nan), np.where(yes, np.nan, v)
    d = np.nanmean(a, 1) - np.nanmean(b, 1)
    se = np.sqrt(np.nanvar(a, 1) / yes.sum(1) + np.nanvar(b, 1) / (~yes).sum(1))
    return np.mean(d / se > 2.5758)


def main(quick=False):
    print(toy_title(__file__), "\n")
    print("  Route 1. Shared wobble explained    near ties that could still follow the push")
    for e in (0.31, 0.6, 0.9, 0.99, 0.999):
        print(f"           {e:10.1%} {follow(np.sqrt(1-e)):28.0%}")
    print("\n  Route 2. One quiet cell, animal deciding")
    for n in (200, 1000, 5000):
        lo, hi = (left_after(n, w) for w in WOBBLE.values())
        print(f"           {n:5d} trials: sees a lean of {lean(n, WOBBLE[0.008])*1e3:4.1f} microvolts; leaves {hi:.0%} to {lo:.0%}")
    p = check(1000, WOBBLE[0.008], rng(363), 400 if quick else 2000)
    print(f"           simulated check at 1,000 trials: caught {p:.0%} of the time (planned 80 %)")
    print(f"           silencing removed {1-(0.21/1.86)**2:.1%} of the wobble in the five cells measured (1.86 to 0.21 mV)\n")
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.6), sharey=True)
    e = np.linspace(0, 1, 500)
    ax[0].plot(100 * e, 100 * follow(np.sqrt(1 - e)), color=BLUE, lw=2)
    ax[0].plot([31], [81], "o", ms=10, color=ORANGE, mec="white", mew=1.5)
    ax[0].text(34, 83, "today: 81", fontsize=10, color=INK)
    ax[0].set_xlabel("shared wobble with a known cause, %")
    ax[0].set_ylabel("near ties an unseen push could still take, in 100")
    ax[0].set_title("Explain more of the wobble", fontsize=10.5, loc="left")
    n = np.logspace(1.5, 5, 200)
    lo, hi = (100 * np.array([left_after(k, w) for k in n]) for w in WOBBLE.values())
    ax[1].fill_between(n, hi, lo, color=BLUE, alpha=0.3, lw=0)
    ax[1].plot(n, lo, color=BLUE, lw=2)
    ax[1].plot(n, hi, color=BLUE, lw=2)
    ax[1].set_xscale("log")
    ax[1].set_xticks([100, 1000, 10000, 100000], ["100", "1,000", "10,000", "100,000"])
    ax[1].set_xlabel("trials with one quiet cell in a deciding animal")
    ax[1].set_title("Silence the network, watch one cell", fontsize=10.5, loc="left")
    ax[1].text(1100, 62, "range from the two published\nsizes of the shared wobble", fontsize=9.5, color=MUTED)
    for a in ax:
        a.axhline(50, color=MUTED, lw=1, ls="--")
        a.set_ylim(48, 102)
        a.grid(color=GRID, lw=0.6)
        for s in ("top", "right"):
            a.spines[s].set_visible(False)
    ax[0].text(2, 51, "50: nothing there", fontsize=9.5, color=MUTED)
    fig.suptitle("[Proposed here] Two ways to shrink the hiding place", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
