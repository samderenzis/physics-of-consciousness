"""Level 4 - What can get through: a last word, a habit, never a story.
Status: [Proposed here] The mathematics of chains and of Polya's urn is established. Reading two lives into it is this study's play.

KNOWN. In a chain of moments the next one depends on the present one and on nothing before it. A smaller mind is a part of the chain, seen only in
its own few states (section 84). In Polya's urn each use of a way makes that way likelier, and the order of the uses leaves no trace at all.
FIRST HALF. Two lives are two parts of one chain. How much does the second learn of the first as the whole passes from one to the other?
SECOND HALF. The whole is worn by use, as a path is. One life goes before, another comes after. Dull twins: two separate chains, and a whole that
doesn't wear. The measure is bits. Picking one of the 21,000 people who died within reach of a search (toy 66.3) takes 14.4.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.special import betaln, gammaln  # noqa: E402
from _common import left_over, np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, GREEN, ORANGE, SOFT, faint_grid, finish  # noqa: E402

STATES, PART = 24, 4
ONE_PERSON = np.log2(21000)


def bits(joint):
    """Shared news of two things, from their table of chances."""
    joint = joint / joint.sum()
    a, b = joint.sum(1, keepdims=True), joint.sum(0, keepdims=True)
    ok = joint > 0
    return float((joint[ok] * np.log2(joint[ok] / (a * b)[ok])).sum())


def door(p, first, second):
    """Bits that the second life's opening moment holds about the first life's last one, and about the one before that
    once the last is known."""
    both = first + second
    out = [i for i in range(len(p)) if i not in both]
    seen = p[np.ix_(both, both)] + p[np.ix_(both, out)] @ np.linalg.solve(np.eye(len(out)) - p[np.ix_(out, out)], p[np.ix_(out, both)])
    v = np.linalg.matrix_power(seen, 4096)[0]
    k = len(first)
    cross = v[:k, None] * seen[:k, k:]
    earlier = v[:k, None, None] * seen[:k, :k, None] * seen[None, :k, k:]          # one before, last, opening
    given = sum(earlier[:, j].sum() * bits(earlier[:, j]) for j in range(k)) / earlier.sum()
    return bits(cross), given


def urn(n, a, b):
    """Chances of 0 to n uses of the first way, when the two ways start with weights a and b and each use adds one."""
    k = np.arange(n + 1)
    return np.exp(gammaln(n + 1) - gammaln(k + 1) - gammaln(n - k + 1) + betaln(a + k, b + n - k) - betaln(a, b))


def worn(n, others=0, wear=1.0):
    """Bits about one life's habit at one fork, read from the next life's. Others have used it n times each before.
    Start weight of each way is 1, and a use adds `wear`. The others' wear is known, so only this donor counts."""
    total, steps = 0.0, others * n
    seen = urn(steps, 1 / wear, 1 / wear)
    for before in range(steps + 1):
        if seen[before] < 1e-7:
            continue
        a, b = 1 / wear + before, 1 / wear + steps - before
        here = urn(n, a, b)
        total += seen[before] * bits(np.array([here[k] * urn(n, a + k, b + n - k) for k in range(n + 1)]))
    return total


def main(quick=False):
    print(toy_title(__file__))
    r, tries = rng(9940), (300 if quick else 4000)
    got = np.empty((tries, 2))
    for i in range(tries):
        p = r.dirichlet(np.full(STATES, 10 ** r.uniform(-1.8, 0.5)), STATES) * 0.999 + 0.001 / STATES
        pick = r.permutation(STATES)[:2 * PART].tolist()
        got[i] = door(p, pick[:PART], pick[PART:])
    print(f"two lives in one chain, {tries:,} random wholes: {np.median(got[:, 0]):.3f} bits in the middle case, {got[:, 0].max():.2f} at most, and never over {np.log2(PART):.0f}")
    print(f"  about anything before the last moment: {left_over(got[:, 1].max(), 1e-9)}")
    print(f"  dull twin, two separate chains: {left_over(bits(np.outer(np.full(PART, 0.25), [0.4, 0.3, 0.2, 0.1])))}")
    print(f"  one person out of 21,000 takes {ONE_PERSON:.1f} bits: {int(np.ceil(ONE_PERSON / np.log2(PART)))} perfect crossings, or {int(np.ceil(ONE_PERSON / np.median(got[:, 0]))):,} ordinary ones")

    uses = (1, 3, 10, 30, 100) if quick else (1, 3, 10, 30, 100, 300)
    alone = [worn(n) for n in uses]
    print("a worn whole, one fork used by one life and then by the next: " + ", ".join(f"{n} uses each {b:.2f} bits" for n, b in zip(uses, alone)))
    print(f"  dull twin, no wear: {left_over(worn(30, wear=1e-9), 1e-6)}")
    n = 30
    each = worn(n)
    print(f"  at {n} uses, one person takes {int(np.ceil(ONE_PERSON / each))} forks that both lives use, if nobody else has used them")
    crowd = (0, 1, 2, 5, 10) if quick else (0, 1, 2, 5, 10, 20, 50)
    many = [worn(n, m) for m in crowd]
    print("  with others there before: " + ", ".join(f"{m} others {b:.4f} bits, {int(np.ceil(ONE_PERSON / b)):,} forks" for m, b in zip(crowd, many)))
    a, b = ("L", "L", "R"), ("R", "L", "L")

    def chance(seq):
        w, out = {"L": 1, "R": 1}, 1.0
        for s in seq:
            out *= w[s] / (w["L"] + w["R"])
            w[s] += 1
        return out
    print(f"  the order of events: left, left, right has chance {chance(a):.4f}, and right, left, left {chance(b):.4f}. The wear they leave is the same, so no later life can tell them apart")
    print(f"  donors: if all who ever lived had worn it alike, {100 * (1 - 8 / 117):.0f} % of the wear would be from the dead, and none of it from any one of them")

    fig, ax = plt.subplots(1, 2, figsize=(13, 6.2))
    ax[0].hist(got[:, 0], bins=np.linspace(0, 2, 41), color=BLUE)
    ax[0].axvline(2, color=ORANGE, lw=3)
    ax[0].text(1.95, ax[0].get_ylim()[1] * 0.6, "the most a door\nof four can pass", ha="right", color=ORANGE)
    ax[0].set(xlabel="bits that pass from one life to the next", ylabel="made-up wholes", title=f"Through a door: a last word.\nOne person takes {ONE_PERSON:.1f} bits")
    faint_grid(ax[0])
    ax[1].plot(crowd, [ONE_PERSON / b for b in many], "o-", color=GREEN, lw=3)
    ax[1].set_yscale("log")
    top = np.array([10, 100, 1000, 10000, 100000, 1000000])
    top = top[top < 3 * ONE_PERSON / many[-1]]
    ax[1].set_yticks(top, [f"{t:,}" for t in top])
    ax[1].minorticks_off()
    ax[1].set(xlabel="other lives that used the same paths before", ylabel="shared habits needed\nto point to one person", title="On worn paths: habits,\nand a crowd hides whose")
    faint_grid(ax[1])
    ax[1].spines["left"].set_color(SOFT)
    finish(fig, __file__, "A shared chain passes a last word, and a worn one passes habits. Neither can pass a story", 80)


if __name__ == "__main__":
    main(quick=quick_flag())
