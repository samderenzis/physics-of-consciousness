"""Level 2 - boundary or bulk: where does the shared information live?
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
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title  # noqa: E402
import _subtle_tools as st  # noqa: E402

BOUNDARY_MAX = 0.70
BULK_MIN = 0.85


def fit_exponent(radii, mi):
    """Power-law exponent of the information against the size of the region."""
    good = mi > 0
    coef = np.polyfit(np.log(np.asarray(radii)[good]), np.log(mi[good]), 1)
    return float(coef[0]), float(np.exp(coef[1]))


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
          "so the channel spectra alone don't give the low one. Blurring through the skull could")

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
    ax2.set_title(f"Awake median {med:.2f}: {call.lower()}", fontsize=10)
    ax2.legend(fontsize=8)
    ax2.grid(axis="y", alpha=0.3)
    savefig(fig, __file__)
    return {"call": call, "awake_exponent": med, "exponents": exps,
            "surrogate": float(np.median(surrogate))}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: {result['call']} at exponent {result['awake_exponent']:.3f} "
          f"(surrogate {result['surrogate']:.3f}, "
          f"{len(result['exponents'])} levels compared)")
