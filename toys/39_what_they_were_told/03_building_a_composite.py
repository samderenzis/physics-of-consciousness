"""Level 3 - Piecing a whole together from fragments, honestly.

Status: [Speculative]. The accounts come in pieces, and assembling them into
one picture is the obvious move. This toy shows why the obvious way of doing
it fails, how it fails worse the more accounts you have, and what the honest
method costs instead.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

# A made-up population, used only to show the shape of the problem: a few real
# themes at stated rates, plus many rare ones that any large pool will contain.
CORE = {"meeting a being": 0.70, "being told something": 0.35,
        "a decision about returning": 0.30, "a boundary not to cross": 0.25}
RARE_COUNT, RARE_RATE = 40, 0.03
POOL_SIZES = (5, 20, 100, 465)      # 465 is the 2023 review's total


def union_block(quick):
    """Why pooling by union gets worse with size."""
    print("Why a composite built by pooling gets worse, not better")
    print()
    gen = rng(39)
    rows = []
    for n in POOL_SIZES:
        core_hits = sum(1 for p in CORE.values()
                        if gen.random() < 1.0 - (1.0 - p) ** n)
        rare_hits = sum(1 for _ in range(RARE_COUNT)
                        if gen.random() < 1.0 - (1.0 - RARE_RATE) ** n)
        rows.append((n, core_hits, rare_hits))
        print(f"  from {n:3d} accounts, a union collects {core_hits}/{len(CORE)}"
              f" real themes and {rare_hits}/{RARE_COUNT} rare ones")
    print()
    print("  A union takes every feature any account mentions, so it collects")
    print("  more of the rare ones as the pool grows. At 465 accounts it has")
    print("  nearly all of them, and the composite describes a person who")
    print("  reported everything, which is nobody. The method that looks most")
    print("  generous to the reports is the one that distorts them most.")
    return rows


def threshold_block():
    """What a frequency threshold does instead."""
    print()
    print("What a frequency threshold does instead")
    print()
    print(f"  {'threshold':>12s}  {'real themes kept':>18s}  {'rare ones kept':>16s}")
    for cut in (0.05, 0.10, 0.20, 0.30, 0.50):
        kept = sum(1 for p in CORE.values() if p >= cut)
        rare = RARE_COUNT if RARE_RATE >= cut else 0
        print(f"  {cut:11.0%}  {kept:18d}  {rare:16d}")
    print()
    print("  Any threshold above the rare rate of 3 per cent removes all forty")
    print("  rare features at once, and a threshold of 30 per cent costs one real")
    print("  theme. So the method is: report each feature with the fraction of")
    print("  accounts that gave it, set the threshold above the noise floor, and")
    print("  say what the threshold was. The threshold is the whole of the method,")
    print("  and a composite published without one cannot be read.")
    best = min(c for c in (0.05, 0.10, 0.20, 0.30)
               if sum(1 for p in CORE.values() if p >= c) == len(CORE))
    return best


def sizes_block():
    """How many accounts a group a theme needs before it can be told from another."""
    print()
    print("How many accounts a theme needs, in each of two groups")
    print()
    z_a, z_b = 2.5758, 0.8416       # one-sided 0.005, and 80 per cent power
    for p1, p2, label in ((0.35, 0.03, "a real theme against a rare one"),
                          (0.35, 0.20, "a real theme against a common artefact"),
                          (0.10, 0.03, "a rare theme against noise")):
        mid = 0.5 * (p1 + p2)
        top = (z_a * np.sqrt(2.0 * mid * (1.0 - mid))
               + z_b * np.sqrt(p1 * (1.0 - p1) + p2 * (1.0 - p2))) ** 2
        n = int(np.ceil(top / (p1 - p2) ** 2))
        print(f"  {label:40s} {p1:4.0%} against {p2:4.0%}: {n:4d}")
    print("  A pool of 465 splits into two groups of 232, which clears the first")
    print("  two and not the third.")


def conflict_block():
    """What to do where accounts disagree."""
    print()
    print("Where the accounts conflict")
    print()
    pairs = (
        ("the return was chosen", "the return was imposed",
         "both are reported; the census and the review each record both"),
        ("the being was identified by the person's own religion",
         "the being was unidentified",
         "identification tracks the culture, the encounter does not"),
        ("the message came in words", "the message came as direct knowing",
         "the only count found is section 68's 13 people"),
    )
    for a, b, note in pairs:
        print(f"  \"{a}\"")
        print(f"    against \"{b}\"")
        print(f"    {note}")
    print()
    print("  A composite that smooths these picks one side silently. Shown side")
    print("  by side they are data: the first pair says the return is not one")
    print("  thing, the second separates the encounter from its identification,")
    print("  and the third is the gap that one interview question would close.")
    return len(pairs)


def honesty_block():
    """What a composite can and cannot be."""
    print()
    print("What a composite can and cannot be")
    print()
    print("  It can be: a table of features, each with how many accounts gave it,")
    print("  a stated threshold, and conflicting pairs shown as pairs.")
    print()
    print("  It cannot be: a narrative. The moment the features are written as")
    print("  one person's story, the story has a shape no account reported, and")
    print("  a reader cannot tell which parts came from 70 per cent of accounts")
    print("  and which from 3 per cent. The 2023 systematic review's own")
    print("  conclusion points the same way: it found the content similar across")
    print("  cultures and religions and the differences sitting in the")
    print("  explanation and the interpretation. A composite of content is")
    print("  defensible. A composite of interpretation is an invention.")
    return 2


def main(quick=False):
    print(toy_title(__file__))
    print()
    rows = union_block(quick)
    best = threshold_block()
    sizes_block()
    conflicts = conflict_block()
    kinds = honesty_block()

    sizes = np.array(POOL_SIZES)
    expected_rare = RARE_COUNT * (1.0 - (1.0 - RARE_RATE) ** sizes)
    fine = np.logspace(0, np.log10(500), 200 if not quick else 40)
    fine_rare = RARE_COUNT * (1.0 - (1.0 - RARE_RATE) ** fine)

    fig, ax = plt.subplots(figsize=(7.6, 4.2))
    ax.semilogx(fine, fine_rare, lw=2, label="rare features a union collects")
    ax.scatter(sizes, [r[2] for r in rows], s=36, color="0.2", zorder=3,
               label="this run")
    ax.axhline(len(CORE), ls="--", lw=1.4, color="0.4",
               label=f"the {len(CORE)} real themes")
    ax.set_xlabel("accounts pooled")
    ax.set_ylabel(f"features in the composite, of {RARE_COUNT} rare ones")
    ax.set_title("Pooling by union buys noise, in proportion to effort")
    ax.legend(fontsize=8, loc="center right")
    ax.grid(alpha=0.3, which="both")
    savefig(fig, __file__)

    print()
    print(f"[figure] a union over 465 accounts collects"
          f" {expected_rare[-1]:.0f} of {RARE_COUNT} rare features;")
    print(f"         a threshold of {best:.0%} keeps every real theme and none of"
          f" them, and {conflicts} conflicting pairs stay as pairs")
    return rows, best, conflicts, float(expected_rare[-1]), kinds


if __name__ == "__main__":
    main(quick=quick_flag())
