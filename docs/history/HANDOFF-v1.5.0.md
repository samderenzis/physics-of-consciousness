# Handoff note, v1.5.0

Working note for whoever picks this up next, human or AI. Not part of the study; not
built from `docs/source/`. The study's own account of what changed is in
`docs/source/98_running.md` under "Version numbers" and "Corrections", which is the
authoritative list.

## The reason for this release: a second rendering fault, larger than the first

v1.4.2 fixed a formula that GitHub rendered as an error box. This release fixes the same
class of fault in tables, and it had been hiding far more.

A markdown table ends at the first blank line. The claims registry, `91_claims.md`, held
one table of 351 rows with **five blank lines inside it**, left there while the file was
being written to group rows by section. Every row below a break has no header above it,
so GitHub stopped treating those rows as a table and printed them as paragraphs with
every pipe character showing. **247 of the registry's 351 rows** rendered that way on the
published page. The corrections table on the running page had the same break and lost its
last 6 rows, which are the ones a reader checking a quoted figure reaches for first.
Section 19 had two rows stranded below a paragraph with no table above them at all.

The sources were valid markdown. The build reproduced them exactly. All 21 gates passed.

That is twice now that a page was published which no check here could see, so there is a
gate for it: **`tools/check_table_rendering.py`, gate 22**. It reads every run of table
rows in the sources, 122 tables, and requires each to begin with a header and a
separator. It also holds a row's cells to its header's count, which catches a dropped
column, and exempts rows carrying mathematics from that count because a formula may
legitimately contain a pipe. Eight tests in `tests/test_metadata.py` cover it, including
one that puts each broken shape back and requires the gate to catch it.

## Section 30: the chance agreement was never unconditional

The indicator audit was sized from Cohen's kappa against a chance agreement of one third,
on the grounds that the scale has three levels. That is wrong as stated. Expected
agreement is the sum over levels of the two raters' marginal proportions multiplied
together, and it reaches one third only when both raters spread their marks evenly.

Toy 30.1 now prints what the assumption is worth, at the same floor of kappa = 0.40, the
same one-sided alpha = 0.005 and the same 80 % power:

| Both raters mark | Chance agreement | Items |
|---|---|---|
| even across the three levels | 0.333 | 38 |
| mildly uneven, 50/30/20 | 0.380 | 45 |
| uneven, 60/25/15 | 0.445 | 58 |
| heavily skewed, 80/10/10 | 0.660 | 132 |

The published 38 is not withdrawn. It is now stated on the condition it always rested on.
Note that the section's falsifier asks for three systems, or 48 items, which clears the
even-marginal figure and falls short of the uneven one, so a real audit has to take its
marginals from its own pilot.

This went into toy 30.1 rather than a new toy 30.6 because the study's format is exactly
five toys per section, 195 in all, and `tests/test_toys.py` enforces it. A sixth was
written first and the test caught it.

## Units that were missing

- **Section 3.** Collapse rate in s^-1, the difference in integrated information in bits,
  the free parameter in s^-1 bit^-2. The bit is carried as a convention marker, not a
  physical dimension; normalising against a reference would make the parameter a plain
  rate at the cost of a second free scale, and the section says why that is not done.
- **Sections 16 and 19** both wrote `\beta` and neither defined it, for two quantities
  that are not the same. In 16 it is a thermal time, `hbar / k_B T_H`, in seconds. In 19
  it is an inverse temperature, `1 / k_B T`, in J^-1. Section 19's now carries a `th`
  subscript so the two do not collide in `docs/full-study.md`, where both appear.

## Three smaller faults

- **96** said three sources could not be read and then listed four.
- **92** said anything reaching ordinary matter does so through one of its four channels.
  The weak interaction reaches ordinary matter too. The claim is now the one that holds,
  which is about range and cross-section rather than about the list being exhaustive.
- **37, 38 and 39** wrote their status line unbolded where the other 36 bold it. That is
  the inconsistency that broke a transclusion earlier in this audit.

## A count that was wrong

`98_running.md` said version 1.2.0 corrected twenty-five faults and that each one is
listed below. The table lists twenty-four. The table is the record, so the prose now
matches it, and the page says plainly that whether a twenty-fifth was found and never
tabulated cannot be settled from what is here.

Two numbers quoted in conversation during this work were also wrong and never reached the
files: the corrections count is **43**, not 23, and the label count of **961** is right
but counts tag occurrences in section bodies only.

## The README

Rebuilt, on the argument that the old opening lost the readers worth having. It led with
"An exploratory repository, written with AI, examining the possible origins and properties
of consciousness", then 2,400 words of prose and a contents list, with no figure anywhere
on the page a visitor actually lands on.

The new order is: the question the study asks; an honest statement that it is AI-assisted,
a working draft and unreviewed; one figure, section 17's six candidate explanations of the
near-death tunnel with the trait that divides them; one argument end to end, section 4's
noise floor from the equation through the ambiguity in the source to the falsifier; three
sample corrections with the point that every gate passed all of them; then the machinery,
explicitly labelled as establishing that figures match programs and pages match sources,
and not that the physics is right.

An earlier plan led with the machinery instead. A review argued that foregrounding 22
checks and 961 labels invites a physicist to ask whether engineering is being substituted
for scientific authority, which this repository's own correction record rather supports.
That argument was accepted.

## State at handoff

- 334 tests pass (326 before, 8 new).
- 22 gates, 0 failing.
- 195 toys, 39 sections, 43 corrections tabulated.
- Build is clean and the drift check passed twice in a row, on consecutive rebuilds.
- `docs/VERSION`, `CITATION.cff` and `.zenodo.json` all read 1.5.0, and gate 20 holds
  them in step.

## Still open, and not fixed here

- **Section 4's noise floor.** An independent check found the Faisal, Selen and Wolpert
  (2008) sentence on page 296 and confirmed it does not say whether the three-orders
  comparison is of variances or of amplitudes. The page states both readings and the
  conclusion that holds either way, which is the right treatment, and it stays.
- **Section 17's scoring matrix** still needs two human raters.
- **CI has never been observed green.** That remains true at this handoff.
- No human specialist has reviewed any of the physics.

## Pushing

From the clone:

```powershell
cd C:\Users\waita\poc-push\repo
# copy the extracted v1.5.0 files over the working tree first
git add -A
git commit -m "v1.5.0: fix table rendering, add gate 22, condition the kappa sizing, rebuild the README"
git push origin main
git tag v1.5.0
git push origin v1.5.0
```

Then check that Zenodo has taken the new release and that the concept DOI
`10.5281/zenodo.25642965` still resolves to it. The badge uses the concept DOI and
Zenodo's dynamic image, so it should not need touching.
