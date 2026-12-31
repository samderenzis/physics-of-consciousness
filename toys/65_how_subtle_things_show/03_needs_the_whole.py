"""Level 2 - does the measure need the whole, or is it an average?
Status: [Proposed here]; the two shapes it tests between are [Established] in physics.

Temperature is an average: measure it on a thousand molecules and you have it, and a
thousandfold more molecules add nothing. A true collective property does not settle that way.
Magnetisation near its critical point, and every quantity that needs the thermodynamic limit,
keeps changing as parts are added, by a power of the number of parts, and the exponent is the
fingerprint. Physics has a standard way of telling the two apart, finite-size scaling, and it
is a way nobody appears to have pointed at consciousness.

The test, with its pass mark fixed before the data was seen: take a standard complexity index
of the recording on 4, 8, 16, 32 and 62 channels, and watch the awake-minus-sedated gap. If
the gap is still growing at the largest size, the index is reading something that needs the
whole. If it has flattened, the index is an average and the number of parts stops mattering.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title  # noqa: E402
import _subtle_tools as st  # noqa: E402

PASS_SLOPE = 0.02          # of the gap at the largest size, per doubling


def per_doubling(sizes, gaps):
    """Change in the gap per doubling of the number of channels, over the last two sizes."""
    steps = np.log2(np.asarray(sizes, dtype=float))
    return float((gaps[-1] - gaps[-2]) / (steps[-1] - steps[-2]))


def main(quick=False):
    sizes, awake = st.measure("index", "awake")
    sed = st.measure("index", "sed")[1]
    sur_a, sur_s = (st.measure("index_unlinked", lv)[1] for lv in ("awake", "sed"))
    subs = range(len(awake))
    print(toy_title(__file__))
    print(f"  people {len(awake)}, sizes {', '.join(map(str, sizes))}, 20 random subsets each, 10 s of recording")
    print("  the index is the deflate-packed length of the binarised envelope, divided by the "
          "same bits shuffled. Higher means less repetitive.")

    gaps = awake - sed
    med_gap = np.median(gaps, axis=0)
    print("  size   awake   sedated    gap (awake minus sedated)")
    for j, size in enumerate(sizes):
        print(f"  {size:4d}   {np.median(awake[:, j]):.4f}  {np.median(sed[:, j]):.4f}   "
              f"{med_gap[j]:+.4f}")

    sign = "sedated scores higher" if med_gap[-1] < 0 else "awake scores higher"
    print(f"  direction at the largest size: {sign}. Eyes-closed alpha is itself highly "
          "repetitive, which pushes the awake value down, and that confound is not removed here.")

    slope = per_doubling(sizes, np.abs(med_gap))
    rel = slope / abs(med_gap[-1])
    per_person = np.array([per_doubling(sizes, np.abs(g)) / max(abs(g[-1]), 1e-9) for g in gaps])
    print(f"  size of the gap, per doubling over the last two sizes: {slope:+.4f} "
          f"({rel:+.3f} of the gap at {sizes[-1]} channels)")
    print(f"  per person: still growing in {int((per_person > PASS_SLOPE).sum())} of {len(subs)}, "
          f"flat or shrinking in {int((per_person <= PASS_SLOPE).sum())}")
    needs_whole = rel > PASS_SLOPE
    print(f"  pass mark {PASS_SLOPE:+.2f} per doubling  ->  "
          f"{'NEEDS THE WHOLE' if needs_whole else 'BEHAVES LIKE AN AVERAGE'}")

    print("  ADDED AFTER SEEING THE RESULT, because the index climbs with size on its own")
    sur_gap = np.median(sur_a - sur_s, axis=0)
    rel_gap = med_gap / ((np.median(awake, axis=0) + np.median(sed, axis=0)) / 2)
    for j, size in enumerate(sizes):
        print(f"    {size:4d} channels: gap {med_gap[j]:+.4f}, same gap in spectrum-matched "
              f"surrogates {sur_gap[j]:+.4f}, gap as a share of the index {rel_gap[j]:+.4f}")
    sur_slope = per_doubling(sizes, np.abs(sur_gap)) / max(abs(sur_gap[-1]), 1e-9)
    rel_slope = per_doubling(sizes, np.abs(rel_gap)) / max(abs(rel_gap[-1]), 1e-9)
    print(f"    per doubling: data {rel:+.3f}, surrogates {sur_slope:+.3f}, "
          f"as a share of the index {rel_slope:+.3f}")
    print("    the surrogates keep each channel's spectrum and throw the coupling away. "
          "Whatever they reproduce is not about the whole.")

    fit = np.polyfit(np.log2(sizes), np.log2(np.abs(med_gap)), 1)
    print(f"  the gap against the number of channels fits a power law with exponent "
          f"{fit[0]:.2f}. An exponent near 0 is an average; near 1, a quantity that grows "
          "with every part added.")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    ax.plot(sizes, np.median(awake, axis=0), "o-", color="#1565c0", label="awake, eyes closed")
    ax.plot(sizes, np.median(sed, axis=0), "s-", color="#6a1b9a", label="sedated")
    for i in range(len(subs)):
        ax.plot(sizes, awake[i], color="#1565c0", alpha=0.18, lw=0.8)
        ax.plot(sizes, sed[i], color="#6a1b9a", alpha=0.18, lw=0.8)
    ax.set_xscale("log", base=2)
    ax.set_xticks(sizes)
    ax.set_xticklabels([str(s) for s in sizes])
    ax.set_xlabel("channels in the subset")
    ax.set_ylabel("packed length, divided by shuffled")
    ax.set_title("The index itself, against the number of parts", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    ax2.plot(sizes, np.abs(med_gap), "o-", color="#b71c1c", label="size of the gap, median person")
    ax2.plot(sizes, np.abs(med_gap)[-1] * np.ones(len(sizes)), "--", color="#616161",
             label="what an average would look like")
    ax2.set_xscale("log", base=2)
    ax2.set_xticks(sizes)
    ax2.set_xticklabels([str(s) for s in sizes])
    ax2.set_xlabel("channels in the subset")
    ax2.set_ylabel("size of the awake minus sedated gap")
    ax2.set_title(f"{'Still growing' if needs_whole else 'Flattening'}: "
                  f"{rel:+.3f} of the final gap per doubling", fontsize=10)
    ax2.grid(alpha=0.3)
    ax2.plot(sizes, np.abs(sur_gap), "^--", color="#00695c",
             label="same gap with the coupling thrown away")
    ax2.legend(fontsize=8)
    savefig(fig, __file__)
    return {"needs_whole": needs_whole, "per_doubling": rel, "exponent": float(fit[0]),
            "gap": med_gap, "surrogate_gap": sur_gap, "relative_gap": rel_gap}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: {'needs the whole' if result['needs_whole'] else 'an average'}; "
          f"exponent {result['exponent']:.2f}, {result['per_doubling']:+.3f} per doubling, "
          f"final gap {result['gap'][-1]:+.4f}, surrogate gap {result['surrogate_gap'][-1]:+.4f}, "
          f"relative gap {result['relative_gap'][-1]:+.4f}")
