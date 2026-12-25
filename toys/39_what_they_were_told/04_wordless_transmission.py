"""Level 4 - A message that arrives without words, priced.

Status: [Speculative]. Reports often say the message came without words, as
direct knowing or thought transfer. If that is a channel, it can be priced,
and the price turns out to be the lowest any claim in this study has carried.
The life review is the exception, and it is a large one.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

VOCABULARY = 5000               # a working vocabulary, for bits per word
REPORTED_RATE = 50.0            # bit/s, what a person can report
SENSORY_RATE = 1e7              # bit/s, what reaches the senses
LIFETIME_YEARS = 75

# Messages as the literature reports them, with their word counts.
MESSAGES = (
    ("it is not your time", 5),
    ("you have to go back", 5),
    ("there is still work for you to do", 8),
    ("you may choose whether to return", 6),
    ("do not cross this", 4),
)


def bits_per_word():
    return np.log2(VOCABULARY)


def message_block():
    """What the reported messages would cost as information."""
    print("What the reported messages would carry")
    print()
    per_word = bits_per_word()
    print(f"  at log2({VOCABULARY:,}) = {per_word:.1f} bits a word:")
    total = 0.0
    for text, words in MESSAGES:
        bits = words * per_word
        total += bits
        print(f"    \"{text}\"{'':{max(0, 36 - len(text))}s}"
              f" {words:2d} words = {bits:5.0f} bits")
    print()
    print(f"  the whole set is {total:.0f} bits, and a single message is"
          f" {MESSAGES[0][1] * per_word:.0f} to {MESSAGES[2][1] * per_word:.0f}")
    print()
    print("  This cuts for the reports rather than against them, and it is worth")
    print("  saying plainly because almost nothing else in this study does. Every")
    print("  bandwidth objection the study has raised is an objection to carrying")
    print("  detail: a picture, a scene, a page of text. The reported messages")
    print("  carry almost no detail. They are short, they repeat across cultures,")
    print("  and they are semantically simple. A channel of a few tens of bits an")
    print("  episode is the cheapest version of any claim in this study, and it")
    print("  is the version the reports actually describe.")
    return total, MESSAGES[0][1] * per_word


def review_block():
    """The life review, which is the expensive exception."""
    print()
    print("The life review, which is the expensive exception")
    print()
    seconds = LIFETIME_YEARS * 365.25 * 86400
    print(f"  a {LIFETIME_YEARS}-year life is {seconds:.3g} s")
    costs = {}
    for rate, label in ((REPORTED_RATE, "the reportable rate"),
                        (SENSORY_RATE, "the sensory input rate")):
        costs[label] = seconds * rate
        print(f"    a full replay at {label:24s} ({rate:,.0f} bit/s)"
              f" is {seconds * rate:.2e} bits")
    print()
    # The gist version: a few hundred episodes, each a sentence.
    episodes, words_each = 300, 12
    gist = episodes * words_each * bits_per_word()
    print(f"  the gist version, {episodes} remembered episodes of about"
          f" {words_each} words each, is {gist:,.0f} bits")
    ratio = costs["the reportable rate"] / gist
    print(f"  so a replay costs {ratio:.1e} times what a gist costs")
    print()
    print("  Those are different claims and the reports do not say which they")
    print("  mean. A review of the gist of a life is tens of thousands of bits")
    print("  and sits inside the cheap channel. A replay of a life is 1e11 to")
    print("  1e17 bits and sits with everything this study has had to rule out.")
    print("  Asking an experiencer whether it was every moment or the sense of a")
    print("  life is one question, and it separates the cheapest claim here from")
    print("  the most expensive.")
    return costs, gist, ratio


def channel_block(single):
    """Where that leaves the channel question."""
    print()
    print("Where that leaves the channel")
    print()
    print("  Section 13's capacity arithmetic rules out channels by how much")
    print("  they would have to carry. At a few tens of bits an episode, almost")
    print("  nothing is ruled out on capacity, which means the reported messages")
    print("  are not where a capacity argument bites. The objections that remain")
    print("  are the ones about direction and content, and they are different:")
    print()
    for point in ("the message has to come from somewhere, and a source that "
                  "holds a goal is a larger claim than a channel that carries bits",
                  "a few tens of bits is also what expectation supplies, since "
                  "'it is not your time' is a sentence a person could compose",
                  "the cheapness cuts both ways: a claim that costs almost "
                  "nothing to transmit also costs almost nothing to confabulate"):
        print(f"    - {point}")
    print()
    print(f"  So the honest summary is that {single:.0f} bits is not the hard")
    print("  part and never was. The hard part is showing that the bits came")
    print("  from outside, which is toy 05's problem and needs content nobody")
    print("  present could have known.")
    return 3


def main(quick=False):
    print(toy_title(__file__))
    print()
    total, single = message_block()
    costs, gist, ratio = review_block()
    points = channel_block(single)

    labels = ["one message", "all five", "life review,\ngist",
              "life review,\nreplay at 50 bit/s",
              "life review,\nreplay at 1e7 bit/s"]
    values = [single, total, gist,
              costs["the reportable rate"], costs["the sensory input rate"]]

    fig, ax = plt.subplots(figsize=(8.0, 4.2))
    ax.bar(range(len(values)), values, color=["0.3", "0.3", "0.5", "0.75", "0.85"])
    ax.set_yscale("log")
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylabel("bits the claim would have to carry")
    ax.set_title("The reported messages are the cheapest claim in this study")
    ax.grid(alpha=0.3, axis="y", which="both")
    savefig(fig, __file__)

    print()
    print(f"[figure] a single message is {single:.0f} bits against a life replay's"
          f" {costs['the reportable rate']:.1e},")
    print(f"         a span of {costs['the reportable rate'] / single:.1e}, with the"
          f" gist version {ratio:.1e} times cheaper than the replay")
    return total, single, gist, ratio, points


if __name__ == "__main__":
    main(quick=quick_flag())
