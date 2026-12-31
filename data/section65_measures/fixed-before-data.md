# Pass marks, fixed before any data was looked at

Written 2026-12-31, before the first byte of EEG was downloaded. Three of the five toys
are tested on public recordings. Their marks are set here so that a miss cannot be
turned into a pass afterwards.

Data: OpenNeuro ds005620 (Bajwa and others, repeated awakenings under propofol sedation,
CC-BY-4.0). 65 channels, 5,000 Hz, float32. Three levels per person are used:
`task-awake_acq-EC` (awake, eyes closed), `task-sed_acq-rest_run-1` (sedation) and
`task-sed2_acq-rest_run-1` (deeper sedation). The first 30 s of each file, decimated to
250 Hz. People excluded in `participants.tsv` are dropped. Target: the first 12 people
with all three recordings.

## Toy 02. Does the mind slow down as it approaches the edge?

The sign: near a tipping point a system returns to rest more slowly, so its lag-1
autocorrelation and its variance both rise. It is how a tipping point announces itself
in climate, in ecology and in lasers.

- **Measure:** lag-1 autocorrelation of each channel's 1 to 45 Hz signal, median over channels, per level.
- **Pass:** median autocorrelation higher under sedation than awake in at least 9 of 12 people, and the median rise across people at least 0.05.
- **Fail:** fewer than 9 of 12, or a rise under 0.05.
- **Also recorded, not part of the pass:** the variance, and whether the deeper level goes further the same way or turns back. A peak at the middle level would be the textbook shape of a system passing an edge; a straight climb would mean the recordings do not bracket the edge.

## Toy 03. Does it need the whole, or is it an average?

The sign: a property that exists only in a whole keeps growing as parts are added and
has no value for a part. An average, like temperature, settles to its value once the
sample is big enough.

- **Measure:** Lempel-Ziv complexity of the binarised signal on channel subsets of 4, 8, 16, 32 and 64 channels, with 20 random subsets at each size; the awake-minus-sedated gap at each size.
- **Pass for "needs the whole":** the gap still grows at the largest size, by at least 0.02 (in units of the gap at 64 channels) per doubling, across the median person.
- **Pass for "an average":** the gap changes by less than 0.02 per doubling over the last two sizes.
- Both outcomes are reported. Neither is treated as a result about consciousness itself, only about this index of it.

## Toy 04. Boundary or bulk?

The sign: in a topological material the new behaviour lives on the edge, and the
information shared between a region and the rest grows with the region's boundary, not
with its area. In an ordinary extensive system it grows with the area.

- **Measure:** Gaussian mutual information between a region of the nearest $r$ channels and all the rest, for $r$ = 2 to 32, fitted as $I(r) \propto r^{a}$.
- **Boundary law:** $a < 0.7$. A region of area $r$ on a sheet has a perimeter going as $r^{0.5}$.
- **Bulk law:** $a > 0.85$.
- **Pass:** the median person falls clearly in one of the two, and the two levels of sedation are compared on the same scale. Anything between 0.7 and 0.85 is reported as undecided.
- This is an electrode-level measurement, not a brain-region one, and the sheet is a scalp and not a crystal. It is a first look, not a verdict.

## Toy 05. How often does each sign cry wolf?

Simulated only. Each test in the checklist is run on systems that have no hidden layer
and no emergent property at all, only a drifting parameter or coloured noise.

- **Pass for a sign:** at the threshold that catches 80 % of true cases, it fires on fewer than 20 % of the null systems.
- A sign that fails this is marked weak in the checklist, however famous it is.
