"""Level 3 - soft minds: a faint link to everyone locks everyone, or does nothing.
Status: [Proposed here].

Two minds with nothing holding them could drift into step through a very weak link. But if every mind
is linked to every other, all those weak links add up. The toy runs crowds and finds the known sharp
edge: under it nobody aligns, over it everybody does. So links must be few.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402

PEOPLE = 8.2e9
Z = 1.645 + 0.842  # one chance in 20 of a false yes, 80 % chance of seeing a real one


def agree(x):
    """How far two settings agree when their link is x times their wandering, 0 to 1 (known result for a pair)."""
    t = np.linspace(0, np.pi, 4001)
    w = np.exp(x * (np.cos(t) - 1))
    return (w * np.cos(t)).sum() / w.sum()


def crowd(total, n, steps, seed, dt=0.02):
    """Agreement between strangers in a crowd of n, each pulled by all the rest with `total` strength; wandering is 1."""
    r = rng(seed)
    th, keep = r.uniform(0, 2 * np.pi, n), []
    for k in range(steps):
        z = np.exp(1j * th).mean()
        th = th + dt * total * np.abs(z) * np.sin(np.angle(z) - th) + np.sqrt(2 * dt) * r.normal(size=n)
        if k > steps // 2:
            keep.append((np.abs(z) ** 2 * n - 1) / (n - 1))
    return float(np.mean(keep))


def main(quick=False):
    print(toy_title(__file__))
    n, steps = (300, 1500) if quick else (2000, 6000)
    pull = np.array([0.5, 1.0, 1.5, 1.8, 2.0, 2.2, 2.5, 3.0, 4.0])
    got = [crowd(k, n, steps, j) for j, k in enumerate(pull)]
    for k, g in zip(pull, got):
        print(f"  all links together {k:.1f} times the wandering: strangers agree {g:+.3f}")
    cap = 2 / PEOPLE
    print(f"  Linked to all {PEOPLE:.1e} people without locking, one link is at most {cap:.1e} of the wandering.")
    print(f"  Two such people agree by {cap / 2:.1e}, and it would take {(Z / (cap / 2)) ** 2:.0e} pairs to see it.")
    few = np.array([1, 2, 5, 15, 50, 150])
    best = np.array([agree(2 / m) for m in few])
    pairs = (Z / best) ** 2
    for m, b, p in zip(few, best, pairs):
        print(f"  linked to {m:3d} others: agreement with each at most {b:.3f}, seen with {np.ceil(p):,.0f} sittings of a pair")
    fig, ax = plt.subplots(1, 2, figsize=(12, 5.8))
    ax[0].plot(pull, got, "o-", color=BLUE, ms=8)
    ax[0].axvline(2, color=ORANGE, lw=2, ls="--")
    ax[0].text(1.93, 0.62, "nobody\nin step", ha="right", color=SOFT)
    ax[0].text(2.75, 0.12, "everybody\nin step", color=SOFT)
    ax[0].set(xlabel="all of one mind's links added up,\nagainst how fast it wanders", ylabel="how far strangers agree", title="A crowd")
    faint_grid(ax[0])
    ax[1].loglog(few, best, "o-", color=ORANGE, ms=8)
    for m, b, p in zip(few, best, pairs):
        ax[1].annotate(f"{np.ceil(p):,.0f}", (m, b), textcoords="offset points", xytext=(8, 5), color=SOFT, fontsize=12)
    ax[1].text(1.1, 0.0065, "small figures: sittings needed to see it", color=SOFT, fontsize=12)
    ax[1].set(xlabel="how many others one mind is linked to", ylabel="most it can agree with each", title="A few close ones")
    ax[1].set_ylim(0.005, 1.1)
    faint_grid(ax[1])
    finish(fig, __file__, "Minds can't be faintly linked to everyone. A few close ones, or none", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
