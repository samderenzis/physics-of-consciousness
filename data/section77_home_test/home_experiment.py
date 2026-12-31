"""The pass marks for the home experiment, and how many flips a push of a given size would need."""
from math import ceil

from scipy.stats import binom, norm

PAIRS = 40
print(f"{PAIRS} pairs, {2 * PAIRS} flips")
for mark in (26, 27, 28):
    print(f"  {mark} or more by luck: {binom.sf(mark - 1, PAIRS, 0.5):.2%}")
for share in (0.6, 0.7, 0.75, 0.8):
    print(f"  if the flip that counts truly scores higher in {share:.0%} of pairs: "
          f"reaches 28 in {binom.sf(27, PAIRS, share):.0%} of tries, stays at 26 or below in {binom.cdf(26, PAIRS, share):.0%}")
print("\nFlips needed to see a mind push a fair coin (80 % chance of seeing it, 5 % false alarms, one-sided)")
for share in (0.6, 0.51, 0.501):
    z = norm.ppf(0.95) + norm.ppf(0.8)
    print(f"  to {share:.1%}: {ceil((z * 0.5 / (share - 0.5)) ** 2):,}")
