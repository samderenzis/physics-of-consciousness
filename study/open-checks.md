## Open checks before publishing

This is the list of what is still unsettled inside the study, kept in the open. Nothing here changes a conclusion, but each item should be settled before the study is used as the basis of a paper. Items keep their numbers when they are settled, so that the sections can point at them.

### Still open

**Check 2.** **IIT toys.** Cross-checked against PyPhi 1.2.0 (IIT 3.0) in section 2: zero versus non-zero agrees everywhere, but parity rings are over-rated by the toy measure. Section 16's scrambler-versus-majority ordering holds in PyPhi (5.18 against 1.27 bits, mean over states). The IIT 4.0 code is now on the package index as release candidates of PyPhi 2.0 (2.0.0rc1 on 15 September 2026, 2.0.0rc4 on 13 October 2026; looked up on 31 December 2026), while a plain install still gives 1.2.0. It was not installed here. Still to do: repeat with 2.0.

**Check 3.** **Bressloff et al. (2001).** Citation and abstract checked: the abstract supports the form-constant claims in section 14. The full text was not read.

**Check 6.** **Tunnel comparison (17). Blocking for paper submission.** Blind rescoring by two raters. Until it is done, every score in the match table is this study's own judgement, and no paper may rest on the table. The rater packet and a preregistration draft are in `data/section17_rater_packet/`; recruiting the raters, preregistering and scoring are still to do. Then run `python tools/kappa.py`, and rerun toy 17.1 if the rankings change.

**Check 7.** **2026 preprints.** All nine 2026 arXiv identifiers resolve (arXiv:2610.35608, 2604.11482, 2609.12527, 2610.00494, 2601.07689, 2611.03596, 2606.12600, 2610.07422, and the LIGO–Virgo–KAGRA paper 2603.19021). None listed a journal reference in the copies of their pages read on 31 December 2026, which were stored between October and December, and two have been revised: 2609.12527 (v3, 25 November 2026) and 2601.07689 (v2, 13 January 2026). Check again before citing them in a paper. Since v0.4, every conclusion that leans on one of them is worded as conditional ("if this result holds") and names a peer-reviewed basis where one exists.

**Check 8.** **Multiverse (21).** The cosmological-constant probabilities in toy 21.5 come from a placeholder model; the comparison of reception rules is a shape, not a fit. Check for newer bubble-collision searches since Feeney et al. (2011).

**Check 9.** **Instant telepathy (22).** The no-go theorem of Sen, Salzger & Vilasini (arXiv:2610.00494) is a v1 preprint; check for revisions. The carrier table assumes an ordinary carrier above 1 MHz; that assumption should be stated wherever the table is quoted.

**Check 10.** **Higher dimensions (23).** The bounds on $M_\ast$ now cite Hannestad & Raffelt (2003, with erratum). Newer collider limits were not checked. Toy 23.2 uses a round 40 µm for the short-range gravity bound; Lee et al. (2020) give 38.6 µm. The $n=2$, $M_\ast=1$ TeV example is now marked as excluded where it is introduced.

**Check 11.** **Hidden properties (24).** Re-checked on 17 December 2026. All six classic citations hold, and four gained detail: Clowe et al. (2006) has seven authors and doi:10.1086/508162; Bell's journal is *Physics Physique Физика*, not *Physics*, published 4 November 1964; Tonomura et al. (1986) has seven authors and is in issue 56(8); and Takens's chapter is in Rand and Young's *Dynamical Systems and Turbulence, Warwick 1980*. Three abstracts were read (Clowe, Hensen, Tonomura's record carries none), and section 24 now quotes the $8\sigma$ mass offset and $S=2.42\pm0.20$ from the first two. What is left: the texts of Bell (1964), Aharonov and Bohm (1959) and Takens (1981) were not read, so their end pages rest on secondary lists and the $m\ge2D+1$ form in section 24 is the textbook statement rather than Takens's own wording.

**Check 13.** **Sections 25 to 30.** In v0.5.2 the thirteen sources added for these sections, and the wording of the Cambridge (2012) and New York (2024) declarations, were checked against the original or a primary record. Toy values in sections 28 to 30 are still illustrative: toy 29.5's condition values are invented and match the data only in direction, and the indicator scores of toy 30.1 are not an assessment of any species or product.

**Check 14.** **The two TiCS letters (30).** The published exchange on indicators of consciousness in AI (Pennartz 2026; Butlin et al. 2026b) is cited by title, journal, pages, date and DOI, all confirmed, but neither letter publishes an abstract and neither text was readable from here, so what each argues is not reported. Searched again on 17 December 2026 for an open copy: the publisher's own abstract pages, an author's university repository record and a research-network profile were all tried, and all three refused the request, so nothing of either text was read. No author preprint of either letter was found. Read both before the write-up, through a library copy; there is no open route from here.

**Check 15.** **The December 2026 journal pass (1, 8, 12, 31).** Six papers were added on 17 December 2026: Colombo et al. (2019) and Shen et al. (2026) on the EEG's spectral slope, and Smith et al. (2021), Zadeh-Haghighi, Siguenza et al. (2026), Rishabh et al. (2026) and Zadeh-Haghighi, Bertolesi et al. (2026) on radical pairs. Every one was read as its PubMed record and abstract only, and each entry in Sources says so. Three things need the full texts. Colombo et al.'s numerical exponents and the correlation with the complexity index are not in the abstract, so the study quotes the direction of their results and no figures. Shen et al.'s abstract does not say over which band the exponent was fitted, which is why the comparison drawn from their two values is stated per decade of frequency. And the tubulin result's effect size and sample size are not in its abstract, so the study says what was measured and not how large it was. None of the arguments built on these papers turns on a figure that is missing, but the tubulin paper is now load-bearing for a proposed experiment in three sections and should be read in full before anyone runs it.

**Check 16.** **The second December 2026 pass (5, 19).** Five more papers were added on 17 December 2026: Swadlow (1990) and Ringo et al. (1994) for cortical conduction velocities and the interhemispheric delay, Attwell & Laughlin (2001) for the oxygen cost of a spike, and Fontenele et al. (2019) with Carvalho et al. (2020) for the spread in avalanche exponents. Every one was read as its PubMed record and abstract, and each abstract states the figure used here, which is why these claims are quotable at all. The full texts would supply three things this study now wants: the distribution of conduction velocities rather than four class means, the neuron density Attwell and Laughlin assume (the per-spike energy in toy 19.4 depends on it directly, and the study supplies a range instead), and the exponent values Fontenele et al. report, which section 19 deliberately does not quote, using the toy's own recomputation instead. Read Attwell and Laughlin in full before anybody quotes the per-spike energy as a measurement rather than a derivation.

**Check 17.** **The third December 2026 pass (5).** Two more papers were added on 17 December 2026, both read as their PubMed record and abstract only: Pins and Bonnet (1996) for the form of Pieron's law, and Noy et al. (2015) for the intracranial result that bears against section 5's 300 ms ignition. Neither abstract gives a number this study quotes, which is why both are used for form and direction alone. Two things wait on the full texts. Pins and Bonnet report exponents that section 5's derived -0.63 should be compared with, and the comparison cannot be made from the abstract; this is the one place where the full text would turn a prediction into a test. Noy et al.'s own latencies and the task contrast they rest on would show whether their 200 ms global spread is the same event section 5 calls ignition. Piéron's 1914 and 1920 papers were not read at all and are credited only through Pins and Bonnet.

**Check 18.** **The telepathy-physics pass (22).** Eight sources were added on 17 December 2026 for the distance-independence and speculative-framework work. Five were read in full: Salart et al. (2008) through arXiv:0808.3316, Yin et al. (2013) through arXiv:1303.0614, Touboul et al. (2022) through arXiv:2209.15487, Planck Collaboration (2020) through arXiv:1807.06205, and Abrams & Lloyd (1998). Three were not. Weinberg (1989) and Gisin (1990) are cited from the reference list of arXiv:quant-ph/0012041 and the papers themselves were not opened, so what they are claimed to show rests on Polchinski (1991), which was read. Bollinger et al. (1991) was first read in two scanned copies whose micro sign was taken for a pico, so the study carried a bound a million times too tight until version 1.14.0. The authors' own fraction, 4 parts in $10^{27}$ of the binding energy per nuclear particle, settles it at 5.8 µHz and $2.4\times10^{-20}$ eV. The area-by-area pass added one more: Cirel'son (1980) was confirmed from the publisher's record only, and its abstract does not state the $2\sqrt2$ value, so the value in section 22 rests on toy 24.3's own computation and not on the paper. Four more were added on 17 December 2026 for the shielding and separation work. Puthoff (1996) was read in full from the open copy, and its seawater-shielding line is a one-clause summary with no trials, depth or attenuation behind it. NBS Handbook 100 (1966) and PSS-78 were read for the two constants and both are defining standards. Puthoff & Targ (1976) was not read: the CIA reading room, which holds the scanned copy, is unreachable from here, and IEEE Xplore was not open either, so the two quoted phrases come from the NASA Technical Reports Server record for the paper and the volume and page range are unconfirmed. Anyone preparing this for submission should get the journal copy and check both the pagination and that the abstract reads as quoted. Two more on 17 December 2026 for the precision-bounds table. Lee et al. (2020) was read through arXiv:2002.11761 and the three figures quoted are its own words; the journal reference in this study's list predates that read and was not rechecked against the published paper. Garriga & Tanaka (2000) was read as an abstract only, which gives no explicit correction formula, so the brane-world argument here is a scaling argument and says so. Three rows of that table are marked as having no bound the search found, which is a claim about the search and not about the literature.

**Check 19.** **The free-energy pass (6).** Three sources were added on 18 December. Umbricht et al. (2000) was confirmed through PubMed with its journal, volume, pages and DOI, and its two percentages (27 % pitch, 21 % duration, 20 volunteers) are quoted from the abstract; the full text was not read. Tiitinen et al. (1994) and Bekinschtein et al. (2009) were read as abstracts only, PubMed Central having returned no full text for the latter, so nothing in the study rests on a method detail from either. The mapping of the measured drop onto the sensory variance in toy 6.2 is this study's own reading of what the mismatch negativity measures, and the limits line for that toy says so. Vöröslakos et al. (2018) was read in full through PubMed Central for section 4, so the milliamp figures, the 80 $\pm$ 5 % loss and the two per-milliamp coefficients are quoted from the paper's own text rather than its abstract. Its cadaver estimate is carried across to living tissue in toy 4.3, which the authors say has no direct in vivo comparison. Pascual-Leone & Walsh (2001) and Silvanto et al. (2005) were added to section 26 as abstracts only, neither having a PubMed Central copy, so the section claims what their abstracts claim, that the back-projection acts early and is critical, and quotes no stimulation delay from either.

**Check 21.** **The witnessing pass (32).** Section 32 was added on 18 December 2026, with five toys. Its physics is textbook except for one paper: the no-hiding theorem, Braunstein and Pati (2007). The preprint was read for the statement of the theorem; the journal record, *Physical Review Letters* **98**, 080502, was read from the first author's own abstract page at York, which gives volume and article number but no DOI, and the publisher's page refused this environment. That is an abstract-level confirmation, in the sense of item 15, and it is the only external claim the section rests on.

Two things to settle. First, the often-quoted figure of about fifty molecular collisions before
a record is scrambled has no primary source this study could find, only secondary accounts, so
toy 32.2 derives 61 from kinetic theory and the section cites the derivation instead of
the figure. If a primary source turns up, cite it and compare. Second, settled on 18 December
2026, and the guess recorded here was wrong. The sourced bound asked for is Zheng & Meister
(2025): human report runs at about 10 bits a second, so a half-hour session carries about
eighteen thousand bits however rich the experience behind it, and their remembered-cityscape
example gives the same order by another route. That is two orders below the million-bit scene
the budget assumed, not the factor of ten this check expected, so the eight-order gap is now
stated as 1.74 orders owed by any human reporter and 6.00 owed by the experiment. The million-
bit figure for a scene stays as an order-of-magnitude estimate, but nothing now rests on it:
the comparison that matters runs from the measured reporting ceiling. What is still open is the
thirteen primary studies behind that review's rate table, which is open check 24.

**Check 22.** **The pool-size literature (32).** Two published tests of the pool-size relation were found and used. The dream-ESP meta-analysis, Storm and five colleagues (2017), was read in full from the University of Adelaide's repository copy, except for its appendix table of individual studies, which fell outside the part of the file that could be read; the trial counts, hit counts and test statistics used here come from its sections 3.1 and 3.2. The forced-choice meta-analysis, Storm, Tressoldi and Di Risio (2012), was not reached: its bibliographic record, abstract and the finding on the number of choices were read from the same repository, and the per-study table behind that finding has not been seen. Timm (2000) is given only as those papers report it, and nothing here rests on it.

One discrepancy to settle. The 2017 paper's $z$ for its four-choice subset, 2.33, reproduces exactly from the counts it prints, 247 hits in 867 trials, with a continuity correction. The $z$ it prints for its two-choice subset, 3.44, does not: 438 hits in 787 trials give 3.17 without the correction and 3.14 with it, and 3.44 would need about 442 hits. Either the counts or the statistic is off by a little in the printed paper. It changes nothing in this study's argument, because the comparison here rests on the counts rather than on the published $z$, and the gap it would open or close is under half a percentage point of hit rate. Reading the appendix table would settle it, and the authors could confirm it in a line.

**Check 24.** **The thirteen rates behind human throughput (13).** The claim that human behavioural
throughput is about 10 bits a second, and the eleven task rates the section quotes from 4.9
to 50 bits a second, are taken from Table 1 of Zheng and Meister's 2025 *Neuron* review,
whose full text was read. The primary studies behind that table, from Hick's choice-reaction
work of 1952 to the speech analysis across 17 languages, were not read here, so each rate is
cited as the review reports it rather than checked against its own paper. The review states
plainly that its figures should be read as rough estimates, and the section's conclusion
survives the whole range: at 4.9 bits a second the required field is 5.4 times under the
detection threshold and at 50 it is 1.6 times under, so every entry in the table lands in the
same place relative to the bound. What a reading of the primaries could change is the shape of
the distribution, not the conclusion.

**Check 25.** **The two 1950s papers behind section 34.** Lashley, Chow and Semmes (1951) and Sperry,
Miner and Myers (1955) are cited by title and citation only. PubMed returns no abstract for
either, and no open copy was reachable from here, so what section 34 reports about how the
gold foil and the mica plate experiments were built comes from Hunt and MacIver's 2026 review,
which quotes both. The quotations are specific enough to place the conductor at the cortical
surface, which is the only feature the calculation uses, and the calculation stands on its own
either way. What a reading of the originals could settle is how much of the surface the strips
and pins actually covered, which would turn the 167 micrometre figure from an upper bound into
a reconstruction. A library copy of either journal would close this.

**Check 26.** **Dyson's metabolic exponents (35).** Dyson (1979), *Reviews of Modern Physics* 51(3), 447,
is the source of the result that a cold civilisation's subjective time can be unbounded while
its energy use is finite, which section 35 uses to explain why a cold universe is no rescue.
The paper was read, but the exponents in its scaling of metabolic rate with temperature come
out garbled in the PDF conversion reachable from here, so the relation is cited through Krauss
and Starkman (2000), who restate it and whose own conclusion the section quotes. A clean copy
of Dyson's section III would let the exponents be quoted from the original. Nothing in the
section depends on the exponents themselves: the Landauer reading of the same question is
marked `Derived here` and is independent of them.

**Check 27.** **The rate at which a lineage loses consciousness (35).** The origin count in toy 35.5 turns
on a ratio nobody has measured: how much easier it is for a lineage to lose consciousness than
to gain it. The toy reports the break-even value, 0.080 with 25 phyla that would have had to lose it, and the whole
dispute between one origin and several sits on which side of that value the true ratio falls.
No estimate of it exists in the literature read for this study, in either direction, and it is
not obvious that any comparative method could produce one without first settling which living
animals are conscious. This is recorded as open rather than settled because the section's
conclusion, that the dispute reduces to one unmeasured number, would be overturned by any
published estimate.

**Check 28.** **What Li et al.'s plus-or-minus values are (31).** The xenon isotope paper is the single
strongest piece of evidence in this study for a quantum degree of freedom mattering to
consciousness, and its abstract is all that could be read from here. Two things in it need the
full paper. First, whether the printed ± are standard deviations of the animals in each group
or standard errors of each fitted ED50. The second is the usual convention for an ED50, and it
is the difference between a replication of 10 mice per group and one of 185. Second, whether
the paper propagated those uncertainties into the figures it calculated for xenon alone. The
printed values say it did not, because they are identical to the decimal point in both rows
while the means grow by 4.558, but a statistical note in the full text could say otherwise.
Toy 31.5 carries every reading rather than choosing one, and the section now reports the
measured row as well as the calculated one. A library copy of *Anesthesiology* 129(2) would
close this, and until it is closed the honest replication size is the worst reading.

**Check 29.** **Stapp's own deceleration papers were not read.** The 46 g figure and the 0.15 to 0.42 s
run durations come from NASA's *History of Research in Space Biology and Biodynamics*, part IV,
which quotes "roughly 46 g's at 500 g's per second rate of onset" and lists Stapp's own papers
in its notes. Neither *Journal of Aviation Medicine* 26 (1955) nor *American Journal of Surgery*
93 (1957) was reachable here. The conclusion in section 16 does not turn on the exact figure,
because the shortfall it prices is a factor of 3 to 51 and tolerance would have to rise by two
or three orders to change it, but the number itself is second-hand.

**Check 30.** **TON 618's mass (settled).** Two papers name the object, and both were read through
a reading tool. Shemmer et al. (2004), Table 2, give a log mass of 10.82, which is 6.6e10 solar
masses, from the H-beta line; toys 16.3 and 16.4 use it. Ge et al. (2019), Table 2, list 10.610,
which is 4.1e10; toys 16.1 and 16.5 use 4e10. Shemmer's warning is about masses taken from
the C IV line, which this one is not. Every conclusion in section 16 is anchored on M87*
instead, whose mass the Event Horizon Telescope measures, so TON 618 appears only as the far end
of a range.

**Check 31.** **How many patients the synchrony null rests on.** The 2025 adversarial test reports 31 iEEG
patients and 655 prefrontal electrodes for the maintenance analysis, and 29 or 28 patients with
583 posterior and 576 prefrontal electrodes for decoding and RSA, but the open copy read for this
study does not give a patient or electrode count for the posterior synchrony analysis itself. So
the patient-level bound computed for the offset null in section 5 cannot be computed for the
synchrony null in section 2, and only its Bayes factors are used there.

**Check 32.** **Whether the 0.75 s synchrony window is the longest or an example.** The paper writes that
the posterior synchrony effects were "early and brief (for example, less than 0.75 s)". The
duration arithmetic in sections 2 and 5 treats 0.75 s as the longest such effect, which the "for
example" does not establish. If the real window is longer than 1.0 s, only the 1.5 s stimuli can
bear on the prediction and the design tests it on one duration, not two.

**Check 34.** **The blind mediumship study's own statistics could not be read.** O'Keeffe & Wiseman (2005) is paywalled here, and the author's thesis, which holds the same study, reaches this machine with its results tables empty. The design is published and two secondary summaries agree on it, so section 18 prices the design with confidence. The count of 1 reading in 25 on which the intended sitter came top is second hand, from the British Psychological Society's research digest, which says "with only one exception", and from a paper database, which says "in 24 out of 25 cases, the wrong person actually rated the reading as more accurate". The paper's own test statistic and p value are unread, so the below-chance figure of $p=.027$ is this study's calculation from that count and not the paper's result.

**Check 35.** **The GPS standard's own UTC table could not be read directly.** The 40 ns figure the clock
ladder prices against is the 95 % global average UTC offset error asserted in the GPS Standard
Positioning Service Performance Standard, 5th edition, April 2020, at section 3.4.4 and Table 3.4-4.
The document reaches this machine, and its text extraction stops before that table, so the figure
here is the one the 2019 performance analysis quotes as the standard it tests against, which is a
primary source for the measured values (1.149 to 2.198 ns) but a second-hand one for the standard.
Nothing turns on the exact figure: the timing arm's margin is 131 at 40 ns and would still be 52 at
100 ns, so the conclusion that no arm is clock-limited survives any plausible correction. What is
not established here is the end-to-end error of a real receiver, which the sources say depends on
the antenna, the cable and the receiver, and which a laboratory running this protocol would have to
measure for itself.

**Check 36.** **Whether the true-memory sensory signature transfers to a target nobody showed the viewer.**
Section 32's witnessing test borrows Slotnick & Schacter (2004): true recognition of a shape draws
more activity in early visual areas than false recognition of a related one, and the authors say the
signature may not be accessible to awareness. Their own further analyses suggest the difference
reflects repetition priming, which by definition needs a prior exposure. On the witnessing claim the
viewing *is* the prior exposure, so the marker might transfer; on the construction reading there was
never an exposure, so it should be absent, which is what makes the test a test. What is not
established is whether a marker built from studied-then-tested shapes behaves the same way for a
target seen once, briefly, and not through the eyes. The paper's full text was not read here, only
the record and abstract through PubMed, so the strength of the priming interpretation inside it is
unchecked. Until that is settled the test is a proposal with a published method behind it rather
than a method ready to run.

**Check 37.** **How tightly the background actually holds the constants, and the amplitude it was not
read for.** Section 33's microwave-background pass uses three Planck abstracts and nothing
deeper. Two quantities it would have liked are not in them. The scalar amplitude is not in
the parameters paper's abstract, so the argument is made from the tilt alone, which is
enough for the point but leaves the sketch's missing amplitude parameter unpriced. And the
constancy of the fine-structure constant at recombination, which is the constraint that
bears on any account in which the laws are a settled habit rather than a fixed fact, is
quoted nowhere here: it has its own Planck analysis, which was not read, so this study says
only that such a constraint exists and gives no figure for it. A reader should treat the
line about the laws being constrained as a placeholder with a real measurement behind it
rather than as a number. **The numbers, added in 1.9.0:** Planck's own analysis (Planck intermediate results XXIV, 2015)
holds the fine-structure constant at the time of the oldest light to $(3.6\pm3.7)\times10^{-3}$ of
its value today and the electron's mass to $(4\pm11)\times10^{-3}$. Both are read from its abstract.

**Check 38.** **What the two published comments on the two-site EEG paper objected to.**
*Neuroscience Letters* printed two letters on Wackermann et al. (2003), by Kalitzin and
Suffczynski and by Thaheld, each with an author reply, and neither is reachable here. So
section 11 records that the paper drew published criticism and does not say what the
criticism was. Two readers who disagreed with the analysis are the natural starting point
for anyone designing the preregistered version, so this is worth reading before the
falsifier in that section is taken up. The same limit already applies to the two *Trends
in Cognitive Sciences* letters in check 14.

**Check 39.** **The two brain-size figures cannot be put on one axis from what was read.**
DeSilva and colleagues state their reduction as about a standard deviation of cranial
volume over 10,000 years; the reassessment states its slope in a cranial size variable
taken from 100-year means. Neither the spread of that size variable nor a conversion to
millilitres was read here, so section 34 reports the two claims as their authors state
them and does not say by how much they differ. The original 2021 paper was not read
directly either, so its dataset and its window are taken from the two papers that reply
to it. Reading the 2021 paper's own figures would close both halves of this.

**Check 41.** **The morphic-resonance study that was replicated, and the replication itself.**
The synthesis cites Roe and Hitchman (2011) from its research-portal record, which carries
the abstract but no DOI, and the paper was not read. Robbins and Roe (2010), the study it
fails to confirm, was not read at all, so the synthesis reports the failure and not what was
originally found. Both are in the *Journal of the Society for Psychical Research*, which is
not indexed where this study can reach it.

**Check 44.** **The shared-quantity registry addresses section files only.**
`docs/source/shared.tsv` lists, for each quantity, the sections that state it, and
`tools/check_shared.py` looks for those strings in `docs/source/sections/NN_*.md`. A
figure stated on a top-level page, the find-your-idea map, the synthesis, the methods or
the claims table, cannot be registered, so it has no gate. That is where the one stale
figure of round 55 was: for five rounds the map read 246 where the grid read 253, while
the synthesis and the claims table were both updated. A test now
holds that one figure on all three pages, which is a patch and not a fix. Fixing it means
letting the sections field name a page as well as a section, which changes the gate's
contract, so it is written down here rather than done quietly.

**Check 46.** **Twenty-five falsifiers still give a direction without a magnitude.**
The 97 sections list 433 predictions and falsifiers. 373 state a number or a formula a
measurement could come out against, and 17 say outright that nothing is predicted,
which is the honest answer where it is the answer. Another 18 would be settled by one
clear instance, so a sample size is the wrong question for them. The other 25 say an effect should
appear, or a region should carry the content, without saying how large an effect or how
many subjects, so a null result of any size reads as a failure to find rather than as a
refutation. That is the same problem this study diagnoses in other people's nulls, where
a null's strength is its denominator. Section 30's indicator audit was the first one
sized, because the arithmetic was already here: 16 indicators on a three-level scale, so
one system can only show agreement above chance at a kappa of 0.62 or more. Sections 17,
31 and 34 followed, and four of their bullets turned out to state a magnitude in words
rather than digits, which the gate's scan for digits had read as no magnitude at all;
that is why the sized count rose by more than the bullets rewritten. Section 20's
four came before them: 265 sessions for the presentiment arm, $2.9\times10^{8}$ bits an arm for the generator work, 110 events for an outside
replication of the global-consciousness result, and 2,336 respondents an order to catch a
QQ deviation of 0.05. Five more followed in sections 1, 2, 8 and 10, then sections 5 and 26, whose falsifiers
each had the number worked out elsewhere in the same section and did not cite it, and one
in section 32, whose falsifier for
the past case had not cited the trial counts the same section states: 966 a side to tell
the two arms apart, but 914 to show the destroyed-record arm within the whole claimed
effect of chance and 3,653 within half of it, because falling to chance is an absence and
needs a margin. Six in that batch
could not be sized, and the reasons are the useful part. Section 6's two need an effect
size for how mismatch responses scale with surprise and for how disrupting precision
changes perception, and the study holds neither. Section 10's attention-schema bullet
needs a lesion or stimulation effect size, and the study holds none. Section 2's
duration bullet rests on a window the Cogitate paper itself writes as "for example", so
there is no criterion to size against. Section 19's shared-universality bullet compares
exponents from neural recordings with exponents from survey data, and the section never
states the survey ones or their errors, so the falsifier rests on data the study does
not hold. The two added in version 1.17.0, in sections 94 and 96, wait for recordings and
follow-ups that nobody has made. Section 1's "or ruling out every version of it" cannot be sized either,
because the surviving collapse variants carry a free function rather than a free number.
Section 19's dissipation-density bullet needs no sizing, because it records its own
refutation by generalised seizures. What is left is mostly lesion, stimulation and no-report work in sections 4, 23, 25, 27 and
28, where the limiting quantity is not statistical power but how many patients with the
right lesion exist, and the study holds no case counts for any of them; section 25's is the
sharpest, because its dispute, Boly and colleagues against Odegaard and colleagues (both 2017), is
over how to read the same few lesion cases. The rest need the same treatment one at a time, and some of them will turn out not to be sizeable from
what is published, which is itself worth recording when it happens.

**Check 48.** **Vasiliev's own report has not been read.** The Faraday-cage claim that the shielding row and section 62 both lean on is taken from the Society for Psychical Research's encyclopedia, which sources it to a popular book of 1973 rather than to Vasiliev's own 1962 report, gives no trial count, and quotes a sympathetic reviewer's criticism that the experiments are not described in the detail a scientific publication would expect. *Experiments in Distant Influence* is not reachable from here. Until someone reads it, the number of trials behind the foundational shielding claim is unknown, and this study states that rather than repeating the claim as though it had a sample size.

**Check 49.** **The band that is actually open has been shielded once, by two sessions.** Of the five shielding and distance results, four bound the megahertz band and above, which no account of telepathy proposes, and one bounds the band below a kilohertz: Deep Quest, whose 170 m of seawater section 92 prices at 57.2 dB at 76 Hz, on two reported sessions. A mu-metal enclosure would close the open band for a few hundred dollars, and nobody has reported running one. Whether a null inside one exists unpublished cannot be established from here.

**Check 50.** **Whether the random-generator experiments whitened their output, and how, could not be read.** The profile page shows that one exclusive-or of two bits raises the bits a steady 1e-3 nudge needs by 250,000 times, and that exclusive-or against a regular template cancels a steady bias exactly. Whether the PEAR programme and the Global Consciousness Project applied either step to the stream they analysed, or only to a hardware calibration channel, decides whether their nulls bear on a steady nudge at all. Neither programme's instrument papers could be reached from here. Until they are, the arithmetic stands as a design lesson and not as a reading of their results, and the pages that cite it say so.

**Check 52.** **For 60 of the claims rows graded as read, the sources list does not say how the paper was read.** Found in the issues pass of 24 December. The provenance gate added earlier that day only looks at entries that state a figure in the sources list itself, so an entry that states none can still carry a section's figures on its authority, which is how the Transparent Psi entry escaped it. `tools/check_source_provenance.py` now counts these and fails if the number grows, so the gap cannot widen while it is worked down. Clearing it means re-reading those papers, one at a time, and writing what was actually read; writing a provenance note for a paper nobody has re-read would be worse than leaving the gap visible.

**Check 53.** **No one has coded a body of accounts for how the tunnel changes over time.** Section 14 now carries a falsifier that turns on the shape of the expansion rather than its duration, which is what makes it testable against accounts that were never timed. Nothing in the literature answers it. Feature *order* has been coded, with the tunnel treated as a single item (Martial et al. 2017 on 154 narratives, and a text-mining study of 158), and Drab (1981) coded whether the light grew, which is the nearest thing to it, and also coded felt speed of movement: 67 of his cases described movement, 12 at a slow to moderate speed and 24 very fast, as Blackmore and Troscianko (1989) report them. That is a different quantity, felt motion rather than the widening of the light, and one label per report cannot show a change within an episode, so it is no partial test. What it does show is that coders working on these narratives have been willing to record rate-like variables, which makes a time-course scheme look feasible rather than fanciful. What has never been coded is the course of a single tunnel: how it began, whether it widened evenly or in a rush, whether it ever slowed. The archives to do it on exist and hold thousands of narratives. Until someone does, this section's central prediction is well posed and untested, and the check is on the field rather than on this study.

**Check 54.** **Three things in section 16 rest on papers this study has not read.** The citation audit of version 1.6.2 resolved every identifier in the sources, and then asked a harder question of section 16: does the paper say what the section says it says. Three do not yet answer it. Walleghem (2025) is cited for the conclusion that outside operations cannot alter the records of observers inside; its abstract sharpens the cloning paradox and derives a no-signalling violation from the firewall argument, and says nothing of the kind, so the section now marks that reading as its own and open. Price (1972) is cited for a decay exponent of $t^{-(2\ell+3)}$, but the exponent depends on whether the multipole is in the exterior initial data or grows during the collapse, and on whether it is read at fixed radius, at null infinity or at the horizon; the case a brain's field belongs to has not been settled and the paper has not been read. And the 46 g deceleration figure is given by secondary accounts as the peak of a single run of about 1.4 seconds, which is not the 0.15 to 0.42 second durations quoted beside it. All three need the originals.

**Check 55.** **The only published speed estimate for the tunnel is unreferenced and does not add up,
and its source has not been read.** Section 14's curve exists because nobody has measured the
cortical wave speed. The one estimate in the literature comes from Cowan (1982), and this study
knows it only as Blackmore and Troscianko (1989) report it: that tunnels fill the visual field
"in about 2.5 msec, corresponding to a propagation velocity of 1 or 2 cm per sec", given, they
say, without data or reference. Those two figures contradict each other by about three orders of
magnitude, since 2.5 ms at 1 to 2 cm/s covers tens of micrometres, and the likely reading is that
seconds were set as msec. Cowan's own paper, in the *International Journal of Quantum Chemistry*
22, 1059–1082, has not been read here, so whether the fault is Cowan's or the report of it is
unsettled, and so is whether he gave any basis for the velocity. This check used
to add that no quantitative growth curve existed. That was wrong: Grüsser (1995) derived one for
migraine, and section 14 now says so. No readable copy of Cowan's paper has been found.

**Check 56.** **The aura data for section 14's test exists; whether it can be had is not known.** Mostly
settled in 1.9.0. Lashley (1941) has five timed positions of one aura, redrawn by Dahlem and
Hadjikhani (2009). Grüsser (1995) had drawings every one to two minutes. Hansen et al. (2013)
digitised more than 1,000 attacks drawn by one person over 18 years. What is left is getting the
digitised drawings, and nobody has been asked. Many of those auras did not run steadily outward, so
the test needs a rule, fixed beforehand, for which ones count.

**Check 57.** **Section 14 applies three magnification fits far outside the eccentricities they were fitted over.** Duncan and Boynton (2003), read in full for this study, fitted $M = 9.81\ \delta^{-0.83}$ between a most foveal stimulus at 1.5° and a most peripheral one at 12°. Toy 14.2 runs it to 90°, a factor of seven beyond its range, and uses it as one of three fits whose agreement is offered as evidence that the predicted shape does not depend on which fit is taken. Whether Horton and Hoyt's $17.3/(E+0.75)$ and Schira's $19.2/(E+0.77)$ were fitted over wider ranges has not been established, because neither paper has been read here; Horton and Hoyt is the fit the whole prediction rests on, which makes it the first thing to check. Partly answered in 1.9.0: Schira's measurements stop at 12° as Duncan and Boynton's do, Horton and Hoyt's own range is still unread, and Wu et al. (2012) measured out to 60°, where the half-radius comes to 80.0 % and not 84 %. Anatomy agrees in outline, the central 15° taking 53.1 % of the primary visual cortex in six brains (Adams, Sincich & Horton 2007). Beyond 60° the curve is still an extrapolation. If all three stop near 12 to 20°, then the agreement between them says only that they agree where they were fitted, the late part of this section's curve is an extrapolation from all three at once, and the half-radius and last-10° figures are weaker than they look.

**Check 59.** **No gate can tell a computed figure from an identity.** Version 1.8.2 found three toys printing a number that is true by construction and reads as a result: toy 8.3's $10^{-13}$ s at 1 nm, which is $1/\gamma$ for the scattering rate the toy is handed; toy 3.2's "whole chain still pure", which is $|\langle\psi|\psi\rangle|^2$ and so 1 for any normalised state; and toy 3.3's unitary-friend rate of 1.000, which is $|\langle+|+\rangle|^2$ because the unitary lab state is the state being projected onto. All three passed every gate, and they had to: a gate here holds a figure to the toy that computes it, and in each case the figure and the program agreed exactly. What none of them can ask is whether the program computed anything. The three were found by reading. The proof-reading of version 1.14.0 read every toy with this in mind and found more: toys 9.3 and 11.2 can come out only one way, toy 36.3 typed in what it said it worked out, toy 56.1 compared four formulas with themselves, and two more rows of toy 74.1 are nought by construction. Each is mended or says so now. One reading by an AI is still not a guarantee. A partial gate looks possible for the narrowest form, a printed quantity whose value does not change when the toy's inputs are perturbed, and that would have caught all three. Until something like it exists, the honest statement is that this study does not know whether any remain.

**Check 61.** **The trait the comparison turns on rests on one 1981 source, read second-hand.** Section 17 and the page of [every tunnel](every-tunnel.md#every-tunnel-from-inside-and-from-the-side) both divide the candidates by whether the bright region grows as the experiencer moves in. Drab (1981) is the only corpus known here to have coded it: 22 of the 30 tunnel cases that mentioned a light said it grew larger. That sample was gathered from interviews, correspondence, archives and published cases and was not NDE-specific, and this study has the figures through Holden and Loseu (2015) and a retrieval of Drab's own passages rather than from the paper itself. Two things would settle how much weight the trait can carry: reading Drab in the original, and finding whether Lerner and colleagues' corpus, which has coded 28 tunnels on other traits, codes change in the light's size. If it does not, nobody has coded this trait in forty-five years and the sorting on the front page of this study leans on one source. **Sharper since 1.9.0 and still open.** The group's *Frontiers* paper and its 2025 preprint do not code it, as far as could be read. A count made here of the 45 published descriptions found 31 people with a light: one that grew, one that pulsed and 29 with nothing said about size. Accounts that were never asked cannot close this check. Asking directly can: if Drab's 73 % is right, 28 people with a light and a definite answer would show it as more than half four times out of five.

**Check 62.** **Colour and passive self-motion are not scored.** Lerner and colleagues report that tunnels are mostly remembered without colour (22 of 28) and wide arches mostly in colour (27 of 31), and that felt self-motion appears in all but one of 28 tunnels and is almost always passive. Both are traits the comparison in section 17 could score across its nine structures, and neither is in the matrix. Scoring them means a judgement for each structure about what it predicts for colour and for the experienced mode of motion, which nobody here has made; adding them without that judgement would put numbers in the table that no one stands behind.

**Check 63.** **The cortical-noise prediction has not been tested against cortical blindness.** Any account that puts the tunnel in the retinotopic map of visual cortex predicts that someone with a destroyed visual cortex should not have one. A reviewer attributes the observation that this is untested to Blackmore and Troscianko (1989), which this study has read in full, but the point was not recorded at the time of that reading and has not been checked back against the paper. The prediction stands either way and is the sharpest test the cortical family has, because it does not need anyone to code a trait.

**Check 64.** **The Edinburgh sender result in section 32 has no source.** The section says hit rates at Edinburgh were 34 % with a known sender and 34 % with no sender, and neither the section nor the sources list says where that comes from. It has been in the study without one since the section was written, and no gate caught it because every citation gate looks for an author and a year and the line names neither. Until the paper is found and read, the line should carry no weight. The section's conclusion that senders do not matter rests on the SRI, SAIC and autoganzfeld results beside it, which are cited.

**Check 65.** **Section 22 does not use a published estimate for how fast non-equilibrium matter relaxes.** Its table lists nonlocal hidden variables out of quantum equilibrium as carrying no laboratory bound. Towler, Russell and Valentini (2012), *Timescales for dynamical relaxation to the Born rule* (arXiv:1103.1589), compute in simulation how quickly such matter settles, and find a roughly exponential approach that is faster the more energy states are involved. That is a cost for the idea and not a laboratory bound, so the table is not wrong, but a warm brain has a great many states and the option may owe an explanation of why it has not relaxed. The abstract was read first and the paper later through a summary. **Worked out in 1.9.0:** about one crossing time by the paper's own estimate, 0.6 to 3.9 picoseconds for atoms in a nanometre at body heat (its simulations with few energy states ran up to some hundreds of times longer), so the departure would have to be renewed some $5\times10^{14}$ times in one session (section 41). It assumes that a result for simple boxes carries over to tissue, which is what stays open.

**Check 66.** **How many predictions the London registry's two best senders sent.** Section 42's nearest lead is that two people held 12 of its 18 hits. If they also sent about 45 % of everything it means nothing, and no source found here gives the number. The registry's own papers would.

**Check 67.** **Whether the bunch at 34 to 37 weeks is more than chance.** Section 44 grouped three changes in the preterm brain after seeing them. Nothing tests whether three such dates would fall that close by luck.

**Check 68.** **The trait scores for people and stars have one scorer.** Section 45's chart and its alignment score are this study's own marking. The rule is written down in `data/section45_scoring_rule.md`, so a second scorer who has not seen the result could check it.

**Check 69.** **The round-trip remainder has missed three tests.** Twice on scalp recordings of people and once, with a related measure, inside 17 mouse brains, where it went the wrong way. The rule and the bar were fixed beforehand each time. The two scalp tests are weaker than they look, because 24 of the 29 clear answers from people woken out of that sedation told of an experience, so waking was set against dreaming and not against blankness. What is still untried is section 52's own measure on recordings from inside human brains, sorted by what people report on waking, and nobody should expect much of it now. Any study that reports time asymmetry as a sign of loops has also to say how it tells news going round from news passing along.

**Check 70.** **What the inside of a reported gap is like has never been asked during one.** Section 43's first test needs a willing practitioner and a soft voice. Every study read here asked afterwards.

**Check 71.** **Many sources behind sections 40 to 61 were read as abstracts or summaries.** The sources list says which, one by one. Those that carry the most weight and most need a full reading are Dreier et al. (2018) for section 40, Trautwein et al. (2024) for section 43, Rossi Sebastiano et al. (2026) for section 44 and Santander et al. (2025) for section 52.

**Check 72.** **Does any star change earlier than its partner's pull explains?** Section 53's one test for getting ready beforehand. It needs close pairs on stretched-out orbits, and a comparison with tide models that already predict some early brightening (arXiv:2404.08774). No thorough search was made for an earlier attempt.

**Check 73.** **Nobody seems to have carried a change of colour round the ring.** Section 58's cheapest test, both ways, on a calibrated screen.

**Check 74.** **Settling time against thinking speed, in the same people.** Section 57's price of agreement stands or falls on it, and open data sets hold both measures.

**Check 75.** **The flat pattern's share in recordings of trained meditators.** Section 57's still note needs it, and the recordings exist.

**Check 76.** **Whether anyone has measured three rungs of the ladder.** One paper on confidence in one's own confidence could not be opened (sections 25, 56 and 58).

**Check 77.** **Windings of brain waves during slow anaesthesia.** Section 58 says they go in whole steps.

**Check 78.** **Why the spread of scores in Escolà-Gascón et al. (2023) is too small.** People's scores differ by 1.9 where fair draws need about 2.6. It may be a slip in reporting. Until it is explained the result carries no weight here (section 60).

**Check 79.** **Whether the 20.7 % first-try rate online is a picture habit.** The paper behind it did not check (section 60).

**Check 80.** **Eleven tries.** The copy of Kolodziejzyk's record has 3,000 right where the published share means about 2,989. The gap is too small to change any result and is not explained (section 60).

**Check 81.** **The Inuit shaman-light is second-hand.** Section 61's table cites it from a popular article. Rasmussen's own book should be read before it is quoted.

**Check 82.** **Words planted during a possession trance.** Section 55 found no study that did it. It needs the consent of the community that holds the practice.

**Check 83.** **What the author's word "consciousness" covers.** Section 59 uses it for knowing that one exists in one place and for something apart from self-awareness in another. Also left open there: whether the root is aware, and whether it lies beneath the laws or can break them.

**Check 84.** **Two split-brain studies disagree, and one of them was read only as an abstract.** Pinto et al. (2017) found two people who answered for either side with either hand; Bekir et al. (2025), now read in full, found three who could not. Whether the first two were passing cues is open.

**Check 85.** **How many ordinary dead people does a child's words fit?** Section 66's cheapest next step for the past-life cases. It needs the statements that were written down first and a list of the dead of the same district, and nobody seems to have done it.

**Check 86.** **The Schouten and Stevenson figures are second-hand.** Section 66 gives 76.7 and 78.4 % from an encyclopedia. The paper of 1998 should be read before they carry weight.

**Check 87.** **The accounts had one reader, a machine.** Sections 68 and 69 rest on marks made once, by rules that are kept in `data/`. A person who has not seen the results could mark a sample. New people should also be asked, with an open question first and then questions that include things nobody has ever reported.

**Check 88.** **The author's view needs one more sentence before its core can be tested.** Can the root be felt when there is nothing in it to feel? Section 67 tests both answers and can't choose between them.

**Check 89.** **The empty mind still needs its pulse.** "Neural correlates of pure presence" (Boly et al. 2024) has now been read. It records 22 meditators in the state that section 85 wants to test, and finds neither the slow waves of sleep nor the fast waves of a busy brain. It gives no magnetic pulse, and the pulse is what the theories disagree about.

**Check 90.** **Section 85's ratings have one reader.** A second, who has not seen them, should mark both tables again.

**Check 91.** **Seven dates in toy 65.1 rest on general knowledge.** The sources list names three of them. The medians would have to move a long way to cross.

**Check 92.** **The test of 1977 that section 3 now cites was read about, not read.** Neither was any later repeat of the version of 2003 found.

**Check 93.** **Two of the new sections rest on one reader's judgement.** Section 86 decides what counts for or against the author's theory, and section 89 sorts 23 signs. Both lists are in `data/`. A second reader who has not seen the results should mark them again.

**Check 94.** **The question sheet needs an ethics board, and its six made-up items need a search.** Before anyone uses section 88's sheet, someone should make sure that no published account holds any of the six, and that the care page's numbers are current.

**Check 95.** **How often does fainting give a light?** Section 89 finds this to be the number that near-death counts need most. A first count is in: 2 of 22 volunteers who were made to faint, and none of a border (Martial et al. 2024). Lempert et al. (1994) found that 60 % of 42 saw or heard things, with no count for lights. Twenty-two people allow anything from 1 to 29 %, so 200 are still needed.

**Check 96.** **The scores of 2022 and the choices of 2016.** Section 86's test of a push on everybody used puzzle scores, with one step that departs from its plan. The record of 30 November 2016 would be the better test, and this study could not reach it.

**Check 97.** **Does what the brain shares with itself live on an edge?** Section 65's mark for an edge is met by electrodes with no edge between them, so the scalp can't answer. Recordings from inside the brain could: neighbouring contacts should share less for their number than contacts picked at random, in most awake people. On the scalp they do, 0.34 against 0.43, but blurring through the skull would do that alone.

**Check 98.** **The bold ideas have had one reader (90).** One AI reader wrote the list of 119, set the rules and gave every mark, and had read the study first. A second reader with the same rules should mark the ledger without seeing the scores. The prediction is that at least four of the same seven end in the top ten.

**Check 99.** **Two sets of numbers are copies of copies (92).** The measured fields for eight people come from a public collection that gives them as CC BY 4.0. The licence on the authors' own store was not seen, and neither copy was compared with the other. The older people's tables were typed by the collection from a handbook. Someone should run the walk again from the authors' own files.

**Check 100.** **The outer turn needs new eyes (92).** The strongest number in section 92 was seen after the marked test failed. Eight new people measured on one grey would settle whether strong colours turn with the walk by 60 degrees or more. The screen test is built (`docs/rings-to-play-with.html`), has been checked only by a program, and no results from people are in.

**Check 101.** **Section 96's published counts are mostly second-hand.** The gaps between lives and the share of solved cases come from the Psi Encyclopedia, Baker's percentages from a later paper and a reference page, Spanos's 35 of 110 from a summary page, and the Brazilian survey from a news report. Greyson (2021) and Gibbs (2025) were read through a page tool. Stevenson (1986), Cook et al. (1983), Baker (1982), Spanos et al. (1991) and Barker & Pasricha (1979) should be opened before any of them carries weight.

**Check 102.** **Has anyone looked for a living match?** Section 96 found no report of a child's "past life" being searched for among living people. One careful search of the unsolved cases would tell.

### Settled, item by item

**Check 1.** **Citations marked `*verify*`.** None remain. The study began its review rounds with 43 marks and now carries none: the gate `tools/check_verify.py --reconcile` reports zero and finds no mismatch between the text and Sources. Three details were cleared in the fourth review and each is recorded where it stands. The late-time luminosity of a collapsing body, formerly cited to Misner, Thorne & Wheeler (1973) without a section number, is now derived in the study from the instability of the circular photon orbit (section 16, toy 16.1), so it rests on no citation. The volume and pages of May et al. (1990) agree across two independent lists, one of them the first author's own organisation, though the journal's own record was not seen and the paper was not read (section 18). The Clinton–Gore percentages are confirmed from Wang and Busemeyer's own prose, with the yes-or-no-only recomputation from their Table 1; Moore's own table is still unread and one preprint's table disagrees with the three sources that agree (section 20). Anything reported from a source that could not be read is now said to be so in place of a mark.

**Check 4.** **Tunnel frequency in prospective NDE studies.** Settled for van Lommel et al. (2001): 19 of the 62 patients with an NDE (31 %) reported moving through a tunnel (Table 2, read in a reprint of the study). AWARE (Parnia et al. 2014) does not report a tunnel share that this study has found.

**Check 5.** **Settled in 1.9.0: the Greyson scale items.** Read from the University of Virginia's description of the scale. It has no item for a tunnel, none for sounds beyond an unidentifiable voice, and nothing on a light changing size. Section 14's summary and section 17's last falsifier said otherwise and are corrected.

**Check 12.** **Figures. Settled.** The figures under `figures/`, 574 of them and about 55 MB in all, stay in the repository, because the study's author asked for them so the pages have a visual side. Every one is shown inline on the page where its toy is discussed, with the toy's own title as its alt text rather than its filename, and the build regenerates them, so a figure cannot go stale against the number beside it. `tools/check_figures.py` fails if a page shows a figure that is not on disk, if a figure on disk is shown by no page, or if the total passes a 50 MB budget (45 MB until version 1.14.0).

**Check 20.** **The evidence-grade pass (all sections).** Every piece of evidence in every section now carries its evidence grade, checked by `tools/check_grades.py`, which also fails if a grade disagrees with the claims table. Three grades were added to the methods table to do it honestly: Textbook, Argument and Expert statement, because a standard physics result, a published philosophical argument and a signed declaration are none of them peer-reviewed measurements. Both of the things this pass left to settle are now settled. The tryptophan superradiance result is published: Babcock et al. (2024) is *Journal of Physical Chemistry B* 128(17), 4035-4046, doi:10.1021/acs.jpcb.3c07936, read in full through PubMed Central (PMC11075083), so it is graded Peer-reviewed in the section and in the claims table. Its wording was tightened at the same time: the fluorescence quantum yield is what was measured, and superradiance is the reading the authors give it, which is how a later review of the same work describes it too. The New York Declaration was graded Peer-reviewed in the claims table and is now graded Expert statement, which is what it is. Five lines carry no grade because each reports an absence of evidence. The gate was then widened twice. It first read only the lines in a section's evidence list, which left 12 graded lines elsewhere unchecked, among them four that close with their grade rather than open with it; it now reads a grade in either place, so every graded line is held against the claims table, 112 of them when the gate was widened and 538 as the study now stands. It then gained a fourth check, that a line graded Peer-reviewed or Replicated names at least one source the sources list gives a journal or a DOI for. That found one real fault: the neural-field result in sections 14, 15 and 17 was cited to arXiv:2207.03901, which has no journal version. The same results are published in two papers, now cited in its place: the MacKay effect in *IFAC-PapersOnLine* (2023) and the Billock and Tsou funnel in *Discrete and Continuous Dynamical Systems - B* (2024). Reading them turned up a distinction the study had missed, and the sections now carry it: one model reproduces both illusions, but not by one mechanism, because the MacKay effect comes out of the linear part and the funnel out of the nonlinearity. Only the abstracts and the arXiv journal records were read, not the two papers in full.

**Check 23.** **What the three orders of magnitude are in (4). Settled in version 1.8.5, for cortex.**
Faisal, Selen and Wolpert (2008) state that Johnson noise and shot noise are "three orders of
magnitude smaller than channel noise in CNS neurons", and do not say whether that compares
voltages or noise power. A measurement answers it for the cells section 4 is about. Jacobson and
colleagues (2005, abstract read) recorded the whole membrane noise of layer 4 to 5 pyramidal
cells in rat neocortex at 0.19 to 0.54 mV. Read as voltages, the three orders would make channel
noise alone 13.1 mV, 24 to 69 times that. Read as power it is 0.41 mV, inside it. This check used
to say that nothing in section 4 turned on the answer. It did: the page went on to call the
brain's own field hopelessly faint, and that was withdrawn in the same version. What is still
open is the comparison made in one preparation: the field, how far it moves the membrane, and the
membrane's noise, all measured in the same awake cortex.

**Check 33.** **A toy accepted a parameter and ignored it, for how long is not known.** Toy 13.3's `power()` took an `alpha` argument and then used a hard-coded critical value of 2.5758, so every call that asked for a different significance level silently got the 0.005 answer. The toy's own printed figures happened to use 0.005, so nothing it ever published was wrong, and the fix reproduces them to four decimal places. All 190 files of toys, tools and tests have now been scanned for the same fault, by walking each function's syntax tree and checking every parameter against every name the body reads. Eight turned up. Six were vestigial: a random generator handed to two functions that build their own, and four values handed to figures that plot something else. Two mattered. `tools/recurring_structure.py` took the amplitude its section 29 integration starts from and ignored it, starting at $10^{-3}$ instead, and that start is what sets the slowing exponent the synthesis reports for sections 14 and 29, so an exponent of 1 reads as 0.91. `toys/_phi.py`'s `cut_probs` ignored the half of the cut it is named for, which left `phi(nodes=...)` comparing an uncut distribution with a cut one: on a four-node system whose first two nodes are driven from outside, it returned 0.919 bits for a subsystem whose $\Phi$ under the measure's own exclusion rule is zero. Nothing published was wrong, because no toy ever passed `nodes`, which a search of all eleven call sites confirmed. The same gate was then pointed at named constants, read across files so that the shared physical constants pass, and found four more values written down and never used. One of those mattered too: section 31's toy held the published standard deviation of the silent $Q_{10}$, $\pm0.59$, and never carried it into the functional share that section quotes, which is why that share was given as 61 % with no range. `tools/check_unused_params.py` now bars both halves of the class, on 190 files and 543 constants, and four tests fence the repairs, one of them by planting a fault and checking that the gate fails on it. That cousin was settled on 22 December by `tools/check_ignored_returns.py`, which found 36 of them. Every one was a block function that prints a figure into the README, and no test called any block function at all, so the printed figure and the tested figure travelled different paths everywhere in the study. No number proved wrong, but nothing would have caught one. The test suite now calls all 39 block functions and reads what they return; what is left of the fix is check 42.

**Check 40.** **Seven section pairs shared a citation while the synthesis grid marked nothing.**
`tools/check_evidence_overlap.py` listed them: 9 and 11, 9 and 16, 14 and 16, 17 and 29,
24 and 34, 29 and 31, and 29 and 32. Settled on 22 December by judging each on its
mechanism rather than on the citation, which is what the check asked for. All seven
turned out to be relationships the grid had missed, so all seven are now marked +, each
with its own entry in the list of what the marks mean, and the summary line then read
253 pairs where it had read 246. The caution that prompted the check still holds: two sections
can use one complexity measure without standing or falling together, and 29 and 31 were
marked only because both claim that measure orders conscious states, not because both
use it. What is left is the same class one level down, the 48 unregistered figures of
check 43.

**Check 42.** **Settled: every block figure a section states is now pinned to a recomputation.**
`tools/check_ignored_returns.py` found 36 functions returning a value that nothing read,
and the test suite then called all 39 block functions and checked every number they
return is finite, which proves each return is reachable but not that it equals what the
module's own helpers compute. Four were compared that way and the rest were not. Deciding
which of the 39 were in scope needed the answer to a question nobody had asked: which
returns a section actually quotes. Running each block and searching its section for the
figure it returns gives 28 that do and 11 that do not, and the 11 return an intermediate
no section states, so leaving them out is this check's own wording rather than a
shortcut. All 28 are now compared with what their module's helpers compute. Two of the
28 come from seeded draws rather than from a helper, and for those the comparison is that
the draw reproduces, which is what there is to compare. One of the 28 returns its own
input ladder, so the comparison goes through the helper that turns that ladder into the
two figures the section states. Nothing had drifted. What remains is a smaller question
than the one this check asked: the 11 unquoted returns are held only as reachable and
finite, which is all a figure nobody reads needs.

**Check 43.** **Settled: all 48 were judged, and 13 of them were one quantity.**
`tools/find_unregistered_figures.py` listed 48 numbers appearing in more than one section
and absent from `shared.tsv`. When this check was written, every one examined was two
quantities sharing digits, and the guess was that the rest would be too. They were not.
Thirteen are genuinely one quantity and are now registered: the human neuron count, the
Landauer cost of a bit at body temperature, Planck's Hubble constant, the bound on a
non-linear term in quantum mechanics, the Margolus-Levitin operation budget for a
lifetime, the two accountings of how many nodes a phi calculation allows, the age of the
universe, the cortical temperature at electrocerebral silence, the shortest length scale
gravity has been tested to, a screened room's attenuation at 1 MHz, the magnetophosphene
threshold, and the 355 of a target's 357 address bits that the pool supplies rather than
the channel. One of those, the operation budget, section 33 states while naming section 32
as its source, so the two were already one figure in the study's own words and not in its
registry. The registry now holds 106 quantities across 188 section statements. The other
35 coincide in digits only, and three of those are not figures at all: a journal volume
number, a DOI and a toy's number read as a decimal. Four were read in full context because
the one-line view was not enough to tell, and the rest were plain from their units. What
it cost to settle was one evening, against the round that wrote the tool and found six.
The broader point stands: the registry can only hold what someone registered, so the
discovery half has to be run, not assumed.

**Check 45.** **Settled in part since: three ideas a searcher would type had no content to point at.** Out-of-body experience is now in sections 43 and 45, and the split brain in sections 7, 41, 49, 52 and 57. Deja vu is still without a section: section 57 mentions it in one line, as one free setting let go, and nothing here tests it. That is a gap in scope and not an error.

**Check 47.** **Figures the study states about itself, on pages no gate addressed.** Round 63
found open check 46 three rounds behind the methods page on the same count, because the
falsifier gate read one page of the two. Looking for that fault deliberately found two more:
the limitations page said the synthesis grid holds 180 pairs when it held 268, and the
record of the evidence-grade pass said all 112 graded lines are held when there are 231. Both
are fixed, and `tools/check_self_counts.py` now works each figure out from the thing itself
and fails where a page states another value. It covers the grid's pairs, the graded lines,
the claims rows, the registered quantities, the toys and the sections. What it does not cover
is a figure stated in words no pattern of its own matches, and the honest reading is that
more such statements exist: the gate holds the wordings the study uses today, not every
wording it might use. A sentence that deliberately gives an earlier round's figure is
recorded in the tool with its reason rather than counted as a fault.

**Check 51.** **Settled in round 79: every figure in the claims table is now recomputed.** The gate `tools/check_claim_figures.py` checks each figure a claims row states against the output and the source of the toy that row cites. Eleven figures once failed it, each checked by hand and recorded with its derivation, because each was arrived at in the prose: unit conversions, an antilog, and divisions of two figures from different toys. All eleven now sit in the toy that cites them, and the gate passes with nothing excused by hand across 378 figures in 130 rows. Moving them turned up two faults the hand checks had been covering. The claims table stated the pooled EEG timing arm at 2,729 trials a pair where its own section and its own toy both say 2,684, so the table contradicted the page it summarises and the note excused it as a figure the toy "argues against rather than computes", which was not true. And the gate itself matched a toy's number anywhere in a cache filename, so in sections 1 to 5, where a section number and a toy number can collide, it read that section's first toy while judging a row citing a different one: section 5's posterior of 83.1 per cent was recorded as prose arithmetic when toy 5.5 prints it. Both are fixed. The lesson is recorded in the gate: a hand check is a promise that someone looked, and these two slipped through exactly there.

**Check 58.** **Settled in version 1.10.1: the 60 fs for electronic coherence in a photosynthetic protein.** The abstract of Duan et al. (2017) was read through PubMed. It gives "rapidly decaying electronic quantum coherence on a timescale of 60 fs" for that protein at ambient temperature in water, which is the figure and the quantity section 8 states. It also says the result gives no hint that such coherence plays any part in the biology. The comparison with Tegmark's microtubule estimate, $10^{-13}$ s against $6\times10^{-14}$ s, therefore stands on a figure that has been read.

**Check 60.** **Settled in version 1.10.1: section 1's account of Gassab et al. is right, with one addition.** A reviewer reported that the 2025 review centres on the Posner model and doubted that it proposes the tests section 1 credits it with. It was read in full through PubMed Central. It does both. It centres on Posner clusters, and on microtubules it proposes measuring a shared excitation through interference in the light from separate blocks, and checking the superradiance by time-resolved spectroscopy. The journal printed a correction in 2026, which was not read. Section 1 now names the paper's main subject as well.

### Settled in the consistency pass

Three sections disagreed with another section about the same quantity. Each was
settled by recomputing it in code and making every section quote the computed
figure, and each retired figure is now barred by `tools/check_shared.py`.

- Trial counts (13 and 32): sections 13 and 32 gave 470 and 464 trials for the
  same test, one arm against chance at $h=0.32$ against $0.25$, one-sided
  $\alpha=0.005$ with 80 % power. Neither was a different calculation. Toy 13.3
  searched $n$ on a grid of 10 and returned the first grid point at or above the
  true figure; toy 32.5 printed the closed form unrounded, 464.07. Both toys now
  use one formula, toy 13.3 searches every integer and checks its answer against
  the closed form, and the figure is 465 in both sections, because a design runs
  whole trials and 464 of them reach a power of 0.7999. The counts derived from
  it moved with it: 592 an arm under the family-wise correction, 2,368 in all,
  and 1,932 for the record comparison.
- Searching for the address (32 against 33): section 32 said a search over the
  357-bit address space is impossible, full stop. Section 33 priced it and found
  it is not: 1.4 kg at the Margolus-Levitin bound clears $2^{178.5}$ tries in
  half an hour with a factor of 1.26 to spare. Section 32 now says what is true,
  that the search is beyond any neural rate by 34.5 orders, and the conclusion it
  was drawn for is unchanged, because a channel that cannot search still has to
  be told where to look.
- The solar system's speed through the microwave background (22 and 33): toy 22.2
  used 370 km/s and toy 33.4 used the measured 369.82 km/s, so the antipodal
  simultaneity window read 53 microseconds in one section and 52 in the other.
  Both toys now use the Planck dipole value and both sections read 52.4.

Then the gate was widened past the sections, because the claims table, the
synthesis grid and the toys themselves repeat what the sections say and are
where a corrected figure is likeliest to survive. It found five more at once:
the retired ganzfeld rate and the old speed through the microwave background in
the claims table, the old speed again in toy 22.2's own docstring, the retired
ganzfeld rate in a line toy 22.3 prints, and a third reading of the simultaneity
window, 52.1 microseconds, in the synthesis grid.

The widened gate then caught a disagreement that had nothing to do with the
three above. Toy 22.5, now toy 62.4, held the preferred-frame timing swing as a hardcoded
52.0 microseconds while toy 22.2 computed 52.4 from the measured speed, and
neither matched the 52.1 the grid reported. That toy now derives the swing from
the speed and the baseline rather than copying it, so the two toys cannot drift
again, and the figures that hang on it moved with it: the offset is 52.4
microseconds across the Earth and 74.1 ns on Salart's 18 km baseline, the timing
arm needs $4.83\times10^6$ trials against a 30 ms button press and
$1.34\times10^5$ against a 5 ms EEG marker, and pooling across fifty pairs
brings the EEG version to 2,684 trials each. Nothing the section concludes
changes: the arm was already out of reach with a person in the chain, and it
still is.

Two more were caught on 18 December, when the frameworks in section 22 were
asked for a rate rather than a quantity. The first is the same fault as that
toy's: toy 13.2 held the antipodal ceiling field as 2.718e-06 mV/mm, a rounded
copy of the figure toy 22.4 derives from the brain's 20 W, and the rounding
moved the published effect's margin off its derived value. Toy 13.2 now derives
the field, and a test holds the two toys to one value and to the square relation
between the field reading and the rate reading. A second rounding of the same
kind survived that fix and was found in the pass of 18 December 2026: both toys
printed the margin to one decimal, as 96.5, and section 22 then squared the
printed figure, which is 9,312 rather than the 9,303 the capacity formula gives.
Both toys now print 96.45 and both sections state it. The second is not a number at
all. The candidate table in section 22 described non-linear quantum evolution as
"unbounded in principle, since the signalling is not rate limited", in a row
whose next cell quoted the bound that limits it. The cell now gives the rate that
bound allows, 5.8 µHz (written as pHz until version 1.14.0, which made the bound
look a million times tighter). Neither of the two corrections of that day changed a
conclusion; the later one did, and section 22 says how.

One near-miss is left alone: 42.5 ms is the light delay across the Earth in
section 22 and the onset of the V1 response in section 26. Those are different
quantities that happen to share a number, which is why the file keys on the
quantity and not on the digits.

### Settled in the fourth review

- Tidal thresholds (16), formerly open check 6: settled. The three illustrative values (1 g, 30 g, 10 kPa) are gone. The two injury values are replaced by the Lagrangian strain thresholds Bain & Meaney (2000) measured in vivo on the guinea pig optic nerve (0.13, 0.18 and 0.28 for electrophysiological impairment; 0.14, 0.21 and 0.34 for morphological damage), converted to a tidal gradient with the shear modulus Budday et al. (2017) measured for human brain tissue (0.4 to 1.4 kPa, so $E=3G$ is 1.2 to 4.2 kPa). The conclusions hold and get sharper: for a 10 $M_\odot$ hole the brain is impaired at about 85 $r_s$, as the old figure had it, but the tidal finale is about 23 ms rather than 290 ms, a factor of 13 below one moment of conscious access instead of about equal to it. The modulus range is now the dominant uncertainty and is reported with every number. The remaining gaps, stated in the section and in the toy's limits line, are that the thresholds come from a guinea pig optic nerve rather than a human brain, that neither source tests tissue in free fall, and that the brain is modelled as a free column of tissue rather than an organ in a skull. The 'felt' threshold has no literature value and is now derived instead: 1 g across a 1.8 m body is a pull of 161 N at the waist, 23 % of a 70 kg body's weight on Earth.
- AI section (30), formerly the blocking part of open check 15: re-checked on 17 December 2026. The peer-reviewed version of Butlin et al. is *Trends in Cognitive Sciences* 30(6), 488–501, in the June 2026 issue and online since 10 November 2025; the study had dated it 2025 and now dates it 2026. Two letters in the same journal were found and confirmed (30(7), 573–574 and 575–576), and two newer frameworks were read: arXiv:2609.35618, whose Bayesian treatment of the same indicators spreads current language models from below 0.01 to about 0.8, and arXiv:2512.19155, which lesions the mechanisms in small agents. The section still makes no claim about any deployed AI system, and nothing found changes a conclusion. What is left of the item is narrower and is now open check 14.
- BMV geometry (12), formerly open check 16: resolved. Toy 12.4 and Bose et al. (2017) use the same geometry. The ratio of the two branch phases is fixed by the geometry alone at $(d+\Delta x)/(d-\Delta x)=3.50$, and the paper's quoted pair ($-0.2$ and $0.7$ rad) and the formula's exact values ($-0.126$ and $+0.440$ rad) both give 3.50. The difference is the mass: the paper gives it both as about $10^{-14}$ kg and as a diamond sphere of radius about 1 µm ($1.47\times10^{-14}$ kg), and its quoted phases correspond to $1.26\times10^{-14}$ kg, a 0.95 µm sphere, between its own two statements. The toy now prints both branch phases in the paper's notation, the geometric ratio test, and the $r^6$ sensitivity; section 12 states the same.

### Settled in the third review

- About 120 citation marks cleared against the original papers, books or catalogue records, with corrections where the text had drifted (among them Feferman 1995, Casali et al. 2013, Chiang et al. 2019, Tsuchiya et al. 2015, Cohen & Dennett 2011, Storm et al. 2010, Brown, Lee & Rho 2008, Reimann et al. 2017, the PEAR pseudo-random results and the Guerrer preprint). New sources were added where the text named none (predictive processing, mismatch negativity, Lodge, modern aether bounds, island papers, Lucadou's model, May's view, analytical overlay, extra-dimension bounds).
- Kellehear: the 2008 census confirms that "the tunnel experience was not described in most non-Western accounts".
- BMV parameters (toy 12.4; the phase geometry is reopened as open check 16), Tegmark's decoherence formula (toy 8.1) and the Michelson–Morley bound (toy 11.1) match their sources; the toy 12.4 docstring is updated.
- Placeholder parameters (toy 14.5, section 15): no data exist to fit them, so they are presented as shapes only, with the sensitivity sweeps showing which claims depend on the values.
- Section 16: LIGO–Virgo–KAGRA find no post-merger echoes (arXiv:2603.19021 [preprint]); Penrose's information-loss view is cited to *Cycles of Time*; Kerr clocks added to toy 16.1.
- Section 19: brain glucose for sleep and propofol taken from PET studies; Meshulam's exponent (1.4 ± 0.06) and Chaisson's values confirmed; Smolin's bound is in tension with two-solar-mass pulsars, as its own supporters said it would be.
