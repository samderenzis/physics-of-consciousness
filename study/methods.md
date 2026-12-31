## How this study was put together

A reader cannot judge a review without knowing how its material was chosen. This part says how, including the parts that are arbitrary.

### How sources were chosen

Sections 1 to 12 and 25 to 30 take the theories that have a current research literature, a named proponent and at least one published empirical test or formal statement. The rest of Part I (sections 31, 34, 35, 43, 44, 55 and 83 to 85) holds the measurements, older ideas and reports those theories have to answer to, and goes back over the theories themselves. Part II (sections 13, 14, 17, 20, 22, 32, 33, 38 to 42, 60 to 62, 66, 68, 69, 75, 76 and 88) takes the anomalous claims that come up most often and have something to count, so that the physics can be worked out rather than asserted. Part III (sections 15, 16, 18, 19, 21, 23, 24, 36, 37, 45 to 54, 56 to 59, 63 to 65, 67, 70 to 74, 77, 78, 86, 87 and 89) is this study's own constructions, and nothing in it is a finding. Part IV (sections 79 to 82) is play. Sections 40 to 61 and 63 to 89 were researched side by side in the last week of December 2026 and joined up afterwards, so where two of them agree the agreement is partly built in. Many of their sources were read as abstracts or summaries, and the sources list says which.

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

Every piece of evidence listed under a section's own heading carries its grade, so the kind of record behind it can be read off without opening the sources. There the grade opens the line, ahead of the status label, so a reader can run an eye down the column. Elsewhere in a section a graded line closes with its grade instead, because those lines open with a point of their own and the grade applies to the working inside them. A line that reports an absence of evidence carries no grade, because there is no record to grade. The gate `tools/check_grades.py` reads a grade in either place, so none escapes the cross-check against the claims table: 509 graded lines, 323 of them in the evidence lists, and 26 lines reporting an absence, with 110 sources graded in both places. A test holds those four numbers to the gate's own tally, so the sentence cannot drift.

The two come apart, and the gaps are the interesting part. A claim can be Established as physics and rest on a single peer-reviewed measurement in biology. The xenon-isotope result in section 31 is the sharpest case: a peer-reviewed measurement, never repeated, load-bearing for sections 1 and 12, and labelled Contested because the paper does not say whether its ± are deviations or standard errors, and on the second reading the comparison it actually measured falls short of significance.

### What a verify mark means

A detail tagged with the word "verify" in italics, in the text or in Sources, is one this study has not confirmed at its original source: the page, equation, table or wording was taken from a secondary source, or the original could not be reached. The tag is on the detail, not on the claim. None remain in this draft: the study began with 43 and cleared them all, and the gate that counts them reports zero and cross-checks the text against Sources both ways. Where a source still could not be read, the entry in Sources says so in plain words instead of carrying a mark, and [Open checks before publishing](open-checks.md#open-checks-before-publishing) records what each of the last three was settled against. A per-source record of the earlier marks is kept outside this repository.

### What the toys are and are not

Each toy is a small program that makes one quantitative point about a section's model. A toy is not evidence. Where a toy uses a published figure, the source is named in its docstring and the figure is used as published; where it uses a chosen value, the docstring says the value was chosen and the per-toy limits table in each section's toy block records what the choice costs. A toy that reproduces a published number is a check that this study has understood the published claim, and nothing more.

### Reproducibility

Everything here is rebuilt from source by the commands in [Running the toys](running.md#running-the-toys). Every toy draws its random numbers from one base seed. It is 0 unless it is changed, `python run_toys.py all -v` prints it, and `python run_toys.py all --seed 7` reruns the set on another seed. The figures in this document were generated by the toys that precede them, in the run that built this draft. The document itself, including every number quoted from a toy, is generated by `python tools/build_readme.py`, so a number in the text and the output block above it cannot drift apart. That covers a figure the build embeds. A figure a section states in its own prose is held a second way:
each of the 28 toy blocks whose figure a section quotes is compared, in the test suite,
with what its own module's helpers compute, so the number the prose states and the number
a test pins are one number. The other 11 blocks return an intermediate no section quotes,
and those are held only as reachable and finite.

### The growing-or-shrinking test, applied to this study's own phenomena

[When physics had to catch up](when-physics-had-to-catch-up.md#when-physics-had-to-catch-up) sets out ten historical cases and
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
  bias-corrected reanalysis gives 0.01, with a range of -0.04 to 0.05, and three others 0.05 to 0.08
  (Bem et al. 2015, Table 3); a preregistered ten-laboratory replication of the same
  protocol gives 49.89 per cent correct over 37,836 trials against 50 per cent chance, and its
  follow-up brings the total to 420,472 trials with no effect (section 18).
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
and nothing in the prose shows that the two no longer agree. 106 quantities
in this study are stated in more than one place, or are a measured constant that
several sections price their arguments against, so they are kept in one file,
`docs/source/shared.tsv`, with the sections that state each one. A second gate, `tools/check_claim_sources.py`, holds the other end of the same problem: every author-year citation in the claims table has to appear in the sources list, and every reference to a toy, 966 of them across these pages, has to point at a toy that is on disk. It also reports the sources list's own entries that nothing else in the study names, which is how four citations missing from the prose were found. A third, `tools/check_limits_figures.py`, does the same for the per-toy limits notes: every toy has to have one, and a figure a note quotes that its toy does not hold is reported for reading. That found a percentage stated from the wrong base, where two notes described one gap as 14.5 per cent in both directions.

The same question can be asked of the study's own falsifiers, and the answer is worth printing. The 92 sections list 412 of them. 356 state a number or a formula a measurement could come out against, four of them a magnitude written in words rather than digits, such as picotesla or the Earth's field. 17 say outright that nothing is predicted, which is the honest answer for pure panpsychism, for the free energy principle as a principle, for an idle hidden property, for a push aimed at single events, and for two versions of the author's view, and each is labelled. A further 18 would be settled by one clear instance, because no sample is involved: a logical requirement, an existence challenge, or a single decisive observation. Asking those for a sample size is asking the wrong question, so the gate now records each one with its reason. The remaining 21 give a direction without a magnitude: they say an effect should appear or a region should carry the content, and a null result of any size would read as a failure to find rather than as a refutation. Open check 46 keeps them as work to do. Section 30's indicator audit was the first one sized, then section 20's four and then sections 17, 31 and 34's, then the batch in sections 1, 2, 8, 10 and 19, because in each case the arithmetic was already in the study. Where it was not, the reason is recorded rather than a number invented.
`tools/check_shared.py` fails if any of those sections stops stating its figure,
and fails if any page of the study states a figure this study has retired, so a
corrected number cannot come back. The scan reaches the claims table, the
synthesis grid and the toys' own docstrings and printed lines, because all three
repeat what the sections say and all three reach the reader. Trial counts are
reported as whole trials, rounded up, because the figure below the ceiling does
not reach the stated power. Ten disagreements were found and settled when the
file was written and then widened, and they are listed in
[Open checks before publishing](open-checks.md#open-checks-before-publishing).

| Value | What it is | Sections that state it |
|---|---|---|
| 10 bits | what a person can report, per second (Zheng & Meister 2025) | 13, 32, 35 |
| 39.15 | speech rate in bits a second (Coupe et al. 2019) | 33 |
| 0.0178 | information per forced-choice trial at h=0.32, k=4, assuming errors spread evenly over the decoys | 13, 22, 32 |
| 465 | trials an arm, one-sided alpha 0.005, 80 per cent power | 13, 32 |
| 592 | trials an arm once one threshold covers four arms | 32 |
| 966 | trials a side to tell two hit rates apart | 32 |
| 1,932 | trials in both arms of the record comparison | 32 |
| 357 | bits to name any event in the observable universe | 22, 32, 33 |
| 178.5 | log2 of the tries a square-root search leaves | 32, 33 |
| 1.26 | how far 1.4 kg at the Margolus-Levitin bound clears the search | 33 |
| 34.5 | orders by which synaptic rates fall short of the search | 32, 33 |
| 1 mV/mm | the measured field that changes spiking | 04, 13, 22 |
| 0.11 mV/mm | a neuron's own thermal noise as a field, at the measured CA1 coupling | 04 |
| 0.12 | mV a field of 1 mV/mm moves a CA1 soma (Bikson et al. 2004) | 04 |
| $0.48$ mm | size of two hidden dimensions at a true scale of 1 TeV | 36 |
| 0.268 | mV/mm the everyday claim needs at 10 bits a second | 13 |
| 3,815 | times the laboratory claim sits under the detection floor | 13, 22 |
| 98,600 | times distance independence fails the everyday claim | 13 |
| 1,329 | bits a second a neuron carries at stimulation strength | 13, 22 |
| 20 W | the brain's whole power budget | 13, 19, 22, 32, 33 |
| 9,114 km | what an Earth-sized aperture resolves at 40 Hz | 13 |
| 1,724 | trials in the false-memory arm | 32, 33 |
| 245 trials | trials to settle the pool-size curve at 64 choices | 32, 33 |
| 0.67 | nanoseconds for the horizon to cross a head | 16 |
| $1.8\times10^4$ | bits a half-hour session can report | 16, 32 |
| 369.82 | the solar system's speed through the CMB in km/s (Planck 2020) | 22, 33, 62 |
| 25 ms | one gamma cycle, the study's unit of a conscious moment | 01, 05, 16, 21, 31 |
| 40 Hz | the gamma band the field arguments are priced at | 01, 13, 22, 31, 62 |
| 1.4 kg | the brain's mass, used in every bound on it | 16, 22, 32, 33 |
| 0.3 s | how long conscious access takes | 05, 16, 20, 31 |
| 100 Hz | a neuron's own bandwidth | 04, 13, 22 |
| 310 K | body temperature, for every thermal figure; 37 C is 310.15 K and the study rounds to 310 throughout, which moves no figure here | 04, 08 |
| 1.84 bits | the 4-node XOR ring on the toy measure, against PyPhi | 02, 16 |
| 32 % | the hit rate the ganzfeld meta-analyses report | 13, 18, 20, 22, 32, 62 |
| 49.89 % | the Transparent Psi Project's result | 13, 18, 20 |
| 12,742 km | the antipodal baseline | 62 |
| 42.5 ms | light delay across the Earth | 22, 62 |
| 52.4 | microseconds two frames disagree by, antipodal | 22, 33, 62 |
| $2.9\times10^{42}$ | the Bekenstein ceiling on a brain, in bits | 16 |
| 74.1 | the preferred-frame offset on Salart's 18 km baseline, in ns | 22 |
| 4.83 | trials to resolve the swing against a 30 ms button press | 62 |
| 1.34 | trials to resolve the swing against a 5 ms EEG marker | 62 |
| 1.31 m/s | slowest measured cortical conduction velocity (Swadlow 1990) | 34 |
| 12.92 m/s | fastest of the same four fibre classes (Swadlow 1990) | 34 |
| 5.803 | millionths of a bit a second a non-linear term below 2.4e-20 eV can carry | 22 |
| 2.0 days | days between distinguishable states at that bound | 22 |
| 1.066 | bits a second the antipodal ceiling field carries in 100 Hz | 22 |
| 96.45 | times the published effect's required field exceeds the antipodal ceiling | 13, 22 |
| 0.315 | the matter fraction today, which is also the share of today's horizon memory its matter can erase | 35 |
| 2.198 | the asymptotic de Sitter temperature in units of 10^-30 K | 35 |
| 2.103 | the Landauer cost of a bit at that floor, in units of 10^-53 J | 35 |
| 2 J | what the brain spends for each bit it can report | 35 |
| 6.74 | times 10^20 that the brain's cost per reported bit exceeds Landauer at 310 K | 35 |
| 128 observations | needed across the middle to put both a true step and a true ramp above 80 per cent at a signal-to-noise of one | 35 |
| 48 observations | needed across the middle to recognise a true step at a signal-to-noise of one, which is not the price of the test | 35 |
| two weeks | by which gestational age runs ahead of postovulatory age | 35 |
| 0.080 | the loss-to-gain cost ratio at which one origin becomes cheaper than three | 35 |
| 7,253 | times the present age of the universe at which star formation has essentially ceased | 35 |
| 4.558 | the single factor between Li et al.'s measured and calculated xenon rows | 31 |
| 0.641 | the isoflurane LORR ED50 the conversion implies, in per cent | 31 |
| 185 | mice per group a replication needs on the worst reading of the published plus-or-minus | 31 |
| 0.45 | the within-agent standard deviation of the spectral exponent, recovered from the published p | 31 |
| 0.68 | how well an absolute spectral exponent classifies the agent in one patient | 31 |
| 46 g | the most sustained acceleration a person is recorded as taking (NASA history part IV) | 16 |
| 1.18 µm | proper height above any horizon at which the vacuum reads body heat, mass-independent | 16 |
| 31 nm | proper height at which the vacuum carries an electronvolt, enough to break a bond | 16 |
| 3.9 fs | how long a free-faller takes to cross the body-heat layer, the warning a firewall gives | 16 |
| 232 | times longer scrambling takes than the longest interior, at 10 solar masses | 16 |
| 0.456 % | upper bound on the share of prefrontal sites that ignite at offset, from 0 of 655 electrodes | 05 |
| 9.21 % | the same bound with the patient as the unit, from 0 of 31 patients | 05 |
| 20.2 | times looser the offset null is by the patient than by the electrode | 05 |
| 53.5 % | where the weakest posterior-synchrony Bayes factor leaves the null, from even odds | 02, 05 |
| 2.61 | ratio of the offset null's Bayes factor to the weakest synchrony null's | 02 |
| 27.93 % | one-sided 95 % upper bound on the ganzfeld hit rate from the 1999 null's 1,198 trials | 13 |
| 99.99 % power | the 1999 null's power against the 32 % the positive meta-analyses report | 13, 18 |
| 28.15 % | smallest ganzfeld hit rate the 1999 database could catch at 80 % power | 13, 18 |
| 36.0 % | smallest hit rate the 2005 blind mediumship test could have called significant | 18 |
| 42.4 % | smallest mediumship hit rate that test could catch at 80 % power | 18 |
| 17.61 % | one-sided 95 % upper bound on the mediumship hit rate from the 1 of 25 reported | 18 |
| 1.2336 | the Earth's speed in the CMB rest frame, in units of c, times 10^-3 | 22 |
| 42.5 $c$ | speed bound a 1 kHz two-site recording across the Earth could set | 62 |
| 235 times | how much stronger the optical speed bound is than the best a two-site EEG test could give | 62 |
| 10^{-3} | the amplitude both threshold integrations start from, which is what sets the slowing exponent they report | 14, 29 |
| 1,106 | trials a cell to tell two hit rates apart at two-sided alpha 0.005 | 32, 62 |
| 966 | the same contrast at one-sided alpha 0.005, the convention sections 13 and 32 use | 32, 62 |
| $1.649\times10^{5}$ km | separation inside which a 550 ms lead orders the two events in every frame | 62 |
| 131 times | how far a GPS-held clock clears what the timing arm needs | 62 |
| 1,198 | four-choice trials in the 1999 ganzfeld meta-analysis (Milton & Wiseman) | 13, 15, 18, 32, 34 |
| 37,836 | preregistered trials in the Transparent Psi Project (Kekecs et al. 2023) | 13, 18, 20 |
| 655 | prefrontal electrodes in the 2025 adversarial test's offset analysis | 02, 05, 34 |
| 0.919 | phi in bits of the XOR triad and the copy pair under the exclusion rule | 02, 07, 30 |
| 1.12 eV | the upper activation energy for cerebral oxygen consumption, the lower being 0.54 | 08, 31 |
| 1.01 | the radius in units of r_s where outside clocks run ten times fast | 16, 17 |
| $8.6\times10^{10}$ neurons | neurons in a human brain (Azevedo et al. 2009) | 02, 19 |
| $2.97\times10^{-21}$ J | the Landauer cost of erasing one bit at body temperature, 310 K | 19, 35 |
| $67.4$ km/s/Mpc | Planck 2018's Hubble constant, the TT,TE,EE+lowE+lensing value | 33, 35 |
| $2.4\times10^{-20}$ | the bound in eV on a non-linear term in quantum mechanics (Bollinger et al. 1991) | 22, 33 |
| $5.42\times10^{53}$ tries | the tries a square-root search over the 357-bit address space needs | 32, 33 |
| 151 | nodes a repertoire-per-partition accounting of phi allows in a lifetime of computing | 02, 19 |
| 252 nodes | nodes a single-cost-per-partition accounting of phi allows in a lifetime of computing | 02, 19 |
| 13.8 | the age of the universe in Gyr, written as billion years in section 19 | 19, 32 |
| 17.8 °C | the cortical temperature at electrocerebral silence, plus or minus 4 | 08, 31 |
| 38.6 µm | the shortest length scale gravity has been tested to (Lee et al. 2020) | 22, 23 |
| 65.7 dB | a screened room's attenuation at 1 MHz, the figure the null-field argument uses | 13, 62 |
| 8.14 mT | the classic magnetophosphene threshold at 20 Hz | 12, 31 |
| 355 | of the 357 bits of a target's address that the pool supplies, not the channel | 32, 33 |
