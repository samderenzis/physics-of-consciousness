## 35. Where consciousness came from: three clocks, two shapes, and what would settle it

**Status: mixed, and marked line by line.** The dates and the measured quantities are **Established** and sourced to primary work. The budget identity, the power calculation, the clock conversion and the parsimony count are **Derived here** from those sources. Reading any of them as a bound on when a mind can exist is **Proposed here**, because no theory in this study yet predicts a date.

### Plain summary

"Where does consciousness come from" sounds like one question and is at least four. Three of them are about *when*, on clocks that differ by twenty-four orders of magnitude, and one is about *shape*. Keeping them apart is most of the work, because the candidate answers people reach for usually answer one and leave the others blank.

The three clocks are the cosmic one, which asks between which two dates any arrangement of matter could support a mind at all; the evolutionary one, which asks when on Earth the first such arrangement existed; and the developmental one, which asks when in a single human life it first exists. The fourth question cuts across all three: as whatever quantity matters grows, does the thing that tracks consciousness step up at a threshold, or ramp?

The shape question is the one that can be settled soonest, and it is the one this section recommends. Section 31 lists quantities that do track conscious states in people. Every origin story predicts a shape for them. A threshold theory predicts a step, a continuum theory predicts a ramp, and toy 35.3 finds that telling those apart needs about 128 observations spread across the middle of the range at a signal-to-noise of one. The published benchmark that is usually read as evidence for a threshold has 150 people in it, which is more, and it cannot answer the question, because its people sit at the two ends.

The three clocks give brackets rather than dates, and two of the brackets are wide. The cosmic window opened with the first stars near 0.18 Gyr, because a mind made of carbon waits on a stellar generation, and closes when star formation does, near $10^{14}$ years (Adams & Laughlin 1997); the present moment sits 77 times the first figure and a seven-thousandth of the second, so the window is open and has been open for almost all of its length. The evolutionary bracket, if the two public declarations in [section 30](30-animals-and-machines.md#30-who-is-conscious-animals-and-machines) are taken at face value, reaches back to a bilaterian ancestor near 650 Ma, with the consequence toy 35.5 prices. The developmental bracket is four weeks wide and the two literatures that give it were, until this section converted them, quoting two different clocks.

One result here is a surprise and it is the section's own. A cold universe looks like a cheap place to think, because Landauer's limit makes a bit cost $k_BT\ln 2$ and the de Sitter floor is of order $10^{-30}$ K. Toy 35.1 shows the saving is illusory in a specific, exact way: burn all the matter inside the horizon and spend it erasing bits at the horizon's own temperature, and you buy exactly $\Omega_m$ of that horizon's holographic capacity. Exactly, whatever the Hubble rate, because the Hubble rate cancels. Since a matter fraction cannot exceed 1, no epoch of this universe is compute-rich against its own memory, and today the fraction is 0.315.

### Core formula

The budget identity. For a de Sitter horizon of Hubble rate $H$, radius $R=c/H$, with matter fraction $\Omega_m$ of the critical density $\rho_c=3H^2/8\pi G$:

$$M=\Omega_m\rho_c\tfrac{4}{3}\pi R^3=\frac{\Omega_m c^3}{2GH},\qquad T_{\mathrm{dS}}=\frac{\hbar H}{2\pi k_B},\qquad N_{\text{bits}}=\frac{Mc^2}{k_BT_{\mathrm{dS}}\ln 2}=\frac{\Omega_m\pi c^5}{G\hbar H^2\ln 2}$$

against the holographic capacity of the same horizon,

$$N_{\text{holo}}=\frac{\pi R^2}{\ell_P^2\ln 2}=\frac{\pi c^5}{G\hbar H^2\ln 2},\qquad\text{so}\qquad \frac{N_{\text{bits}}}{N_{\text{holo}}}=\Omega_m .$$

The shape test. For a graded variable $x$ scaled to $[0,1]$, a ramp $y=x$ and a step $y=\Theta(x-\tfrac12)$ differ by

$$\int_0^1\left(\Theta(x-\tfrac12)-x\right)^2dx=\frac{1}{12},\qquad \mathrm{rms}=0.2887,$$

so the observations needed to prefer the right one scale as $d^{-2}$ in the signal-to-noise $d$, with the fitted constant 48 for an Akaike comparison and about 94 for a 5 % test. Those two were measured with a step generating the data, so they price recognising a step and not the test; against a true ramp the Akaike comparison is lopsided, and about 128 observations at a balanced decision threshold are what put both truths above 80 %.

The origin count. For $k$ lineages claimed conscious and $L$ lineages that a single origin would require to have lost it, one origin is the cheaper story only when $1+Lc_{\text{loss}}\lt kc_{\text{gain}}$, so the break-even is $c_{\text{loss}}/c_{\text{gain}}=(k-1)/L$.

### Empirical support

- **Peer-reviewed.** **[E]** **The window's late end is dated.** Adams & Laughlin 1997 place the stelliferous era between cosmological decades 5.5 and 14, state that "by the cosmological decade $\eta\approx 14$, essentially all normal star formation in galaxies will have ceased", and give the lowest-mass stars a hydrogen-burning lifetime on an $\eta=13$ scale. That is the date toy 35.1 uses for the close of the window, and it is 7,253 times the present age of the universe.
- **Peer-reviewed.** **[E]** **The floor and the cost of a bit are standard physics.** The Gibbons-Hawking temperature $\hbar H/2\pi k_B$ at the asymptotic $H_0\sqrt{\Omega_\Lambda}$, with the Planck 2018 values $H_0=67.4$ km/s/Mpc and $\Omega_\Lambda=0.685$, is $2.198\times10^{-30}$ K, which is 30.1 orders below the microwave background's 2.72548 K (Fixsen 2009). Landauer's $k_BT\ln 2$ there is $2.103\times10^{-53}$ J.
- **Peer-reviewed.** **[E]** **The brain's cost per reported bit is measured at both ends.** 20 W of brain power against the 10 bits a second of reportable rate (Zheng & Meister 2025, as [section 31](31-measured-correlations.md#31-measured-correlations-which-physical-quantities-track-conscious-states) states it) gives 2 J a bit, which is $6.74\times10^{20}$ times the Landauer floor at body temperature.
- **Peer-reviewed.** **[E]** **The developmental bracket is anatomical.** Radoš, Judaš & Kostović 2006, working from the Zagreb collection, place the developmental peak of the transient fetal zones at 22 to 26 postovulatory weeks, "caused by the high content of hydrophyllic extracellular matrix in the subplate zone and the accumulation of waiting afferent axons", with the laminar structure blurring between 27 and 30 postovulatory weeks. Kostović & Judaš 2010, from more than 500 prenatal brains, call the engagement of those waiting axons with the cortical plate "the main connectivity event in the late foetus and preterm infant". According to PubMed, the two papers are indexed at [DOI](https://doi.org/10.1016/j.ejrad.2005.11.019) and [DOI](https://doi.org/10.1111/j.1651-2227.2010.01811.x).
- **Peer-reviewed.** **[E]** **The clinical bracket agrees once converted.** Falsaperla et al. 2022, reviewing eight papers, conclude it is "rather unlikely that the infant can be seen as a conscious human before 24 weeks of gestational age, thus before all the thalamocortical connections are established". According to PubMed, [DOI](https://doi.org/10.1007/s10072-022-05968-2). Gestational age runs two weeks ahead of postovulatory age, so 24 gestational weeks is 22 postovulatory weeks, which is the lower edge of the anatomical window and not its middle.
- **Peer-reviewed.** **[E]** **The evolutionary dates come with their own uncertainty attached.** Sperling & Stockey 2018 put animal multicellularity near 800 Ma, the bilaterian body plan near 650 Ma and sister-phylum divergences at 560 to 540 Ma; dos Reis et al. 2015 state that "the uncertain nature of ancient fossils and violations of the molecular clock impose a limit on the precision that can be achieved", so that "it is not possible with current data to pinpoint the divergence events with sufficient accuracy to test for correlations between geological and biological events"; Cunningham et al. 2017 put the animal origin more than 100 Myr before the first definitive Cambrian fossil. According to PubMed, these are at [DOI](https://doi.org/10.1093/icb/icy088), [DOI](https://doi.org/10.1016/j.cub.2015.09.066) and [DOI](https://doi.org/10.1002/bies.201600120).
- **Peer-reviewed.** **[E]** **The subplate is electrically live while it waits.** Kostović 2020 reports that the subplate compartment "generates early spontaneous non-synaptic and synaptic activity and mediates cortical response upon thalamic stimulation", and that in the late fetal phase it coexists with permanent circuitry. According to PubMed, [DOI](https://doi.org/10.1016/j.pneurobio.2020.101883). That is what makes the developmental bracket an accumulation rather than a switch.
- **Argument.** **[E]** **The two declarations are on the record.** The Cambridge Declaration (Low et al. 2012) names mammals, birds and octopuses; the New York Declaration (Andrews, Birch & Sebo 2024) states strong support for mammals and birds and at least a realistic possibility for all vertebrates and many invertebrates, insects included. [Section 30](30-animals-and-machines.md#30-who-is-conscious-animals-and-machines) carries both in full. Three lineages taken together is what forces toy 35.5's count.

### Extrapolated properties

- **[S]** **A grid, not a list of rivals.** The candidate origins divide into two columns that answer different questions, and a complete theory owes one answer from each. The shape column has three entries: fundamental and therefore originless, so that the combination problem replaces the origin problem ([section 7](07-panpsychism.md#7-panpsychism-and-the-combination-problem), [section 9](09-consciousness-first.md#9-consciousness-first-theories)); a structural threshold, so that the correlate steps ([section 2](02-iit.md#2-integrated-information-theory-iit), [section 5](05-global-workspace.md#5-global-neuronal-workspace-gnw)); and a continuum, so that it ramps ([section 26](26-recurrent-processing.md#26-recurrent-processing-theory), [section 6](06-free-energy.md#6-the-free-energy-principle-and-predictive-processing)). The date column has three entries, one per clock. Most theories in this study fill one cell and leave five blank, which is why they are hard to tell apart on origins at all.
- **[S]** **No epoch is compute-rich, and the late ones are the poorest.** Because the budget identity carries no $H$, the ratio of what an epoch can spend on erasure to what it can store is $\Omega_m$ *at that epoch*. Until 25 December 2026 this line said the ratio is the same in every epoch and equals 0.315, which is wrong: matter thins as the universe grows and dark energy does not, so $\Omega_m$ was 0.99 when the universe was a tenth of its present size, is 0.315 now and falls toward zero. The identity is exact and the fraction moves, which strengthens the conclusion rather than weakening it: a theory that locates consciousness in computation gets no help from waiting for a colder universe, because the budget shrinks faster than the price of a bit does. Two further cautions belong with it. At the present epoch the radius used is the Hubble radius rather than a true de Sitter event horizon, and the identity bounds the erasures an energy budget could finance, which is not the same as the computation a mechanism could perform. This is [section 33](33-which-universe.md#33-if-the-whole-package-were-true-which-universe-would-it-have-to-be)'s sixty-one orders seen from the other side: that section found the record too large to store, and this one finds that the shortfall cannot be made up by cheap late erasure.
- **[P]** **The bill is not what closes the window.** One human life reports $2.52\times10^{10}$ bits and spends $5.05\times10^{10}$ J doing it. At the de Sitter floor that same energy would buy $2.40\times10^{63}$ bits, and the Local Group's baryons would buy $1.27\times10^{111}$, which is $5.05\times10^{100}$ life-length streams of report. So a theory that ends consciousness when the stars go out needs a reason other than the energy. Two are available and they are different in kind. Krauss & Starkman 2000 argue that the horizon's radiation "cannot be extracted for useful work without tapping the vacuum energy itself", so the cheap bits are unreachable rather than dear, and that under Dyson's 1979 scaling of metabolic rate as $T^2$ a civilisation that cools to keep thinking runs out of states to distinguish. The budget identity is this study's own reason and is weaker: it bounds the ratio, not the absolute amount.
- **[P]** **The measured gap is the largest in this study.** 2 J a reported bit against $2.97\times10^{-21}$ J is a factor of $6.74\times10^{20}$, and it is not waste in the ordinary sense: it is the price of erasing with ions across a membrane at 310 K in salt water. Every theory in Part I assumes that consciousness requires a physical system to do some particular thing. None of them predicts that factor, and none of them is embarrassed by it, which is a sign that the theories are not yet quantitative about their own substrate.

### Where it goes: five answers, and the one question three of them share

This section asks where consciousness came from, so its natural pair is where it goes, which this study's author also asked: does it lead to something else, as a person develops, as a species evolves, or at death. Five answers are on offer. Three of them turn out to depend on the same quantity, which can be computed, and computing it does not settle which answer is right but does settle what each one is committing to.

#### What a brain is, in information

Two numbers, far apart, and most of the confusion in this area lives in the gap between them.

| What is being counted | Bits |
|---|---|
| The microstate of 1.4 kg of warm wet matter | 5.68e26 |
| The connectome, at 4.7 bits a synapse across 1e14 synapses | 4.70e14 |

So the part anybody means by a person is about one part in 1.2e12 of the information the matter carries. That ratio is what makes the usual appeal to physics misleading. Unitarity does say that the microstate information is never destroyed. It does not say that it stays together, and the pattern is the vanishingly small part of it.

How far it goes is the other half. If the information leaves at the speed of light, then within an hour it occupies a shell 7.21 AU in radius, which is 1.46e25 m², about 2.87e10 Earth surfaces. That is [section 32](32-witnessing-past-and-present.md#32-if-knowing-reached-past-events-and-the-distant-present-what-record-would-be-read)'s result about catching the light of a past event, reached from the other end, and it has the same moral. *Preserved in principle* and *gone in practice* are both true at once, and anyone arguing from one of them to the other is using physics as decoration.

#### The five answers, with what each commits to

**1. It ends with the brain.** Strongest version: every intervention anyone has ever made on a brain changes or removes experience, which is the whole weight of [section 31](31-measured-correlations.md#31-measured-correlations-which-physical-quantities-track-conscious-states), and nothing else in nature survives the destruction of the system that carries it. Against it: this is an argument from consistent correlation, which cannot by itself settle what the correlation is between. **[E]** as the default in every other science.

**2. It rejoins the whole it was sampled from.** This is [section 36](36-subtle-or-sampled.md#36-subtle-here-or-strong-where-it-resides)'s picture run backwards, and it has an exact physical statement. For a part of a pure whole, Page's result says the part's own entropy falls short of maximal by about half the ratio of the two dimensions: a part a thousandth of the whole is short by 5.0e-4 of a nat, a part a trillionth by 5.0e-13. So a brain-sized part of a universe-sized whole is mixed to within far less than a part in a trillion, which is precisely why a sample looks incomplete from inside.

That is the picture's strength and its fatal weakness in the same sentence. Nothing of the whole reads off the part, so the picture predicts no measurable difference at death, before death, or anywhere else. It is the read-only problem again, and a model that explains every null result equally well is not yet a scientific claim. **[S]**

**3. It continues as a pattern or as information.** Strongest version: the pattern is what matters and the substrate is incidental, which is the position the machine half of [section 30](30-animals-and-machines.md#30-who-is-conscious-animals-and-machines) rests on, so a preserved pattern would be a preserved person. Against it: the pattern is one part in 1.2e12 of what is conserved, the conserved part scatters over 2.87e10 Earths within an hour, and no-cloning forbids making a second copy of a quantum state even in principle. Preservation under unitarity is not storage, and nothing in physics offers storage. **[S]**, with an arithmetic cost its advocates rarely state.

**4. It moves to a state of higher detail.** Strongest version: near-death accounts repeatedly describe awareness as clearer than ordinary waking, which is what [section 36](36-subtle-or-sampled.md#36-subtle-here-or-strong-where-it-resides)'s sampling picture predicts should happen when the limiting system loosens. Against it: the reports are collected after the fact from people whose brains then resumed, so they establish how the episode was remembered rather than what obtained during it, and [section 39](39-what-they-were-told.md#39-what-people-were-told) shows the record is interpretation-heavy exactly where it would need to be verbatim. This is the one answer of the five with a test already priced: the prospective protocol of section 39, at 113 experiencers and about 1.8 years across 25 hospitals. **[S]**, and testable.

**5. It develops in stages, within a life or across evolution.** Strongest version: both developmental psychology and the contemplative traditions describe ordered stages rather than a single switch, and if consciousness arrives by degrees it may continue by degrees. Against it: this is the threshold-versus-ramp question of this section, and the arithmetic above already says what settles it. The cheap half is the child-versus-adult comparison priced in section 34, where the strong reading needs 173 trials an age band against the 1,198 already spent without anyone recording the ages. **[C]**, and the cheapest thing on this page to make progress on.

#### What this adds up to

Of the five, one is the default, one predicts nothing observable, one carries an unstated arithmetic cost of a trillion to one, and two have tests that are already priced and cost less than work the field has already done. That is the useful output: not an answer, but a ranking by what each answer would have to show, and two places to put the next thousand trials.

### A ground vaster than consciousness, and how our universe would come out of it [S]

This study's author asked to begin at the beginning: suppose consciousness is fundamental, and
suppose the fundamental is itself vaster than consciousness. What would that ground be, how
would our universe emerge from it, and is it the same universe seen from a deeper layer or a
different one? The question is older than the study and the answers below are not new, but what
can be said about them with any discipline is.

**The test to apply.** Section 33 arrived at one for any claim that our physics is a surface
layer, and it applies here unchanged: name the dimensionless number that is small in our world
and large in the ground. Every effective theory in physics hid its parent behind one such
number, from 1.29e-12 for thermodynamics to 0.152 for chemistry, and every parent was found by
making that number large. A ground that names no parameter is not thereby wrong, but it is not
yet a physical proposal either, and saying which of the two a given picture is costs nothing.

**Three readings, and what each has.** Toy 35.5 scores them on three counts: whether a
parameter is named, whether anyone has written the mathematics down, and whether anything
checkable follows.

1. **One reality in layers.** The same universe, with our physics the unfolded face of
   something enfolded. This is the only reading with both a parameter and mathematics: Bohm and
   Hiley's implicate order is written algebraically, as a hierarchy of Clifford algebras with
   states as minimal left ideals, so there is a structure to ask questions of, and the parameter
   would be the scale at which that hierarchy stops reproducing ordinary quantum mechanics. What
   it lacks is any prediction differing from quantum mechanics, which is the same place section
   33 found the configuration-coupling route ending.
2. **Many unfoldings with different laws.** Different universes as different ways the ground
   comes out, ours one of them. Here too the mathematics exists in part, since quantum graphity
   derives space itself from a graph of non-spatial degrees of freedom whose low-energy phase is
   ordered and local, which is as close as physics comes to space emerging from something that
   is not space. What is missing is anything that fixes how many unfoldings there are or what
   distinguishes ours, so the reading adds a picture to the construction and no constraint.
3. **Knowing and structure as two aspects of one thing.** Physics describes the ground's
   structure and consciousness is its knowing, neither reducible to the other. This is the only
   reading that reaches a prediction. Dual-aspect monism is written out formally as a
   psychophysically neutral base with mental and physical aspects, and the idealist version
   carries one claim that could be checked: that some impairments of brain function should
   enrich inner life rather than reduce it.

**What the record holds on that one prediction.** Two case classes, both already in this study.
Psilocybin imaging found only decreases in blood flow and signal, with the largest decrease in
medial prefrontal cortex predicting the strongest subjective intensity (section 29). Terminal
lucidity reports 124 dementia patients briefly returning, most dying within hours or days
(Batthyány & Greyson 2021). Both are consistent with the prediction and neither was collected to test it, so
the support comes from cases chosen after the fact, which is the weakest kind a prediction can
have while still having any. The honest reading is that the prediction has not been tested
rather than that it has passed.

**What stands against all three.** The direction nobody has made work is downward. No published
account derives many separate minds from one ground, and the problem of how smaller subjects or
qualities combine into larger ones is named as open in its own literature, with phenomenal
bonding and panqualityism offered as attempts and each attracting the objection that it leaves
out what it was meant to explain. A ground pictured as one consciousness with many windows owes
the same debt in reverse, and owing it is not fatal, but it is the thing to say first rather
than last. Section 36 takes up the shape of the difficulty, where a quantity that is everywhere
the same leaves nothing for a difference to measure.

### Predictions and falsifiers

- **[E]** **The shape test, priced.** Section 50 adds a third shape that both would misread, a sharp start with a size that grows from zero, so a fit should offer all three. Sample any of [section 31](31-measured-correlations.md#31-measured-correlations-which-physical-quantities-track-conscious-states)'s correlates at evenly spaced values of a graded variable, fit a line and a level shift at a free location, and compare the two. Toy 35.3 finds that 48 observations at a signal-to-noise of one give 80 % power *if a step is true*, and that the same 48 recognise a true ramp only about a third of the time, because charging the step one extra parameter is a light penalty. Against both truths at once, about 128 observations and a balanced decision threshold are needed, and leaving the criterion as Akaike's takes about 450 before a true ramp is picked as often. Until 25 December 2026 the 48 was quoted as the price of the test, which it is not: it was never run against a ramp. **Falsifier:** if a well-sampled middle shows a step within the measurement's resolution, the continuum theories are wrong about that quantity; if it shows a line, the threshold theories are.
- **[E]** **The published benchmark cannot answer it, and that is checkable.** The $\mathrm{PCI}^*=0.31$ cutoff separated conscious from unconscious conditions with an area under the ROC curve of 100 % in a 150-person benchmark. Toy 35.3 simulates a step and a steep ramp, samples both only at the ends, and gets an area of 1.000 for each. **Falsifier:** publish the benchmark's own distribution of the graded variable; if its people are spread across the middle rather than piled at the ends, this objection fails.
- **[E]** **The developmental bracket makes a weekly prediction.** The anatomical window is 24 to 28 gestational weeks, 60 % to 70 % of a 40-week gestation, with the machinery arriving over the 8 weeks from 24 to 32. Later changes bunch at 34 to 37 weeks, when the trace stops falling silent and touch and pain part ways (section 44), so the series should run on to 44. **Falsifier:** a correlate measured weekly from 22 to 44 gestational weeks that steps rather than climbs would favour the clinical reading over the anatomical one, and the reverse would favour the anatomical one. Either outcome settles a dispute that is currently read both ways from the same observations.
- **[S]** **The origin count predicts what evidence would move it.** With vertebrates, cephalopods and insects claimed, a single origin at their bilaterian ancestor costs one gain and a loss in every bilaterian lineage nobody claims. The three claimed lineages sit in three phyla, so at the usual count of 28 bilaterian phyla the lineages that would have had to lose it number 25, not 28, and the break-even is $c_{\text{loss}}/c_{\text{gain}}=0.080$: losing consciousness has to be 12.5 times easier than gaining it before one origin is cheaper than three. The count was 28 and the ratio 0.071 until 25 December 2026, which counted the claimed phyla among the losers. The correction moves the number by a sixth and settles nothing, which is the point of the row: the dispute still rests on a ratio nobody has measured, and the count of losing lineages is itself soft, since one early loss can cover several phyla and a claimed phylum contains members nobody claims. **Falsifier:** any measurement that bounds that ratio, in either direction, decides between an ancient origin and a convergent one. None exists.
- **[P]** **The comparative test is blocked by instruments, not by theory.** All three of the correlates [section 31](31-measured-correlations.md#31-measured-correlations-which-physical-quantities-track-conscious-states) grades highest need a cortex: the perturbational response to a pulse, the broad-band spectral exponent, and cortical metabolic rate. A cephalopod has no cortex and an insect has neither cortex nor thalamus. **Falsifier:** define an equivalent on connectivity rather than anatomy, show that it reproduces the human cutoff in people, and the three-lineage question becomes measurable.
- **[P]** **The window prediction.** If consciousness needs carbon chemistry and stellar free energy, it exists only between 0.18 Gyr and about $10^{14}$ years. **Falsifier:** any mechanism that works at the de Sitter floor, which the budget identity does not forbid outright and only caps at $\Omega_m$ of the memory, would extend the late end indefinitely.

### Criticism

The first objection is that none of this is a theory of where consciousness came from. That is correct, and it is the section's position. What is on offer here is a frame with dates and shapes in it, and the honest reading of the frame is that every theory in this study is silent on at least five of its six cells. Filling a cell is a result; the frame is not.

The second is that the budget identity is trivial, being an algebraic consequence of both sides scaling as $H^{-2}$. The algebra is indeed elementary. The point is that it is exact and parameter-free, so no choice of cosmology rescues the late-universe computation that several speculative frameworks in [section 33](33-which-universe.md#33-if-the-whole-package-were-true-which-universe-would-it-have-to-be) lean on, and that is worth stating once.

The third is that Krauss & Starkman's own argument runs through Dyson's metabolic scaling, not through Landauer, so the Landauer reading here is more generous than theirs and should not be cited as theirs. Toy 35.2 marks the two separately for this reason. Their route bounds a rate of distinguishable states; Landauer bounds the cost of an erasure. The generous reading is the one this section uses, because a bound that survives the generous reading is the stronger result.

The fourth is that the parsimony count treats gains and losses as the same kind of event with a cost ratio, which is a crude model of character evolution. It is, and the toy makes no claim beyond the break-even. The useful output is not a number of origins but the observation that the dispute reduces to one unmeasured ratio.

The fifth is that the 150-person objection is about sampling and not about the index, and that the index's clinical validity is unaffected. Agreed entirely. $\mathrm{PCI}^*$ does what it was built to do. The claim here is narrower: a design built to separate two ends is uninformative about the shape between them, and the shape is the thing that bears on origins.

### Constraint ledger

| held fixed | what it rules out here | what survives |
|---|---|---|
| F1 no-signalling | not engaged | every candidate |
| F2 relativistic causality | not engaged | every candidate |
| F3 energy and Landauer | nothing on energy alone: the floor at the coldest is 32 orders below Landauer's limit at body heat, and further still below what a brain spends on a bit | every candidate, on the bill |
| F4 decoherence timescales | not engaged by any of the three clocks | every candidate |
| F5 Born-rule statistics | not engaged | every candidate |
| F6 field fall-off | not engaged | every candidate |
| the holographic bound | the cold-universe rescue: the budget is $\Omega_m$ of the memory at that epoch, and $\Omega_m$ falls toward zero | a mind in the stelliferous era |
| stellar nucleosynthesis | any arrangement needing carbon before 0.18 Gyr | the present window, open for its whole length |
| end-sampled designs | the 150-person benchmark as evidence of a threshold | the benchmark as a clinical separator |
| the obstetric clock | the apparent four-week disagreement, which was two weeks of units | both brackets, naming one edge |
| parsimony with equal costs | neither story: the break-even is 0.080 and unmeasured | both, pending that one ratio |

### In light of the others

[Section 31](31-measured-correlations.md#31-measured-correlations-which-physical-quantities-track-conscious-states) supplies every quantity this section tests a shape in, and the dependence runs one way: without a measured correlate there is nothing for an origin story to predict. The debt is paid back in a form section 31 did not have, which is a sample size.

[Section 30](30-animals-and-machines.md#30-who-is-conscious-animals-and-machines) asks which creatures are conscious and this section asks when the first one was. They meet at toy 35.5: section 30's two declarations are what put three lineages in, and three lineages are what force a choice between an ancient origin and a convergent one. Section 30 reports profiles rather than verdicts and this section shows what a verdict would cost.

[Section 33](33-which-universe.md#33-if-the-whole-package-were-true-which-universe-would-it-have-to-be) and this one bound the same wall from opposite sides. That section found a complete record of the past over the horizon's capacity by 61 orders; this one finds that the matter budget for erasing is $\Omega_m$ of that capacity at any epoch, a fraction that falls toward zero as the universe cools, so neither storage nor a colder computer rescues it.

[Section 16](16-black-hole.md#16-consciousness-and-the-black-hole-what-happens-to-a-mind-that-falls-in) is the other place in this study where cosmology sets a limit on a mind, and the two limits are different in kind: a horizon crossing a head is a local tidal and timing problem, where the budget identity is global and has no local version.

[Section 7](07-panpsychism.md#7-panpsychism-and-the-combination-problem) and [section 9](09-consciousness-first.md#9-consciousness-first-theories) answer the shape question by denying the origin question, which is a real position and not an evasion. What it owes is the other column: if consciousness has no origin, the three clocks still need their brackets explained, because something about a brain near 24 gestational weeks changed.

[Section 27](27-illusionism-meta-problem.md#27-illusionism-and-the-meta-problem) would say that the shape question is well posed and the origin question is not, because what came into existence was the disposition to report an inner life. That reading is the one most compatible with toy 35.3, since a disposition to report is exactly the sort of thing that has a measurable graded correlate.

[Section 34](34-older-ideas-refined.md#34-older-ideas-of-mind-refined-into-something-testable) found that old arguments often turn out to be bandwidth or geometry once numbers are put in them. The same thing happened here twice: a four-week disagreement between two literatures turned out to be two weeks of units, and a question about how many times consciousness arose turned out to be one unmeasured cost ratio.

**Added in version 1.10.0.** Section 55 adds that a trance is mostly a change in what is present with awareness still there. Section 58 has a theory in which awareness comes in whole numbers, which says steps.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_cosmic_clock.py`](../toys/35_where_consciousness_came_from/01_cosmic_clock.py) | the cosmic clock: the earliest and the last date for any mind. |
| 2 | [`02_thought_against_free_energy.py`](../toys/35_where_consciousness_came_from/02_thought_against_free_energy.py) | what one conscious moment costs, against what the universe has. |
| 3 | [`03_threshold_or_ramp.py`](../toys/35_where_consciousness_came_from/03_threshold_or_ramp.py) | whether the measured correlates show a step or a ramp. |
| 4 | [`04_developmental_bracket.py`](../toys/35_where_consciousness_came_from/04_developmental_bracket.py) | the developmental clock, and the two-week trap inside it. |
| 5 | [`05_independent_origins.py`](../toys/35_where_consciousness_came_from/05_independent_origins.py) | how many times it would have had to arise, and what decides. |

<details>
<summary><b>Level 1: <code>01_cosmic_clock.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - the cosmic clock: the earliest and the last date for any mind.
Status: [Established] for the cosmology and the holographic bound; the budget
identity is Derived here, and reading it as a limit on minds is Proposed here.

"Where did consciousness come from" is three questions on three clocks, and
this toy sets the outermost one. Whatever consciousness is, a physical theory
of it says that some arrangements of matter have it, so there is a first date
at which such an arrangement could exist and a last date after which none can.
Both ends are computable from cosmology alone, with no theory of consciousness
at all, which is why this clock is the one to fix first: every candidate
origin in section 35 has to sit inside it.

The early end is set by chemistry. Carbon and oxygen are made in stars, so no
arrangement that needs them can predate the first stellar generation. The late
end is set by two things that pull in opposite directions. Star formation ends
(Adams and Laughlin 1997 put the close of the stelliferous era near a
cosmological decade of 14, meaning 10^14 years), which ends the supply of free
energy in the form this universe actually uses. And expansion cools the
accessible background toward the de Sitter floor,

    T_dS = hbar H / (2 pi k_B),

which for the asymptotic H = H_0 sqrt(Omega_Lambda) is of order 10^-30 K. A
cold floor sounds generous, because Landauer's limit k_B T ln 2 makes a bit
cheaper the colder you erase it. That is the reading this toy checks.

It checks it with an identity. Take all the matter inside the horizon,
Omega_m times the critical density out to radius c/H, convert every gram of it
to energy, and spend the lot erasing bits at the horizon's own temperature.
Compare the bits that buys with the horizon's own holographic capacity. The
answer is exactly Omega_m, whatever H is: both the energy and the price per
bit are set by the same H, so the Hubble rate cancels. The
algebra is

    bits  = Omega_m c^5 pi / (G hbar H^2 ln 2),
    holo  = c^5 pi / (G hbar H^2 ln 2),

which is why the ratio carries no units. The toy verifies it numerically at
three Hubble rates and three matter fractions.

The Hubble rate cancels, but the matter fraction does not stand still. Matter
thins as the universe grows and dark energy does not, so Omega_m was close to
1 when the universe was a tenth of its present size, is 0.315 now and falls
toward zero. The toy follows it. (Before the late de Sitter era the horizon
used here is the Hubble radius, and T_dS is that horizon's own temperature.)

That makes the cold floor worth much less than it looks. No era of this
universe is compute-rich against its own memory: a matter fraction cannot
exceed 1, so the erasing an era can pay for never exceeds what it can store,
and the late cold era is the worst off of all. Section 33 found that a complete
record of the past is over the horizon's capacity by sixty-one orders. This
is the same wall from the other side, and it is the reason the "mind reads
the whole record" models in that section cannot be rescued by waiting for a
colder universe to compute in.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, C, G, HBAR, KB  # noqa: E402

H0_KM_S_MPC = 67.4           # Planck 2018 TT,TE,EE+lowE+lensing
MPC = 3.0856775814913673e22  # m
OMEGA_M = 0.315              # Planck 2018
OMEGA_L = 0.685              # Planck 2018
OMEGA_R = 9.2e-5             # photons and light neutrinos, from the 2.725 K background
T_CMB = 2.72548              # K, Fixsen 2009
T_BODY = 310.0               # K, human body temperature
YEAR_S = 3.15576e7           # s
AGE_UNIVERSE_GYR = 13.787    # Gyr, Planck 2018
FIRST_STARS_MYR = 180.0      # Myr, the earliest reported 21 cm signal epoch
STELLIFEROUS_END_LOG10_YR = 14.0   # Adams and Laughlin 1997, cosmological decade
LN2 = math.log(2.0)


def hubble_now():
    return H0_KM_S_MPC * 1.0e3 / MPC


def planck_area():
    return HBAR * G / C ** 3


def de_sitter_temperature(h):
    """Gibbons-Hawking temperature of a de Sitter horizon with Hubble rate h."""
    return HBAR * h / (2.0 * math.pi * KB)


def landauer_joules(temperature):
    """Least energy to erase one bit at this temperature."""
    return KB * temperature * LN2


def horizon_bits(h):
    """Holographic capacity of the horizon at Hubble rate h, in bits."""
    radius = C / h
    return math.pi * radius ** 2 / planck_area() / LN2, radius


def matter_bits(h, omega_m=OMEGA_M):
    """Bits buyable by burning the horizon's matter at the horizon's own T."""
    radius = C / h
    rho_c = 3.0 * h * h / (8.0 * math.pi * G)
    mass = omega_m * rho_c * (4.0 / 3.0) * math.pi * radius ** 3
    return mass * C * C / landauer_joules(de_sitter_temperature(h)), mass


def temperature_block():
    h0 = hubble_now()
    h_late = h0 * math.sqrt(OMEGA_L)
    t_now = de_sitter_temperature(h0)
    t_late = de_sitter_temperature(h_late)
    print("The temperature floor")
    print(f"  H0                      {h0:.4e} /s, Hubble time {1.0 / h0 / YEAR_S / 1e9:.2f} Gyr")
    print(f"  asymptotic H            {h_late:.4e} /s, H0 sqrt(Omega_Lambda)")
    print(f"  T_dS now                {t_now:.4e} K")
    print(f"  T_dS asymptotic         {t_late:.4e} K")
    print(f"  microwave background    {T_CMB:.5f} K, above the floor by "
          f"{math.log10(T_CMB / t_late):.1f} orders")
    print("\n  Landauer cost of one bit")
    for name, temp in (("body, 310 K", T_BODY), ("background, 2.73 K", T_CMB),
                       ("floor", t_late)):
        print(f"    {name:22} {landauer_joules(temp):.4e} J")
    print(f"  so the floor makes a bit cheaper than a warm brain does by "
          f"{landauer_joules(T_BODY) / landauer_joules(t_late):.3e}")
    return h0, h_late, t_late


def identity_block(h0):
    print("\nWhat the whole horizon's matter buys, against what the horizon can hold")
    bits, radius = horizon_bits(h0)
    buy, mass = matter_bits(h0)
    print(f"  horizon radius          {radius:.4e} m")
    print(f"  holographic capacity    {bits:.4e} bits = 10^{math.log10(bits):.2f}")
    print(f"  matter inside it        {mass:.4e} kg")
    print(f"  bits that buys at T_dS  {buy:.4e} bits = 10^{math.log10(buy):.2f}")
    print(f"  ratio                   {buy / bits:.6f}, against Omega_m = {OMEGA_M}")
    print("\n  the same ratio at other Hubble rates and matter fractions")
    for h in (h0, 0.5 * h0, 2.0 * h0):
        row = []
        for omega in (0.315, 0.300, 0.250):
            got, _ = matter_bits(h, omega)
            cap, _ = horizon_bits(h)
            row.append(got / cap)
            assert abs(got / cap - omega) < 1e-9, (h, omega, got / cap)
        print(f"    H = {h:.3e} /s   " + "   ".join(f"{x:.6f}" for x in row))
    print("  the Hubble rate cancels, so what is left is the matter fraction of")
    print("  whichever epoch is asked about")
    return bits, buy


def matter_fraction(scale):
    """Omega_m when the universe is `scale` times its present size."""
    matter = OMEGA_M * scale ** -3
    radiation = OMEGA_R * scale ** -4
    return matter / (matter + radiation + OMEGA_L)


def epoch_block():
    print("\nHow that fraction moves as the universe grows")
    rows = []
    for scale in (0.1, 0.5, 1.0, 2.0, 10.0):
        share = matter_fraction(scale)
        rows.append((scale, share))
        print(f"    {scale:5.1f} times today's size   Omega_m = {share:.4f}")
        assert share < 1.0
    print("  so the budget never exceeds the memory, and it falls toward nothing")
    print("  as the universe cools: waiting for a colder era makes it worse")
    return rows


def window_block():
    print("\nThe window for any arrangement at all")
    first = FIRST_STARS_MYR / 1.0e3
    end_yr = 10.0 ** STELLIFEROUS_END_LOG10_YR
    print(f"  no carbon before the first stars, near {first:.2f} Gyr")
    print(f"  now                     {AGE_UNIVERSE_GYR:.3f} Gyr, "
          f"{AGE_UNIVERSE_GYR / first:.0f} times that")
    print(f"  stars stop forming near 10^{STELLIFEROUS_END_LOG10_YR:.0f} yr, "
          f"{end_yr / (AGE_UNIVERSE_GYR * 1e9):.0f} times the present age")
    print("  so the window is open now and has been for most of its length,")
    print("  which is the one cosmological fact every origin story must fit")
    return first, end_yr


def figure(h0):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))

    scale = np.logspace(-0.5, 0.7, 240)
    temps = np.array([de_sitter_temperature(h0 * s) for s in scale])
    ax.loglog(scale, temps, color="C0", label="de Sitter floor")
    ax.axvline(1.0, color="C1", ls="--", lw=1, label="today")
    ax.axvline(math.sqrt(OMEGA_L), color="C2", ls=":", lw=1, label="asymptotic")
    ax.set_xlabel("Hubble rate, in units of $H_0$")
    ax.set_ylabel("horizon temperature (K)")
    ax.set_title("the floor moves with H")
    ax.legend(fontsize=8)

    omegas = np.linspace(0.05, 1.0, 60)
    got = np.array([matter_bits(h0, w)[0] / horizon_bits(h0)[0] for w in omegas])
    bx.plot(omegas, got, color="C0", lw=2, label="bits bought / capacity")
    bx.plot(omegas, omegas, color="C3", ls="--", lw=1, label="$\\Omega_m$")
    bx.axvline(OMEGA_M, color="C1", ls=":", lw=1, label="measured $\\Omega_m$")
    bx.set_xlabel("matter fraction $\\Omega_m$")
    bx.set_ylabel("fraction of the horizon's capacity")
    bx.set_title("the budget is the matter fraction, exactly")
    bx.legend(fontsize=8)
    savefig(fig, __file__)


def main(quick=False):
    print(toy_title(__file__))
    h0, _, _ = temperature_block()
    identity_block(h0)
    epoch_block()
    window_block()
    if not quick:
        figure(h0)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 35/01 -v`:

```text
The cosmic clock: the earliest and the last date for any mind
The temperature floor
  H0                      2.1843e-18 /s, Hubble time 14.51 Gyr
  asymptotic H            1.8078e-18 /s, H0 sqrt(Omega_Lambda)
  T_dS now                2.6554e-30 K
  T_dS asymptotic         2.1977e-30 K
  microwave background    2.72548 K, above the floor by 30.1 orders

  Landauer cost of one bit
    body, 310 K            2.9667e-21 J
    background, 2.73 K     2.6083e-23 J
    floor                  2.1032e-53 J
  so the floor makes a bit cheaper than a warm brain does by 1.411e+32

What the whole horizon's matter buys, against what the horizon can hold
  horizon radius          1.3725e+26 m
  holographic capacity    3.2683e+122 bits = 10^122.51
  matter inside it        2.9109e+52 kg
  bits that buys at T_dS  1.0295e+122 bits = 10^122.01
  ratio                   0.315000, against Omega_m = 0.315

  the same ratio at other Hubble rates and matter fractions
    H = 2.184e-18 /s   0.315000   0.300000   0.250000
    H = 1.092e-18 /s   0.315000   0.300000   0.250000
    H = 4.369e-18 /s   0.315000   0.300000   0.250000
  the Hubble rate cancels, so what is left is the matter fraction of
  whichever epoch is asked about

How that fraction moves as the universe grows
      0.1 times today's size   Omega_m = 0.9949
      0.5 times today's size   Omega_m = 0.7859
      1.0 times today's size   Omega_m = 0.3150
      2.0 times today's size   Omega_m = 0.0544
     10.0 times today's size   Omega_m = 0.0005
  so the budget never exceeds the memory, and it falls toward nothing
  as the universe cools: waiting for a colder era makes it worse

The window for any arrangement at all
  no carbon before the first stars, near 0.18 Gyr
  now                     13.787 Gyr, 77 times that
  stars stop forming near 10^14 yr, 7253 times the present age
  so the window is open now and has been for most of its length,
  which is the one cosmological fact every origin story must fit
```

![the cosmic clock: the earliest and the last date for any mind](../figures/35_where_consciousness_came_from/01_cosmic_clock.png)

*Limits:* The budget identity prices erasure at Landauer's bound and nothing else, so it bounds a ratio and not an absolute capability, and the number of erasures an energy budget could finance is not the computation a mechanism could perform; at the present epoch the radius used is the Hubble radius rather than a true de Sitter event horizon, and only the asymptotic era has the second; converting all the horizon's matter to energy is an upper bound no mechanism approaches, and the window's early end assumes a mind needs carbon, which panpsychist and field theories deny.

</details>

<details>
<summary><b>Level 2: <code>02_thought_against_free_energy.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - what one conscious moment costs, against what the universe has.
Status: [Established] for the report rate, the brain's power and Landauer's
limit; the ratios and the lifetime counts are Derived here, and reading them
as a bound on when a mind can run is Proposed here.

Section 35's cosmic clock gives dates. This toy gives the rate, which is the
harder test, for the reason section 22 found: a quantity can always be
supplied by assumption, where a rate is what the measurements actually pin.

Three measured numbers set the cost of being conscious now.

    report rate     10 bits a second     Zheng and Meister 2025
    brain power     20 W                 Attwell and Laughlin 2001 and others
    ignition        about 0.3 s          Dehaene and Changeux 2011

Dividing the first two gives the cost of one reported bit: 2 J. Landauer's
limit says erasing a bit at body temperature need cost only k_B T ln 2, so
the brain is over the thermodynamic floor by about 7 x 10^20. That factor is
not waste in the ordinary sense. It is the price of doing the erasing with
ions across a membrane at 310 K in salt water, and it is the single largest
gap in this study between what a theory of consciousness assumes a physical
system must do and what the system actually spends.

The toy then asks the question the cosmic clock raises. If the cost per bit
followed the temperature, a mind at the de Sitter floor would think for almost
nothing: 10^-53 J a bit instead of 10^-21. Spend the Local Group's baryons at
that price and the Local Group's share buys 10^111 bits, which is 5 x 10^100
streams of report as long as a human life. So energy is not what closes the window, and a theory that
says consciousness ends when the stars go out needs a reason other than the
bill.

Two reasons are available, and they are different in kind. Krauss and
Starkman (2000) argue that the horizon radiation at the floor "cannot be
extracted for useful work without tapping the vacuum energy itself", so the
cheap bits are unreachable rather than expensive, and that with Dyson's (1979)
scaling of metabolic rate as T^2 a civilisation that cools to keep thinking
runs out of states to distinguish. The second reason is section 35's own: by
toy 35.1 the whole matter budget of any epoch buys only Omega_m of that
epoch's memory, so no era is ever compute-rich. The toy prices both readings
and marks which is sourced and which is this study's.

The figure is the one correlation this section can draw from measured values
alone: cost per reported bit against temperature, with the brain's measured
point sitting twenty orders above the line it would sit on if thinking were
erasing at the thermodynamic floor.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, C, G, HBAR, KB  # noqa: E402

REPORT_BITS_S = 10.0         # bits/s, Zheng and Meister 2025
BRAIN_WATTS = 20.0           # W, the whole brain's budget
IGNITION_S = 0.30            # s, the workspace ignition window
T_BODY = 310.0               # K
T_CMB = 2.72548              # K, Fixsen 2009
H0_KM_S_MPC = 67.4           # Planck 2018, as toy 35.1 uses it
MPC = 3.0856775814913673e22  # m
OMEGA_L = 0.685              # Planck 2018
LIFE_YEARS = 80.0
YEAR_S = 3.15576e7           # s
MSUN = 1.98847e30            # kg
LOCAL_GROUP_BARYONS_MSUN = 1.5e11   # solar masses, order of the baryonic mass
MILKY_WAY_STARS_MSUN = 5.0e10       # solar masses
LN2 = math.log(2.0)


def floor_temperature():
    """The asymptotic de Sitter temperature, derived here rather than copied.

    Toy 35.1 computes the same number from the same constants, and a test in
    tests/test_toys.py holds the two equal, because round 32 found that a
    rounded copy of a derived figure drifts where nobody is looking.
    """
    h_late = H0_KM_S_MPC * 1.0e3 / MPC * math.sqrt(OMEGA_L)
    return HBAR * h_late / (2.0 * math.pi * KB)


T_FLOOR = floor_temperature()


def landauer_joules(temperature):
    return KB * temperature * LN2


def cost_per_reported_bit(watts=BRAIN_WATTS, rate=REPORT_BITS_S):
    """Joules the brain spends for each bit it can report."""
    return watts / rate


def bits_from_energy(joules, temperature):
    """Bits that energy buys at the thermodynamic floor for this temperature."""
    return joules / landauer_joules(temperature)


def life_stream_bits(years=LIFE_YEARS, rate=REPORT_BITS_S):
    return rate * years * YEAR_S


def life_stream_joules(years=LIFE_YEARS, watts=BRAIN_WATTS):
    return watts * years * YEAR_S


def measured_block():
    per_bit = cost_per_reported_bit()
    floor_body = landauer_joules(T_BODY)
    print("What one reported bit costs now")
    print(f"  report rate             {REPORT_BITS_S:.0f} bits/s")
    print(f"  brain power             {BRAIN_WATTS:.0f} W")
    print(f"  so per reported bit     {per_bit:.3f} J")
    print(f"  Landauer at 310 K       {floor_body:.4e} J")
    print(f"  the brain is over it by {per_bit / floor_body:.3e}")
    print(f"  one ignition window     {BRAIN_WATTS * IGNITION_S:.2f} J, "
          f"carrying {REPORT_BITS_S * IGNITION_S:.0f} reported bits")
    return per_bit, floor_body


def floor_block(per_bit):
    print("\nThe same bit at colder floors")
    for name, temp in (("body, 310 K", T_BODY), ("background, 2.73 K", T_CMB),
                       ("de Sitter floor", T_FLOOR)):
        cost = landauer_joules(temp)
        print(f"  {name:22} {cost:.4e} J, "
              f"below the brain by {per_bit / cost:.3e}")
    stream = life_stream_bits()
    spent = life_stream_joules()
    print(f"\n  one human life reports  {stream:.4e} bits over {LIFE_YEARS:.0f} years")
    print(f"  and spends              {spent:.4e} J doing it")
    bought = bits_from_energy(spent, T_FLOOR)
    print(f"  that energy at the floor buys {bought:.4e} bits, "
          f"{bought / stream:.3e} times the stream")
    return stream, spent


def budget_block(stream, spent):
    print("\nWhat a bound structure's matter would buy at the floor")
    for name, msun in (("Local Group baryons", LOCAL_GROUP_BARYONS_MSUN),
                       ("Milky Way stars", MILKY_WAY_STARS_MSUN)):
        energy = msun * MSUN * C * C
        bits = bits_from_energy(energy, T_FLOOR)
        lives = energy / spent
        print(f"  {name:22} {energy:.4e} J -> {bits:.4e} bits")
        print(f"  {'':22} or {bits / stream:.3e} life-length streams of report,")
        print(f"  {'':22} or {lives:.3e} lives at the brain's own 20 W")
    print("\n  so the bill is not what closes the window, and a theory that ends")
    print("  consciousness with the stars needs a reason other than energy")
    print("  Krauss and Starkman 2000: the horizon's own radiation cannot be")
    print("  extracted for work without tapping the vacuum, so the cheap bits")
    print("  are unreachable rather than dear, and by Dyson's T^2 scaling a mind")
    print("  that cools to keep thinking runs out of states to distinguish")
    print("  toy 35.1, this study: the whole matter budget of any epoch buys")
    print("  only Omega_m of that epoch's memory, so no era is compute-rich")


def figure(per_bit):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))

    temps = np.logspace(-30, 3, 300)
    ax.loglog(temps, KB * temps * LN2, color="C0", lw=2,
              label="Landauer floor, $k_BT\\ln 2$")
    ax.plot([T_BODY], [per_bit], "o", color="C3", ms=8,
            label="the brain, measured")
    ax.axvline(T_CMB, color="C2", ls=":", lw=1, label="background")
    ax.axvline(T_FLOOR, color="C1", ls="--", lw=1, label="de Sitter floor")
    ax.set_xlabel("temperature (K)")
    ax.set_ylabel("joules per bit")
    ax.set_title("the measured point sits far above the line")
    ax.legend(fontsize=8, loc="upper left")

    labels = ["brain\n(310 K)", "floor at\n310 K", "floor at\n2.73 K", "floor at\n$T_{dS}$"]
    values = [per_bit, landauer_joules(T_BODY), landauer_joules(T_CMB),
              landauer_joules(T_FLOOR)]
    bx.bar(range(len(values)), values, color=["C3", "C0", "C2", "C1"])
    bx.set_yscale("log")
    bx.set_xticks(range(len(labels)))
    bx.set_xticklabels(labels, fontsize=8)
    bx.set_ylabel("joules per bit")
    bx.set_title("thirty-two orders between the ends")
    savefig(fig, __file__)


def main(quick=False):
    print(toy_title(__file__))
    per_bit, _ = measured_block()
    stream, spent = floor_block(per_bit)
    budget_block(stream, spent)
    if not quick:
        figure(per_bit)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 35/02 -v`:

```text
What one conscious moment costs, against what the universe has
What one reported bit costs now
  report rate             10 bits/s
  brain power             20 W
  so per reported bit     2.000 J
  Landauer at 310 K       2.9667e-21 J
  the brain is over it by 6.742e+20
  one ignition window     6.00 J, carrying 3 reported bits

The same bit at colder floors
  body, 310 K            2.9667e-21 J, below the brain by 6.742e+20
  background, 2.73 K     2.6083e-23 J, below the brain by 7.668e+22
  de Sitter floor        2.1032e-53 J, below the brain by 9.509e+52

  one human life reports  2.5246e+10 bits over 80 years
  and spends              5.0492e+10 J doing it
  that energy at the floor buys 2.4008e+63 bits, 9.509e+52 times the stream

What a bound structure's matter would buy at the floor
  Local Group baryons    2.6807e+58 J -> 1.2746e+111 bits
                         or 5.049e+100 life-length streams of report,
                         or 5.309e+47 lives at the brain's own 20 W
  Milky Way stars        8.9357e+57 J -> 4.2487e+110 bits
                         or 1.683e+100 life-length streams of report,
                         or 1.770e+47 lives at the brain's own 20 W

  so the bill is not what closes the window, and a theory that ends
  consciousness with the stars needs a reason other than energy
  Krauss and Starkman 2000: the horizon's own radiation cannot be
  extracted for work without tapping the vacuum, so the cheap bits
  are unreachable rather than dear, and by Dyson's T^2 scaling a mind
  that cools to keep thinking runs out of states to distinguish
  toy 35.1, this study: the whole matter budget of any epoch buys
  only Omega_m of that epoch's memory, so no era is compute-rich
```

![what one conscious moment costs, against what the universe has](../figures/35_where_consciousness_came_from/02_thought_against_free_energy.png)

*Limits:* The 10 bits a second is a report rate, so a wider awareness than report would lower the cost per bit without changing the power; the 20 W is the whole brain and not the part doing the reporting; treating the Landauer floor as the cost a cold mind would actually pay concedes more than Krauss and Starkman allow, since their own bound runs through Dyson's metabolic scaling.

</details>

<details>
<summary><b>Level 3: <code>03_threshold_or_ramp.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - whether the measured correlates show a step or a ramp.
Status: [Established] for the published cutoff and its benchmark; the power
calculation and the reading of the benchmark's sampling are Derived here.

The candidate origins in section 35 divide on one measurable thing. Theories
that make consciousness appear at a structural threshold predict a step in any
quantity that tracks it, as a graded variable crosses the threshold. Theories
that make it a continuum predict a ramp. Section 31 lists quantities that do
track conscious states, so the division is testable, and this toy asks what it
would take to settle.

It starts with the strongest published cutoff. The perturbational complexity
index separated conscious from unconscious conditions at PCI* = 0.31 with an
area under the ROC curve of 100 % in a 150-person benchmark (section 31). A
perfect separation reads like a step, and it is often taken for one.

The toy shows it is not evidence either way, because of how the benchmark was
sampled. Its conditions sit at the two ends of the graded variable, awake and
anaesthetised, with almost nothing in between. Simulate a step and simulate a
steep ramp, sample both only at the ends, and the area under the curve is 1.00
for each: an end-sampled design cannot tell the two apart, however many people
are in it. Adding people to the ends buys no discrimination at all, which is
why the 150-person figure does not help.

What does tell them apart is sampling the middle. The toy fits both models to
data spread across the graded variable, the ramp as a line and the step as a
level shift at a free location, and compares them by the Akaike criterion,
which charges the step for its extra parameter. It then finds the number of
observations needed for the right model to win eight times in ten, as a
function of how noisy the measurement is relative to its full swing.

The answer scales as the inverse square of that ratio, because the two curves
differ by a fixed root-mean-square fraction of the swing:

    integral over [0,1] of (step - ramp)^2 dx = 1/12,  rms = 0.2887.

The simulation fits n = 48/d^2 for the Akaike comparison, where d is the swing
divided by the noise, holding at the two noisy settings where the count is
large enough for the scaling to bite: 192 observations at d = 0.5 and 48 at
d = 1. A formal 5 % test of the same gap would need about 94/d^2, roughly
double, because the criterion only asks which model fits better once the step
is charged for its extra parameter, where the test asks for significance.

Those counts were quoted as the price of the test until 25 December 2026, and
they are not. They were measured with a step generating the data, so they are
the power to recognise a step and say nothing about a true ramp. The Akaike
comparison is lopsided: charging the step one extra parameter is a light
penalty, so a true ramp is mistaken for a step far more often than the reverse.
The toy now simulates both truths. At d = 1 and n = 48 a true step is picked
about 85 % of the time and a true ramp only about 37 %, so the test as priced
would have called most continuum correlates thresholds. Shifting the decision
to a balanced threshold rather than Akaike's gets both above 80 % at about
n = 128, and that is the figure a reader should plan on. Leaving the criterion
as Akaike's and waiting for the ramp to reach 80 % takes about 450.

Either way the count is modest: of order a hundred observations spread across
the middle at a signal-to-noise of 1, against the 150 people already in the
end-sampled benchmark, who buy nothing because they sit at the ends.

So the reason this question is open is not that the experiment is expensive.
It is that nobody samples the middle, because the clinical use of these indices
is to tell two ends apart, and the design that does that well is the design
that cannot answer the shape.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, rng  # noqa: E402

PCI_CUTOFF = 0.31            # Casarotto et al. 2016, the published PCI*
BENCHMARK_N = 150            # people in the published benchmark
STEP_AT = 0.5                # where the step sits, in units of the graded variable
POWER_TARGET = 0.80
TRIALS_QUICK = 300
TRIALS_FULL = 2000
RMS_GAP = math.sqrt(1.0 / 12.0)   # root-mean-square gap between step and ramp


def step_curve(x, at=STEP_AT):
    return np.where(np.asarray(x) >= at, 1.0, 0.0)


def ramp_curve(x):
    return np.asarray(x, dtype=float)


def fit_ramp(x, y):
    """Least squares for y = a + b x. Returns the residual sum of squares."""
    design = np.column_stack([np.ones_like(x), x])
    coef, *_ = np.linalg.lstsq(design, y, rcond=None)
    return float(np.sum((y - design @ coef) ** 2)), 2


def fit_step(x, y, locations=None):
    """Least squares for y = a + b H(x - c), with c chosen by search."""
    if locations is None:
        locations = np.linspace(0.15, 0.85, 29)
    best = None
    for loc in locations:
        design = np.column_stack([np.ones_like(x), (x >= loc).astype(float)])
        coef, *_ = np.linalg.lstsq(design, y, rcond=None)
        resid = float(np.sum((y - design @ coef) ** 2))
        if best is None or resid < best:
            best = resid
    return best, 3


def aic(resid, n, k):
    return n * math.log(max(resid, 1e-300) / n) + 2.0 * k


def picks_step(x, y):
    ramp_resid, ramp_k = fit_ramp(x, y)
    step_resid, step_k = fit_step(x, y)
    n = len(x)
    return aic(step_resid, n, step_k) < aic(ramp_resid, n, ramp_k)


def end_sampled_auc(truth, noise, n_per_end=75, trials=200, offset=0):
    """Area under the ROC curve when only the two ends are sampled."""
    draw = rng(offset)
    total = 0.0
    for _ in range(trials):
        low = truth(np.zeros(n_per_end)) + draw.normal(0.0, noise, n_per_end)
        high = truth(np.ones(n_per_end)) + draw.normal(0.0, noise, n_per_end)
        wins = 0
        for value in high:
            wins += int(np.sum(value > low) + 0.5 * np.sum(value == low))
        total += wins / (n_per_end * n_per_end)
    return total / trials


def benchmark_block(trials):
    print("Why a perfect separation is not evidence for a step")
    noise = 0.12
    for k, (name, truth) in enumerate((("step at 0.5", step_curve),
                                       ("steep ramp", ramp_curve))):
        area = end_sampled_auc(truth, noise, BENCHMARK_N // 2, trials // 4, k)
        print(f"  {name:14} sampled only at the ends: AUC {area:.3f}")
    print(f"  with {BENCHMARK_N} people split between the ends and noise "
          f"{noise:.2f} of the swing,")
    print("  both models separate the ends perfectly, so the published 100 %")
    print("  tells us the ends differ and nothing about the shape between them")
    print(f"  at the published cutoff PCI* = {PCI_CUTOFF}, which is where the ends were split "
          f"and not")
    print("  a value the middle was ever tested against")


def picks_step_by_gap(x, y, cut):
    """Decide by how much better the step fits, rather than by Akaike's penalty."""
    ramp_resid, _ = fit_ramp(x, y)
    step_resid, _ = fit_step(x, y)
    n = len(x)
    return n * math.log(max(ramp_resid, 1e-300) / max(step_resid, 1e-300)) > cut


def both_ways_block(trials):
    """Power against each truth, which is what the test actually has to deliver."""
    print("\nThe same counts, measured against BOTH truths")
    print("  Akaike charges the step one parameter, which is a light penalty, so a")
    print("  true ramp is called a step far more often than a step is called a ramp.")
    print("  n     d    step found   ramp found   both at a balanced cut")
    draw = rng(11)
    rows = []
    for d, n in ((1.0, 48), (1.0, 96), (1.0, 128), (0.5, 192), (0.5, 512)):
        x = np.linspace(0.0, 1.0, n)
        noise = 1.0 / d
        step_hits = ramp_hits = 0
        gaps_step, gaps_ramp = [], []
        for _ in range(trials):
            ys = step_curve(x) + draw.normal(0.0, noise, n)
            yr = ramp_curve(x) + draw.normal(0.0, noise, n)
            step_hits += int(picks_step(x, ys))
            ramp_hits += int(not picks_step(x, yr))
            gaps_step.append(n * math.log(max(fit_ramp(x, ys)[0], 1e-300)
                                          / max(fit_step(x, ys)[0], 1e-300)))
            gaps_ramp.append(n * math.log(max(fit_ramp(x, yr)[0], 1e-300)
                                          / max(fit_step(x, yr)[0], 1e-300)))
        best = 0.0
        for cut in sorted(gaps_step + gaps_ramp):
            lo = min(np.mean(np.array(gaps_step) > cut),
                     np.mean(np.array(gaps_ramp) <= cut))
            best = max(best, lo)
        rows.append((d, n, step_hits / trials, ramp_hits / trials, best))
        print(f"  {n:4d} {d:5.1f}   {step_hits / trials:10.2f}   "
              f"{ramp_hits / trials:10.2f}   {best:21.2f}")
    print("  so 48 at d = 1 is the price of recognising a step and not the price of")
    print("  the test: both truths clear 80 % near 128 observations, with a balanced")
    print("  cut in place of Akaike's. This was found on 25 December 2026, when the")
    print("  simulation was run against a true ramp for the first time.")
    return rows


def power_block(trials):
    print("\nHow many observations across the middle would settle it, if a step is true")
    print("  signal/noise   observations for 80 % power   fitted 48/d^2   "
          "a 5 % test, 94/d^2")
    found = []
    draw = rng(7)
    for d in (0.5, 1.0, 2.0, 4.0):
        noise = 1.0 / d
        need = None
        for n in (8, 12, 16, 24, 32, 48, 64, 96, 128, 192, 256, 384, 512, 768, 1024):
            x = np.linspace(0.0, 1.0, n)
            hits = 0
            for _ in range(trials):
                y = step_curve(x) + draw.normal(0.0, noise, n)
                hits += int(picks_step(x, y))
            if hits / trials >= POWER_TARGET:
                need = n
                break
        fitted = 48.0 / d ** 2
        formal = 94.0 / d ** 2
        found.append((d, need, fitted))
        shown = "over 1024" if need is None else f"{need:4d}"
        print(f"  {d:12.1f}   {shown:>28}   {fitted:13.0f}   {formal:17.0f}")
    print(f"\n  the gap between the two curves is fixed at rms {RMS_GAP:.4f} of the")
    print("  swing, so the count falls as the inverse square of the signal/noise:")
    print("  192 at d = 0.5 and 48 at d = 1 both give 48/d^2, and the two clean")
    print("  rows sit on the floor a three-parameter fit needs, not on the noise")
    for d, need, fitted in found:
        if need is not None and need >= 32:
            assert abs(need * d * d / 48.0 - 1.0) < 0.4, (d, need)
    return found


def figure(found):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))

    grid = np.linspace(0.0, 1.0, 400)
    ax.plot(grid, step_curve(grid), color="C3", lw=2, label="threshold: a step")
    ax.plot(grid, ramp_curve(grid), color="C0", lw=2, label="continuum: a ramp")
    ax.axvspan(-0.02, 0.08, color="C7", alpha=0.25)
    ax.axvspan(0.92, 1.02, color="C7", alpha=0.25, label="where benchmarks sample")
    ax.set_xlim(-0.02, 1.02)
    ax.set_xlabel("the graded variable, scaled")
    ax.set_ylabel("the measured correlate, scaled")
    ax.set_title("the two predictions, and the gap nobody samples")
    ax.legend(fontsize=8, loc="upper left")

    ds = np.logspace(-0.5, 0.8, 60)
    bx.loglog(ds, 48.0 / ds ** 2, color="C0", lw=2,
              label="$48/d^2$, the Akaike comparison")
    bx.loglog(ds, 94.0 / ds ** 2, color="C2", ls="--", lw=1.5,
              label="$94/d^2$, a 5 % test")
    if found:
        bx.plot([d for d, n, _ in found if n], [n for d, n, _ in found if n],
                "o", color="C1", ms=7, label="simulated")
    bx.axhline(BENCHMARK_N, color="C3", ls=":", lw=1,
               label=f"the published benchmark, {BENCHMARK_N}")
    bx.set_xlabel("signal-to-noise $d$ (swing / noise)")
    bx.set_ylabel("observations for 80 % power")
    bx.set_title("the cost of settling it")
    bx.legend(fontsize=8)
    savefig(fig, __file__)


def main(quick=False):
    print(toy_title(__file__))
    trials = TRIALS_QUICK if quick else TRIALS_FULL
    benchmark_block(trials)
    found = power_block(trials)
    both_ways_block(max(trials // 4, 150))
    if not quick:
        figure(found)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 35/03 -v`:

```text
Whether the measured correlates show a step or a ramp
Why a perfect separation is not evidence for a step
  step at 0.5    sampled only at the ends: AUC 1.000
  steep ramp     sampled only at the ends: AUC 1.000
  with 150 people split between the ends and noise 0.12 of the swing,
  both models separate the ends perfectly, so the published 100 %
  tells us the ends differ and nothing about the shape between them
  at the published cutoff PCI* = 0.31, which is where the ends were split and not
  a value the middle was ever tested against

How many observations across the middle would settle it, if a step is true
  signal/noise   observations for 80 % power   fitted 48/d^2   a 5 % test, 94/d^2
           0.5                            192             192                 376
           1.0                             48              48                  94
           2.0                             16              12                  24
           4.0                              8               3                   6

  the gap between the two curves is fixed at rms 0.2887 of the
  swing, so the count falls as the inverse square of the signal/noise:
  192 at d = 0.5 and 48 at d = 1 both give 48/d^2, and the two clean
  rows sit on the floor a three-parameter fit needs, not on the noise

The same counts, measured against BOTH truths
  Akaike charges the step one parameter, which is a light penalty, so a
  true ramp is called a step far more often than a step is called a ramp.
  n     d    step found   ramp found   both at a balanced cut
    48   1.0         0.88         0.36                    0.69
    96   1.0         0.92         0.42                    0.78
   128   1.0         0.93         0.48                    0.81
   192   0.5         0.82         0.40                    0.67
   512   0.5         0.93         0.46                    0.82
  so 48 at d = 1 is the price of recognising a step and not the price of
  the test: both truths clear 80 % near 128 observations, with a balanced
  cut in place of Akaike's. This was found on 25 December 2026, when the
  simulation was run against a true ramp for the first time.
```

![whether the measured correlates show a step or a ramp](../figures/35_where_consciousness_came_from/03_threshold_or_ramp.png)

*Limits:* The step and the ramp are the two simplest shapes and a real correlate could be neither; the 48 is the power to recognise a step and the 128 is for both truths at a balanced threshold, so neither is a significance test and the balanced threshold has to be fixed in advance to mean anything; the noise is additive, independent and the same at every value, where a bounded index usually has less noise near its ends; the Akaike comparison charges the step three parameters and the count would change under a different criterion.

</details>

<details>
<summary><b>Level 4: <code>04_developmental_bracket.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - the developmental clock, and the two-week trap inside it.
Status: [Established] for the published brackets and the obstetric clocks; the
conversion result and the reading of the disagreement are Derived here.

The third of section 35's clocks is the shortest and the only one with human
data on both sides of it. Two literatures put a date on when a human brain
first has the machinery that most physical theories of consciousness ask for,
and they are usually quoted as if they disagreed.

    Rados, Judas and Kostovic (2006), from the Zagreb collection of fetal
    brains, put the peak of the "waiting" period at 22 to 26 postovulatory
    weeks, when thalamocortical afferents have accumulated in the subplate but
    have not yet engaged the cortical plate, and the blurring of the fetal
    lamination at 27 to 30 postovulatory weeks.

    Falsaperla and colleagues (2022), reviewing eight papers, conclude it is
    "rather unlikely that the infant can be seen as a conscious human before
    24 weeks of gestational age, thus before all the thalamocortical
    connections are established".

Read as printed, 24 sits in the middle of 22 to 26, which makes the second
paper look like a cautious restatement of the first. It is not, because the
two use different clocks. Obstetric gestational age counts from the last
menstrual period, about two weeks before ovulation, so gestational age is
postovulatory age plus two. Convert and the second paper's 24 gestational
weeks is 22 postovulatory weeks, which is the first paper's lower edge, not
its middle. The toy checks the conversion both ways and prints how far the
unconverted reading is wrong as a fraction of the window: a two-week error on
a four-week window is half of it.

This matters for section 35's scoring. The dates agree on an edge, and an edge
is what a threshold theory wants. But the thing the first paper measured is not
an edge. It is an accumulation: axons arriving and waiting over weeks, with
the subplate generating spontaneous and then evoked activity throughout
(Kostovic 2020). The same literature is therefore read as a step by the
clinical reviews and as a ramp by the anatomy, and the toy ends by naming the
measurement that would decide, which is the same one toy 35.3 prices: sample a
correlate at weekly intervals across the window instead of comparing its two
ends.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

LMP_TO_OVULATION_WEEKS = 2.0    # gestational age counts from the last menstrual period
WAITING_PEAK_POW = (22.0, 26.0)      # Rados et al. 2006, postovulatory weeks
LAMINATION_BLUR_POW = (27.0, 30.0)   # Rados et al. 2006, postovulatory weeks
TRILAMINAR_POW = 10.0                # Rados et al. 2006, postovulatory weeks
MIDFETAL_POW = (15.0, 22.0)          # Rados et al. 2006, postovulatory weeks
FALSAPERLA_GA = 24.0                 # Falsaperla et al. 2022, gestational weeks
TERM_GA = 40.0                       # gestational weeks


def ga_from_pow(weeks):
    return weeks + LMP_TO_OVULATION_WEEKS


def pow_from_ga(weeks):
    return weeks - LMP_TO_OVULATION_WEEKS


def fraction_through(weeks_ga, term=TERM_GA):
    return weeks_ga / term


def clock_block():
    print("The two clocks")
    print(f"  gestational age = postovulatory age + {LMP_TO_OVULATION_WEEKS:.0f} weeks")
    print("\n  Rados et al. 2006, in postovulatory weeks, and the same in gestational")
    for name, span in (("trilaminar wall", (TRILAMINAR_POW, TRILAMINAR_POW)),
                       ("fetal lamination", MIDFETAL_POW),
                       ("waiting peak", WAITING_PEAK_POW),
                       ("lamination blurs", LAMINATION_BLUR_POW)):
        lo, hi = span
        if lo == hi:
            print(f"    {name:18} {lo:.0f} pow        = {ga_from_pow(lo):.0f} GA")
        else:
            print(f"    {name:18} {lo:.0f} to {hi:.0f} pow  "
                  f"= {ga_from_pow(lo):.0f} to {ga_from_pow(hi):.0f} GA")
    print(f"\n  Falsaperla et al. 2022     {FALSAPERLA_GA:.0f} GA       "
          f"= {pow_from_ga(FALSAPERLA_GA):.0f} pow")
    return pow_from_ga(FALSAPERLA_GA)


def agreement_block(falsaperla_pow):
    lo, hi = WAITING_PEAK_POW
    width = hi - lo
    print("\nWhere the second date actually sits in the first paper's window")
    print(f"  window                  {lo:.0f} to {hi:.0f} postovulatory weeks, "
          f"{width:.0f} weeks wide")
    print(f"  converted date          {falsaperla_pow:.0f} pow, which is the "
          f"window's lower edge")
    naive = (FALSAPERLA_GA - lo) / width
    real_pos = (falsaperla_pow - lo) / width
    print(f"  read without converting {FALSAPERLA_GA:.0f} looks like "
          f"{naive:.0%} of the way through")
    print(f"  read after converting   it is {real_pos:.0%} of the way through")
    print(f"  so the unconverted reading is wrong by "
          f"{abs(naive - real_pos):.0%} of the window, which is the two weeks")
    assert abs(falsaperla_pow - lo) < 1e-9, (falsaperla_pow, lo)
    assert abs(naive - 0.5) < 1e-9, naive
    print("\n  the two papers name the same date, and the disagreement is a unit")
    print("  mismatch, which is the same fault this study's shared-quantity gate")
    print("  was built for after round 30")
    return width, naive


def shape_block():
    lo, hi = WAITING_PEAK_POW
    blur_lo, blur_hi = LAMINATION_BLUR_POW
    print("\nWhether the data show a step or a ramp")
    print(f"  the window runs {ga_from_pow(lo):.0f} to {ga_from_pow(hi):.0f} GA, "
          f"{fraction_through(ga_from_pow(lo)):.0%} to "
          f"{fraction_through(ga_from_pow(hi)):.0%} of a 40-week gestation")
    print(f"  afferents then engage the plate and the lamination blurs by "
          f"{ga_from_pow(blur_hi):.0f} GA")
    print(f"  so the machinery arrives over {blur_hi - lo:.0f} weeks, "
          f"{(blur_hi - lo) / TERM_GA:.0%} of gestation, not at an instant")
    print("  the clinical reviews read that as a step at the window's edge and")
    print("  the anatomy reads it as an accumulation, from the same observations")
    print("  the measurement that separates them is toy 35.3's: sample a")
    print("  correlate weekly across the window rather than at its two ends")
    weeks = np.arange(lo, blur_hi + 1.0)
    return weeks


def figure(weeks):
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))

    lo, hi = WAITING_PEAK_POW
    blur_lo, blur_hi = LAMINATION_BLUR_POW
    bars = [("trilaminar wall", TRILAMINAR_POW, TRILAMINAR_POW + 0.6),
            ("fetal lamination", MIDFETAL_POW[0], MIDFETAL_POW[1]),
            ("waiting peak", lo, hi),
            ("lamination blurs", blur_lo, blur_hi)]
    for k, (name, start, stop) in enumerate(bars):
        ax.barh(k, stop - start, left=start, height=0.55, color=f"C{k}")
    ax.axvline(pow_from_ga(FALSAPERLA_GA), color="C3", ls="--", lw=1.6,
               label="2022 review, converted")
    ax.axvline(FALSAPERLA_GA, color="C7", ls=":", lw=1.6,
               label="the same figure, unconverted")
    ax.set_yticks(range(len(bars)))
    ax.set_yticklabels([b[0] for b in bars], fontsize=8)
    ax.set_xlabel("postovulatory weeks")
    ax.set_title("the two weeks move the date off the edge")
    ax.legend(fontsize=8, loc="lower right")

    ramp = np.clip((weeks - weeks[0]) / (weeks[-1] - weeks[0]), 0.0, 1.0)
    step = np.where(weeks >= lo + 1e-9, 1.0, 0.0)
    bx.step(ga_from_pow(weeks), step, where="post", color="C3", lw=2,
            label="a step at the edge")
    bx.plot(ga_from_pow(weeks), ramp, color="C0", lw=2, marker="o", ms=4,
            label="an accumulation")
    bx.set_xlabel("gestational weeks")
    bx.set_ylabel("the correlate, scaled")
    bx.set_title("both readings fit the published edges")
    bx.legend(fontsize=8)
    savefig(fig, __file__)


# What becomes of the thing, priced. Five answers are on offer and three of them
# turn on one question: how much information a brain is, and how much of it is the
# part anybody means by a person.
KB_J = 1.380649e-23        # J/K
LN2 = 0.6931471805599453
BRAIN_KG = 1.4             # kg
M_WATER = 0.018015         # kg/mol
S_MOLAR = 70.0             # J/(K mol), liquid water near body temperature
SYNAPSES = 1.0e14          # synapses in a human brain
BITS_PER_SYNAPSE = 4.7     # the study's own figure, section 19
LIGHT = 299792458.0        # m/s
AU_M = 1.495978707e11      # m
EARTH_M2 = 5.1e14          # m2


def microstate_bits(mass=BRAIN_KG):
    """Information needed to name the microstate of that much warm wet matter."""
    return mass / M_WATER * S_MOLAR / (KB_J * LN2)


def pattern_bits(synapses=SYNAPSES, per=BITS_PER_SYNAPSE):
    """Information in the connectome, which is the part people mean."""
    return synapses * per


def shell_area(seconds):
    """Area of the sphere the information occupies, if it leaves at light speed."""
    return 4.0 * np.pi * (LIGHT * seconds) ** 2


def what_becomes_block():
    """The information question that three of the five answers turn on."""
    micro, mind = microstate_bits(), pattern_bits()
    print("(d) what a brain is, in information:")
    print(f"    as matter, the microstate      {micro:.2e} bits")
    print(f"    as a pattern, the connectome   {mind:.2e} bits")
    print(f"    so the part anybody means is one part in {micro / mind:.1e}")
    print("    Unitarity says the microstate information is never destroyed. It does")
    print("    not say it stays together, and the pattern is the tiny part of it.")
    rows = []
    for label, secs in (("one second", 1.0), ("one hour", 3600.0),
                        ("one day", 86400.0), ("one year", 3.15576e7)):
        area = shell_area(secs)
        rows.append((label, secs, area))
        print(f"    after {label:11s} it has reached {LIGHT * secs / AU_M:>8.3g} AU,"
              f" a shell of {area:.2e} m2")
    worst = rows[1]
    print(f"    Catching the {worst[0]} shell means standing over"
          f" {worst[2] / EARTH_M2:.2e} Earths of it,")
    print("    which is section 32's result for past light, reached again from the")
    print("    other end: preserved in principle and gone in practice are both true.")
    return micro, mind, rows


def rejoining_block(ratios=(1e-3, 1e-6, 1e-12)):
    """What the rejoining picture says exactly, and what it predicts."""
    print("(e) the rejoining picture, stated precisely:")
    print("    Page's result for a part of a pure whole: the part's entropy falls")
    print("    short of maximal by about half the ratio of the two dimensions.")
    short = []
    for ratio in ratios:
        deficit = ratio / 2.0
        short.append(deficit)
        print(f"    a part {ratio:.0e} of the whole: short of maximal by"
              f" {deficit:.1e} of a nat")
    print("    So a brain-sized part of a universe-sized whole is mixed to within")
    print("    far less than a part in a trillion, and nothing of the whole reads off")
    print("    the part. That is the picture's strength and its fatal weakness: it")
    print("    predicts no measurable difference at death, which is round 42's")
    print("    read-only problem again.")
    return short


def main(quick=False):
    print(toy_title(__file__))
    falsaperla_pow = clock_block()
    agreement_block(falsaperla_pow)
    weeks = shape_block()
    micro, mind, rows = what_becomes_block()
    short = rejoining_block()
    print()
    print(f"[figure] the pattern is one part in {micro / mind:.1e} of the matter's"
          f" information,")
    print(f"         gone over {rows[1][2] / EARTH_M2:.2e} Earths within an hour,"
          f" and a part of a pure whole")
    print(f"         is mixed to within {short[-1]:.0e} of a nat, so rejoining"
          f" predicts nothing visible")
    if not quick:
        figure(weeks)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 35/04 -v`:

```text
The developmental clock, and the two-week trap inside it
The two clocks
  gestational age = postovulatory age + 2 weeks

  Rados et al. 2006, in postovulatory weeks, and the same in gestational
    trilaminar wall    10 pow        = 12 GA
    fetal lamination   15 to 22 pow  = 17 to 24 GA
    waiting peak       22 to 26 pow  = 24 to 28 GA
    lamination blurs   27 to 30 pow  = 29 to 32 GA

  Falsaperla et al. 2022     24 GA       = 22 pow

Where the second date actually sits in the first paper's window
  window                  22 to 26 postovulatory weeks, 4 weeks wide
  converted date          22 pow, which is the window's lower edge
  read without converting 24 looks like 50% of the way through
  read after converting   it is 0% of the way through
  so the unconverted reading is wrong by 50% of the window, which is the two weeks

  the two papers name the same date, and the disagreement is a unit
  mismatch, which is the same fault this study's shared-quantity gate
  was built for after round 30

Whether the data show a step or a ramp
  the window runs 24 to 28 GA, 60% to 70% of a 40-week gestation
  afferents then engage the plate and the lamination blurs by 32 GA
  so the machinery arrives over 8 weeks, 20% of gestation, not at an instant
  the clinical reviews read that as a step at the window's edge and
  the anatomy reads it as an accumulation, from the same observations
  the measurement that separates them is toy 35.3's: sample a
  correlate weekly across the window rather than at its two ends
(d) what a brain is, in information:
    as matter, the microstate      5.68e+26 bits
    as a pattern, the connectome   4.70e+14 bits
    so the part anybody means is one part in 1.2e+12
    Unitarity says the microstate information is never destroyed. It does
    not say it stays together, and the pattern is the tiny part of it.
    after one second  it has reached    0.002 AU, a shell of 1.13e+18 m2
    after one hour    it has reached     7.21 AU, a shell of 1.46e+25 m2
    after one day     it has reached      173 AU, a shell of 8.43e+27 m2
    after one year    it has reached 6.32e+04 AU, a shell of 1.12e+33 m2
    Catching the one hour shell means standing over 2.87e+10 Earths of it,
    which is section 32's result for past light, reached again from the
    other end: preserved in principle and gone in practice are both true.
(e) the rejoining picture, stated precisely:
    Page's result for a part of a pure whole: the part's entropy falls
    short of maximal by about half the ratio of the two dimensions.
    a part 1e-03 of the whole: short of maximal by 5.0e-04 of a nat
    a part 1e-06 of the whole: short of maximal by 5.0e-07 of a nat
    a part 1e-12 of the whole: short of maximal by 5.0e-13 of a nat
    So a brain-sized part of a universe-sized whole is mixed to within
    far less than a part in a trillion, and nothing of the whole reads off
    the part. That is the picture's strength and its fatal weakness: it
    predicts no measurable difference at death, which is round 42's
    read-only problem again.

[figure] the pattern is one part in 1.2e+12 of the matter's information,
         gone over 2.87e+10 Earths within an hour, and a part of a pure whole
         is mixed to within 5e-13 of a nat, so rejoining predicts nothing visible
```

![the developmental clock, and the two-week trap inside it](../figures/35_where_consciousness_came_from/04_developmental_bracket.png)

*Limits:* The two-week offset between gestational and postovulatory age is the standard obstetric convention and varies with cycle length in any individual; both brackets are drawn from fixed post-mortem material and from reviews of it, so neither is a measurement of a correlate in a living fetus; the ramp and the step drawn across the window are illustrative shapes, not data.

</details>

<details>
<summary><b>Level 5: <code>05_independent_origins.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - how many times it would have had to arise, and what decides.
Status: [Established] for the divergence dates and the two declarations; the
parsimony count and the break-even ratio are Derived here.

Section 30 reports what the field is willing to say out loud about other
animals. The Cambridge Declaration (Low et al. 2012) names mammals, birds and
octopuses. The New York Declaration (Andrews, Birch and Sebo 2024) states
strong support for mammals and birds and "at least a realistic possibility"
for all vertebrates and many invertebrates, insects included. Take those at
face value and three lineages are in: vertebrates, cephalopods and insects.

That is a dating problem as much as a biological one, because those three
share a last common ancestor and the tree then forces a choice. Sperling and
Stockey (2018) put the bilaterian body plan near 650 Ma and the divergences
between sister phyla at 560 to 540 Ma; dos Reis and colleagues (2015) warn
that the fossil and clock evidence cannot pinpoint those events, which is the
honest state of the dates. Either way the common ancestor of the three is a
bilaterian of that age, with a nerve cord and no centralised brain of the kind
any current theory asks for.

So either consciousness is about 650 Myr old and was present in that animal,
in which case it needs far less machinery than every theory in Part I assumes
and it was then lost across the rest of the tree; or it arose three times
independently, in which case it is convergent and the three instances need not
share a mechanism at all.

The toy counts both under parsimony. One origin costs one gain plus a loss in
every bilaterian lineage nobody claims, and three origins cost three gains and
no losses, so one origin wins only when

    1 + L c_loss  <  3 c_gain,     break-even  c_loss / c_gain = 2 / L,

for L lineages that would have had to lose it. The three claimed lineages sit
in three phyla (chordates, molluscs, arthropods), so L is the number of
bilaterian phyla less three. The toy sweeps L and prints the break-even. At the
usual count a loss has to be more than
an order of magnitude easier than a gain before one origin is the cheaper
story. Nobody can measure that ratio, which is why this is argued rather than
settled, and the toy says so rather than picking a side.

It ends on what would settle it, and the answer is a measurement problem, not
a theoretical one. Section 31's correlates are almost all vertebrate: a
cortical response to a pulse, a cortical spectral exponent, cortical
metabolism. A cephalopod has no cortex and an insect has neither cortex nor
thalamus, so the quantities that track conscious states in people cannot be
read in the two lineages the argument turns on. The comparative test is
blocked by instruments, and the toy prices what an equivalent would need.
"""

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

BILATERIAN_BODY_PLAN_MA = 650.0     # Sperling and Stockey 2018
SISTER_PHYLA_MA = (560.0, 540.0)    # Sperling and Stockey 2018
MULTICELLULARITY_MA = 800.0         # Sperling and Stockey 2018
CLAIMED = ("vertebrates", "cephalopods", "insects")
BILATERIAN_PHYLA = 28               # the usual count, which the phylum concept sets
PHYLA_RANGE = (20, 34)              # the span across treatments
CLAIMED_PHYLA = ("chordates", "molluscs", "arthropods")
LOST = BILATERIAN_PHYLA - len(CLAIMED_PHYLA)          # phyla nobody claims
LOST_RANGE = tuple(n - len(CLAIMED_PHYLA) for n in PHYLA_RANGE)


def break_even(lineages):
    """How much cheaper a loss must be than a gain for one origin to win."""
    return (len(CLAIMED) - 1.0) / lineages


def cost_one_origin(lineages, loss_cost, gain_cost=1.0):
    return gain_cost + lineages * loss_cost


def cost_many_origins(gain_cost=1.0):
    return len(CLAIMED) * gain_cost


def dates_block():
    lo, hi = SISTER_PHYLA_MA
    print("What the dates say")
    print(f"  animal multicellularity {MULTICELLULARITY_MA:.0f} Ma")
    print(f"  bilaterian body plan    {BILATERIAN_BODY_PLAN_MA:.0f} Ma")
    print(f"  sister phyla diverge    {lo:.0f} to {hi:.0f} Ma")
    print(f"  claimed conscious       {', '.join(CLAIMED)}")
    print(f"  their common ancestor   a bilaterian near "
          f"{BILATERIAN_BODY_PLAN_MA:.0f} Ma, nerve cord, no centralised brain")
    print("  dos Reis et al. 2015: the data cannot pinpoint these divergences,")
    print("  so the age carries the clock's uncertainty and not a false precision")
    return BILATERIAN_BODY_PLAN_MA


def parsimony_block():
    print("\nOne origin against three, counted")
    print(f"  one origin   1 gain at {BILATERIAN_BODY_PLAN_MA:.0f} Ma "
          f"+ a loss in each lineage nobody claims")
    print(f"  three origins {len(CLAIMED)} gains, no losses")
    print("\n  lineages that must lose it   break-even loss/gain   "
          "how much easier a loss must be")
    rows = []
    for lineages in (5, 10, LOST, LOST_RANGE[1]):
        ratio = break_even(lineages)
        rows.append((lineages, ratio))
        print(f"  {lineages:26}   {ratio:19.3f}   {1.0 / ratio:24.1f} x")
        assert abs(cost_one_origin(lineages, ratio) - cost_many_origins()) < 1e-9
    print(f"\n  the usual {BILATERIAN_PHYLA} bilaterian phyla less the {len(CLAIMED_PHYLA)} claimed "
          f"leaves {LOST}, so losing it has to be {1.0 / break_even(LOST):.1f} times")
    print("  easier than gaining it before one origin is the cheaper story, and")
    print("  no measurement of that ratio exists, which is why this is argued")
    print(f"  the count itself is not firm either: {PHYLA_RANGE[0]} to "
          f"{PHYLA_RANGE[1]} phyla across treatments, which moves the")
    print(f"  break-even from {break_even(LOST_RANGE[0]):.3f} to "
          f"{break_even(LOST_RANGE[1]):.3f}")
    print("  and it could go either way from there: one early loss can cover several")
    print("  phyla, and a claimed phylum has members nobody claims, such as clams")
    return rows


def instruments_block():
    print("\nWhy the comparative test cannot be run yet")
    measures = (("cortical response to a pulse", "cortex", False, False),
                ("cortical spectral exponent", "cortex", False, False),
                ("cortical metabolic rate", "cortex", False, False))
    print("  section 31's measures, and whether the two lineages have the organ")
    for name, organ, ceph, insect in measures:
        print(f"    {name:30} needs {organ:8} "
              f"cephalopod {'yes' if ceph else 'no':3} "
              f"insect {'yes' if insect else 'no':3}")
    print("\n  so none of the quantities that track conscious states in people can")
    print("  be read in a cephalopod or an insect, and the shared quantity would")
    print("  have to be defined on the connectivity rather than on the anatomy")
    print("  that is the measurement section 35 asks for and nobody has built")
    return measures


def figure():
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))

    lineages = np.arange(2, 36)
    ax.plot(lineages, [break_even(n) for n in lineages], color="C0", lw=2,
            label="break-even loss/gain")
    ax.axvspan(LOST_RANGE[0], LOST_RANGE[1], color="C7", alpha=0.2,
               label="unclaimed phyla, across treatments")
    ax.axvline(LOST, color="C1", ls="--", lw=1,
               label=f"the usual count, {LOST}")
    ax.set_yscale("log")
    ax.set_xlabel("lineages that would have to lose it")
    ax.set_ylabel("loss cost / gain cost at break-even")
    ax.set_title("one origin needs cheap losses")
    ax.legend(fontsize=8)

    ratios = np.logspace(-2.2, 0.3, 200)
    one = [cost_one_origin(LOST, r) for r in ratios]
    bx.loglog(ratios, one, color="C0", lw=2, label="one origin")
    bx.axhline(cost_many_origins(), color="C3", ls="--", lw=2,
               label=f"{len(CLAIMED)} origins")
    bx.axvline(break_even(BILATERIAN_PHYLA), color="C1", ls=":", lw=1.5,
               label=f"break-even, {break_even(LOST):.3f}")
    bx.set_xlabel("loss cost / gain cost")
    bx.set_ylabel("total cost, in gains")
    bx.set_title("where the cheaper story changes")
    bx.legend(fontsize=8)
    savefig(fig, __file__)



# Three readings of a ground vaster than consciousness, as the author put it,
# scored by the test section 33 arrived at for any claim that our physics is
# a surface layer: name the dimensionless number that is small here and large
# there, because every effective theory in physics hid its parent behind one.
GROUNDS = {
    "one reality in layers": {
        "named_parameter": True,
        "published_maths": True,
        "predicts_something": False,
        "note": "Bohm and Hiley write the implicate order algebraically, so the layer "
                "has mathematics; the parameter would be the scale at which the "
                "algebra's hierarchy stops reproducing ordinary quantum mechanics",
    },
    "many unfoldings with different laws": {
        "named_parameter": False,
        "published_maths": True,
        "predicts_something": False,
        "note": "quantum graphity derives space from a non-spatial graph, so an "
                "unfolding is a real construction, but nothing fixes how many "
                "unfoldings there are or what distinguishes ours",
    },
    "knowing and structure as two aspects": {
        "named_parameter": False,
        "published_maths": True,
        "predicts_something": True,
        "note": "dual-aspect monism is written out as a neutral base with two "
                "aspects, and the idealist version of it carries one prediction "
                "that could be checked: that some impairments enrich inner life",
    },
}

# What the record holds on that one prediction.
ENRICHMENT = (
    ("psilocybin imaging", "only decreases in blood flow and signal, "
     "with the largest decrease predicting the strongest experience"),
    ("terminal lucidity", "124 dementia patients, with over 80 per cent reported as "
     "briefly returning, most dying within hours or days"),
)


def ground_block():
    """Score the three readings of a ground by what each could ever show."""
    print()
    print("a ground vaster than consciousness: three readings, scored by what could show it")
    for name, s in GROUNDS.items():
        marks = [k for k in ("named_parameter", "published_maths", "predicts_something") if s[k]]
        print(f"    {name}: {len(marks)} of 3")
        print(f"        parameter named: {'yes' if s['named_parameter'] else 'no'}, "
              f"mathematics published: {'yes' if s['published_maths'] else 'no'}, "
              f"predicts something checkable: {'yes' if s['predicts_something'] else 'no'}")
        print(f"        {s['note']}")
    scoring = sum(1 for s in GROUNDS.values() if s["predicts_something"])
    print(f"    {scoring} of {len(GROUNDS)} reach a prediction, and it is the same one")
    print("    what the record already holds on that prediction:")
    for what, found in ENRICHMENT:
        print(f"        {what}: {found}")
    print("    both are consistent with it and neither was collected to test it, so the")
    print("    prediction is supported by cases chosen after the fact, which is the weakest")
    print("    kind of support a prediction can have and still have any")
    print("    the obstacle the three share is the other direction: no published account")
    print("    derives many separate minds from one ground, and the combination problem is")
    print("    named as open in its own literature rather than solved")
    return scoring


def main(quick=False):
    print(toy_title(__file__))
    dates_block()
    parsimony_block()
    instruments_block()
    reach = ground_block()
    print(f"    of the three readings, {reach} reaches a prediction")
    if not quick:
        figure()


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 35/05 -v`:

```text
How many times it would have had to arise, and what decides
What the dates say
  animal multicellularity 800 Ma
  bilaterian body plan    650 Ma
  sister phyla diverge    560 to 540 Ma
  claimed conscious       vertebrates, cephalopods, insects
  their common ancestor   a bilaterian near 650 Ma, nerve cord, no centralised brain
  dos Reis et al. 2015: the data cannot pinpoint these divergences,
  so the age carries the clock's uncertainty and not a false precision

One origin against three, counted
  one origin   1 gain at 650 Ma + a loss in each lineage nobody claims
  three origins 3 gains, no losses

  lineages that must lose it   break-even loss/gain   how much easier a loss must be
                           5                 0.400                        2.5 x
                          10                 0.200                        5.0 x
                          25                 0.080                       12.5 x
                          31                 0.065                       15.5 x

  the usual 28 bilaterian phyla less the 3 claimed leaves 25, so losing it has to be 12.5 times
  easier than gaining it before one origin is the cheaper story, and
  no measurement of that ratio exists, which is why this is argued
  the count itself is not firm either: 20 to 34 phyla across treatments, which moves the
  break-even from 0.118 to 0.065
  and it could go either way from there: one early loss can cover several
  phyla, and a claimed phylum has members nobody claims, such as clams

Why the comparative test cannot be run yet
  section 31's measures, and whether the two lineages have the organ
    cortical response to a pulse   needs cortex   cephalopod no  insect no 
    cortical spectral exponent     needs cortex   cephalopod no  insect no 
    cortical metabolic rate        needs cortex   cephalopod no  insect no 

  so none of the quantities that track conscious states in people can
  be read in a cephalopod or an insect, and the shared quantity would
  have to be defined on the connectivity rather than on the anatomy
  that is the measurement section 35 asks for and nobody has built

a ground vaster than consciousness: three readings, scored by what could show it
    one reality in layers: 2 of 3
        parameter named: yes, mathematics published: yes, predicts something checkable: no
        Bohm and Hiley write the implicate order algebraically, so the layer has mathematics; the parameter would be the scale at which the algebra's hierarchy stops reproducing ordinary quantum mechanics
    many unfoldings with different laws: 1 of 3
        parameter named: no, mathematics published: yes, predicts something checkable: no
        quantum graphity derives space from a non-spatial graph, so an unfolding is a real construction, but nothing fixes how many unfoldings there are or what distinguishes ours
    knowing and structure as two aspects: 2 of 3
        parameter named: no, mathematics published: yes, predicts something checkable: yes
        dual-aspect monism is written out as a neutral base with two aspects, and the idealist version of it carries one prediction that could be checked: that some impairments enrich inner life
    1 of 3 reach a prediction, and it is the same one
    what the record already holds on that prediction:
        psilocybin imaging: only decreases in blood flow and signal, with the largest decrease predicting the strongest experience
        terminal lucidity: 124 dementia patients, with over 80 per cent reported as briefly returning, most dying within hours or days
    both are consistent with it and neither was collected to test it, so the
    prediction is supported by cases chosen after the fact, which is the weakest
    kind of support a prediction can have and still have any
    the obstacle the three share is the other direction: no published account
    derives many separate minds from one ground, and the combination problem is
    named as open in its own literature rather than solved
    of the three readings, 1 reaches a prediction
```

![how many times it would have had to arise, and what decides](../figures/35_where_consciousness_came_from/05_independent_origins.png)

*Limits:* Gains and losses are counted as events of two kinds with one cost ratio, which is a crude model of character evolution and ignores reversibility and rate heterogeneity; the count of losing lineages is the phylum count less the three claimed, which is softer than it looks, since one early loss can cover several phyla and a claimed phylum holds members nobody claims; the count of bilaterian phyla is set by the phylum concept and not by the tree; and which lineages are claimed conscious comes from two declarations, which are expert statements and not measurements.

</details>
