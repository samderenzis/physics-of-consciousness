# Prediction, sum and pass marks

Written 2026-12-31 05:11 UTC, before any of the people's numbers were opened. "The author" is the owner of this study.

**What had been seen by then.** The words of Hong and others (their results section, not their tables): thresholds are smallest near grey, grow with distance from it, and the ellipses mostly point outward. The headings of the data files, the counts and the published screen calibration. The first test in section BJ on MacAdam's one person. The words of Ennis and Zaidi, not their plotted points.

## The sum
Take each person's ruler (how small a step they can just tell, at each place and in each direction), carry a small change of colour round a ring centred on grey, and read the angle it has turned by. A plus sign means it turns the same way as the walk, as on a globe. A minus sign means it turns against the walk, as on a saddle. The method (`data/scripts/walk.py`) recovers known turns on made-up rulers: 59.45 for 59.45 on a globe, -33.93 for -33.93 on a saddle, 0.00 on flat ground seen through a warped map.

There is a second way to say the same thing. **Turn = 360 degrees minus how fast the ring grows, in steps, for each step outward.** Flat ground: the ring grows by 6.28 steps for each step out.

## What the formulas expect, on the plane those eight people saw
| ring, as a share of the screen's range | chroma | 1994 formula | 2000 formula |
|---|---|---|---|
| 0.2 | 7 to 11 | -32 | -25 |
| 0.4 | 13 to 24 | -43 | +28 |
| 0.6 | 19 to 37 | -43 | +51 |
| 0.8 | 25 to 53 | -37 | +8 |

**The two formulas disagree about the direction.** The later one has an extra twist for blue, and that twist decides the sign. The study's best bet leaned on the later one.

## What one person's 6,000 trials can show
Made-up people, eight for each formula, went through 6,000 trials and a fit of the published kind. On ring 0.4 one person's turn is uncertain by about 17 to 21 degrees, on ring 0.6 by about 40. The 1994 formula reads -25 and the 2000 formula +32 on ring 0.4, flat ground +1. So **no single person can settle it, and eight together can.** Ring 0.4 is the main ring for that reason.

## Pass marks
**W1. Is the ground curved?** Eight people, ring 0.4, the mean of their turns. Beside it stands flat ground: for each person the flat ruler that comes nearest to theirs, put through made-up trials and the same fit.
- **Win:** the mean is 20 degrees or more either way, outside the middle 95 % of what eight flat-ground people give, and at least 7 of the 8 have the same sign.
- **Loss:** the mean is under 10 degrees and inside the flat range.
- Anything else is undecided.

**W2. Which way does it turn?** The mean, with its spread, against what each formula reads through the same trials (-25 and +32). A formula is out if its value lies outside the 95 % interval of the mean.
Our guess beforehand, from the words of the paper: against the walk. Weakly held, about 6 in 10.

**W3. Do people differ?** The spread between the eight set against the spread the trials alone would give. **Win:** p under 0.05.

**W4. Five other people and MacAdam's own.** Brown and MacAdam 1949 (two people with full tables, and the 1942 person), Wyszecki and Fielder 1971 (three). The same ring drawn in their coordinates, log of the ruler smoothed by a quadratic (first choice), with a straight and a cubic fit and a moving average beside it. **Backs W1** if at least 5 of the 6 turn the way the eight do. These sets used other backgrounds and a matching task, so they can support and can't overrule.

**W5. Free against words (Ennis and Zaidi 2019).** Their free judges missed: two routes to the middle of a four-sided figure ended apart. Work out how far apart curved ground of the kind found in W1 would put them. **Counts for the turn** if the misses seen match in direction and lie within a factor of two for at least 5 of the 8 (four people, two figures). **Doesn't count** if curved ground predicts misses under half the size of those seen.

A reasoned objection is written down now, before the numbers. Their words task asked for "halfway in red-green and halfway in blue-yellow at once". Anything judged on two separate scales lies on flat ground whatever the eye does: with F and H the two scales, the ruler is F'^2 + H'^2 and its turn is exactly zero. So flatness in words was built into the question.

---
# Addendum, written 2026-12-31 05:18 UTC, after the eight people were opened
**What was seen.** On ring 0.4, the main ring, the eight turns average +3 degrees and scatter by 61. On ring 0.2 seven of eight turn against the walk (mean -46). On ring 0.6 all eight turn with it (mean +122). So the ring chosen beforehand is the one where a saddle near grey and a globe further out cancel. The marks above stand as written. The pattern on the other rings was seen afterwards and needs a fresh test.

**W6. A fresh test of the outer turn.** Koenderink, van Doorn, Braun and Gegenfurtner (2026) measured eight other people at 35 colours in the whole red-green-blue cube. Only the table's headings have been read. Cut their field with the plane of equal brightness through mid grey, smooth the log of the ruler over the cube with a quadratic (first choice; linear and moving average beside it), and walk the same rings.
- **Backs the outer turn:** +20 degrees or more on ring 0.6 and above 95 % of flat ground with the same scatter.
- **Speaks against it:** under +10 degrees, or the other direction.
- Written beforehand: they compared a disk with a ring of nearly the same colour round it, so the eye was adapted near each colour and not to one grey. If the outer turn comes from being adapted to grey, it should be weak or gone here.
