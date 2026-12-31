"""Level 1 - Which features cross cultures, and which do not.

Status: [Speculative] for what it means; [Established] for the census itself.
If something is conveyed in these experiences, the feature that conveys it has
to be there in every culture. Kellehear's census of non-Western accounts says
which features are, and the answer is not the one either side expects.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

CULTURES = 11                   # China, India, Thailand, Tibet, Western New
                                # Britain, Hawaii, Guam, Maori, Native America,
                                # Africa, Aborigine
CASES_LOW, CASES_HIGH = 274, 354

# Feature: (present, questionable, absent) across the eleven, from the census.
FEATURES = (
    ("encountering beings", 11, 0, 0),
    ("life review", 4, 1, 6),
    ("the tunnel", 0, 6, 5),
)


def census_block():
    """What the census found, feature by feature."""
    print("What the census found across eleven cultures")
    print()
    print(f"  {CASES_LOW} to {CASES_HIGH} non-Western cases, from {CULTURES}"
          f" cultures or groups")
    print()
    for name, present, quest, absent in FEATURES:
        print(f"  {name:22s} present {present:2d}/{CULTURES}"
              f" ({100.0 * present / CULTURES:5.1f} %)"
              f"   questionable {quest}   absent {absent}")
    return CASES_LOW, CASES_HIGH


def reading_block():
    """What that ordering costs each account."""
    print()
    print("What the ordering costs each account")
    print()
    print("  The feature that could carry a message, meeting a being, is the one")
    print("  present in every culture the census covers. The feature that is most")
    print("  famous in the West, the tunnel, is present in none of the eleven and")
    print("  questionable in six. The life review sits between, at 4 of 11.")
    print()
    print("  For the cultural-expectation account, that ordering is backwards.")
    print("  If these experiences are built from what a culture expects, the")
    print("  Western feature that everyone has heard of should travel best, and")
    print("  it travels worst. The census does not refute the account, since the")
    print("  being is also the feature every culture has a template for, but it")
    print("  does put the account's clearest prediction the wrong way round.")
    print()
    print("  For the conveyed-information account, the ordering is what it needs")
    print("  and no more. A universal encounter is a necessary condition for a")
    print("  universal message, not evidence of one. What is conveyed still has")
    print("  to be shown to be the same, and the census does not test that.")
    print()
    print("  For this study, the useful consequence is narrower. Any claim built")
    print("  on the tunnel is built on a feature told mostly in the West, though a")
    print("  newer Chinese sample has 6 of 23 (section 59). Any claim built on the")
    print("  encounter is built on one of the two features the census's author")
    print("  calls cross-cultural; the other is reaching another realm.")
    return 11.0 / CULTURES


def contrast_block():
    """How large the gap between the features is, as a count."""
    print()
    print("How large the gap is")
    print()
    beings, tunnel = 11, 0
    print(f"  beings present in {beings} of {CULTURES}, tunnel in {tunnel} of"
          f" {CULTURES}: a difference of {beings - tunnel} cultures out of {CULTURES}")
    # A sign test on eleven paired cultures: if the two features were equally
    # likely, the chance of one winning all eleven is 2^-11 each way.
    p = 2.0 ** -(CULTURES - 1)
    print(f"  if the two were equally likely in each culture, one winning all")
    print(f"  {CULTURES} by chance has probability {p:.2e} two-sided")
    print()
    print("  That is a crude test and it is the right crude test: the census is")
    print("  a presence-or-absence table over eleven cultures, so a sign test is")
    print("  all its data support. A finer analysis would need case counts per")
    print("  feature per culture, which the census does not publish.")
    return p


def main(quick=False):
    print(toy_title(__file__))
    print()
    low, high = census_block()
    share = reading_block()
    p = contrast_block()

    names = [n for n, _, _, _ in FEATURES]
    present = [v for _, v, _, _ in FEATURES]
    quest = [v for _, _, v, _ in FEATURES]
    absent = [v for _, _, _, v in FEATURES]
    idx = np.arange(len(names))

    fig, ax = plt.subplots(figsize=(7.6, 4.0))
    ax.barh(idx, present, color="0.25", label="present")
    ax.barh(idx, quest, left=present, color="0.6", label="questionable")
    ax.barh(idx, absent, left=np.array(present) + np.array(quest),
            color="0.85", edgecolor="0.5", label="absent")
    ax.set_yticks(idx)
    ax.set_yticklabels(names, fontsize=9)
    ax.set_xlabel(f"cultures, of {CULTURES}")
    ax.set_title("The feature that could carry a message is in every culture")
    ax.legend(fontsize=8, loc="center left", bbox_to_anchor=(1.01, 0.5))
    ax.grid(alpha=0.3, axis="x")
    savefig(fig, __file__)

    print()
    print(f"[figure] beings in {100 * share:.0f} per cent of cultures against the"
          f" tunnel in none, over {low} to {high} cases;")
    print(f"         a sign test over {CULTURES} cultures puts that at p ="
          f" {p:.1e}, which is the most the census's data allow")
    return low, high, share, p


if __name__ == "__main__":
    main(quick=quick_flag())
