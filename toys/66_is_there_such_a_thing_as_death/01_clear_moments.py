"""Level 3 - Clear moments near the end: when they come, and what has to be left for them.
Status: [Proposed here] (labels as in the README's label table).

Three collections of clear moments in severe dementia disagree about how close to death they come. The
first half turns one of them (Griffin and others 2024, bereaved carers, 279 episodes) into a rate per day,
and asks how much extra watching near the end would make the peak by itself. The second half damages a
small memory network in two ways, links cut (lost) and cells answering each other more weakly (blocked),
and asks how much can be cut before no surge brings anything back.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

EPISODES = 279
SHARE = [0.056, 0.040, 0.083, 0.341]          # last day, days 2-3, days 4-7, 1 week to 6 months
DAYS = [1, 2, 4, 175]
NAMES = ["last day", "days 2-3", "days 4-7", "1 week to\n6 months"]
COLLECT = {"collected cases\n(Batthyány & Greyson)": (115, 123), "bereaved carers\n(Griffin)": (50, 279),
           "filmed in a hospice\n(Gilmore-Bykovskyi)": (0, 9)}
OLD, NEW = 1.0, 0.65     # how strongly old and recent memories are laid down
EVERYDAY, SURGE = 0.8, 6.0  # strength of the cells' answer to one another: worn out, and at its best


def rate(n, quick):
    """Episodes per day in each window, with a bootstrap range."""
    k = np.round(np.array(SHARE) * n)
    boot = rng(1).poisson(k, (2000 if quick else 20000, len(k))) / np.array(DAYS)
    return k, k / np.array(DAYS), np.percentile(boot, [2.5, 97.5], axis=0)


def when_they_come(quick, ax):
    """Counts per day of life left, and how much watching would explain the peak."""
    print("  Share of clear moments that came in the last seven days of life:")
    for name, (a, b) in COLLECT.items():
        print(f"    {name.replace(chr(10), ' '):48s} {a} of {b} = {a / b:.0%}")
    k, r, ci = rate(EPISODES, quick)
    print("\n  Griffin's 279, per day of life, all people together:")
    for n, kk, rr, lo, hi in zip(NAMES, k, r, *ci):
        print(f"    {n.replace(chr(10), ' '):20s} {kk:4.0f} episodes  {rr:5.2f} a day  (95 % range {lo:.2f} to {hi:.2f})")
    peak = r[0] / r[3]
    print(f"\n  The last day beats an ordinary day of the last six months by {peak:.0f} times.")
    print(f"  Days 4 to 7 beat it by {r[2] / r[3]:.0f} times.")
    print("  Extra watching that would make the peak with no change in the person at all:")
    for h in (0.5, 1, 2, 4):
        print(f"    family used to be there {h:3.1f} h a day, then round the clock: {24 / h:.0f} times")
    print(f"  So watching alone is enough only if they used to be there {24 / peak:.1f} h a day or less.")
    if quick:
        return
    y = [a / b * 100 for a, b in COLLECT.values()]
    ax[0].barh(range(3), y, color=[ORANGE, BLUE, BLUE], height=0.55)
    ax[0].set_yticks(range(3))
    ax[0].set_yticklabels(COLLECT.keys())
    ax[0].invert_yaxis()
    for i, v in enumerate(y):
        ax[0].text(v + 1.5, i, f"{v:.0f} %", va="center", color=INK)
    ax[0].set_xlim(0, 112)
    clean(ax[0], "share that came in the last week of life", "", "Who you ask decides the answer")
    ax[1].bar(range(4), r, color=[ORANGE, ORANGE, ORANGE, MUTED], width=0.6)
    ax[1].errorbar(range(4), r, yerr=[r - ci[0], ci[1] - r], fmt="none", ecolor=INK, lw=1)
    ax[1].set_xticks(range(4))
    ax[1].set_xticklabels(NAMES)
    for i, v in enumerate(r):
        ax[1].text(i + 0.06, v + 0.5, f"{v:.1f}", color=INK)
    clean(ax[1], "time before death", "clear moments per day, all 279 together", "Yet day for day, the last day stands out")


def network(n, each, seed):
    """Memories as patterns of on and off cells, half of them old and strong, half recent and weak."""
    r = rng(seed)
    pats = r.choice([-1.0, 1.0], (2 * each, n))
    strength = np.repeat([OLD, NEW], each)
    w = (pats * strength[:, None]).T @ pats / n
    np.fill_diagonal(w, 0)
    return pats, w, r


def recall(w, pats, gain, r, steps):
    """Start from a half-right hint, let the cells talk, and return how much of each memory is there."""
    n = pats.shape[1]
    s = np.where(r.random(pats.shape) < 0.25, -pats, pats)
    keep = np.zeros(len(pats))
    for t in range(steps):
        p = 1 / (1 + np.exp(-2 * gain * (s @ w)))
        s = np.where(r.random(s.shape) < p, 1.0, -1.0)
        if t >= steps // 2:
            keep += (s * pats).sum(1) / n / (steps - steps // 2)
    return np.clip(keep, 0, 1)


def sweep(gain, cuts, n, each, runs):
    """Recall of old and recent memories for each share of links cut."""
    out = np.zeros((len(cuts), 2))
    for seed in range(runs):
        pats, w, r = network(n, each, 100 + seed)
        u = r.random(w.shape)
        for i, c in enumerate(cuts):
            m = recall(np.where(u < c, 0, w), pats, gain, r, 24)
            out[i] += m[:each].mean() / runs, m[each:].mean() / runs
    return out


def blocked_or_lost(quick, ax):
    """Recall as links are cut, worn out and in a surge."""
    n, runs = (300, 2) if quick else (900, 5)
    cuts = np.linspace(0, 0.98, 8 if quick else 26)
    each = 5
    day, surge = sweep(EVERYDAY, cuts, n, each, runs), sweep(SURGE, cuts, n, each, runs)
    print("  share of links cut | worn out: old, recent | in a surge: old, recent")
    for i in range(0, len(cuts), 1 if quick else 3):
        print(f"        {cuts[i]:4.0%}         |    {day[i, 0]:.2f}, {day[i, 1]:.2f}      |   {surge[i, 0]:.2f}, {surge[i, 1]:.2f}")
    half = [cuts[np.argmax(surge[:, j] < 0.5)] if (surge[:, j] < 0.5).any() else 1.0 for j in (0, 1)]
    print(f"\n  Worn out, the network recalls {day[0, 0]:.2f} of an old memory with no link cut at all.")
    print(f"  A surge brings old memories back until about {half[0]:.0%} of the links are gone,")
    print(f"  and recent ones only until about {half[1]:.0%}.")
    print("  Beyond that no surge helps, because there is nothing left to wake.\n")
    if quick:
        return
    ax.plot(cuts * 100, surge[:, 0], color=ORANGE, lw=2.6, label="in a surge: old memories")
    ax.plot(cuts * 100, surge[:, 1], color=ORANGE, lw=2.2, ls="--", label="in a surge: recent memories")
    ax.plot(cuts * 100, day[:, 0], color=BLUE, lw=2.6, label="on an ordinary day: old memories")
    ax.axvspan(half[0] * 100, 98, color=MUTED, alpha=0.13, lw=0)
    ax.text(half[0] * 100 + 1, 0.62, "past here,\na clear moment\nneeds another\nexplanation", fontsize=9.5, color=INK)
    ax.set_ylim(0, 1.05)
    clean(ax, "links lost for good (%)", "how much of a memory comes back", "")
    ax.legend(frameon=False, loc="lower left", fontsize=9.5)
    ax.set_title("A silent mind can still be whole underneath, up to a limit", fontsize=10.5, loc="left")


def main(quick=False):
    print(toy_title(__file__), "\n")
    fig = None if quick else plt.figure(figsize=(11.5, 9.4))
    g = None if quick else fig.add_gridspec(2, 2)
    when_they_come(quick, None if quick else [fig.add_subplot(g[0, 0]), fig.add_subplot(g[0, 1])])
    blocked_or_lost(quick, None if quick else fig.add_subplot(g[1, :]))
    if quick:
        return
    fig.suptitle("Day for day the last days are the richest, and a silent mind can still be whole underneath, up to a limit", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
