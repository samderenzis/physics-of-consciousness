"""Level 4 - boundary or bulk: where does the shared information live?
Status: [Proposed here] for the application; the two laws it tests between are [Established].

A topological material looks ordinary inside and does its new trick only at the edge. The
mathematical mark of that is a boundary law: the information a region shares with the rest of
the system grows with the region's boundary, not with its area. An ordinary extensive system
obeys an area law instead, and the difference between the two exponents is how physicists tell
a surface phenomenon from a bulk one without knowing the mechanism.

Near-death accounts are full of edges: a border, a threshold, a line not to cross. That is a
report and not a measurement. This toy asks the measurable half of the question: on a scalp
recording, does a patch of channels share information with the rest in proportion to its
perimeter or to its area? The pass marks, fixed before the data was seen, are an exponent
below 0.7 for a boundary law and above 0.85 for a bulk one.

The mark was met, and a later review found that it proves little. Channels picked at random
from the whole head make no patch and have no edge, and they meet it too. So does a made-up
scalp where a few signals reach every channel and place means nothing. Both are printed last.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, rng, savefig, toy_title  # noqa: E402
import _subtle_tools as st  # noqa: E402

BOUNDARY_MAX = 0.70
BULK_MIN = 0.85

# The awake recordings read a second time from the raw files (OpenNeuro ds005620, same twelve
# people, same steps as data/section65_measures/make_measures.py): the exponent per person for
# runs of neighbouring channels, and for channels picked at random (mean of 20 orders).
NEIGHBOURS = np.array([0.277, 0.318, 0.314, 0.336, 0.394, 0.341, 0.445, 0.290, 0.368, 0.242, 0.367, 0.353])
SCATTERED = np.array([0.307, 0.373, 0.415, 0.412, 0.464, 0.437, 0.532, 0.360, 0.442, 0.289, 0.454, 0.443])


def fit_exponent(radii, mi):
    """Power-law exponent of the information against the size of the region."""
    good = mi > 0
    coef = np.polyfit(np.log(np.asarray(radii)[good]), np.log(mi[good]), 1)
    return float(coef[0]), float(np.exp(coef[1]))


def no_place(signals, radii, generator, channels=62, own=0.3):
    """Exponent for a made-up scalp where a few signals reach every channel and place means nothing."""
    reach = generator.normal(size=(channels, signals))
    cov = reach @ reach.T + own * np.eye(channels)
    sd = np.sqrt(np.diag(cov))
    cov = 0.99 * cov / np.outer(sd, sd) + 0.01 * np.eye(channels)
    logdet = lambda idx: np.linalg.slogdet(cov[np.ix_(idx, idx)])[1]  # noqa: E731
    every = np.arange(channels)
    shared = []
    for r in np.asarray(radii).astype(int):
        starts = np.linspace(0, channels - r, 12).astype(int)
        shared.append(np.mean([0.5 * (logdet(every[s:s + r]) + logdet(np.delete(every, np.s_[s:s + r]))
                                      - logdet(every)) for s in starts]))
    return fit_exponent(radii, np.array(shared))[0]


def main(quick=False):
    radii = st.measure("shared", "awake")[0]
    print(toy_title(__file__))
    print(f"  region sizes {radii[0]} to {radii[-1]} channels, 12 positions each")
    print("  channels are in the file's back-to-front order, so a run of indices is a patch "
          "of scalp. That is the weakest part of the setup.")

    exps = {}
    curves = {}
    for lv in st.LEVELS:
        curves[lv] = st.measure("shared", lv)[1]
        es = exps[lv] = np.array([fit_exponent(radii, mi)[0] for mi in curves[lv]])
        print(f"    {lv:6s} exponent median {np.median(es):.3f}  "
              f"range {min(es):.3f} to {max(es):.3f}")

    med = float(np.median(exps["awake"]))
    if med < BOUNDARY_MAX:
        call = "BOUNDARY LAW"
    elif med > BULK_MIN:
        call = "BULK LAW"
    else:
        call = "UNDECIDED"
    print(f"  awake median exponent {med:.3f}; marks were {BOUNDARY_MAX} and {BULK_MIN}  ->  {call}")
    print(f"  a perimeter on a sheet goes as r^0.5 and an area as r^1.0, so {med:.2f} sits "
          f"{'nearer the perimeter' if abs(med - 0.5) < abs(med - 1.0) else 'nearer the area'}")

    short = radii[: len(radii) // 2]
    e_short = [fit_exponent(short, curves["awake"][i][: len(short)])[0] for i in range(len(exps['awake']))]
    print(f"  fitted on the small regions only ({short[0]} to {short[-1]} channels): "
          f"median {np.median(e_short):.3f}. The large regions leave little 'rest' to share with, "
          "so they bend the fit down.")

    drop = np.median(exps["sed"]) - np.median(exps["awake"])
    print(f"  sedated minus awake: {drop:+.3f} in the exponent; deeper minus awake "
          f"{np.median(exps['sed2']) - med:+.3f}")
    per_person_drop = exps["sed"] - exps["awake"]
    print(f"  the exponent moves the same way in {int((per_person_drop < 0).sum())} of "
          f"{len(per_person_drop)} people (down) and {int((per_person_drop > 0).sum())} (up)")

    surrogate = [fit_exponent(radii, mi)[0] for mi in st.measure("shared_unlinked", "awake")[1]]
    print(f"  with the coupling thrown away, the exponent is {np.median(surrogate):.3f}, "
          "so the channel spectra alone don't give the low one")

    print("  ADDED IN A LATER REVIEW: does a low exponent need an edge?")
    print(f"    the raw files read again: neighbours {np.median(NEIGHBOURS):.2f}, channels picked anywhere on "
          f"the head {np.median(SCATTERED):.2f}; neighbours lower in {int((NEIGHBOURS < SCATTERED).sum())} of {len(SCATTERED)}")
    generator = rng(65)
    for signals in (1, 3, 6):
        made = np.median([no_place(signals, radii, generator) for _ in range(5 if quick else 20)])
        print(f"    a made-up scalp with {signals} signal(s) reaching every channel and no place in it: {made:.2f}")
    print(f"    all of these are under the mark of {BOUNDARY_MAX}, so meeting it does not show an edge")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 5.2))
    cols = {"awake": "#1565c0", "sed": "#6a1b9a", "sed2": "#00695c"}
    for lv in st.LEVELS:
        ax.plot(radii, np.median(curves[lv], axis=0), "o-", color=cols[lv], label=lv)
    ref = np.median(curves["awake"], axis=0)[0]
    ax.plot(radii, ref * (np.asarray(radii) / radii[0]) ** 0.5, "--", color="#9e9e9e",
            label="a perimeter law, r^0.5")
    ax.plot(radii, ref * (np.asarray(radii) / radii[0]) ** 1.0, ":", color="#424242",
            label="an area law, r^1.0")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_xlabel("channels in the region")
    ax.set_ylabel("information shared with the rest (nats)")
    ax.set_title("Boundary or bulk", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, which="both")

    ax2.boxplot([exps[lv] for lv in st.LEVELS], positions=[1, 2, 3])
    ax2.set_xticks([1, 2, 3])
    ax2.set_xticklabels(["awake", "sedated", "deeper"])
    ax2.axhline(0.5, color="#9e9e9e", ls="--", label="perimeter")
    ax2.axhline(1.0, color="#424242", ls=":", label="area")
    ax2.axhspan(BOUNDARY_MAX, BULK_MIN, color="#ffe082", alpha=0.5, label="undecided band")
    ax2.set_ylabel("fitted exponent")
    ax2.set_title(f"Awake median {med:.2f}: under the mark, but so is no edge at all", fontsize=10)
    ax2.axhline(np.median(SCATTERED), color="C3", ls="-.", lw=1, label="channels picked anywhere, awake")
    ax2.legend(fontsize=8)
    ax2.grid(axis="y", alpha=0.3)
    savefig(fig, __file__)
    return {"call": call, "awake_exponent": med, "exponents": exps,
            "surrogate": float(np.median(surrogate))}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: the mark for a {result['call']} is met and does not show an edge, at exponent {result['awake_exponent']:.3f} "
          f"(surrogate {result['surrogate']:.3f}, "
          f"{len(result['exponents'])} levels compared)")
