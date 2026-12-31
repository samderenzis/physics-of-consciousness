## Limitations

What follows is this study's own account of where it is weakest. It is deliberately specific, because a general disclaimer tells a reader nothing.

**The gates check consistency, not correctness, and version 1.1.0 is what showed how much that
leaves open.** Twenty-five faults were found over two rounds by recomputing the worst-affected
pages from scratch, and every gate in this repository had passed every one of them, because a
gate holds a figure to the toy that computes it and nothing here asks whether the toy's physics
is right, whether the units on two sides of a comparison match, whether a model produces what the
prose says it predicts, or whether a sample size supports the sentence it appears in. Five of the
twenty-five came from four of the five exploratory equations on the samplers page, which is the
worst rate of any page, and eight more from the study's own constructions in sections 15, 22, 32
and 35. Nothing taken from the literature has yet failed an audit here; everything that failed was
written for this study, which is the single most useful thing a reader can know about which parts
to trust. One fault was a figure that is not reproducible between machines at all, and one was a
wall-clock timing printed into a generated page, which meant the build step that is supposed to
prove the pages match the code could not pass on any machine. The audit itself was two AI reviews and a recomputation, with no human specialist
involved, so it should be read as a first pass and not as peer review.
[Corrections](running.md#corrections) lists them. The honest reading of the repository's central promise,
that every figure is traceable, is that a figure here is traceable to its source, or to the
program or the lines of arithmetic that produced it, and no further.

**It reviews theories against physics, not against each other's data.** The constraint ledgers ask what each theory costs in physics. That is a real test, and it is not the test most of these theories fail or pass on. Where the decisive evidence is neuroscientific rather than physical, this study reports it but does not weigh it the way a specialist review would.

**Most of the evidence measures responsiveness, not experience.** This runs through the whole study and is set out in section 31. Loss of the righting reflex in a rodent, the bedside criteria for the vegetative and minimally conscious states, and anaesthetic potency are all measures of what a system does, not of what it feels. The one measure anchored to report rather than behaviour is the complexity index, and its benchmark was built on people who could report, which anchors it to report rather than to experience.

**A reader cannot always tell which figures were verified at source.** Every source entry that states a research figure says how the paper was read, and a gate keeps it that way. But for 60 of the claims rows graded as peer-reviewed or replicated, the entry they cite states no figure of its own and says nothing about how it was read, so the reader cannot tell whether the figure in the section came from the paper or from a search result. One such figure, a participant count, turned out to be unverified and is now marked as such in section 13. The number is recorded as open check 52 and a gate fails if it grows.

**Several load-bearing results are single studies.** The xenon-isotope and epothilone results carry more weight in this study than any other experimental findings, and neither has an independent replication. Section 31 says what a replication would cost, which is 10 mice per group if the xenon paper's ± are deviations and 185 if they are standard errors of the fitted ED50, and the paper does not say which.

**The selection of anomalous claims is not systematic.** Sections 13, 14, 17, 20, 22, 38 to 42, 60 to 62, 66, 68, 69, 75, 76 and 88 take the claims that come up most often, which is not the same as the claims with the best evidence, and not a sample of anything.

**The constructions in Part III are not findings and are not peer reviewed, and Part IV is play.** They are labelled **Proposed here** throughout. Their purpose is to make a vague idea precise enough to be wrong, and that is all a reader should take from them.

**The synthesis grid is a judgement.** Its 762 pairs are marked by hand, by this study, from the sections' own content. The script that checks it verifies that the grid is symmetric and agrees with the list beneath it; nothing checks that any individual mark is the right call. A reader who disagrees with a mark should read the pair's one-line reason in the list, which is there for exactly that.

**Labels are this study's calls.** Nobody else has reviewed them. The label table under the abstract defines what each one claims, so a reader can disagree with a specific label rather than with the scheme.

**The pool-size argument leans on two meta-analyses this study could not read in full.** Section 32's finding that the published pool sizes cannot separate the two readings of the channel rests on counts and test statistics quoted from Storm and colleagues (2017), whose appendix table of individual studies was out of reach, and on the abstract of Storm, Tressoldi and Di Risio (2012), whose full text was not reached. Both are peer-reviewed specialist journals. The derivation that follows from those numbers stands on its own and is checked in toy 32.4, but the numbers themselves have not been traced to the individual studies, and one of the paper's own printed statistics does not reproduce from its own counts, which open check 22 records.

**Four sources could not be read, though every detail taken from them is now confirmed elsewhere or derived here.** Moore's own table, the two *Trends in Cognitive Sciences* letters and the 1990 remote-viewing paper are behind paywalls or not indexed; what the study reports from each, and what confirmed it, is set out in [Open checks before publishing](open-checks.md#open-checks-before-publishing). No claim in the study now rests on a detail that was taken from background knowledge and never checked.

**Behavioural throughput is used as a stand-in for the content of an experience.** Section 13
asks what rate telepathy would need to be the thing people mean by it, and answers with the
measured rate at which people can report, type, speak or act on what they know, about 10 bits
per second. That is a measure of what gets out, not of what an experience contains, and a
shared experience need not be reportable to be shared. The substitution is made because the
reportable rate is the only one anyone has measured, and it is conservative in one direction
only: if a shared experience carried more than its reportable content, the demand on the
channel would rise and the bounds would bite harder, which is why the section states the
reportable figure as a floor rather than as the answer.

**The detection and fall-off bounds are stated together but do not reach equally far.** Section
22 prices both, and section 13 shows that only fall-off touches the effect the experiments
actually report: the detection floor sits ten million times above the published information rate,
so it rules out a usable channel rather than the published claim. A reader who takes the receiver
arithmetic as a refutation of that claim has taken it further than it goes. The study added the
qualification only after running the arithmetic backwards, and section 22 did not carry it
before.

**Section 4's noise comparison joins measurements that were not made together.** It sets a field
measured in anaesthetised ferrets, a coupling measured in rat hippocampus and in ferret slices,
and a membrane noise measured in rat neocortex slices side by side, and no one has measured all
three in the same cells. The couplings are for steady fields; at 50 to 60 Hz they are about 0.4
as large. Slices are quiet, and in a living brain synaptic input makes the voltage wander more
than it does in a dish, which would push the field further under one cell's noise. Three of the
five papers were read as abstracts only. So "within a factor of a few" is as much as the
comparison supports, and which side of the noise the field falls on is not settled.

**The 1 mV/mm threshold is for single-cell spiking, and other sections use it as the detection
floor.** Slice networks have responded to 0.25 to 0.5 mV/mm, so sections 13 and 22 could be asked
to use a floor two to four times lower. Their distances and rates would move by that much and
their conclusions would not: the shortfall at planetary range is 368,000, and the ratios
section 13 quotes between a protocol and the floor do not depend on where the floor is set. The
closest call is the published effect's field at the antipodes, 96 times over the most a brain
could send there, which would become at least 24.

**Section 32 overstated its own central gap until 18 December 2026.** The information budget
compared the claim to a scene as sight delivers one, about a million bits, and called the
result an eight-order gap. Nearly two of those orders belong to human report, which runs at
about 10 bits a second whatever is behind it, so they would stand even if witnessing were real.
The gap is now stated as 1.74 orders owed by any reporter and 6.00 owed by the experiment, and
the earlier figure appears in the section as a correction rather than being removed. A reader
who saw the earlier number quoted elsewhere should use the split.

**The million-bit figure for a scene is still an estimate.** It is an order-of-magnitude
number, not a measurement, and the study found no sourced bound on the information content of a
visual experience as opposed to a report of one. Nothing now rests on it, because the
comparison that matters runs from the measured reporting ceiling, but the 1.74-order half of
the split moves with it.

**The 1951 experiment is reassessed from a review's quotations, not from the paper.** PubMed
holds no abstract for Lashley, Chow and Semmes (1951) or for Sperry, Miner and Myers (1955),
and no open copy of either was reachable, so what section 34 says about how those experiments
were built comes from a 2026 review that quotes them. The quoted wording is enough to place
the conductor on the cortical surface, which is what the calculation turns on, but a reader
who wants the geometry exactly should read the originals. The calculation itself is
independent of them.

**The foil calculation idealises the conductor.** Toy 34.2 treats the metal as an infinite
perfect conductor on a flat boundary, which is the standard image-method setup and makes the
shorting as complete as a surface conductor can make it. The 1951 experiment used strips and
pins rather than a continuous sheet, so the real geometry shorted less than the calculation
does, and the 167 micrometre depth is an upper bound on what that design could have reached.
That direction favours the conclusion, so the conclusion does not rest on the idealisation,
but the number should not be read as a reconstruction of the original apparatus.

**A line each is not a philosophy.** The fifteen-row table in section 34 states each older
idea in one sentence and names one modern theory it maps onto. Every row loses most of what
its author wrote, and some of the mappings are contested in the literature on those authors.
The rows are there to help a reader find the physics, not to settle what Aristotle or
Whitehead meant.

**A nuclear spin bound is not a bound on every channel.** Section 22 reads Bollinger and
colleagues' limit on a non-linear term in the $^9$Be$^+$ nuclear spin Hamiltonian as a
ceiling on what a signalling extension of quantum mechanics could carry. That step assumes
the term the spectroscopy bounds is the term that would carry a message. A theory with a
non-linearity that leaves nuclear spins alone would escape the bound entirely, and no
experiment in the study's reach rules one out. The row is quoted because the measurement is
real and public, not because the inference from it is tight.

**A rate bound is only as good as the band it is quoted in.** The carrier row of the same
table converts a field into a rate through the Shannon formula, taking 1 mV/mm as the field
that gives unit signal-to-noise in a 100 Hz band, which is the convention section 13 adopted
from the field-detection threshold. The threshold is measured; the band is a choice, and a
wider band moves the rate. Nothing in the comparison turns on it, because the shortfalls run
to thousands and the band would have to move by that factor, but the figure is not a
measurement.

**Three clocks give brackets, not a date.** Section 35 answers "where did consciousness come
from" with a frame and two settled unit questions, not with an origin. The cosmic bracket is
open for almost its whole length, so it excludes almost nothing; the evolutionary bracket
depends on which lineages are claimed, and that comes from two expert declarations rather
than from measurements; and the developmental bracket is drawn from post-mortem anatomy
rather than from a correlate measured in a living fetus. A reader looking for the date should
read the section as saying which experiment would produce one.

**The budget identity bounds a ratio, not a capability.** That burning a horizon's matter at
the horizon's own temperature buys exactly the matter fraction of its holographic capacity is
exact and carries no epoch. It still says nothing about what any mechanism could actually
collect or spend, and converting all the matter to energy is an upper bound that nothing
approaches. It rules out the cold-universe rescue of a late computation and nothing else.

**The shape test assumes two shapes.** Toy 35.3 prices the choice between a step and a ramp,
which are the two simplest curves and the two that the theories in Part I actually predict. A
real correlate could be neither, and a sigmoid steep enough to look like a step at the
sampling resolution would be scored as one. The sample sizes are therefore the cost of
separating the two stated hypotheses, not of recovering the true curve.

**The nulls in this study are not priced except where it says so.** Sections 2 and 5 now say what
the 2025 adversarial test's two headline nulls exclude, and the arithmetic changed how both should
be read. Every other null quoted in this study is still passed on as the source stated it, with no
bound on what it rules out: the ganzfeld meta-analysis that found no significant effect, the blind
mediumship study that found no evidence, the entanglement tests that found no hidden influence,
the 1951 gold foil experiment, and the arXiv search that found no paper supporting the tunnel
throat. A null with no denominator is a claim about what was looked for, not about what is there,
and the three things that set its strength, the denominator, the unit that is really independent
and the evidential weight, are rarely reported together. Pricing the rest is the obvious next piece
of work, and until it is done a reader should not take two nulls in this study as equally strong
merely because both are stated plainly. Three of them now are: both arms of the 2025 adversarial test (section 5) and the 1999 ganzfeld meta-analysis (section 13). Three more are: the 2005 blind mediumship test and the two speed bounds on a superluminal hidden influence (sections 18 and 22). Two are not: the 1951 foil experiment of section 34 and the search that found no paper supporting the tunnel throat of section 15 are still passed on as their sources stated them, so a reader cannot tell from this study how much either excludes.

**The study's own code was only checked for this class of fault in December 2026.** Three of its
numbers came from functions that accepted a parameter and then ignored it, and four more values were
written down as named constants and never used. The gate that bars both, `tools/check_unused_params.py`,
was written after the faults were found, not before, so what it reports is clean by construction. Two
of the seven mattered: the slowing exponent that sections 14 and 29 contribute to the synthesis was
set by a starting amplitude the code accepted and discarded, and section 31's functional share was
quoted without the published uncertainty that was sitting in the same file. Both are corrected above
and in those sections. Neither was wrong in a way a reader could have caught, which is the point: the
figures were reproducible, internally consistent and derived from the sources, and still carried a
parameter nobody had chosen. Other classes of the same kind are not gated. A function may return a
value its caller never reads, a toy may compute a quantity it never prints, and a figure may recompute
what the printed table already holds. None of those can state a wrong number, but each can make a
reader believe a figure was used where it was not.
