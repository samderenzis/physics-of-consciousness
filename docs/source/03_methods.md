## How this study was put together

A reader cannot judge a review without knowing how its material was chosen. This part says how, including the parts that are arbitrary.

### How sources were chosen

Sections 1 to 12 and 25 to 30 take the theories that have a current research literature, a named proponent and at least one published empirical test or formal statement. Sections 13, 14, 17, 20 and 22 take the anomalous claims that come up most often and have a quantitative literature to argue with, so that the physics can be worked out rather than asserted. Sections 15, 16, 18, 19, 21, 23 and 24 are this study's own constructions, and nothing in them is a finding.

For each claim the study tries to reach the primary source: the paper that reports the measurement, not a review that mentions it, and not a popular account. Where a figure could only be found quoted at second hand, the study says so in the sentence that uses it.

What was left out, and these are real gaps: literature not in English; the clinical literature on anaesthesia depth monitoring, which is large and would bear on section 31; and almost all of the philosophical literature before 1990, which is cited only where a section turns on it. Null results are harder to find than positive ones in every area touched here, and nothing in this study corrects for that.

### The two scales used

The study grades two different things, and mixing them up is the commonest way to misread it.

The **status label** says how a claim stands as a claim: **[E]** Established, **[C]** Contested, **[S]** Speculative, **[P]** Proposed here. It is in the table under the abstract.

The **evidence grade** says what kind of record stands behind it, and it is the last column of the overview table:

| Grade | What it takes |
|---|---|
| **Replicated** | Independent groups have repeated the measurement and agree. |
| **Peer-reviewed** | Published after review, not yet independently repeated. |
| **Preprint** | Posted, not yet peer reviewed. Tagged [preprint] wherever cited. |
| **Derived here** | Worked out in this study from established physics, with the working in a toy that checks itself against the closed form. No citation carries it. |
| **Recomputed here** | Published, and this study has evaluated the source's own formula with the source's own parameters and reports where the two agree and differ. |
| **Textbook** | Standard established physics or mathematics that rests on no single paper. |
| **Argument** | A published argument rather than a measurement. Nothing in it is claimed to have been observed. |
| **Expert statement** | A signed declaration or consensus statement by named researchers, not a measurement. |
| **First-person report** | Something a person reports having noticed, their own or another's. It can establish that an experience was had and what it was like, and it is often the first notice anyone takes of a thing worth measuring. It cannot by itself choose between explanations of that experience, because memory reorganises around what happened next and near misses go unrecorded. A report made before the outcome was known, dated, with its confidence and its misses, carries more than one made after. |

Every piece of evidence listed under a section's own heading carries its grade, so the kind of record behind it can be read off without opening the sources. There the grade opens the line, ahead of the status label, so a reader can run an eye down the column. Elsewhere in a section a graded line closes with its grade instead, because those lines open with a point of their own and the grade applies to the working inside them. A line that reports an absence of evidence carries no grade, because there is no record to grade. The gate `tools/check_grades.py` reads a grade in either place, so none escapes the cross-check against the claims table: 262 graded lines, 152 of them in the evidence lists, and 7 lines reporting an absence, with 61 sources graded in both places. Those four numbers were counted by hand until 18 December, when the total proved six too high; a test now holds the sentence to the gate's own tally, so it cannot drift again. It has already caught the sentence four times since, on 22 December, when four rounds added graded lines and sources. The gate has had two blind spots of its own, both found by watching the cross-check fail to rise when a source was added to both places. It could not see a surname of fewer than three letters, fixed on 18 December, and it read only a bullet’s first physical line, so every citation past the first wrap was invisible, fixed the same day. Neither had hidden a disagreement, and the second brought four more sources under the check. The gate pairs a source by surname and year, and until 18 December it could not see a surname of fewer than three letters, so sources such as Hu et al. (2020) were passing unchecked; it now matches those in the two forms a citation takes, and no disagreement was hiding behind them.

The two come apart, and the gaps are the interesting part. A claim can be Established as physics and rest on a single peer-reviewed measurement in biology. The xenon-isotope result in section 31 is the sharpest case: a peer-reviewed measurement, never repeated, load-bearing for sections 1 to 6, and labelled Contested since 25 December 2026 because the paper does not say whether its ± are deviations or standard errors, and on the second reading the comparison it actually measured falls short of significance.

### What a verify mark means

A detail tagged with the word "verify" in italics, in the text or in Sources, is one this study has not confirmed at its original source: the page, equation, table or wording was taken from a secondary source, or the original could not be reached. The tag is on the detail, not on the claim. None remain in this draft: the study began with 43 and cleared them all, and the gate that counts them reports zero and cross-checks the text against Sources both ways. Where a source still could not be read, the entry in Sources says so in plain words instead of carrying a mark, and [Open checks before publishing](#open-checks-before-publishing) records what each of the last three was settled against. A per-source record of the earlier marks is kept outside this repository.

### What the toys are and are not

Each toy is a small program that makes one quantitative point about a section's model. A toy is not evidence. Where a toy uses a published figure, the source is named in its docstring and the figure is used as published; where it uses a chosen value, the docstring says the value was chosen and the per-toy limits table in each section's toy block records what the choice costs. A toy that reproduces a published number is a check that this study has understood the published claim, and nothing more.

### Reproducibility

Everything here is rebuilt from source by the commands in [Running the toys](#running-the-toys). Every toy takes a seed and prints it, the default is 0, and `python run_toys.py all --seed 7` reruns the set on another seed. The figures in this document were generated by the toys that precede them, in the run that built this draft. The document itself, including every number quoted from a toy, is generated by `python tools/build_readme.py`, so a number in the text and the output block above it cannot drift apart. That covers a
figure the build embeds. A figure a section states in its own prose is held a second way:
each of the 28 toy blocks whose figure a section quotes is compared, in the test suite,
with what its own module's helpers compute, so the number the prose states and the number
a test pins are one number. The other 11 blocks return an intermediate no section quotes,
and those are held only as reachable and finite.

### The growing-or-shrinking test, applied to this study's own phenomena

[When physics had to catch up](#when-physics-had-to-catch-up) sets out ten historical cases and
the one test that separated the real anomalies from the empty ones: the real ones grew sharper
as instruments improved and controls tightened, and the false ones shrank. The test is kept on
that page without any mention of this study's subjects, so a reader can form a view before
seeing the scoring. Here is the scoring, which is uncomfortable.

- **Ganzfeld telepathy.** The 2010 analysis of 1997 to 2008 gave an effect size of 0.142. The
  2024 Stage 2 Registered Report, covering 1974 to 2020 with its analysis plan fixed in advance,
  gives about 0.08, roughly half. Within itself the newer analysis found no decline and passed
  four publication-bias tests, so this is the gentlest case on the list, but the better-controlled
  number is the smaller one (section 13).
- **Random-generator mind-matter effects.** The 380-study meta-analysis found the effect
  strongly and inversely related to sample size, which is how publication bias behaves rather
  than how a real effect behaves, and a preregistered replication came back with a Bayes factor
  of 11.07 for the null (section 20).
- **Precognition.** The 2015 meta-analysis of 90 experiments gives Hedges' g of 0.09; a
  bias-corrected reanalysis gives 0.008; a preregistered ten-laboratory replication of the same
  protocol gives 49.89 per cent correct over 37,836 trials against 50 per cent chance, and its
  follow-up adds 420,472 trials with no effect (section 18).
- **Mind-biased quantum randomness.** The double-slit result that most directly tested it was
  not confirmed by an independent replication of 10,000 trials, whose sham comparison went the
  other way (section 22).
- **The sidereal-time effect.** The original reported a peak near 13:30 local sidereal time. The
  replication with 3,678 fresh trials found a peak near 08:30 instead. An effect that moves five
  hours when retested is worse for the hypothesis than a clean null, because there is no longer
  an hour to aim at (section 13).
- **Instrumented hauntings.** Where instruments were taken into the reportedly haunted places,
  nearly all of the events had ordinary physical explanations, and the unusual experiences that
  remained were experiences rather than instrument readings (section 38).
- **Presentiment.** The one that went the other way. The 2012 meta-analysis gives 0.21 and the
  2018 one gives 0.28, so this effect grew rather than shrank. It also has no preregistered
  replication, which is the thing that would make the growth mean something (section 18).

So of seven, six shrank, moved or failed to replicate as the measurements improved, and the one
that grew is the one nobody has yet tried to replicate under a fixed plan. On the historical
test, that is the pattern the dissolved anomalies showed, not the pattern the real ones showed.
Stating it that plainly is this study's own standard applied to its own subject matter, and a
reader who concludes from this page that the phenomena are artefacts is reading it correctly.
What would change the scoring is a preregistered result that is larger than its predecessors
rather than smaller, which is why so many of the falsifiers here are written as preregistration
plans with their sample sizes priced.

### Numbers that more than one section uses

A long document contradicts itself one rewrite at a time. A figure is corrected
in the section that owns it and left standing in the section that borrowed it,
and nothing in the prose shows that the two no longer agree. 104 quantities
in this study are stated in more than one place, or are a measured constant that
several sections price their arguments against, so they are kept in one file,
`docs/source/shared.tsv`, with the sections that state each one. A second gate, `tools/check_claim_sources.py`, holds the other end of the same problem: every author-year citation in the claims table has to appear in the sources list, and every reference to a toy, 628 of them across these pages, has to point at a toy that is on disk. It also reports the sources list's own entries that nothing else in the study names, which is how four citations missing from the prose were found. A third, `tools/check_limits_figures.py`, does the same for the per-toy limits notes: every toy has to have one, and a figure a note quotes that its toy does not hold is reported for reading. That found a percentage stated from the wrong base, where two notes described one gap as 14.5 per cent in both directions.

The same question can be asked of the study's own falsifiers, and the answer is worth printing. The 39 sections list 187 of them. 158 state a number or a formula a measurement could come out against, four of them a magnitude written in words rather than digits, such as picotesla or the Earth's field. Nine say outright that nothing is predicted, which is the honest answer for pure panpsychism, for the free energy principle as a principle, and for an idle hidden property, and each is labelled. A further 8 would be settled by one clear instance, because no sample is involved: a logical requirement, an existence challenge, or a single decisive observation. Asking those for a sample size is asking the wrong question, so the gate now records each one with its reason. The remaining 12 give a direction without a magnitude: they say an effect should appear or a region should carry the content, and a null result of any size would read as a failure to find rather than as a refutation. Open check 46 keeps them as work to do. Section 30's indicator audit was the first one sized, then section 20's four and then sections 17, 31 and 34's, then the batch in sections 1, 2, 8, 10 and 19, because in each case the arithmetic was already in the study. Where it was not, the reason is recorded rather than a number invented.
`tools/check_shared.py` fails if any of those sections stops stating its figure,
and fails if any page of the study states a figure this study has retired, so a
corrected number cannot come back. The scan reaches the claims table, the
synthesis grid and the toys' own docstrings and printed lines, because all three
repeat what the sections say and all three reach the reader. Trial counts are
reported as whole trials, rounded up, because the figure below the ceiling does
not reach the stated power. Ten disagreements were found and settled when the
file was written and then widened, and they are listed in
[Open checks before publishing](#open-checks-before-publishing).

<!-- SHARED -->
