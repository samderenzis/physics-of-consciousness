# Handoff: where version 1.2.0 stands, and what version 1.3.0 should do

A working note for whoever picks this up next, person or AI. It is not part of the study and
the build does not touch it. Delete it before publishing if you would rather it were not public.

## What 1.2.0 is

Version 1.0.0 was audited over two rounds on 24 and 25 December 2026, by recomputing the
worst-affected pages from scratch and putting the same questions to two AI reviews. That found
**twenty-five faults in the study and three in its own gates.** Every one of them had passed
every gate. Version 1.1.0 was built after the first round and never published, because the
second round found eleven more faults before it went out.

The second round is the more useful one to learn from, because it went after the equations
written for this study rather than its arithmetic. Four of its findings are cases where the
prose claimed something the equation does not produce: a cap that the coupled model removes, a
distribution a fixed threshold cannot generate, a sample size measured against only one of two
truths, and an entropy read as information about an event. **Nothing taken from the literature
has yet failed an audit here. Everything that failed was written for this study.**

The full list, with each old figure, its replacement, and whether the conclusion survived, is
the **Corrections** section of `docs/source/98_running.md`. Read it before quoting any figure
from 1.0.0. The two that cost the study something rather than correcting a number:

- **The xenon isotope result (section 31) dropped from Established to Contested.** The paper
  does not say whether its ± are standard deviations or standard errors of the fitted ED50. On
  the second reading, which is the usual convention for an ED50, the comparison it actually
  measured stands at about 1.35 standard errors. Sections 1 to 6 lost their firmest
  experimental support.
- **Section 15's looming cap is not a prediction of the framework.** It was derived with the
  throat radius frozen, and P3 opens the throat as a square root in time, so at onset the rate
  diverges rather than being capped. What survives is a cap after the opening, at the radius
  the throat has reached by the moment of passage, which kappa(t) fixes.
- **Sampler equation 1 has no measurable consequence.** A germanium bound constrains an
  integration-dependent term only in units of that system's own integration, and nobody has
  computed it for a crystal.
- **Toy 32.2's entropy is a ceiling, not a record.** Thermodynamic entropy counts microstates
  consistent with a macrostate; what a reader of the past would need is the mutual information
  between the event and the room, and nothing here computes it.

## What has actually been verified, and how

On one machine, on 25 December 2026:

- `python -m pytest -q tests/` — 284 passed.
- `python run_toys.py all` — 195 of 195 passed.
- Every gate in `.github/workflows/ci.yml` — all pass.
- `python tools/build_readme.py` then `git diff` against the committed pages — **no drift, run
  twice.** This had never been true before 1.1.0: toy 2.3 printed its own wall-clock runtime
  into a generated page, so the rebuild step produced a different README every run and the
  check that is supposed to prove the pages match the code could not pass on any machine.

None of this has been run on GitHub's own machines. Confirm the workflow is green there before
trusting any of it, and expect cross-machine differences in three toys that print signed zeros
or a residual near the floating-point floor. None of those three is quoted anywhere.

## The thing to carry forward

**A passing gate is not evidence of correctness.** The gates check that a number in the prose
matches the program that produced it. Nothing in this repository asks whether the program's
physics is right, whether the units on two sides of a comparison match, or whether a sample
size supports the sentence it appears in. Every one of the fourteen faults sat inside that gap.

Two faults were in the gates themselves, and one of them had been hiding a fault in the study:
`check_claim_figures.py` crashed on an overflow, so the row it crashed on had never been
checked, and that row held a figure which is not reproducible at all.

## What 1.2.0 should do

**P0. Finish what the second round started.** It re-derived the samplers page and sections 15,
22, 32 and 35, and found something in every one of them. The constructions it has *not* been
through are sections 16, 18, 19, 21, 23, 24, 33, 36 and 37. Give them the same four tests: units
on both sides, limiting cases, whether the stated result follows from the assumptions, and
whether the model produces what the prose says it predicts. That fourth test is the one that
keeps failing, and it is the one no gate here can run.

Two specific things to carry in: a figure printed to more digits than the computation supports
is a fault even when the digits are stable on one machine, and any claim that an equation
predicts a *distribution* needs the distribution simulated, not asserted.

**P1. Trace the load-bearing sample sizes to the papers.** Open check 52 records 60 claims rows
graded as read whose source entry does not say how it was read. Start with the ones sections 1
to 6 depend on. Two specific leads:

- Section 5 says the 2025 adversarial test had 237 participants across all three methods. The
  paper's abstract says 256, and the arms the section itself lists (MEG 65, fMRI 73, iEEG 31)
  come to 169. Resolve all three numbers against the paper.
- That paper is **Cogitate Consortium et al. (2025)**, *Nature* 642(8066), 133–142,
  doi:10.1038/s41586-025-08888-1. Cite it that way. Francis Fallon is one of about forty
  authors, not the first, and citing it as "Fallon et al." would be wrong.

**P2. Make the gates check one thing they cannot check now.** A unit check on comparisons would
have caught the bits-per-trial-against-bits-per-second fault on the samplers page, which was
the largest single error in 1.0.0 by magnitude, and it would have caught section 22's round trip
too, which divided a time by a speed. Nothing else in the audit is as mechanisable.

**P2b. Re-run the step-or-ramp simulation against every shape it is used to decide between.**
The 48-observation figure was measured against a true step alone and was quoted as the price of
the test for a year. The same question should be asked of every other power figure in the study:
which truth was it simulated under?

## What not to do

- **Do not add more self-documenting pages.** The study already carries open checks,
  limitations and corrections. A reader looking for the physics has to get past all of it
  first, and three more registers would make that worse rather than better. Record findings in
  the pages that own them.
- **Do not mark an open check settled without the document.** Checks 48, 49 and 50 need
  paywalled or unreachable papers and cannot be closed by editing this repository. Say so
  rather than reasoning around them.
- **Do not edit `README.md`, `study/` or `docs/full-study.md`.** They are generated. Edit
  `docs/source/` and rebuild, as `AGENTS.md` sets out.
- **Do not print a measured time, a machine-dependent residual or the conditioning of a
  singular matrix into any output a page quotes.** Two of the fourteen faults were that.

## Things only a person can do

These are not editing jobs and no amount of analysis substitutes for them:

1. **Section 17's blind rescoring.** The rater packet and a preregistration draft are in
   `data/section17_rater_packet/`. Until two raters have scored it, every number in that
   section's match table is this study's own judgement, and no paper may rest on it. It needs
   two people and an afternoon.
2. **An independent xenon isotope replication**, reporting measured rather than calculated
   ED50 values and saying whether its ± are deviations or errors. 10 mice per group on one
   reading, 185 on the other.
3. **Library access** to the three sources that could not be read, listed in the open checks.

## A note on dates

`docs/VERSION` holds 1.1.0, and `CITATION.cff` gives a release date of 2026-12-25, which is
the UTC date the pages were built and matches the build stamp under every title. If the tag
goes up on a day that reads differently in your own timezone, change the one in `CITATION.cff`
rather than the build stamp.
