# Phase 3/4 audit: every figure against its caption  — COMPLETE

The caption IS the toy's docstring first line (build_readme.py:126), so checking
a figure against its caption is checking the toy against its docstring. One pass.

Covered: 39 sections, 195 toys, 191 figures. 4 toys are text-only by design
(01/01, 02/02, 03/01, 03/02).

## Fault B: caption cut mid-sentence   5 found, ALL FIXED
The docstring first line wrapped; the caption took line 1 only, so the published
alt text was half a sentence.  08/04, 13/03, 13/04, 13/05, 14/05.
Joined. Gates 0 failing, 339 tests pass. A gate would stop this recurring.

## Fault A: caption and figure disagree   12 found, 11 fixed in 1.7.0

Status checked against the programs on 26 December 2026. Types 1 and 2 are fixed. The one
left is toy 01/05, Type 3, which still draws no lattice. The tables below are as found.

### Type 1 - computed, printed, never plotted  (8)
The toy works out both sides of the comparison its caption names, prints both,
and plots one. The missing values already exist in the function.

| toy | caption promises | figure shows |
|---|---|---|
| 01/02 | why the tubulin count is model-dependent | collapse time for five objects |
| 02/01 | entropy AND mutual information | mutual information only |
| 11/02 | Fechner's log VERSUS Stevens' power law | only the Stevens fit |
| 13/03 | how much data, AND what the data say | power only; Bayes factors printed |
| 16/05 | SEVEN origin views | one lumped line plus three timescales |
| 19/05 | how much a brain and a universe CAN COMPUTE, and selection | selection only |
| 20/04 | Power, DRIFT and flexibility | power and flexibility |
| 31/02 | FIVE physical quantities with measured cutoffs | PCI bands and two bounds |

### Type 2 - figure over-delivers, fix the caption  (3)
| 02/03 | Phi across architectures | panel 2: cost of exact Phi, 1e140 vs Lloyd's bound |
| 05/02 | ignition and hysteresis | panel 2: axonal loop time vs path length |
| 19/04 | stars, galaxies, bodies and brains | panel 2: conscious level vs glucose use |

### Type 3 - needs a new panel drawn  (1)
| 01/05 | a microtubule lattice | one dose-response curve; no lattice |

### Watch, not called
05/05 panel 3 is a power calculation under a caption about preregistered predictions.
34/04 says "bits, watts and trials"; bits feed the watts panel rather than having one.

## Where the faults are
All 12 are in sections 1-20. Sections 21-39 are clean: 95 toys, no Fault A.
The habit appears in the earlier-written sections and stops.

## Method
Four automated passes failed and each was checked before being reported:
regex missed the combined ax.set(...) form (140 false positives); it missed
titles set from a loop variable (1); conjunction-counting flagged 70, mostly
noise; word-overlap flagged 56, mostly paraphrase, and missed 05/02.
Fault A needs reading. Fault B is mechanical.
