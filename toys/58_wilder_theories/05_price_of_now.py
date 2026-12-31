"""Level 5 - what a flowing now has to cost, and where its true zero is.
Status: [Proposed here].

Anything that goes round and round without being pushed is impossible at rest temperature:
the going round has to be paid for. Barato and Seifert (2017) proposed the price, and Ohga, Ito
and Kolchinsky (2023) proved it: a wheel
of N steps driven by an energy A (in units of kT) keeps its beat for at most
cot(pi/N) tanh(A/2N) / (2 pi) turns. The toy checks real little wheels against that, prices
a felt second, and works out how often a remembered self must be rewritten to stay itself.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, HBAR, KB, np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402
from math import comb  # noqa: E402


def beat(n, drive, gen=None):
    """Turns kept by a wheel of n steps whose forward/backward odds multiply to exp(drive) round the wheel."""
    f = np.full(n, np.exp(drive / (2 * n)))
    b = np.full(n, np.exp(-drive / (2 * n)))
    if gen is not None:
        s = np.exp(gen.normal(0, 1, n))
        f, b = f * s, b * s
    w = np.zeros((n, n))
    for i in range(n):
        w[(i + 1) % n, i] += f[i]
        w[i, (i + 1) % n] += b[i]
    w -= np.diag(w.sum(0))
    e = np.linalg.eigvals(w)
    e = e[np.abs(e) > 1e-9]
    first = e[np.argmax(e.real)]
    return abs(first.imag / first.real) / (2 * np.pi)


def bound(n, drive):
    """The ceiling on turns kept."""
    return np.tanh(drive / (2 * n)) / np.tan(np.pi / n) / (2 * np.pi)


def lost(copies, worn):
    """Chance that a majority of the copies of one item is worn before the next rewrite."""
    need = copies // 2 + 1
    return sum(comb(copies, k) * worn ** k * (1 - worn) ** (copies - k) for k in range(need, copies + 1))


def main(quick=False):
    print(toy_title(__file__), "\n")
    gen = rng(925)
    print("  drive (kT)   turns kept, even wheel of 100   best of uneven wheels   ceiling")
    for a in (0, 20, 40, 100, 400):
        some = max(beat(100, a, gen) for _ in range(5 if quick else 40))
        print(f"  {a:10d} {beat(100, a):31.2f} {some:23.2f} {bound(100, a):9.2f}")
    kt = KB * 310
    price = 4 * np.pi ** 2 * kt
    print(f"\n  So a loop that keeps one turn costs at least {4*np.pi**2:.1f} kT a lap = {price:.2e} J at body heat: about {price/(20.5*kt):.1f} ATP molecules.")
    print(f"  A brain's 20 W could pay for {20/price:.1e} such laps a second. At rest (drive 0) the number is exactly 0.\n")
    bits = 80 * 365.25 * 86400
    grain = 1e-6 * 9.81 * 1e-3
    print(f"  One free bit a second for 80 years: {bits:.2e} bits, at least {bits * kt * np.log(2):.1e} J to write down,")
    print(f"  {grain / (bits * kt * np.log(2)):,.0f} times less than lifting a milligram grain by a millimetre.")
    fastest = 2 * np.pi * kt / HBAR
    print(f"  Fastest forgetting allowed at body heat: {fastest:.1e} a second. A cell that forgets 100 times a second is {fastest / 100:.0e} times slower.")
    print(f"  A black hole that forgets in one human moment of 0.295 s weighs {0.295 * C ** 3 / (4 * G * 1.989e30):,.0f} suns.\n")
    worn = 0.01
    print("  copies of each item   items of a million lost in 80 years, rewritten daily (1 % of copies worn a day)")
    for c in (1, 5, 9, 15):
        print(f"  {c:19d} {1e6 * (1 - (1 - lost(c, worn)) ** (80 * 365)):26,.4g}")
    print()
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.6))
    x = np.linspace(0, 400, 80)
    ax[0].plot(x, [bound(100, v) for v in x], color=INK, lw=1.8, ls="--")
    ax[0].plot(x, [beat(100, v) for v in x], color=BLUE, lw=2.4)
    for v in np.linspace(20, 400, 14):
        ax[0].plot([v] * 4, [beat(100, v, gen) for _ in range(4)], "o", ms=4.5, color=ORANGE, mec="white", mew=0.5)
    ax[0].text(395, bound(100, 400) + 0.35, "even wheel, right at the ceiling", ha="right", fontsize=9.5, color=INK)
    ax[0].text(300, 3.0, "uneven wheels", fontsize=9.5, color=MUTED)
    ax[0].plot([0], [0], "o", ms=10, color=BLUE, mec="white", clip_on=False, zorder=5)
    ax[0].text(120, 0.25, "true zero: no push, no flow", fontsize=9.5, color=MUTED)
    ax[0].set_ylim(0, 6.5)
    clean(ax[0], "energy spent going round once, in units of kT", "turns kept before the beat is lost", "A now that flows has a price, and a real zero")
    days = np.logspace(0, 3, 60)
    for c, col, s in ((5, ORANGE, ":"), (9, BLUE, "--"), (15, INK, "-")):
        y = [1e6 * (1 - (1 - lost(c, 1 - 0.99 ** d)) ** (80 * 365 / d)) for d in days]
        ax[1].plot(days, y, color=col, ls=s, lw=2.2, label=f"{c} copies of each item")
    ax[1].set_xscale("log")
    ax[1].set_xticks([1, 7, 30, 365])
    ax[1].set_xticklabels(["daily", "weekly", "monthly", "yearly"])
    ax[1].minorticks_off()
    ax[1].set_yscale("log")
    ax[1].set_ylim(0.1, 4e6)
    ax[1].set_yticks([1, 100, 1e4, 1e6])
    ax[1].set_yticklabels(["1", "100", "10,000", "1 million"])
    ax[1].minorticks_off()
    ax[1].legend(frameon=False, loc="lower right", fontsize=9)
    clean(ax[1], "how often the self is rewritten", "items lost in 80 years, of a million", "Staying yourself: a few copies, rewritten often")
    fig.suptitle("Flow of time and staying yourself both have to be paid for", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
