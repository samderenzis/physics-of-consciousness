"""Level 1 - the perturbational complexity cutoff: what it separates and what it does not.
Status: [Established] (labels as in the README's label table).

Casarotto et al. (2016) stimulated the cortex with single TMS pulses at
about 120 V/m and measured the Lempel-Ziv complexity of the evoked cortical
response, normalised by source entropy, as the perturbational complexity
index PCI (0 to 1). In a benchmark of 150 people whose own reports settled
whether experience was present, a cutoff of PCI* = 0.31 separated the two
groups with an area under the ROC curve of 100 %.

The toy takes the per-condition PCI_max figures published in that paper's
Table 1 (number of subjects, median, minimum, maximum) and asks two
questions. First, how far each condition sits from the cutoff. Second,
what a measure of *responsiveness* would have said about the same people:
REM sleep and ketamine anaesthesia are the test cases, because subjects
there were behaviourally unresponsive yet reported vivid experience on
waking. The numbers are the paper's, not simulated; the toy only arranges
and compares them.

The subject counts here are the per-condition counts of that one table,
which is not the same set as the 150-person benchmark used to fit the
cutoff: some conditions in the table were part of the benchmark and some
were the patients the fitted cutoff was then applied to. So read the
agreement counts below as a tally over the table, not as a fresh test of
the cutoff on independent data.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

PCI_STAR = 0.31

# condition: (subjects with a PCI_max, median, min, max, responsive?, reported experience?)
# Casarotto et al. (2016), Annals of Neurology 80(5), Table 1 (PCI_max columns).
TABLE1 = [
    ("NREM sleep",          18, 0.25, 0.15, 0.31, False, False),
    ("midazolam",            6, 0.30, 0.23, 0.31, False, False),
    ("xenon",                6, 0.23, 0.11, 0.31, False, False),
    ("propofol",             6, 0.26, 0.23, 0.31, False, False),
    ("REM sleep (dreaming)", 8, 0.48, 0.36, 0.56, False, True),
    ("ketamine",             6, 0.43, 0.36, 0.52, False, True),
    ("wakefulness",        102, 0.53, 0.39, 0.70, True,  True),
    ("locked-in syndrome",   5, 0.47, 0.44, 0.60, True,  True),
    ("subcortical stroke",  16, 0.52, 0.36, 0.61, True,  True),
    ("cortical stroke",     18, 0.46, 0.34, 0.57, True,  True),
    ("emergence from MCS",   9, 0.52, 0.39, 0.61, True,  True),
]


def side(lo, hi, cut=PCI_STAR):
    """Where a condition's PCI_max range sits relative to the cutoff."""
    if hi <= cut:
        return "all at or below"
    if lo > cut:
        return "all above"
    return "straddles"


def confusion(key):
    """Counts of subjects by the stated key ('report' or 'responsive') against the PCI cutoff.

    Returns (above & key true, above & key false, at-or-below & key true,
    at-or-below & key false). A condition whose whole range sits on one side
    of the cutoff contributes all its subjects to that side.
    """
    a_t = a_f = b_t = b_f = 0
    for name, n, med, lo, hi, resp, rep in TABLE1:
        flag = rep if key == "report" else resp
        above = lo > PCI_STAR
        if above and flag:
            a_t += n
        elif above:
            a_f += n
        elif flag:
            b_t += n
        else:
            b_f += n
    return a_t, a_f, b_t, b_f


def main(quick=False):
    print(f"PCI_max by condition against the published cutoff PCI* = {PCI_STAR}")
    print("  condition               n   median   range        where it sits")
    for name, n, med, lo, hi, resp, rep in TABLE1:
        print(f"  {name:22s} {n:3d}   {med:.2f}   {lo:.2f}-{hi:.2f}    {side(lo, hi)}")

    for key, label in (("report", "reported experience"), ("responsive", "behavioural responsiveness")):
        a_t, a_f, b_t, b_f = confusion(key)
        agree = a_t + b_f
        total = a_t + a_f + b_t + b_f
        print(f"\nagainst {label}: PCI_max > PCI* and {label} present: {a_t};"
              f" above without it: {a_f}; at or below with it: {b_t}; neither: {b_f}")
        print(f"  the cutoff agrees with {label} for {agree} of {total} subjects"
              f" ({agree / total:.0%})")

    a_t, a_f, b_t, b_f = confusion("responsive")
    dissociated = sum(n for name, n, med, lo, hi, resp, rep in TABLE1
                      if lo > PCI_STAR and rep and not resp)
    assert dissociated == a_f, "every above-cutoff unresponsive subject should be a reporter"
    print(f"\nThe {dissociated} people the cutoff puts above PCI* while they were unresponsive are the")
    print("REM-sleep and ketamine conditions: unresponsive at the time, reporting vivid")
    print("experience on waking. So the index tracks reportable experience, not responsiveness.")
    print("A measure built on responsiveness would have placed those two conditions with the")
    print("anaesthetics, below the cutoff, and the index does not.")
    print("\nNo condition in the table falls the other way: there is no group at or below the")
    print("cutoff that reported experience. That asymmetry is what the cutoff is for, and it is")
    print("also why a low PCI on its own is weaker evidence than a high one.")

    fig, ax = plt.subplots(figsize=(8, 4))
    for i, (name, n, med, lo, hi, resp, rep) in enumerate(TABLE1):
        colour = "tab:red" if (rep and resp) else ("tab:green" if rep else "tab:blue")
        ax.plot([lo, hi], [i, i], color=colour, lw=3, solid_capstyle="butt")
        ax.plot([med], [i], "o", color=colour, ms=5)
        ax.text(hi + 0.01, i, f"n={n}", va="center", fontsize=7, color="0.3")
    ax.axvline(PCI_STAR, color="k", ls="--", lw=1)
    ax.text(PCI_STAR, len(TABLE1) - 0.3, " PCI* = 0.31", fontsize=8, va="top")
    ax.set_yticks(range(len(TABLE1)))
    ax.set_yticklabels([t[0] for t in TABLE1], fontsize=7)
    ax.set_xlabel("PCI$_{max}$ (published median and range)")
    ax.set_xlim(0.05, 0.78)
    ax.set_title("red: responsive and reporting; green: unresponsive but reporting; blue: no report",
                 fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
