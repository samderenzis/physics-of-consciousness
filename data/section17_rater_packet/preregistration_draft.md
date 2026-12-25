# Preregistration draft: blind rescoring of the section 17 trait matrix

**Status:** draft, not registered. It is to be reviewed and registered (for example on OSF) before any rater sees the packet.

## Question

Do two independent raters, blind to this study's scores, reproduce the section 17 matrix of nine near-death tunnel traits (R1 to R9) against nine tunnel-like structures (S1 to S9), and do the study's conclusions survive their scores?

## Design

- **Raters:** two, with a background in physics or neuroscience, not involved in the study, who have not read section 17. Each receives only `data/section17_rater_packet/` (trait definitions, neutral structure descriptions, renders without scores, the 0/1/2 rubric, and a blank 81-cell sheet in that rater's own shuffled order).
- **Independence:** raters work alone and do not communicate about scores until both sheets are returned.
- **Rubric:** 2 = the structure produces the trait by itself; 1 = partly, inverted or only with an extra assumption; 0 = absent.
- **Excluded from the packet:** the study's scores (toy 17.1, figure 17.1, section 17's table), the side-by-side figure 17.5, and the study's conclusions.

## Primary outcome

Linearly weighted Cohen's kappa between rater A and rater B over the 81 cells, computed by `python tools/kappa.py`.

## Secondary outcomes

Raw agreement and unweighted kappa between the raters; weighted kappa of each rater against the study's original scores; the list of cells where raters disagree.

## Thresholds, fixed in advance

| Weighted kappa (A against B) | Reading | Consequence |
|---|---|---|
| 0.60 or above | substantial agreement | the adjudicated matrix replaces the study's scores |
| 0.40 to 0.59 | moderate | the adjudicated matrix replaces the study's scores, and section 17 states that agreement was only moderate |
| below 0.40 | poor | the matrix is reported as unreliable, and section 17's ranking claims are withdrawn rather than adjusted |

## Adjudication

After both sheets are in and the agreement figures are recorded, the two raters meet to discuss each cell where they disagree and agree a consensus score. A cell they cannot agree on goes to a third rater, who sees both scores and both raters' notes, and whose score is final. The consensus matrix, not the study's original, is then used.

## Conclusions to be tested, stated now

1. The column totals of the original matrix are 8, 10, 5, 6, 9, 8, 4, 9, 6 (S1 to S9); the highest single structure is S2 (hovering, 10 of 18).
2. Only S1 (wormhole) and S8 (cortical map) score 2 on R3 (light grows on approach).
3. No structure scores 2 on R5 (sounds) or R7 (life review).
4. The best pair, S5 with S8, reaches 15 of 18; S1 with S8 reaches 12.

After adjudication, toy 17.1 is rerun on the consensus matrix and each of these four is reported as held or changed. A change in any of them is reported in section 17, whatever its direction.

## Data and code

Filled sheets are collected with `python tools/make_rater_packet.py --collect A.csv B.csv`, which copies them into `data/section17_rescoring_rater_a.csv` and `_b.csv`; `python tools/kappa.py` then reports the outcomes. All sheets, including disagreements and notes, are published with the study.
