"""Level 2 - Steady because the whole is vast.
Status: [Proposed here]. The mathematics is textbook; the reading is ours.

Can a small sliver be stable by itself? Let it trade freely with the rest of a thing with n sides,
of which k are the sliver. The whole always adds up to 1. Whatever share the sliver starts with, it
drifts to its fair share k/n and then wobbles round it by about

    wobble / share = sqrt( 2 (n - k) / (k (n + 2)) ) .

Only a sliver that is cut off from the rest keeps the share it started with.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402

from _weird import AQUA, BLUE, INK, ORANGE, faint_grid, finish  # noqa: E402

FAIR = 0.1


def trade(n, start, steps, gen, size=0.15):
    """A point wandering on a ball in n directions; the share is how much of it lies in the first k."""
    k = int(FAIR * n)
    x = np.zeros(n)
    x[:k] = np.sqrt(start / k)
    x[k:] = np.sqrt((1 - start) / (n - k))
    out = np.empty(steps)
    for t in range(steps):
        x = x + size * gen.normal(size=n) / np.sqrt(n)
        x /= np.linalg.norm(x)
        out[t] = (x[:k] ** 2).sum()
    return k, out


def main(quick=False):
    print(toy_title(__file__) + "\n")
    gen, steps = rng(1120), 600 if quick else 6000
    print("   sides in all   in the sliver   starts with   ends near   wobble (theory)")
    keep = {}
    for n in (20, 200, 20000 if not quick else 2000):
        for start in (0.9, 0.0):
            k, path = trade(n, start, steps, gen)
            late = path[steps // 3:]
            theory = np.sqrt(2 * (n - k) / (k * (n + 2)))
            keep[(n, start)] = path
            print(f"   {n:>8,}   {k:>13,}   {100 * start:>9.0f} %   {100 * late.mean():>7.1f} %   {100 * late.std() / late.mean():5.1f} % ({100 * theory:.1f} %)")
    big = max(n for n, _ in keep)
    print("\n   So a sliver that trades isn't stable by itself: its first share is forgotten. What holds it steady")
    print("   is the size of the whole and of the sliver. A sliver that never trades keeps its share for ever,")
    print("   and then nothing outside it can ever tell that it is there.")
    late = keep[(big, 0.9)][steps // 3:]
    print(f"\nIn one line: with {big:,} sides the sliver settles at {100 * late.mean():.1f} % and wobbles by {100 * late.std() / late.mean():.1f} % of that, wherever it began.")
    fig, ax = plt.subplots(1, 2, figsize=(11, 5), sharey=True)
    show = min(steps, 1500)
    for a, n, word in ((ax[0], 20, "2 sides of 20"), (ax[1], big, f"{int(FAIR * big):,} sides of {big:,}")):
        a.plot(100 * keep[(n, 0.9)][:show], color=ORANGE, lw=1.5)
        a.plot(100 * keep[(n, 0.0)][:show], color=BLUE, lw=1.5)
        a.axhline(100 * FAIR, color=AQUA, lw=2)
        a.set_title(word)
        a.set_xlabel("time")
        a.set_xticks([])
        faint_grid(a)
    ax[0].set_ylabel("the sliver's share of the whole, %")
    ax[1].text(show * 0.97, 14, "its fair share", ha="right", color=INK)
    ax[1].text(show * 0.1, 78, "started with 90 %", color=INK)
    ax[1].text(show * 0.45, 3, "started with none", color=INK)
    finish(fig, __file__, "A sliver is not steady by itself. A vast whole holds it steady.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
