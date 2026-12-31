# The rule, fixed before the recordings were read

Written 2026-12-30 23:11 UTC. At this point only the file layouts had been opened (names of regions, number of units, start and stop times of each state). No spike time had been read.

## The question

Three of this section's models say that what matters is news going **round**, and not news going **from** some places **to** others. Earlier work, in brains and here, measured the two together as "time asymmetry". They can be separated exactly, so the claim can fail.

## Data

DANDI 000458 (Claar and colleagues, Allen Institute; Neuropixels probes inside mouse cortex, thalamus and hippocampus). Every session that holds both an awake and an isoflurane block: 18 sessions, 17 mice. The mouse recorded twice counts once, as the average.

## Preparation

- Units are pooled by named brain region. Regions with fewer than 15 units and fibre tracts are left out. A session needs at least 3 regions.
- Only the quiet part between stimuli is used: from 1.5 s after each electrical or visual stimulus to 0.05 s before the next.
- Spikes are counted in 10 ms bins. In each region the state with more spikes per second is thinned at random until both states have the same rate.
- Counts are square-rooted, the mean of each quiet window is removed, and each region is scaled to unit variance within its state.

## Measure

For lags of 10 to 100 ms, C(lag) is the matrix of correlations between region i now and region j later. K = C - C transposed is the time-asymmetric part, S = C + C transposed the symmetric part.

K splits exactly (Hodge) into

- **from-to**: g_ij = a_i - a_j, with a_i the row mean of K. News flowing down a ranking, with no round trip.
- **going round**: K - g. What is left, which is made of closed loops only.

To keep noise from counting, each square is a product of two estimates made from separate halves of the windows (odd and even), averaged over 20 random splits. Each is divided by the same product for S, summed over lags.

## Bar

1. **Primary.** Going round is higher awake than under isoflurane in at least 13 of 17 mice (one-sided sign test p = 0.025) **and** a one-sided Wilcoxon test gives p < 0.025.
2. **Specific.** The fall in going round is larger than the fall in from-to, as a log ratio, in at least 13 of 17. If 1 passes and 2 fails, the result supports "time asymmetry" and not "going round" in particular.
3. **Recovery** (reported, no bar). In sessions with a recovery block, going round moves back towards the awake value.

A pass would not show that going round is experience. It would fit several ordinary accounts, since isoflurane changes much else. A miss counts against models 2 and 7 as stated.

## Change, 2026-12-30 23:12 UTC, before any awake-against-isoflurane comparison was run

The measure above failed its own check on made-up networks. A one-way chain, which has no loop at all, scored higher on "going round" (0.20) than a ring did (0.07). The reason: noise passing down a chain also breaks time symmetry, and lagged correlations cannot tell the two apart. So the measure is replaced. Data, preparation and bar stay as written.

**New measure.** In 20 ms bins, fit the matrix M that best predicts every region from all regions one bin earlier (least squares, small ridge of 1 % of the mean variance). For every three regions, the news going round one way less the other way is

  c_ijk = M_ij M_jk M_ki - M_ik M_kj M_ji

which is exactly zero in any network without a loop, and in any network whose loops run equally both ways. **Going round** is the sum over triples of c (odd half) times c (even half), then its signed sixth root, so that it is in the units of a link. **From-to** is the sum over pairs of (M_ij - M_ji) odd times even, signed square root. **Answered links**, reported beside them, is the average of M_ij M_ji across halves, signed square root. Each is divided by the number of triples or pairs before the root.

## Outcome of the first test, 2026-12-30 23:14 UTC

**Missed, and the wrong way round.** Going round was higher awake in 1 of 17 mice. Every link measure roughly doubles under isoflurane, because the slow waves of anaesthesia push all regions together.

**A lead found afterwards, so it proves nothing by itself.** As a share of all link strength, the one-way part rises from a median of 0.42 awake to 0.76 under isoflurane, in 14 of 17 mice, and falls back in 7 of 9 on recovery. Awake, links are answered; under the drug they mostly run one way.

## Second rule, fixed before the second set of recordings was read

Data: DANDI 000061 (Girardeau and colleagues), hippocampus and amygdala of 4 rats, 40 sessions with sleep scored. Only the file layout of one session was opened. Places are the probe shanks with at least 5 units. Wake against non-REM sleep, cut into 2.25 s windows, all preparation and formulas as above.

**Bar.** The one-way share, from-to divided by all links, is higher in non-REM than awake in all 4 rats (session median) and in at least two thirds of usable sessions. Four rats are too few for a proper p value, and sleepers often dream, so a pass is support and not proof.

## Outcome of the second test, 2026-12-30 23:16 UTC

**The bar could not be tried as written.** Sleep scoring exists for one rat only (7 usable sessions of 40). In that rat the lead goes the other way: the one-way share is 0.62 awake and 0.35 in non-REM, higher asleep in 1 of 7 sessions. So the lead does not carry over to ordinary sleep there, and it stands only as something seen once, afterwards, in mice under isoflurane.

One slip, corrected before any result was seen: the first run looked for the wrong label names and shank field, and returned nothing.
