"""Level 4 - keeping a message by rewriting it: links wear out, and three ways of renewing them.
Status: [Proposed here]. The yardstick, how many times over a record had the chance to be wiped, is toy 50.2's.

The links between 400 identical parts are wiped at a steady rate and grow back blank. Five
different messages are written first. Then the links are renewed in one of three ways:
  left alone  nothing refills them
  flow        they refill to the one strength the surroundings set, as a flame or a storm does
  rewriting   the body drifts from a random start into whatever it still remembers, and that
              activity refills the links
After N wipes, which of the five can still be read?
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig  # noqa: E402

M, P, WIPE, EVERY = 400, 5, 0.01, 2                    # parts, messages, share of links wiped a step, steps between recalls
WAYS = {"none": "left alone", "flow": "refilled evenly", "rewriting": "refilled by use"}


def settle(j, s, r, heat=0.15, steps=12):
    """Let the parts pull on each other until they rest."""
    for _ in range(steps):
        h = j @ s / np.abs(j).sum(1).clip(1e-9)
        s = np.where(r.random(M) < 1 / (1 + np.exp(np.clip(-2 * h / heat, -60, 60))), 1, -1)
    return s


def once(way, wipes, r):
    """Messages still readable, and whether the links have become one uniform form."""
    messages = r.choice([-1, 1], (P, M))
    j = (messages.T @ messages).astype(float)
    np.fill_diagonal(j, 0)
    for t in range(int(wipes / WIPE)):
        gone = np.triu(r.random((M, M)) < WIPE, 1)
        j[gone | gone.T] = 0
        if way == "flow":
            j += WIPE * (np.sqrt(P) - j)
        if way == "rewriting" and t % EVERY == 0:
            s = settle(j, r.choice([-1, 1], M), r)
            j = j * (1 - WIPE * EVERY) + WIPE * EVERY * P * np.outer(s, s)
        np.fill_diagonal(j, 0)
    read = sum(abs(p @ settle(j, np.where(r.random(M) < 0.15, -p, p), r)) / M > 0.8 for p in messages)
    return read, abs(settle(j, r.choice([-1, 1], M), r).mean()) > 0.5


def main(quick=False):
    r = rng(5)
    wipes, runs = ([0, 1, 10] if quick else [0, 1, 3, 10]), (2 if quick else 5)
    print(f"  messages of {P} still readable after N wipes, mean of {runs} runs")
    print("  way               " + "".join(f"  N={n:<4d}" for n in wipes) + "  runs left with one uniform form")
    kept = {}
    for way, name in WAYS.items():
        v = [[once(way, n, r) for _ in range(runs)] for n in wipes]
        kept[way] = [float(np.mean([a for a, _ in x])) for x in v]
        form = np.mean([b for _, b in v[-1]])
        print(f"  {name:16s}  " + "".join(f"  {x:<6.1f}" for x in kept[way]) + f"  {100 * form:.0f} %")
    print("  a flow keeps its form and no message; only refilling by use keeps one, and a computer's memory does it too")

    fig, ax = plt.subplots(figsize=(8, 4.4))
    for (way, name), c in zip(WAYS.items(), ("#8a8a8a", "#f47230", "#257de0")):
        ax.plot(range(len(wipes)), kept[way], "-o", lw=2, color=c, label=name)
    ax.set_xticks(range(len(wipes)), [str(n) for n in wipes])
    ax.set(xlabel="times over that the links have been wiped", ylabel="messages of five still readable", ylim=(-0.2, 5.3))
    ax.legend(frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.suptitle("[Proposed here] A flow keeps its shape; keeping a message takes rewriting it", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
