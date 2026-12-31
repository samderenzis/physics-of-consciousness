"""Level 5 - A perfect map without "you are here".
Status: [Proposed here] The puzzle is Perry's and Lewis's (1979); the count of bits is ours.
"""
import os
import sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from _common import np, plt, savefig, quick_flag, rng, toy_title  # noqa: E402

BLUE, ORANGE, GREY = "#2a6f97", "#d1662b", "#8a8a8a"
SIDE = 16


def trial(bits, r):
    """The walker holds the whole map and the goal, and knows `bits` yes-or-no facts about where it is itself."""
    me, goal = r.integers(0, SIDE, 2), r.integers(0, SIDE, 2)
    known = [bits // 2 + bits % 2, bits // 2]
    guess = []
    for x, k in zip(me, known):
        block = SIDE >> k
        guess.append((x // block) * block + r.integers(0, block))
    want = goal - np.array(guess)
    return np.array_equal(me + want, goal)


def main(quick=False):
    print(toy_title(__file__))
    r = rng(5)
    n = 2000 if quick else 40000
    total = int(2 * np.log2(SIDE))
    b = np.arange(total + 1)
    hit = np.array([np.mean([trial(k, r) for _ in range(n)]) for k in b])
    print(f"  {SIDE * SIDE} places, map complete to the last detail: arrives {100 * hit[0]:.2f} % of the time (chance {100 / SIDE ** 2:.2f} %)")
    print(f"  add {total} bits, 'you are here': {100 * hit[-1]:.0f} %")
    vol, inst = 510e6 * 1e6 / 0.1, 4.35e17 / 0.1
    print(f"  for a person: which 10 cm square of the Earth's surface is {np.log2(vol * 10):.0f} bits, which tenth of a second since the start {np.log2(inst):.0f} bits")
    cost = (np.log2(vol * 10) + np.log2(inst)) * 1.380649e-23 * 310 * np.log(2)
    print(f"  wiping and rewriting all of it costs at least {cost:.1e} J, about {cost / 20:.0e} s of a brain's running")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4.6), gridspec_kw=dict(width_ratios=[1, 1.2]))
    g = np.arange(6)
    for x in g:
        ax[0].plot([x, x], [0, 5], color="#cccccc", lw=1)
        ax[0].plot([0, 5], [x, x], color="#cccccc", lw=1)
    ax[0].plot(4, 4, "*", color=ORANGE, ms=20)
    ax[0].text(4.2, 4.25, "goal", color=ORANGE)
    for x, y in ((1, 1), (3, 0), (0, 4), (5, 2)):
        ax[0].text(x, y, "?", ha="center", va="center", fontsize=17, color=BLUE, fontweight="bold")
    ax[0].set(title="The map is complete. Which way do you go?", aspect="equal", xlim=(-0.4, 5.6), ylim=(-0.4, 5.6))
    ax[0].axis("off")
    ax[1].plot(b, 100 * hit, color=BLUE, lw=2, marker="o")
    ax[1].set(title='Only "you are here" helps', xlabel="yes-or-no facts known about where you yourself are", ylabel="reaches the goal (%)")
    ax[1].spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
