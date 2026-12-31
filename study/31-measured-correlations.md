## 31. Measured correlations: which physical quantities track conscious states

**Status: Established** for the measurements themselves, **Contested** for what they mean. Every theory in this study has to answer to these numbers, and most of the sections above were written around the theories rather than around the data. This section collects the data.

### Plain summary

Ask what physically changes when someone loses consciousness and comes back, and the honest answer is that a handful of quantities have been measured carefully enough to be worth a theory's attention. They are not the quantities most theories talk about.

Seven stand out. The brain's **energy use** falls and recovers, and there is a floor below which awareness does not appear. The brain's **response to a push** gets simpler: send a magnetic pulse into the cortex and the echo is complex when someone is conscious and compressible when they are not. **Nuclear spin** in an anaesthetic gas changes how much of it is needed, which on any ordinary account of anaesthesia it should not. And **magnetic fields** change what a person sees and feels, but only at strengths far above anything a brain or the atmosphere produces.

Two more come from older work and are the most quantitative of all. **Temperature**: cool a brain and its electrical activity stops at a measured temperature, and the rate at which its oxygen use falls changes where function goes, which lets the cost of function be separated from the cost of upkeep. **Solubility**: a general anaesthetic's potency times its solubility in a membrane lipid is constant, a law that holds to within the scatter for one solvent and fails for others, and that some lipid-soluble compounds break outright by abolishing nothing at all.

A seventh is the newest and, for a theory, the most awkward. Plot the power of the resting EEG against frequency on log axes, take out the oscillatory peaks, and what is left is close to a straight line. Its **slope** steepens when consciousness goes and returns when consciousness does. Under ketamine, which leaves people unresponsive but with vivid experience to report afterwards, the slope stays where it is in wakefulness. That makes it the one quantity here that tracks the experience rather than the responsiveness, which is exactly the distinction the cautions below turn on.

Five of the seven are correlations: a quantity that tracks the state. They are energy use, the response to a push, nuclear spin, temperature and the spectral slope. The other two are behaviours: a known force law and a known partition law, each with a known size, which tell you what a field or a molecule can and cannot do. Both kinds constrain a theory, and the second kind constrains it harder, because a force law does not care what anyone believes about consciousness.

Two cautions run through everything here. Most of this work measures **responsiveness** in an animal or a patient, and responsiveness is not experience: people in REM sleep and under ketamine are unresponsive and report vivid experience afterwards. And a correlation in a clinical population is not a mechanism; it is a place where a mechanism would have to show up.

### Core formula

Two of the quantities here are measurements with no formula behind them, and two follow from laws this study holds fixed.

The perturbational complexity index compresses the cortical response to a pulse. For a binarised spatiotemporal response matrix $SS$ of $N$ sources over $T$ samples,

$$\mathrm{PCI}=\frac{c_L(SS)\,\log_2(NT)}{H(SS)\,N\,T},\qquad H(SS)=-p\log_2 p-(1-p)\log_2(1-p)$$

where $c_L$ is the Lempel-Ziv complexity of the matrix read as one binary string and $p$ is the fraction of ones, so $H$ is the source entropy that normalises it (Casarotto et al. 2016; Lempel & Ziv 1976). The empirical cutoff is $\mathrm{PCI}^{*}=0.31$.

For a magnetic field, two laws fix what is possible. A static field $B$ acting on an ionic current density $J$ along a column of length $L$ presses on the cupula with

$$p=JBL\quad\text{(Pa)},$$

and an oscillating field of amplitude $B$ at frequency $f$ induces, around a path of radius $r$,

$$E=\pi f r B\quad\text{(V/m)}.$$

Both are linear in $B$, which is the whole argument of toys 31.3 and 31.4: a field twelve orders of magnitude weaker does twelve orders of magnitude less, and no choice of frequency inside the biological range makes that up.

A third formula is needed because this section's job is to price what would break each correlation, and a correlation is broken by a measurement, which has a size. For a two-group comparison at a two-sided $\alpha$ with power $1-\beta$, the number needed in each group is

$$n=\frac{2\,(z_{\alpha/2}+z_{\beta})^{2}}{d^{2}},\qquad d=\frac{\mu_1-\mu_2}{\sigma},$$

and for two proportions the same expression with $d$ replaced by the arcsine difference $h=2\arcsin\sqrt{p_1}-2\arcsin\sqrt{p_2}$. Where a paper reports only a difference, its group sizes and a $p$ value, $d$ runs the other way out of the same test: $t=F^{-1}_{\nu}(1-p/2)$ with $\nu=n_1+n_2-2$, then $d=t\sqrt{1/n_1+1/n_2}$, which also recovers the standard deviation the paper did not print. Every replication size quoted below is this formula at $\alpha=0.05$ and 80 % power, marked `Derived here`, and each one assumes the published $p$ came from the two-sample test it appears to be.

### Empirical support

- **Peer-reviewed.** **[E]** The resting EEG's broad-band spectral exponent, the slope of its power spectral density once the oscillatory peaks are removed, steepened on loss of consciousness in every subject given xenon or propofol, while ketamine, which left experience reportable afterwards, kept a wakefulness-like broad-band decay and flattened only the 20 to 40 Hz part. The exponent correlated highly with the perturbational complexity index measured in the same laboratory's earlier work. Fifteen healthy volunteers, five per agent, each dosed to unresponsiveness at Ramsay 6, with the presence of experience settled by delayed report (Colombo et al. 2019).
- **Peer-reviewed.** **[E]** Under steady-state anaesthesia the exponent itself has been measured: 2.07 under propofol in 27 patients and 2.37 under sevoflurane in 17, a difference of 0.30 at $p=0.039$, from a retrospective analysis of an open clinical database (Shen et al. 2026).
- **Peer-reviewed.** **[E]** A metabolic floor. Cortical glucose metabolism at about 42 % of the normal rate accompanied or preceded the return of awareness, and that figure accounted for the current or imminent presence of awareness in 94 % of 131 patients with disorders of consciousness (Stender et al. 2016).
- **Peer-reviewed.** **[E]** A complexity cutoff. $\mathrm{PCI}^{*}=0.31$ separated conscious from unconscious conditions with an area under the ROC curve of 100 % in a 150-person benchmark whose members could report, and reached 94.7 % sensitivity, 36 of 38, in the minimally conscious state (Casarotto et al. 2016).
- **Peer-reviewed.** **[E]** The cutoff leads the bedside diagnosis. Of 43 patients judged vegetative, 9 sat above the cutoff, and 6 of those 9 had emerged to the minimally conscious state at six months, against 5 of 21 below it: 67 % against 24 %, a factor of 2.8 (Casarotto et al. 2016; toy 31.2). The full text, read in the issues pass, adds that one of the 9 and two of the 21 had an unknown outcome, so on the known cases the figures are 6 of 8 and 5 of 19, 75 % against 26 %, a factor of 2.8 either way. The figures above are the conservative reading, which counts an unknown outcome as no emergence.
- **Peer-reviewed.** **[C]** Nuclear spin changes anaesthetic potency. Four stable xenon isotopes of identical polarisability, 3.60 cubic angstroms, differed in the dose needed to abolish the righting reflex in mice, 80 mice in four groups of 20. Xenon alone is too weak at one atmosphere, so every measurement was made with 0.50 % isoflurane present, giving 15 ± 4 % and 16 ± 5 % for the two spin-zero isotopes against 22 ± 5 % and 23 ± 7 % for the two with nuclear spin. The figures the paper headlines, and that everyone citing it quotes, are for xenon on its own: 70 ± 4 % and 72 ± 5 % against 99 ± 5 % and 105 ± 7 % (Li et al. 2018). Those were calculated from the first row, not measured, and toy 31.5 recovers the conversion, which is one constant of 4.558 across all four isotopes and implies an isoflurane potency of 0.641 % that the literature supports. **This line is labelled Contested**, because whether the measured comparison is significant at all depends on what the paper's ± means, and the paper does not say: read as standard errors of fitted ED50 values, which is the usual convention for an ED50, the measured row stands at about 1.31 standard errors, short of the conventional bar. The measurement is real and peer reviewed, which is what the grade records; what it establishes is not settled, which is what the label now records.
- **Peer-reviewed.** **[E]** Stabilising microtubules delays anaesthetic unconsciousness. Male rats given 0.75 mg/kg epothilone B took on average 69 s longer to lose the righting reflex under 4 % isoflurane, Cohen's d 1.9, not accounted for by repeated isoflurane exposure (Khan et al. 2024).
- **Replicated.** **[E]** A static magnetic field moves a sense organ. People inside an MRI magnet develop a sustained nystagmus that scales with field strength, reverses with magnet polarity, varies with head orientation and is absent in people without labyrinthine function, consistent with a Lorentz force on endolymph ionic currents (Roberts et al. 2011).
- **Peer-reviewed.** **[E]** An oscillating field changes what a person sees, at 8.14 mT. The classic magnetophosphene threshold at 20 Hz corresponds to an in-situ retinal electric field that Hirata et al. (2011) give as 53 mV/m in the exposure standard IEEE C95.6, and their anatomically detailed models put the brain field 10 % to 70 % above that value.
- **Peer-reviewed.** **[E]** Losing the brain's blood supply takes consciousness within about nine seconds, and it stays away for about twelve. In 888 episodes in healthy people on a centrifuge, unconsciousness came a mean of 9.10 s after the acceleration began when it built up at 1 G a second or faster, and never sooner than 5 s (Whinnery & Forster 2013). In 501 episodes of acceleration-induced loss of consciousness, absolute incapacitation, which is the unconsciousness, averaged 11.9 s, relative incapacitation 16 s and total incapacitation 28 s, with myoclonic convulsions in about 70 % of episodes lasting about 4 s, and dreamlike experience reported after the longer episodes (Whinnery & Whinnery 1990).

- **Peer-reviewed.** **[E]** Cortical electricity stops at a measured temperature. In 109 patients cooled for circulatory arrest, nasopharyngeal temperature at each event was: periodic complexes in the EEG 29.6 ± 3 °C, burst suppression 24.4 ± 4 °C, loss of the somatosensory N20-P22 21.4 ± 4 °C, electrocerebral silence 17.8 ± 4 °C, and loss of N13 17.3 ± 4 °C. Only 60 % were silent by 18 °C or 30 minutes, and the only absolute predictors of silence were a temperature below 12.5 °C and more than 50 minutes of cooling (Stecker et al. 2001).
- **Peer-reviewed.** **[E]** The temperature coefficient of cerebral metabolism changes where function stops. In dogs, the $Q_{10}$ of cerebral oxygen consumption was 2.23 from 37 to 27 °C, 4.53 from 27 to 14 °C, and 2.19 ± 0.59 from 13 to 7 °C once the EEG was already silent. The authors read the last figure as the direct effect of temperature on reaction rates alone (Michenfelder & Milde 1991, 1992).
- **Peer-reviewed.** **[E]** Lipid solubility is not sufficient for anaesthesia. Of fourteen polyhalogenated or perfluorinated compounds tested in rats, nine had products of MAC and oil-gas partition coefficient between 3.7 and 24.8 atm against 1.8 atm for conventional inhaled anaesthetics, and five abolished nothing at all when given alone, instead raising desflurane's MAC, despite dissolving in lipid and reaching the central nervous system (Koblin et al. 1994).
- **Peer-reviewed.** **[E]** Anaesthetic potency tracks solubility with a slope of $-1$ in one solvent only. For seven inhaled anaesthetics, the slope of log MAC against log solubility was $-1.04\pm0.07$ in lecithin, $-0.87\pm0.05$ in olive oil and $-0.82\pm0.05$ in benzene; the Meyer-Overton law requires exactly $-1$ (Taheri et al. 1991). The pharmacology nonetheless points to proteins rather than lipids as the target (Franks & Lieb 1994).

### Extrapolated properties

- **[C]** The metabolic correlate is not an information bound. The measured cost of one spike with its synaptic consequences is $2\times10^{10}$ times $k_BT$ and about $10^{10}$ times Landauer's quantum (section 19, toy 19.4), so the energy a conscious brain uses is the price of ion pumps and synaptic currents, not of handling bits. Reading the first quantity in this section as a brain approaching a limit on computation is wrong by ten orders of magnitude, which is also why a generalised seizure can raise energy use while experience goes.
- **[C]** A difference in the exponent is a fixed factor in the shape of the spectrum, whatever band it is fitted over: each 0.30 in the exponent is a factor of $10^{0.30}=2.0$ per decade of frequency in the ratio of low-frequency to high-frequency power. The 0.30 between propofol and sevoflurane is therefore a doubling per decade, which is a large difference between two agents that produce the same clinical state (toy 31.2, **Derived here**).
- **[C]** Both measured anaesthetic exponents sit at or just above 2, and 2 is the exponent a single relaxation process gives: a signal with an exponential autocorrelation of time constant $\tau$ has $S(f)\propto1/(1+(2\pi f\tau)^2)$, which is flat below a knee at $f_k=1/(2\pi\tau)$ and falls as $f^{-2}$ above it. If that reading is right, the knee fixes a time constant: a knee anywhere from 5 to 20 Hz means $\tau=8$ to 32 ms, the same decade as the 25 ms to 0.3 s that recurs across this study (toy 31.2, **Derived here**). Neither paper's abstract reports a knee, so this is a reading to be checked, not a result.

- **[C]** The two clinical cutoffs are not the same measurement. Metabolism is a scalar rate; the complexity index is a dimensionless compressibility of a spatiotemporal response. A system could in principle burn the energy without producing the structured response. No published series has applied both to one cohort, so the comparison in toy 31.2 is a comparison of published rates, not a measurement.
- **[C]** Applied together, with the overlap between their errors unknown, a both-must-agree rule would be between 89 % and 94 % correct and an either-suffices rule between 95 % and 100 %, by the Fréchet bounds (toy 31.2). The bounds are wide because the two measures are plainly not independent: a cortex below the metabolic floor is unlikely to mount a complex response.
- **[C]** The complexity index tracks reportable experience, not responsiveness. In the published table, 14 subjects sat above the cutoff while behaviourally unresponsive, and all of them were in REM sleep or under ketamine, both of which yield reports of vivid experience on waking. No condition sat at or below the cutoff while reporting experience (toy 31.1). That asymmetry is also why a low value is weaker evidence than a high one.
- **[S]** The xenon result is the strongest single piece of evidence in this study for a quantum degree of freedom mattering to consciousness, and it is one experiment in one laboratory. Everything turns on what its ± means, and the paper does not say. On the measured row, read as a standard deviation it is a standardised difference of 1.31 and the published groups of 20 are ample; read as a standard error of each fitted ED50, which is the usual convention for an ED50, it is 0.29, the measured comparison stands at about 1.31 standard errors, which is short of significance, and a replication needs 185 mice per group rather than 10 (toy 31.5). So the sample size is a weakness on one reading and not on the other, and the absence of an independent replication is a weakness on both.
- **[C]** A Schumann-scale field cannot act by either known route. A 3 T magnet exceeds a 1 pT field by a factor of $3\times10^{12}$, and because both force laws are linear in $B$ the ratio is the same whatever the assumed current density, which toy 31.3 demonstrates across four decades of it. By induction, the Schumann fundamental falls short of the measured phosphene threshold by a factor of $2.1\times10^{10}$; closing that by frequency alone would need about $4\times10^{11}$ Hz (toy 31.4).
- **[C]** So the field readings in sections 13 and 22 are not refuted by this, but they are pinned: either they name a coupling that is not the Lorentz force and not Faraday induction, and say how to measure it, or they are claiming an effect ten orders of magnitude below the weakest field effect on experience anyone has recorded.
- **[C]** The same argument leaves section 4 alone, and the distinction is worth stating because it is easy to get wrong. Both calculations start from a magnetic flux density measured outside the head. The brain's own local field potentials are electric fields inside tissue, of order volts per metre, which is above the 53 mV/m threshold rather than below it. A theory built on the brain's endogenous field in situ is not constrained by these numbers; a theory built on an external magnetic field at picotesla strength is. The MEG figure quoted later in this section is the field that leaks out of the head, not the field the tissue sits in.
- **[C]** Two unrelated measurements put the end of awareness at the same temperature. Cooling from 37 °C at the measured $Q_{10}$ of 2.23 reaches Stender et al.'s 42 % metabolic floor at 26.2 °C, which is 0.45 standard deviations from the measured burst-suppression temperature of 24.4 ± 4 °C. A PET study of brain-injured patients and a cooling curve in cardiac surgery have nothing in common but the brain, and they agree (toy 31.2). The comparison crosses a species line, because the coefficient is a dog's and the temperatures are people's. **Derived here.**
- **[C]** About 61 % of cerebral metabolism pays for function rather than for upkeep, and the share follows from two temperature coefficients alone. From 27 to 14 °C the measured rate falls 7.13-fold; chemistry alone, at the $Q_{10}$ of 2.19 measured once the EEG was silent, would fall 2.77-fold. The excess factor of 2.57 is what was switched off. No model of the brain and no assumption about what the function is enters the calculation. The size of the share is much less certain than that figure suggests: the silent $Q_{10}$ is published as $2.19\pm0.59$, and carrying that standard deviation through moves the excess factor to between 1.89 and 3.87 and the share to between 47 % and 74 %. What survives it is the existence of the share, since it vanishes only if the silent $Q_{10}$ equals the shutting-down one of 4.53, which is 3.97 standard deviations away (toy 31.2). **Derived here.**
- **[C]** The Meyer-Overton law survives only for a membrane lipid. Lecithin's slope sits 0.6 standard deviations from $-1$, olive oil's 2.6 and benzene's 3.6, so the law's exact form is ruled out for the two simple solvents and not for lecithin (toy 31.2). That constrains where anaesthetics act without saying what they do there, and a tight fit to a lipid is not by itself evidence for a lipid target. **Derived here** from the published slopes.
- **[C]** The temperature results bound any theory that locates consciousness in a physical quantity the brain maintains. Whatever that quantity is, cooling by 19.2 K must be enough to suspend it, because by then the cortex is electrically silent, and it must be restorable rather than destroyed, because patients recover from that depth. How little cooling would end a conscious state is not in this series, because every patient in it was anaesthetised throughout. The window is narrow and the same for every candidate mechanism.
- **[S]** The two figures measure different things. The nine seconds is a budget: how long consciousness runs on what the brain already holds once fresh blood stops arriving, and an upper figure for that, because it is counted from the start of the acceleration and not from the moment the flow stops. The twelve seconds is a recovery time. Together they bound any carrier: one with a long passive lifetime and no running cost would have to explain why nobody stays conscious through such an episode.

### What today's instruments can and cannot reach

Several sections here propose measuring a brain's own magnetic field, and section 22 asks
what a carrier would have to do at range. That turns on an instrument floor, so here is the
floor as published, and what it leaves open.

- **Peer-reviewed.** **[E]** The best atomic magnetometer in the literature reaches
  160 aT$/\sqrt{\text{Hz}}$ at 40 Hz in a 0.45 cm$^3$ measurement volume (Dang, Maloof &
  Romalis, arXiv:0910.2206; the copy read carries no journal reference).
- **Textbook.** **[E]** The standard review of magnetoencephalography gives the alpha rhythm
  over the posterior head as 1 to 2 pT, evoked fields as "several tens or hundreds of
  femtoteslas", and the thermal noise of body tissue, which it calls "the ultimate limit for
  the sensitivity of a biomagnetometer", as of order 0.1 fT$/\sqrt{\text{Hz}}$
  (Hämäläinen et al. 1993).
- **Derived here.** **[E]** Those two numbers sit a factor of 1.6 apart. So the magnetic route
  is no longer limited by the instrument: what stands in the way is the subject being warm,
  and no better magnetometer removes that. Any proposal here that asks for a more sensitive
  magnetometer is asking for something that would buy at most 60 per cent.
- **Derived here.** **[E]** A current dipole's field falls as $1/r^3$, so from 3 cm at the
  scalp the alpha rhythm reaches that floor at 0.74 m and an evoked field at 0.30 m
  (toy 31.4). A brain's own magnetic field is undetectable, by the best instrument that
  exists and by any instrument the thermal limit allows, beyond about arm's length.
- **Derived here.** **[E]** Averaging does not rescue it. White noise falls as $1/\sqrt{t}$,
  so detection range grows as $t^{1/6}$ and doubling the range costs 64 times the recording.
  At the antipodal baseline of 12,742 km the field is $1.96\times10^{-38}$ T, short of the
  floor by $5.11\times10^{21}$, and closing that takes $2.61\times10^{43}$ s, about
  $6\times10^{25}$ times the age of the universe.
- **Argument.** **[E]** What this does and does not settle. It closes the ordinary magnetic
  field as a carrier at any useful distance, which was already the reading of sections 4 and
  22, and it closes it by thermodynamics rather than by engineering, so a future instrument
  does not reopen it. It says nothing about a carrier that is not the brain's own magnetic
  field, which is the whole of section 22's analysis.

Sorting the measurements this study proposes by what equipment they need: the near-field
work in sections 4, 5 and 31 is doable now, since magnetoencephalography already runs at
$1.5\times10^4$ times its noise floor for alpha; the two-site protocols in sections 13, 32
and 62 are doable now and limited by subjects rather than sensors, as section 13's own
count shows; and any measurement of a brain's field at a distance is in the third class, not
for want of a device but because the thermal floor forbids it.

### Predictions and falsifiers

- **[C]** Two measurements would settle what the spectral slope is tracking. Fit the aperiodic part with a knee as well as a slope, in the same subjects, and see whether the knee moves with the state and whether the slope above it is 2: if the slope is well away from 2 and no knee appears in the band, the relaxation reading above is wrong and the exponent is something else. And test the exponent against reportable experience rather than against responsiveness, in a larger sample than five per agent, using ketamine and REM sleep as the cases where the two come apart. If the exponent tracks responsiveness after all, it loses the one property that makes it more interesting than the other six quantities here.

- **[C]** The exponent's absolute value is not yet a marker, and the published statistics say how far short it falls. Shen et al. (2026) separate propofol from sevoflurane by 0.30 in the exponent at $p=0.039$ with 27 and 17 patients. Running that $p$ backwards through the two-sample test gives $t=2.13$, a standardised difference of 0.66, and a within-agent standard deviation of 0.45 that the paper does not print (`Derived here`). The spread across patients under one agent is therefore half again the difference between agents, and an exponent read off one patient classifies the agent with an area under the ROC curve of 0.68, against 1.00 for $\mathrm{PCI}^{*}$ against state in a larger cohort. A replication needs 37 per group, 74 patients. The falsifier is the cross-sectional measurement: take the exponent in patients with no baseline of their own and see whether an absolute threshold classifies state at all. If it does not, every clinical use of a fixed exponent fails while Colombo et al.'s within-subject result stands untouched, and the exponent is a paired marker only.
- **[C]** Complexity reads the wrong way round in two places. The response to a touch is more complex asleep than awake in newborns, and turns to the adult pattern at 3 to 4 months (Rossi Sebastiano et al. 2026), and the variety of the ongoing signal rose while content fell in deep meditative absorption (Chowdhury et al. 2025). So a high score cannot yet be read as more experience in a newborn or in a trained meditator (sections 43 and 44).

- **[C]** Run the two clinical cutoffs on one cohort. If they disagree more often than either errs alone, which is arithmetically possible, the two quantities track different things and at most one of them is measuring what the theories care about. **Sized here:** the metabolic floor errs on 6 % of patients and $\mathrm{PCI}^{*}$ on 5.3 %, so their disagreement has to lie between 0.7 % if one set of errors sits inside the other and 11.3 % if no patient is failed by both. Telling those two apart takes 21 patients, and showing that disagreement exceeds the worse cutoff's own error rate takes 275. The cheap version answers the question that matters, which is whether the two measurements fail on the same patients (**Derived here**).

- **[C]** The prognostic lead is the cheapest clinical test in this section and it is one patient wide. Of 43 patients judged vegetative, 6 of the 9 above the cutoff emerged against 5 of the 21 below it, which is Fisher's exact $p=0.042$ (`Derived here`): move one patient across either cell and it is no longer significant. The arcsine difference is 0.89, so a replication needs 20 per group, 40 patients, barely more than the 30 the result rests on. If a cohort of that size finds no difference in emergence between patients above and below the cutoff, the index measures the current state and carries no information about the next six months, which is the claim that would change what happens at a bedside.
- **[C]** An independent laboratory repeats the xenon isotope comparison, blinded to isotope, reporting the ED50 values it measures in the mixture rather than only the ones it calculates for xenon alone, and saying whether its ± are deviations or errors. No difference between the spin-zero and spin-bearing isotopes would remove the result that sections 1 and 12 lean on hardest. How big that study has to be is not settled by the published paper, and the spread is the finding: on the measured row the standardised difference is 1.31 reading the ± as a deviation and 0.29 reading it as a standard error of each fitted ED50, which is the usual convention for an ED50, so the replication needs 10 or 185 mice per group (`Derived here`, toy 31.5). The published groups of 20 are ample on the first reading and underpowered on the second. Size a replication for 185 per group and it settles the question whichever reading is right, which is still a cheap experiment, and until someone runs it the quantum sections rest on one study whose error bars cannot be read with confidence.
- **[C]** There is a window between the fields that biology answers to and the fields that conscious states answer to, and it is narrow enough to close. Radical-pair chemistry responds at roughly 0.5 to 3 mT (section 12). The lowest perceptual effect recorded above is 8.14 mT, oscillating, and it works through the induced electric field, not through spin; the vestibular effect needs 1.5 T. A static field of a few mT therefore sits where the chemistry is known to respond and where neither of this section's two mechanisms can act: it induces nothing in a still head, and its Lorentz force on the cupula is some 500 times weaker than at 1.5 T. Any change in a conscious state at that strength would have to be spin, and no such change has been reported. This is the cheapest outstanding test in the study and it cuts both ways.
- **[C]** A replicated perceptual or behavioural effect of an applied field at picotesla strength, which is 8.14 billion times below the 8.14 mT of the lowest perceptual effect on record, so nearly ten orders of magnitude (`Derived here`), with sham-exposure controls and the field measured at the head, would show the induced-field argument above is not the binding constraint.
- **[C]** A vestibular effect of a static field at or below the Earth's field, about 50 µT and so 30,000 times below the 1.5 T the measured vestibular effect needs (`Derived here`), confirmed to be labyrinthine the way Roberts et al. confirmed it, would do the same for the force-law argument.
- **[C]** A patient with sustained awareness and reports, measured below 42 % of normal cortical metabolism, would break the metabolic floor. A single well-documented case would do it, because the claim is a floor and not a tendency.
- **[C]** Measure cerebral metabolism and cortical temperature in the same patients during cooling. If awareness is lost well away from 42 % of normal metabolism, the agreement reported above is a coincidence of two cohorts rather than one threshold seen twice.
- **[C]** Repeat the two-interval $Q_{10}$ measurement in a species whose cortex is silent at a different temperature. If the excess factor is not close to 2.5, the 61 % functional share is an artefact of the dog preparation rather than a general property. The published uncertainty already allows 1.89 to 3.87, so the test has to beat that band to say anything: it needs the silent $Q_{10}$ to a standard deviation nearer 0.2 than 0.6, which means more animals or a wider temperature interval, not a repeat of the same size.
- **[C]** The law has already been broken, so the open test is the other way round: apply Koblin et al.'s (1994) control to any mechanism this study discusses. Five of their fourteen compounds dissolve in lipid, reach the brain and abolish nothing, and in their own words any change produced by conventional anaesthetics and deemed important for the anaesthetic state should not be produced by these non-anaesthetics. Run the xenon-isotope comparison of this section, or the microtubule experiment of section 1, with a non-anaesthetic in place of the anaesthetic: if the effect appears anyway, it is not the effect that matters.

- **[C]** The Meyer-Overton slope is broken in two solvents out of three and the published standard errors say so without needing a new experiment. Against the required $-1$, Taheri et al.'s (1991) slopes give $z=-0.57$ in lecithin ($p=0.57$), $z=+2.60$ in olive oil ($p=0.009$) and $z=+3.60$ in benzene ($p=0.0003$) (`Derived here`). So the law holds in the one solvent that is a phospholipid and fails in the two that are not, which is what a protein or interface target predicts and what a bulk lipid target does not. The falsifier runs the other way: a solvent that is not a phospholipid and returns a slope statistically indistinguishable from $-1$ would show the pattern is about solvent chemistry rather than about the site, and would take this argument away from sections 1 and 31 both.

- **[C]** The microtubule result is the cheapest experiment in the whole study and nobody has run it again. Khan et al. (2024) report Cohen's $d=1.9$, but each rat was its own control, so no size for a replication with separate groups can be read from it (section 1). Two things would break it: an independent group finding no delay at 0.75 mg/kg of epothilone B in either sex, or the same delay produced by a drug that crosses into the brain and binds nothing in the cytoskeleton. The second is the sharper test, because epothilone B does more than stabilise microtubules.
- **[S]** On the nine-second budget: a conscious state maintained markedly longer than that after circulatory arrest, measured rather than inferred from later report, would point to a carrier with a different energy profile. Section 14 discusses why the existing reports do not establish this.

### Criticism

The obvious objection to this whole section is that correlations of this kind are measured in clinical populations, under anaesthesia, or in rodents, and none of those is a healthy person having an ordinary experience. That is right, and it limits what follows from the numbers. A floor measured in brain-injured patients may not be the floor in an intact brain.

The second objection is that most of this measures responsiveness. The righting reflex in a rodent is a motor response; the vegetative and minimally conscious states are defined by behaviour at the bedside. The complexity index is the exception, and its benchmark was built on people who could report, so even it is anchored to report rather than to experience.

The third is selection. These results were chosen because they are quantitative, primary and bear on the theories here. A different reviewer would choose differently, and nothing in this study corrects for the fact that striking results are easier to find and more likely to be published than null ones. The xenon and epothilone results are exactly the shape a systematic error in a single laboratory takes.

### Constraint ledger

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Every quantity here is measured within ordinary physics: two of the arguments in this section are applications of F6, and the temperature arguments use F3, since the metabolic rate is an energy budget and the Arrhenius scaling of reaction rates with temperature is ordinary chemistry. |

### In light of the others

This section is the bill the rest of the study has to pay.

Sections 1, 3 and 12, the quantum theories, get their direct experimental support in this study from the xenon and epothilone results, both single studies measuring a reflex in a rodent, and now from a third kind of result: nuclear spin changing how tubulin polymerizes in a dish, under a field, with a radical-pair model that fits it (section 12). The third is not a measurement on a conscious state at all, which is both its weakness and the reason it is worth more than the other two: it is repeatable on a bench, and it turns the question into one about field strength that this section's own numbers can bound. Section 8's decoherence argument is untouched by them.

Sections 13 and 22, with their field readings, are the ones the force laws pin down. The numbers in toys 31.3 and 31.4 are not an objection to the idea that fields matter, since fields plainly do matter at the strengths used in stimulation; they are an objection to the particular strengths those sections invoke.

Sections 2, 5 and 26, which turn on integration, workspace ignition and recurrence, fare best: the complexity cutoff is close to what they predict, and it was built to test exactly that family of claims. Section 2's integrated information is the measure the index was meant to approximate, though the index is not a measure of integrated information and its own authors do not claim it is.

Sections 10 and 25 get the sharpest gift here, which is the dissociation in toy 31.1: a measure that puts unresponsive dreamers and ketamine subjects on the conscious side of a line is a measure that treats experience and access as separable, which is the question those sections argue about.

Section 28's case for the brainstem gains from the metabolic floor, which is cortical, and from the nine-second budget, which is about perfusion rather than cortex.

Section 1 gains an experiment it has not run. Koblin et al.'s non-anaesthetics dissolve in lipid, reach the brain and abolish nothing, so they are the control for any claim that an anaesthetic acts through a particular structure. If epothilone B delays unconsciousness because anaesthetics act in microtubules, a non-anaesthetic should leave microtubules alone; if it does not, the microtubule effect is not the one that matters. The same control applies to the xenon isotope result and to every mechanism in sections 1 and 12.

Every section with a physical substrate now faces the temperature window. Whatever carries a conscious state has to fail by 19.2 K of cooling, because the cortex is electrically silent at 17.8 °C, and has to be restorable from there, because patients recover. That is a hard constraint on a quantum proposal in particular, and section 8 works it out there. The short of it: a coherence time has a temperature dependence of its own, and it is shallow whichever channel dominates, $T^{3/2}$ for Tegmark's ion scattering and $1/T$ for a channel limited by a mode's thermal occupation. Over the 19.2 K that abolishes the cortical EEG, either one changes by a factor of 1.1 while the measurements above have cerebral oxygen consumption falling 9.0-fold. The two commonest channels also pull opposite ways, so such a proposal cannot say which way cooling should push it until it names its channel. The temperature dependence of consciousness is the temperature dependence of enzyme chemistry, at 0.54 to 1.12 eV, not of coherence, at an energy of order $k_BT$.

The spectral slope reaches three sections at once. Section 19 is built on power laws in cortical activity, and this is a power law in the same signal measured under a controlled loss of consciousness, so the two should be fitted together rather than apart. Section 8 is about steepness, and so is this: both agents steepen the spectrum, and the question in both places is what sets an exponent. And the study's recurring 25 ms to 0.3 s, listed as the third recurring structure in the synthesis, would gain a fourth independent source if the aperiodic knee turned out to lie between 5 and 20 Hz. Sections 10 and 25 gain most, because the ketamine result is a second dissociation of experience from responsiveness alongside the one in toy 31.1, and this time the quantity that stays put is a physical property of the signal rather than a derived index.

**Added in version 1.10.0.** The list of cases where variety and richness part company gains two. In section 55 trance reports got longer while variety fell. In section 54 the model star with the richest answer fails every test of knowing itself.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_pci_threshold.py`](../toys/31_measured_correlations/01_pci_threshold.py) | the perturbational complexity cutoff: what it separates and what it does not. |
| 2 | [`02_physical_cutoffs.py`](../toys/31_measured_correlations/02_physical_cutoffs.py) | of five measured cutoffs, the two that can be paired: causal structure and energy. |
| 3 | [`03_lorentz_labyrinth.py`](../toys/31_measured_correlations/03_lorentz_labyrinth.py) | the one magnetic field known to move a sense organ, scaled down. |
| 4 | [`04_induction_threshold.py`](../toys/31_measured_correlations/04_induction_threshold.py) | induced electric field: the one route a weak oscillating field has. |
| 5 | [`05_effect_size_and_power.py`](../toys/31_measured_correlations/05_effect_size_and_power.py) | two large unreplicated effects, and what it would take to confirm them. |

<details>
<summary><b>Level 1: <code>01_pci_threshold.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - the perturbational complexity cutoff: what it separates and what it does not.
Status: [Established] (labels as in the README's label table).

Casarotto et al. (2016) stimulated the cortex with single TMS pulses at
about 120 V/m and measured the Lempel-Ziv complexity of the evoked cortical
response, normalised by source entropy, as the perturbational complexity
index PCI (0 to 1). In a benchmark of 150 people whose own reports settled
whether experience was present, a cutoff of PCI* = 0.31 separated the two
groups with an area under the ROC curve of 100 %.

The toy takes the per-condition PCI_max figures published in that paper's
Table 1 (number of subjects, median, minimum, maximum) and asks two
questions. First, how far each condition sits from the cutoff. Second,
what a measure of *responsiveness* would have said about the same people:
REM sleep and ketamine anaesthesia are the test cases, because subjects
there were behaviourally unresponsive yet reported vivid experience on
waking. The numbers are the paper's, not simulated; the toy only arranges
and compares them.

The subject counts here are the per-condition counts of that one table,
which is not the same set as the 150-person benchmark used to fit the
cutoff: some conditions in the table were part of the benchmark and some
were the patients the fitted cutoff was then applied to. So read the
agreement counts below as a tally over the table, not as a fresh test of
the cutoff on independent data.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

PCI_STAR = 0.31

# condition: (subjects with a PCI_max, median, min, max, responsive?, reported experience?)
# Casarotto et al. (2016), Annals of Neurology 80(5), Table 1 (PCI_max columns).
TABLE1 = [
    ("NREM sleep",          18, 0.25, 0.15, 0.31, False, False),
    ("midazolam",            6, 0.30, 0.23, 0.31, False, False),
    ("xenon",                6, 0.23, 0.11, 0.31, False, False),
    ("propofol",             6, 0.26, 0.23, 0.31, False, False),
    ("REM sleep (dreaming)", 8, 0.48, 0.36, 0.56, False, True),
    ("ketamine",             6, 0.43, 0.36, 0.52, False, True),
    ("wakefulness",        102, 0.53, 0.39, 0.70, True,  True),
    ("locked-in syndrome",   5, 0.47, 0.44, 0.60, True,  True),
    ("subcortical stroke",  16, 0.52, 0.36, 0.61, True,  True),
    ("cortical stroke",     18, 0.46, 0.34, 0.57, True,  True),
    ("emergence from MCS",   9, 0.52, 0.39, 0.61, True,  True),
]


def side(lo, hi, cut=PCI_STAR):
    """Where a condition's PCI_max range sits relative to the cutoff."""
    if hi <= cut:
        return "all at or below"
    if lo > cut:
        return "all above"
    return "straddles"


def confusion(key):
    """Counts of subjects by the stated key ('report' or 'responsive') against the PCI cutoff.

    Returns (above & key true, above & key false, at-or-below & key true,
    at-or-below & key false). A condition whose whole range sits on one side
    of the cutoff contributes all its subjects to that side.
    """
    a_t = a_f = b_t = b_f = 0
    for name, n, med, lo, hi, resp, rep in TABLE1:
        flag = rep if key == "report" else resp
        above = lo > PCI_STAR
        if above and flag:
            a_t += n
        elif above:
            a_f += n
        elif flag:
            b_t += n
        else:
            b_f += n
    return a_t, a_f, b_t, b_f


def main(quick=False):
    print(f"PCI_max by condition against the published cutoff PCI* = {PCI_STAR}")
    print("  condition               n   median   range        where it sits")
    for name, n, med, lo, hi, resp, rep in TABLE1:
        print(f"  {name:22s} {n:3d}   {med:.2f}   {lo:.2f}-{hi:.2f}    {side(lo, hi)}")

    for key, label in (("report", "reported experience"), ("responsive", "behavioural responsiveness")):
        a_t, a_f, b_t, b_f = confusion(key)
        agree = a_t + b_f
        total = a_t + a_f + b_t + b_f
        print(f"\nagainst {label}: PCI_max > PCI* and {label} present: {a_t};"
              f" above without it: {a_f}; at or below with it: {b_t}; neither: {b_f}")
        print(f"  the cutoff agrees with {label} for {agree} of {total} subjects"
              f" ({agree / total:.0%})")

    a_t, a_f, b_t, b_f = confusion("responsive")
    dissociated = sum(n for name, n, med, lo, hi, resp, rep in TABLE1
                      if lo > PCI_STAR and rep and not resp)
    assert dissociated == a_f, "every above-cutoff unresponsive subject should be a reporter"
    print(f"\nThe {dissociated} people the cutoff puts above PCI* while they were unresponsive are the")
    print("REM-sleep and ketamine conditions: unresponsive at the time, reporting vivid")
    print("experience on waking. So the index tracks reportable experience, not responsiveness.")
    print("A measure built on responsiveness would have placed those two conditions with the")
    print("anaesthetics, below the cutoff, and the index does not.")
    print("\nNo condition in the table falls the other way: there is no group at or below the")
    print("cutoff that reported experience. That asymmetry is what the cutoff is for, and it is")
    print("also why a low PCI on its own is weaker evidence than a high one.")

    fig, ax = plt.subplots(figsize=(8, 4))
    for i, (name, n, med, lo, hi, resp, rep) in enumerate(TABLE1):
        colour = "tab:red" if (rep and resp) else ("tab:green" if rep else "tab:blue")
        ax.plot([lo, hi], [i, i], color=colour, lw=3, solid_capstyle="butt")
        ax.plot([med], [i], "o", color=colour, ms=5)
        ax.text(hi + 0.01, i, f"n={n}", va="center", fontsize=7, color="0.3")
    ax.axvline(PCI_STAR, color="k", ls="--", lw=1)
    ax.text(PCI_STAR, len(TABLE1) - 0.3, " PCI* = 0.31", fontsize=8, va="top")
    ax.set_yticks(range(len(TABLE1)))
    ax.set_yticklabels([t[0] for t in TABLE1], fontsize=7)
    ax.set_xlabel("PCI$_{max}$ (published median and range)")
    ax.set_xlim(0.05, 0.78)
    ax.set_title("red: responsive and reporting; green: unresponsive but reporting; blue: no report",
                 fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 31/01 -v`:

```text
PCI_max by condition against the published cutoff PCI* = 0.31
  condition               n   median   range        where it sits
  NREM sleep              18   0.25   0.15-0.31    all at or below
  midazolam                6   0.30   0.23-0.31    all at or below
  xenon                    6   0.23   0.11-0.31    all at or below
  propofol                 6   0.26   0.23-0.31    all at or below
  REM sleep (dreaming)     8   0.48   0.36-0.56    all above
  ketamine                 6   0.43   0.36-0.52    all above
  wakefulness            102   0.53   0.39-0.70    all above
  locked-in syndrome       5   0.47   0.44-0.60    all above
  subcortical stroke      16   0.52   0.36-0.61    all above
  cortical stroke         18   0.46   0.34-0.57    all above
  emergence from MCS       9   0.52   0.39-0.61    all above

against reported experience: PCI_max > PCI* and reported experience present: 164; above without it: 0; at or below with it: 0; neither: 36
  the cutoff agrees with reported experience for 200 of 200 subjects (100%)

against behavioural responsiveness: PCI_max > PCI* and behavioural responsiveness present: 150; above without it: 14; at or below with it: 0; neither: 36
  the cutoff agrees with behavioural responsiveness for 186 of 200 subjects (93%)

The 14 people the cutoff puts above PCI* while they were unresponsive are the
REM-sleep and ketamine conditions: unresponsive at the time, reporting vivid
experience on waking. So the index tracks reportable experience, not responsiveness.
A measure built on responsiveness would have placed those two conditions with the
anaesthetics, below the cutoff, and the index does not.

No condition in the table falls the other way: there is no group at or below the
cutoff that reported experience. That asymmetry is what the cutoff is for, and it is
also why a low PCI on its own is weaker evidence than a high one.
```

![the perturbational complexity cutoff: what it separates and what it does not](../figures/31_measured_correlations/01_pci_threshold.png)

*Limits:* The per-condition subject counts of one published table, not the 150-person benchmark that fitted the cutoff.

</details>

<details>
<summary><b>Level 2: <code>02_physical_cutoffs.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - of five measured cutoffs, the two that can be paired: causal structure and energy.
Status: [Established] for the published figures, [Proposed here] for the comparisons drawn from them.

Five groups measured five different physical quantities and each found a
threshold or a law. None of the five is the same measurement as another.

1. Energy. Stender et al. (2016) measured the cerebral metabolic rate of
   glucose with FDG-PET and found that a minimum of about 42 % of the normal
   cortical rate accompanied or preceded the return of awareness. That figure
   accounted for the current or imminent presence of awareness in 94 % of 131
   patients.
2. Causal structure. Casarotto et al. (2016) measured the perturbational
   complexity index and found a cutoff of PCI* = 0.31.
3. Temperature. Stecker et al. (2001) recorded, in 109 patients cooled for
   circulatory arrest, the nasopharyngeal temperature of each electrical
   event: periodic complexes at 29.6 +/- 3 C, burst suppression at
   24.4 +/- 4 C, electrocerebral silence at 17.8 +/- 4 C, and the loss of the
   somatosensory N20-P22 at 21.4 +/- 4 C and N13 at 17.3 +/- 4 C.
   Michenfelder & Milde measured the temperature coefficient of cerebral
   oxygen consumption in dogs across the same range: Q10 = 2.23 from 37 to
   27 C, 4.53 from 27 to 14 C (1991), and 2.19 +/- 0.59 from 13 to 7 C once
   the EEG was already silent (1992).
4. Solubility. The Meyer-Overton correlation: anaesthetic potency times
   solubility in a hydrophobic phase is constant. Taheri et al. (1991)
   measured seven inhaled anaesthetics in five solvents and fitted the slope
   of log MAC against log solubility: -1.04 +/- 0.07 for lecithin,
   -0.87 +/- 0.05 for olive oil, -0.82 +/- 0.05 for benzene.
5. Spectral slope. The resting EEG's power spectrum, with its oscillatory
   peaks removed, falls off as a power law in frequency. Colombo et al. (2019)
   found that its exponent steepened on loss of consciousness under xenon and
   propofol in every subject, while ketamine, which left experience reportable,
   left the broad-band decay where wakefulness has it. Shen et al. (2026)
   measured the exponent itself at steady state: 2.07 under propofol (n = 27)
   and 2.37 under sevoflurane (n = 17), p = 0.039.

The toy sets the first two accuracies side by side and bounds what a joint
rule can do, shows where the two disagree in the published vegetative-state
cohort, and then derives four things from the third, fourth and fifth:

  * the share of cerebral metabolism that pays for function rather than for
    chemistry, read off the two Q10 values alone;
  * the temperature at which the 42 % metabolic floor should be crossed, which
    can be compared with the measured burst-suppression temperature; and
  * which solvent's slope is statistically consistent with the law's exact
    form, potency x solubility = constant, which requires a slope of -1;
  * what a difference of 0.30 in the spectral exponent amounts to, which is a
    factor of 2 per decade of frequency in the shape of the spectrum; and
  * the relaxation time a knee in that spectrum would imply, since an exponent
    of 2 above a knee is what one relaxation process gives.

DERIVED HERE: every number in the last three bullets. The inputs are the four
groups' own published figures; the arithmetic on them is this study's.

The disagreement counts for the first two are [Proposed here]: those two papers
studied overlapping but not identical patient groups, so the cross-tabulation
is a comparison of published rates, not a measurement on one cohort. The
temperature comparison crosses a species line as well, which the output says.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# Stender et al. (2016), Current Biology 26(11): 42 % of normal cortical
# metabolism; accounted for current or imminent awareness in 94 % of 131 patients.
METABOLIC_FRACTION = 0.42
METABOLIC_ACCURACY = 0.94
METABOLIC_N = 131

# Casarotto et al. (2016), Annals of Neurology 80(5).
PCI_STAR = 0.31
PCI_BENCHMARK_N = 150
PCI_MCS_HIT = (36, 38)          # 94.7 % sensitivity in the minimally conscious state

# Casarotto Table 2 / text: the 43 vegetative-state patients by PCI band,
# and how many had emerged to MCS at six months.
# Stecker et al. (2001), Ann Thorac Surg 71(1): nasopharyngeal temperature, mean +/- SD,
# of each electrophysiological event in 109 patients cooled for circulatory arrest.
COOLING_EVENTS = [
    ("periodic complexes in the EEG", 29.6, 3.0),
    ("EEG burst suppression", 24.4, 4.0),
    ("somatosensory N20-P22 gone", 21.4, 4.0),
    ("electrocerebral silence", 17.8, 4.0),
    ("somatosensory N13 gone", 17.3, 4.0),
]
T_NORMAL = 37.0

# Michenfelder & Milde: temperature coefficient of cerebral oxygen consumption in dogs.
Q10_ACTIVE = 2.23        # 37 to 27 C, EEG active (1991)
Q10_SHUTTING = 4.53      # 27 to 14 C, EEG shutting down (1991)
Q10_SILENT = 2.19        # 13 to 7 C, EEG already silent (1992)
Q10_SILENT_SD = 0.59

# Taheri et al. (1991), Anesth Analg 72(5): slope of log MAC against log solubility,
# with the paper's own standard deviations. The law needs exactly -1.
MO_SLOPES = {"lecithin": (-1.04, 0.07), "olive oil": (-0.87, 0.05), "benzene": (-0.82, 0.05)}

# Koblin et al. (1994), Anesth Analg 79(6): products of MAC and oil/gas partition
# coefficient, in atmospheres, for compounds that disobey the law and for conventional ones.
MO_NONANAESTHETIC = (3.7, 24.8)
MO_CONVENTIONAL = 1.8
# aperiodic exponent of the resting EEG at steady state (Shen et al. 2026)
SPECTRAL_EXPONENT = {"propofol (n=27)": 2.07, "sevoflurane (n=17)": 2.37}

VS_BANDS = [
    ("no response (PCI = 0)", 13, 0, 0),
    ("low (0 < PCI <= 0.31)", 21, 5, 21),
    ("high (PCI > 0.31)", 9, 6, 9),
]


def joint_rule(p_a, p_b):
    """Accuracy bounds for two rules of known accuracy, with their overlap unknown.

    Both-must-agree is at best min(p_a, p_b) and at worst p_a + p_b - 1.
    Either-suffices is at best min(1, p_a + p_b) and at worst max(p_a, p_b).
    These are the Frechet bounds; no assumption of independence is made,
    because the two measures are plainly not independent.
    """
    both = (max(0.0, p_a + p_b - 1.0), min(p_a, p_b))
    either = (max(p_a, p_b), min(1.0, p_a + p_b))
    return both, either


def metabolic_fraction(delta_t, q10):
    """Fraction of the 37 C metabolic rate left after cooling by delta_t kelvin."""
    return q10 ** (-delta_t / 10.0)


def temperature_for_fraction(fraction, q10):
    """Temperature at which the metabolic rate falls to the given fraction of normal."""
    return T_NORMAL - 10.0 * np.log(fraction) / np.log(1.0 / q10)


def functional_share(t_hi=27.0, t_lo=14.0, q10_observed=Q10_SHUTTING, q10_chemistry=Q10_SILENT):
    """Share of metabolism at t_hi that paid for function, not chemistry.

    Over the interval the measured rate falls by q10_observed ** (dT/10). Pure
    chemistry would fall by q10_chemistry ** (dT/10), the coefficient measured
    once the EEG was already silent. The ratio of the two is the factor by which
    something beyond chemistry was switched off.
    """
    dt = (t_hi - t_lo) / 10.0
    observed_drop = q10_observed ** dt
    chemistry_drop = q10_chemistry ** dt
    excess = observed_drop / chemistry_drop
    return 1.0 - 1.0 / excess, observed_drop, chemistry_drop, excess


def sigma_from_minus_one(slope, sd):
    """How many standard deviations a fitted slope sits from the law's exact -1."""
    return abs(slope + 1.0) / sd


def ratio_per_decade(delta_beta):
    """How much a difference in spectral exponent changes the spectrum's shape.

    A power spectrum f^-beta has, across one decade of frequency, a low-to-high
    power ratio of 10^beta. Two exponents differing by delta_beta therefore
    differ by 10^delta_beta in that ratio, whatever band either was fitted over.
    """
    return 10.0 ** delta_beta


def lorentzian_slope(f_over_knee):
    """d log S / d log f for S(f) = 1 / (1 + (f / f_knee)^2)."""
    x2 = f_over_knee ** 2
    return -2.0 * x2 / (1.0 + x2)


def knee_tau(f_knee_hz):
    """The relaxation time a knee frequency implies: f_knee = 1 / (2 pi tau)."""
    return 1.0 / (2.0 * np.pi * f_knee_hz)


def main(quick=False):
    # Internal checks: the two temperature conversions must invert each other, and the
    # functional share must be independent of the interval's length.
    assert abs(metabolic_fraction(T_NORMAL - temperature_for_fraction(0.42, Q10_ACTIVE),
                                  Q10_ACTIVE) - 0.42) < 1e-12
    _, _, _, _excess = functional_share()
    assert abs(_excess - (Q10_SHUTTING / Q10_SILENT) ** 1.3) < 1e-12

    print("Five physical quantities, five papers")
    print(f"  energy:    {METABOLIC_FRACTION:.0%} of normal cortical glucose metabolism")
    print(f"             accounted for awareness in {METABOLIC_ACCURACY:.0%} of {METABOLIC_N} patients"
          " (Stender 2016)")
    print(f"  structure: PCI* = {PCI_STAR}")
    print(f"             separated the {PCI_BENCHMARK_N}-person benchmark with AUC 100 %"
          " (Casarotto 2016)")
    print(f"             sensitivity in the minimally conscious state:"
          f" {PCI_MCS_HIT[0]}/{PCI_MCS_HIT[1]} = {PCI_MCS_HIT[0] / PCI_MCS_HIT[1]:.1%}")

    mcs_sens = PCI_MCS_HIT[0] / PCI_MCS_HIT[1]
    both, either = joint_rule(METABOLIC_ACCURACY, mcs_sens)
    print("\nIf the two were applied to the same patient, with their overlap unknown:")
    print(f"  both must clear the cutoff: between {both[0]:.0%} and {both[1]:.0%} correct")
    print(f"  either one suffices:        between {either[0]:.0%} and {either[1]:.0%} correct")
    print("  The lower bounds assume the two measures fail on different patients as far as")
    print("  arithmetic allows. Nothing here shows they are independent, and they are not:")
    print("  a cortex below 42 % of normal metabolism is unlikely to mount a complex response.")

    print("\nThe published vegetative-state cohort, split by PCI band (Casarotto 2016):")
    print("  band                       n   emerged to MCS by 6 months")
    for label, n, emerged, denom in VS_BANDS:
        rate = f"{emerged}/{denom} = {emerged / denom:.0%}" if denom else "none"
        print(f"  {label:25s} {n:3d}   {rate}")
    _, high_n, high_emerged, high_denom = VS_BANDS[2]
    _, _, low_emerged, low_denom = VS_BANDS[1]
    high_rate = high_emerged / high_denom
    low_rate = low_emerged / low_denom
    ratio = high_rate / low_rate
    print(f"\n  Patients above the cutoff emerged at {ratio:.1f} times the rate of those below it"
          f" ({high_rate:.0%} against {low_rate:.0%}).")
    print(f"  Those {high_n} are the interesting cases: judged vegetative at the bedside, above the")
    print("  cutoff on the physics, and two thirds of them later met the behavioural criteria")
    print("  for the minimally conscious state. The measure led the diagnosis.")

    print("\nWhat would break the pairing: a patient series in which the two cutoffs disagree")
    print("more often than either errs alone. That is arithmetically possible and would mean")
    print("the quantities track different things. No published series has tested them together")
    print("on one cohort, which is why the comparison above is labelled a conjecture.")

    print("\n3. TEMPERATURE. Where the electrical events fall as the brain is cooled")
    print("   (Stecker et al. 2001, 109 patients, nasopharyngeal temperature):")
    for label, t_mean, t_sd in COOLING_EVENTS:
        frac = metabolic_fraction(T_NORMAL - t_mean, Q10_ACTIVE)
        print(f"     {label:30s} {t_mean:5.1f} +/- {t_sd:.0f} C   "
              f"metabolism at {frac:5.1%} of normal (Q10 = {Q10_ACTIVE})")
    print("   Only 60 % of their patients were silent by 18 C or 30 minutes; the only absolute")
    print("   predictors of silence were below 12.5 C and more than 50 minutes of cooling.")

    t_floor = temperature_for_fraction(METABOLIC_FRACTION, Q10_ACTIVE)
    burst_t, burst_sd = COOLING_EVENTS[1][1], COOLING_EVENTS[1][2]
    gap = abs(t_floor - burst_t) / burst_sd
    print(f"\n   DERIVED HERE. Cooling at Q10 = {Q10_ACTIVE} reaches Stender's "
          f"{METABOLIC_FRACTION:.0%} metabolic floor")
    print(f"   at {t_floor:.1f} C. The measured burst-suppression temperature is "
          f"{burst_t:.1f} +/- {burst_sd:.0f} C,")
    print(f"   which is {gap:.2f} standard deviations away. A PET study of brain-injured patients")
    print("   and a cooling curve in cardiac surgery, with nothing in common but the brain,")
    print("   put the end of awareness in the same place. The Q10 is a dog's and the")
    print("   temperatures are people's, so this is a cross-species comparison.")

    share, obs, chem, excess = functional_share()
    print(f"\n   DERIVED HERE. From 27 to 14 C the measured rate falls {obs:.2f}-fold "
          f"(Q10 = {Q10_SHUTTING}),")
    print(f"   while chemistry alone would fall {chem:.2f}-fold (Q10 = {Q10_SILENT}, measured once")
    print(f"   the EEG was already silent). The excess factor is {excess:.2f}, so about "
          f"{share:.0%} of cerebral")
    print("   metabolism at 27 C was paying for function rather than for upkeep. That share is")
    print("   read off two temperature coefficients and nothing else: no assumption about what")
    print("   the function is, and no model of the brain.")

    lo_share, _, _, lo_ex = functional_share(q10_chemistry=Q10_SILENT + Q10_SILENT_SD)
    hi_share, _, _, hi_ex = functional_share(q10_chemistry=Q10_SILENT - Q10_SILENT_SD)
    sd_away = (Q10_SHUTTING - Q10_SILENT) / Q10_SILENT_SD
    print(f"   The silent Q10 is published as {Q10_SILENT} +/- {Q10_SILENT_SD}, and that standard "
          f"deviation was")
    print(f"   sitting in this file unused until 18 December 2026. Carried through, one sigma "
          f"moves")
    print(f"   the excess factor from {excess:.2f} to between {lo_ex:.2f} and {hi_ex:.2f}, and the "
          f"functional share from")
    print(f"   {share:.0%} to between {lo_share:.0%} and {hi_share:.0%}. The share vanishes only if "
          f"the silent Q10 equals the")
    print(f"   shutting-down one, {Q10_SHUTTING}, which is {sd_away:.2f} standard deviations away, "
          f"so that some of the")
    print("   metabolism pays for function is safe and the size of the share is not.")

    print("\n4. SOLUBILITY. The Meyer-Overton correlation needs potency x solubility to be")
    print("   constant, which means a slope of exactly -1 for log MAC against log solubility.")
    print("   Taheri et al. (1991), seven anaesthetics (slope +/- SD, distance from -1):")
    for solvent, (slope, sd) in MO_SLOPES.items():
        s = sigma_from_minus_one(slope, sd)
        verdict = "consistent with the law" if s < 2 else "rules the law out for this solvent"
        print(f"     {solvent:12s} {slope:+.2f} +/- {sd:.2f}   {s:4.1f} sigma   {verdict}")
    print(f"   And the law is not sufficient either. Koblin et al. (1994) tested 14 polyhalogenated")
    print(f"   or perfluorinated compounds in rats: 9 had MAC x oil/gas products of "
          f"{MO_NONANAESTHETIC[0]} to {MO_NONANAESTHETIC[1]} atm")
    print(f"   against {MO_CONVENTIONAL} atm for conventional anaesthetics, and 5 abolished nothing "
          f"at all while")
    print("   dissolving in lipid and reaching the brain. Their own test follows: any change that")
    print("   conventional anaesthetics produce and that matters for anaesthesia should not be")
    print("   produced by these non-anaesthetics.")
    print("   So the law holds exactly for a membrane lipid and fails for the simple solvents,")
    print("   which is the paper's own conclusion. It constrains where anaesthetics act without")
    print("   saying what they do there: Franks & Lieb (1994) argue from the pharmacology that")
    print("   they act on proteins, not on lipids, so a tight fit to a lipid solvent is not by")
    print("   itself evidence for a lipid target.")

    print("\n5. SPECTRAL SLOPE. Once the oscillatory peaks are removed, the resting EEG's power")
    print("   spectrum is close to a straight line on log axes. Its exponent steepens when")
    print("   consciousness goes (Colombo et al. 2019) and has itself been measured at steady")
    print("   state (Shen et al. 2026):")
    for name, beta in SPECTRAL_EXPONENT.items():
        print(f"     {name:20s} exponent {beta:.2f}")
    betas = list(SPECTRAL_EXPONENT.values())
    d_beta = abs(betas[1] - betas[0])
    ratio = ratio_per_decade(d_beta)
    assert abs(ratio_per_decade(1.0) - 10.0) < 1e-12
    assert abs(lorentzian_slope(100.0) + 2.0) < 1e-3, lorentzian_slope(100.0)
    print(f"   the two differ by {d_beta:.2f}, a factor of {ratio:.2f} per decade of frequency in the")
    print("   ratio of low-frequency to high-frequency power, whatever band either was fitted over.")
    print("   Both sit at or just above 2, which is the exponent one relaxation process gives:")
    print(f"     S(f) = 1 / (1 + (f / f_knee)^2) has log-log slope"
          f" {lorentzian_slope(100.0):.4f} a hundred knees up,")
    print("     and is flat below the knee, with f_knee = 1 / (2 pi tau), so")
    for f_k in (5.0, 10.0, 20.0):
        print(f"       a knee at {f_k:4.1f} Hz means tau = {1e3 * knee_tau(f_k):4.1f} ms")
    print("   A knee anywhere in 5 to 20 Hz lands in the study's recurring 25 ms to 0.3 s decade.")
    print("   NOT MEASURED: neither abstract reports a knee, so this is a reading to be checked.")

    fig, axes = plt.subplots(1, 2, figsize=(9, 4.0))
    ax = axes[0]
    names = [b[0].split(" (")[0] for b in VS_BANDS]
    rates = [emerged / denom if denom else 0.0 for _, _, emerged, denom in VS_BANDS]
    ax.bar(names, rates, color=["0.6", "tab:blue", "tab:red"])
    for i, ((_, _, emerged, denom), r) in enumerate(zip(VS_BANDS, rates)):
        ax.text(i, r + 0.02, f"{emerged}/{denom}" if denom else f"0/{VS_BANDS[i][1]}",
                ha="center", fontsize=8)
    ax.set_ylabel("emerged to MCS by 6 months")
    ax.set_ylim(0, 0.85)
    ax.set_title("vegetative state, by PCI band", fontsize=9)
    ax.tick_params(axis="x", labelsize=7)

    ax = axes[1]
    lo = [both[0], either[0]]
    hi = [both[1], either[1]]
    ax.barh(["both must clear", "either suffices"], np.array(hi) - np.array(lo),
            left=lo, color=["tab:purple", "tab:green"])
    for i, (a, b) in enumerate(zip(lo, hi)):
        ax.text(b + 0.01, i, f"{a:.0%}-{b:.0%}", va="center", fontsize=8)
    ax.set_xlim(0.5, 1.12)
    ax.set_xlabel("possible accuracy of the joint rule")
    ax.set_title("bounds with the overlap unknown", fontsize=9)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 31/02 -v`:

```text
Five physical quantities, five papers
  energy:    42% of normal cortical glucose metabolism
             accounted for awareness in 94% of 131 patients (Stender 2016)
  structure: PCI* = 0.31
             separated the 150-person benchmark with AUC 100 % (Casarotto 2016)
             sensitivity in the minimally conscious state: 36/38 = 94.7%

If the two were applied to the same patient, with their overlap unknown:
  both must clear the cutoff: between 89% and 94% correct
  either one suffices:        between 95% and 100% correct
  The lower bounds assume the two measures fail on different patients as far as
  arithmetic allows. Nothing here shows they are independent, and they are not:
  a cortex below 42 % of normal metabolism is unlikely to mount a complex response.

The published vegetative-state cohort, split by PCI band (Casarotto 2016):
  band                       n   emerged to MCS by 6 months
  no response (PCI = 0)      13   none
  low (0 < PCI <= 0.31)      21   5/21 = 24%
  high (PCI > 0.31)           9   6/9 = 67%

  Patients above the cutoff emerged at 2.8 times the rate of those below it (67% against 24%).
  Those 9 are the interesting cases: judged vegetative at the bedside, above the
  cutoff on the physics, and two thirds of them later met the behavioural criteria
  for the minimally conscious state. The measure led the diagnosis.

What would break the pairing: a patient series in which the two cutoffs disagree
more often than either errs alone. That is arithmetically possible and would mean
the quantities track different things. No published series has tested them together
on one cohort, which is why the comparison above is labelled a conjecture.

3. TEMPERATURE. Where the electrical events fall as the brain is cooled
   (Stecker et al. 2001, 109 patients, nasopharyngeal temperature):
     periodic complexes in the EEG   29.6 +/- 3 C   metabolism at 55.2% of normal (Q10 = 2.23)
     EEG burst suppression           24.4 +/- 4 C   metabolism at 36.4% of normal (Q10 = 2.23)
     somatosensory N20-P22 gone      21.4 +/- 4 C   metabolism at 28.6% of normal (Q10 = 2.23)
     electrocerebral silence         17.8 +/- 4 C   metabolism at 21.4% of normal (Q10 = 2.23)
     somatosensory N13 gone          17.3 +/- 4 C   metabolism at 20.6% of normal (Q10 = 2.23)
   Only 60 % of their patients were silent by 18 C or 30 minutes; the only absolute
   predictors of silence were below 12.5 C and more than 50 minutes of cooling.

   DERIVED HERE. Cooling at Q10 = 2.23 reaches Stender's 42% metabolic floor
   at 26.2 C. The measured burst-suppression temperature is 24.4 +/- 4 C,
   which is 0.45 standard deviations away. A PET study of brain-injured patients
   and a cooling curve in cardiac surgery, with nothing in common but the brain,
   put the end of awareness in the same place. The Q10 is a dog's and the
   temperatures are people's, so this is a cross-species comparison.

   DERIVED HERE. From 27 to 14 C the measured rate falls 7.13-fold (Q10 = 4.53),
   while chemistry alone would fall 2.77-fold (Q10 = 2.19, measured once
   the EEG was already silent). The excess factor is 2.57, so about 61% of cerebral
   metabolism at 27 C was paying for function rather than for upkeep. That share is
   read off two temperature coefficients and nothing else: no assumption about what
   the function is, and no model of the brain.
   The silent Q10 is published as 2.19 +/- 0.59, and that standard deviation was
   sitting in this file unused until 18 December 2026. Carried through, one sigma moves
   the excess factor from 2.57 to between 1.89 and 3.87, and the functional share from
   61% to between 47% and 74%. The share vanishes only if the silent Q10 equals the
   shutting-down one, 4.53, which is 3.97 standard deviations away, so that some of the
   metabolism pays for function is safe and the size of the share is not.

4. SOLUBILITY. The Meyer-Overton correlation needs potency x solubility to be
   constant, which means a slope of exactly -1 for log MAC against log solubility.
   Taheri et al. (1991), seven anaesthetics (slope +/- SD, distance from -1):
     lecithin     -1.04 +/- 0.07    0.6 sigma   consistent with the law
     olive oil    -0.87 +/- 0.05    2.6 sigma   rules the law out for this solvent
     benzene      -0.82 +/- 0.05    3.6 sigma   rules the law out for this solvent
   And the law is not sufficient either. Koblin et al. (1994) tested 14 polyhalogenated
   or perfluorinated compounds in rats: 9 had MAC x oil/gas products of 3.7 to 24.8 atm
   against 1.8 atm for conventional anaesthetics, and 5 abolished nothing at all while
   dissolving in lipid and reaching the brain. Their own test follows: any change that
   conventional anaesthetics produce and that matters for anaesthesia should not be
   produced by these non-anaesthetics.
   So the law holds exactly for a membrane lipid and fails for the simple solvents,
   which is the paper's own conclusion. It constrains where anaesthetics act without
   saying what they do there: Franks & Lieb (1994) argue from the pharmacology that
   they act on proteins, not on lipids, so a tight fit to a lipid solvent is not by
   itself evidence for a lipid target.

5. SPECTRAL SLOPE. Once the oscillatory peaks are removed, the resting EEG's power
   spectrum is close to a straight line on log axes. Its exponent steepens when
   consciousness goes (Colombo et al. 2019) and has itself been measured at steady
   state (Shen et al. 2026):
     propofol (n=27)      exponent 2.07
     sevoflurane (n=17)   exponent 2.37
   the two differ by 0.30, a factor of 2.00 per decade of frequency in the
   ratio of low-frequency to high-frequency power, whatever band either was fitted over.
   Both sit at or just above 2, which is the exponent one relaxation process gives:
     S(f) = 1 / (1 + (f / f_knee)^2) has log-log slope -1.9998 a hundred knees up,
     and is flat below the knee, with f_knee = 1 / (2 pi tau), so
       a knee at  5.0 Hz means tau = 31.8 ms
       a knee at 10.0 Hz means tau = 15.9 ms
       a knee at 20.0 Hz means tau =  8.0 ms
   A knee anywhere in 5 to 20 Hz lands in the study's recurring 25 ms to 0.3 s decade.
   NOT MEASURED: neither abstract reports a knee, so this is a reading to be checked.
```

![of five measured cutoffs, the two that can be paired: causal structure and energy](../figures/31_measured_correlations/02_physical_cutoffs.png)

*Limits:* The four quantities come from four papers; the two clinical cutoffs rest on overlapping but not identical cohorts, and the joint-rule bounds assume nothing about their overlap. The temperature comparison puts a dog's temperature coefficient against human cooling temperatures, and treats cerebral metabolism as a single quantity that cooling scales uniformly. The band on the functional share carries one published standard deviation, the silent coefficient's; the shutting-down coefficient of 4.53 is quoted in the source without one, so the band is narrower than the measurement warrants, and the two intervals are treated as independent although they come from the same laboratory and preparation. The spectral-exponent figures come from two abstracts, one of which does not say over which band the exponent was fitted, so the toy states that comparison per decade of frequency rather than per band; the relaxation reading of an exponent near 2 is a reading, not a measurement, since neither paper's abstract reports a knee.

</details>

<details>
<summary><b>Level 3: <code>03_lorentz_labyrinth.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - the one magnetic field known to move a sense organ, scaled down.
Status: [Established] for the effect and its field dependence, [Derived here] for the pressures.

Roberts et al. (2011) found that people inside a strong MRI magnet develop a
sustained nystagmus: the eyes drift with the static field present and stop
when it is removed. The effect grew with field strength, reversed with the
polarity of the magnet, changed with head orientation, and was absent in
people with no labyrinthine function. Their explanation is a Lorentz force:
the ionic current that the dark cells push through the endolymph sits in the
field, and the resulting force per unit volume, f = J x B, presses on the
cupula.

This matters for the field theories in this study, because it is the clearest
case of a magnetic field changing what a person experiences through known
physics, with no new mechanism needed. So it also sets a scale. The toy runs
that scale down from an MRI magnet to the fields the field theories actually
invoke.

The pressures are derived here, not taken from the paper. The assumptions are
printed with them. The headline result is the ratio between two fields, and
the ratio does not depend on the assumed current density at all, because the
current density cancels. The toy demonstrates that cancellation rather than
asserting it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# Assumptions for the absolute numbers. These are order-of-magnitude values
# chosen here, not measurements reported by Roberts et al.
I_DARK = 1.0e-6        # A, ionic current through the endolymph
A_CUPULA = 2.0e-7      # m^2, cupula cross-section (about 0.2 mm^2)
L_COLUMN = 5.0e-3      # m, length of endolymph column the force acts along
J_DARK = I_DARK / A_CUPULA   # A/m^2

FIELDS = [
    ("MRI, 7 T", 7.0, "nystagmus reported"),
    ("MRI, 3 T", 3.0, "nystagmus reported"),
    ("MRI, 1.5 T", 1.5, "nystagmus reported"),
    ("fridge magnet at the skin", 5.0e-3, "no vestibular effect reported"),
    ("Earth's field", 5.0e-5, "no vestibular effect reported"),
    ("transcranial magnetic stimulation, mean over a pulse", 1.0e-1, "acts by induction, not this route"),
    ("Schumann resonance, section 13", 1.0e-12, "no vestibular effect reported"),
    ("brain's own field at the scalp (MEG)", 1.0e-13, "no vestibular effect reported"),
]


def lorentz_pressure(B, J=J_DARK, L=L_COLUMN):
    """Pressure across the cupula from f = J x B acting along a column of length L.

    Units: [A/m^2][T][m] = [N/m^3][m] = N/m^2 = Pa.
    """
    return J * B * L


def fmt(x):
    return f"{x:.3g}"


def main(quick=False):
    print("Assumptions for the absolute pressures (chosen here, not measured):")
    print(f"  ionic current            {fmt(I_DARK)} A")
    print(f"  cupula cross-section     {fmt(A_CUPULA)} m^2")
    print(f"  so current density       {fmt(J_DARK)} A/m^2")
    print(f"  column length            {fmt(L_COLUMN)} m")
    print("  pressure across the cupula  p = J B L")

    print("\n  field                                                 B (T)      p (Pa)    observed")
    rows = []
    for name, B, note in FIELDS:
        p = lorentz_pressure(B)
        rows.append((name, B, p, note))
        print(f"  {name:52s} {fmt(B):>9s}  {fmt(p):>10s}    {note}")

    b_mri, b_schumann = 3.0, 1.0e-12
    ratio = b_mri / b_schumann
    print(f"\nA 3 T magnet exceeds a 1 pT Schumann field by a factor of {fmt(ratio)}.")
    print("Because p is linear in B, the pressure ratio is the same number, whatever the")
    print("current density is. Checking that across four decades of assumed current density:")
    for J in (0.5, 5.0, 50.0, 500.0):
        r = lorentz_pressure(b_mri, J=J) / lorentz_pressure(b_schumann, J=J)
        print(f"  J = {J:6.1f} A/m^2   pressure ratio = {fmt(r)}")
        assert abs(r / ratio - 1.0) < 1e-9, "the ratio must not depend on J"
    print("  So the conclusion below survives any plausible error in the assumptions above.")

    print("\nWhere the threshold must lie, from the observations alone:")
    print("  The effect appears at 1.5 T and above. Nobody reports vertigo from the Earth's")
    print(f"  field, which is {fmt(1.5 / 5.0e-5)} times weaker. So the threshold for this route sits")
    print("  somewhere in that gap, and the Earth's field is already below it.")
    print(f"  A 1 pT field is a further factor of {fmt(5.0e-5 / 1.0e-12)} below the Earth's field.")
    print("  A mechanism of this kind therefore cannot be how a Schumann-scale field would")
    print("  act on a brain. Any theory in sections 13 or 20 that invokes such a field needs")
    print("  a different coupling, not this one, and should say which.")

    print("\nFalsifier for the derivation: a vestibular or perceptual effect of a static field")
    print("at or below the Earth's field, replicated, with labyrinthine origin confirmed the way")
    print("Roberts et al. confirmed it, would show the force law is not the limiting factor.")

    fig, ax = plt.subplots(figsize=(8, 4.2))
    names = [r[0] for r in rows]
    ps = [r[2] for r in rows]
    colours = ["tab:red" if "reported" == r[3][:8] else "tab:blue" for r in rows]
    colours = ["tab:red" if r[3].startswith("nystagmus") else "0.6" for r in rows]
    y = np.arange(len(rows))
    ax.barh(y, ps, color=colours)
    ax.set_yticks(y)
    ax.set_yticklabels([n if len(n) < 34 else n[:31] + "..." for n in names], fontsize=7)
    ax.set_xscale("log")
    ax.set_xlabel("pressure across the cupula from $p = JBL$ (Pa, log scale)")
    ax.set_title("red: nystagmus observed at this field. grey: no vestibular effect reported.",
                 fontsize=8)
    ax.invert_yaxis()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 31/03 -v`:

```text
Assumptions for the absolute pressures (chosen here, not measured):
  ionic current            1e-06 A
  cupula cross-section     2e-07 m^2
  so current density       5 A/m^2
  column length            0.005 m
  pressure across the cupula  p = J B L

  field                                                 B (T)      p (Pa)    observed
  MRI, 7 T                                                     7       0.175    nystagmus reported
  MRI, 3 T                                                     3       0.075    nystagmus reported
  MRI, 1.5 T                                                 1.5      0.0375    nystagmus reported
  fridge magnet at the skin                                0.005    0.000125    no vestibular effect reported
  Earth's field                                            5e-05    1.25e-06    no vestibular effect reported
  transcranial magnetic stimulation, mean over a pulse       0.1      0.0025    acts by induction, not this route
  Schumann resonance, section 13                           1e-12     2.5e-14    no vestibular effect reported
  brain's own field at the scalp (MEG)                     1e-13     2.5e-15    no vestibular effect reported

A 3 T magnet exceeds a 1 pT Schumann field by a factor of 3e+12.
Because p is linear in B, the pressure ratio is the same number, whatever the
current density is. Checking that across four decades of assumed current density:
  J =    0.5 A/m^2   pressure ratio = 3e+12
  J =    5.0 A/m^2   pressure ratio = 3e+12
  J =   50.0 A/m^2   pressure ratio = 3e+12
  J =  500.0 A/m^2   pressure ratio = 3e+12
  So the conclusion below survives any plausible error in the assumptions above.

Where the threshold must lie, from the observations alone:
  The effect appears at 1.5 T and above. Nobody reports vertigo from the Earth's
  field, which is 3e+04 times weaker. So the threshold for this route sits
  somewhere in that gap, and the Earth's field is already below it.
  A 1 pT field is a further factor of 5e+07 below the Earth's field.
  A mechanism of this kind therefore cannot be how a Schumann-scale field would
  act on a brain. Any theory in sections 13 or 20 that invokes such a field needs
  a different coupling, not this one, and should say which.

Falsifier for the derivation: a vestibular or perceptual effect of a static field
at or below the Earth's field, replicated, with labyrinthine origin confirmed the way
Roberts et al. confirmed it, would show the force law is not the limiting factor.
```

![the one magnetic field known to move a sense organ, scaled down](../figures/31_measured_correlations/03_lorentz_labyrinth.png)

*Limits:* Current density, cupula area and column length are order-of-magnitude values chosen here, not measurements; only the field ratio is assumption-free.

</details>

<details>
<summary><b>Level 4: <code>04_induction_threshold.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - induced electric field: the one route a weak oscillating field has.
Status: [Established] for the threshold and the standard, [Derived here] for the scaling.

A static field acts on moving charge. An oscillating field also induces an
electric field, by Faraday's law, and that is the route by which weak
alternating magnetic fields are known to affect a person at all. The clearest
measured threshold is the magnetophosphene: a faint flicker at the edge of
vision when the head sits in an alternating field. Hirata et al. (2011)
report the classic threshold as 8.14 mT at 20 Hz, and give 53 mV/m as the
corresponding in-situ retinal electric field in the exposure standard IEEE
C95.6. That value is used here as they report it; the standard itself was not
consulted.

For a circular path of radius r in a uniform field B sin(2 pi f t), the flux
is pi r^2 B sin(2 pi f t), so the induced electromotive force is
2 pi^2 r^2 f B cos(2 pi f t), and dividing by the circumference 2 pi r gives
a field amplitude

    E = pi f r B.

The toy first checks that this reproduces the standard's own number, by
solving for the radius that turns 8.14 mT at 20 Hz into 53 mV/m. It then
applies the same law to the fields the field theories in this study invoke.
The comparison is the point: induction is linear in both f and B, so a field
a trillion times weaker is not made up for by changing the frequency within
any biological range.

A second block turns the question round, from what a field does to a person to what
an instrument can pick up from one. The best magnetometer in the literature sits
within a factor of 1.6 of the thermal noise of body tissue, which the standard review
calls the ultimate limit for a biomagnetometer, so the magnetic route is no longer
limited by the device. The block finds how far a brain's own field can be followed
before it reaches that floor, and what averaging would cost to follow it further.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# Hirata et al. (2011), Physics in Medicine and Biology 56(13).
B_PHOSPHENE = 8.14e-3     # T
F_PHOSPHENE = 20.0        # Hz
E_IEEE = 53.0e-3          # V/m, C95.6 in-situ retinal field as reported by Hirata et al.
MODEL_EXCESS = (0.10, 0.70)   # anatomical models gave 10 to 70 % above the standard

# The receiving side: what a magnetometer can pick up, not what a field does to a person.
# Hamalainen et al. (1993), Reviews of Modern Physics 65(2), 413-497, section I.E.
B_ALPHA = 1.5e-12         # T, the alpha rhythm over posterior head, reported as 1 to 2 pT
B_EVOKED = 1.0e-13        # T, evoked fields, reported as tens to hundreds of fT
FLOOR_BODY = 1.0e-16      # T/rtHz, thermal noise of body tissue, which the same review
                          # calls "the ultimate limit for the sensitivity of a biomagnetometer"
# Dang, Maloof & Romalis, arXiv:0910.2206: 160 aT/rtHz at 40 Hz in 0.45 cm^3.
FLOOR_BEST = 1.6e-16      # T/rtHz, the best atomic magnetometer reported there
R_SCALP = 0.03            # m, sensor to source in magnetoencephalography
R_ANTIPODE = 1.2742e7     # m, the antipodal baseline this study uses elsewhere
AGE_UNIVERSE_S = 4.35e17  # s


def dipole_field(B0, r0, r):
    """A current dipole's field falls as 1/r^3."""
    return B0 * (r0 / r) ** 3


def detection_range(B0, floor, r0=R_SCALP):
    """Where a dipole field crosses a noise floor, in one second of averaging."""
    return r0 * (B0 / floor) ** (1.0 / 3.0)


def integration_time(shortfall):
    """White noise falls as 1/sqrt(t), so closing a shortfall costs its square."""
    return shortfall ** 2


def induced_E(f, B, r):
    """Amplitude of the induced electric field around a loop of radius r. Units: V/m."""
    return np.pi * f * r * B


def loop_radius(E, f, B):
    """The loop radius that makes E = pi f r B come out at E."""
    return E / (np.pi * f * B)


# name, frequency (Hz), amplitude (T), where it comes from
CASES = [
    ("magnetophosphene threshold", F_PHOSPHENE, B_PHOSPHENE, "measured threshold"),
    ("power line at 1 m, 60 Hz", 60.0, 1.0e-6, "typical environmental"),
    ("Schumann fundamental, section 13", 7.83, 1.0e-12, "invoked by a field theory"),
    ("Schumann 2nd mode", 14.3, 1.0e-12, "invoked by a field theory"),
    ("brain's own field at the scalp (MEG)", 10.0, 1.0e-13, "measured, section 20"),
    ("hypothetical 40 Hz field at MEG strength", 40.0, 1.0e-13, "invoked by a field theory"),
]


def detection_block():
    """What the best instrument in existence can reach, and where the limit sits."""
    print("The receiving side: whose limit is it, the instrument's or the body's?")
    ratio = FLOOR_BEST / FLOOR_BODY
    print(f"  best magnetometer reported   {FLOOR_BEST * 1e18:.0f} aT/rtHz at 40 Hz, in 0.45 cm^3")
    print(f"  thermal noise of body tissue {FLOOR_BODY * 1e18:.0f} aT/rtHz, the review's own"
          f" ultimate limit")
    print(f"  the device sits at           {ratio:.2f} times that floor")
    print("  So the magnetic route is no longer instrument limited. What stands in the way")
    print("  is the subject being warm, and no better magnetometer removes that.")

    print("\n  How far a brain's own field can be followed, in one second:")
    print("  signal                        at the scalp      floor used     range")
    ranges = {}
    for name, B0 in (("alpha rhythm", B_ALPHA), ("evoked field", B_EVOKED)):
        for fname, floor in (("body", FLOOR_BODY), ("device", FLOOR_BEST)):
            d = detection_range(B0, floor)
            ranges[(name, fname)] = d
            print(f"  {name:28s}  {B0 * 1e12:6.2f} pT      {fname:8s}     {d:.2f} m")
    best = max(ranges.values())
    assert best < 1.0, "the range must fall inside a metre"
    print(f"  The furthest of those is {best:.2f} m. Not kilometres: less than arm's length.")

    far = dipole_field(B_ALPHA, R_SCALP, R_ANTIPODE)
    shortfall = FLOOR_BODY / far
    t_needed = integration_time(shortfall)
    print(f"\n  At the antipodal baseline of {R_ANTIPODE / 1e3:,.0f} km the same field is"
          f" {far:.3g} T,")
    print(f"  short of the floor by {shortfall:.3g}. Averaging buys 1/sqrt(t), so closing it")
    print(f"  takes {t_needed:.3g} s, which is {t_needed / AGE_UNIVERSE_S:.3g} times the age of"
          f" the universe.")
    print("  Range grows as the sixth root of time, so doubling it costs 64 times as long.")
    doubled = integration_time((2.0 ** 3))
    assert abs(doubled - 64.0) < 1e-9, "doubling the range must cost 64 times the time"
    return best, shortfall, t_needed


def main(quick=False):
    detection_block()
    print()
    r = loop_radius(E_IEEE, F_PHOSPHENE, B_PHOSPHENE)
    print("Check the law against the published standard")
    print(f"  threshold field            {B_PHOSPHENE * 1e3:.2f} mT at {F_PHOSPHENE:.0f} Hz")
    print(f"  in-situ field for it       {E_IEEE * 1e3:.0f} mV/m (C95.6, as Hirata et al. report it)")
    print(f"  loop radius that gives it  {r * 100:.1f} cm, from r = E / (pi f B)")
    back = induced_E(F_PHOSPHENE, B_PHOSPHENE, r)
    assert abs(back - E_IEEE) < 1e-12, "the radius must reproduce the standard's field"
    print(f"  checking forwards          pi f r B = {back * 1e3:.0f} mV/m, as required")
    lo, hi = MODEL_EXCESS
    print(f"  Hirata et al. report that anatomically detailed models put the brain field"
          f" {lo:.0%} to {hi:.0%}")
    print("  above the standard's value, so a single loop radius is a simplification of"
          " their result.")

    print(f"\nThe same law at other fields, with the same {r * 100:.1f} cm loop:")
    print("  case                                           f (Hz)      B (T)     E (V/m)   vs threshold")
    rows = []
    for name, f, B, origin in CASES:
        E = induced_E(f, B, r)
        rows.append((name, f, B, E, origin))
        print(f"  {name:44s} {f:7.2f}  {B:9.1e}  {E:10.3g}   {E / E_IEEE:9.2e}")

    schumann = [row for row in rows if "Schumann fundamental" in row[0]][0]
    shortfall = E_IEEE / schumann[3]
    print(f"\nThe Schumann fundamental falls short of the measured threshold by a factor"
          f" of {shortfall:.2e}.")
    print("To close that gap by frequency alone, since E is linear in f, the field would")
    print(f"have to oscillate at about {F_PHOSPHENE * shortfall:.2e} Hz, which is far outside any")
    print("rhythm a brain produces and far above where tissue stops following a field at all.")
    print("So the shortfall cannot be argued away by picking a different brain rhythm.")

    print("\nWhat this does and does not show. It does not show that a weak field has no")
    print("effect: the phosphene threshold is a threshold for one coarse conscious report,")
    print("not for every physical consequence. It shows that any theory invoking an external")
    print("field at picotesla strength must say what couples to it, because induction at that")
    print("strength delivers a field roughly ten orders of magnitude below the weakest effect")
    print("on experience anyone has measured.")

    print("\nIt also does not touch the brain's own electric field inside the skull, and that")
    print("distinction matters for section 4. The rows above start from a magnetic flux density")
    print("measured outside the head and induce a field from it. The brain's endogenous local")
    print("field potentials are electric fields in tissue, of order volts per metre, which is")
    print(f"already above the {E_IEEE * 1e3:.0f} mV/m threshold rather than below it. So a theory built on the")
    print("brain's own field in situ is not constrained by this calculation at all; a theory")
    print("built on an external magnetic field at picotesla strength is. The MEG rows above are")
    print("the field that leaks out, not the field the tissue sits in.")

    print("\nFalsifier: a replicated perceptual or behavioural effect of an applied field at")
    print("picotesla strength, with a sham-exposure control and the exposure measured at the")
    print("head, would show that the induced-field route is not the binding constraint.")

    fig, ax = plt.subplots(figsize=(8, 4.2))
    names = [row[0] for row in rows]
    Es = [row[3] for row in rows]
    colours = ["tab:red" if "threshold" in row[4] else "0.6" for row in rows]
    y = np.arange(len(rows))
    ax.barh(y, Es, color=colours)
    ax.axvline(E_IEEE, color="k", ls="--", lw=1)
    ax.text(E_IEEE, -0.75, " measured threshold", fontsize=7, va="top")
    ax.set_yticks(y)
    ax.set_yticklabels([n if len(n) < 36 else n[:33] + "..." for n in names], fontsize=7)
    ax.set_xscale("log")
    ax.set_xlabel("induced electric field $E = \\pi f r B$ (V/m, log scale)")
    ax.set_title("red: the one field strength measured to change what a person sees", fontsize=8)
    ax.invert_yaxis()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 31/04 -v`:

```text
The receiving side: whose limit is it, the instrument's or the body's?
  best magnetometer reported   160 aT/rtHz at 40 Hz, in 0.45 cm^3
  thermal noise of body tissue 100 aT/rtHz, the review's own ultimate limit
  the device sits at           1.60 times that floor
  So the magnetic route is no longer instrument limited. What stands in the way
  is the subject being warm, and no better magnetometer removes that.

  How far a brain's own field can be followed, in one second:
  signal                        at the scalp      floor used     range
  alpha rhythm                    1.50 pT      body         0.74 m
  alpha rhythm                    1.50 pT      device       0.63 m
  evoked field                    0.10 pT      body         0.30 m
  evoked field                    0.10 pT      device       0.26 m
  The furthest of those is 0.74 m. Not kilometres: less than arm's length.

  At the antipodal baseline of 12,742 km the same field is 1.96e-38 T,
  short of the floor by 5.11e+21. Averaging buys 1/sqrt(t), so closing it
  takes 2.61e+43 s, which is 6e+25 times the age of the universe.
  Range grows as the sixth root of time, so doubling it costs 64 times as long.

Check the law against the published standard
  threshold field            8.14 mT at 20 Hz
  in-situ field for it       53 mV/m (C95.6, as Hirata et al. report it)
  loop radius that gives it  10.4 cm, from r = E / (pi f B)
  checking forwards          pi f r B = 53 mV/m, as required
  Hirata et al. report that anatomically detailed models put the brain field 10% to 70%
  above the standard's value, so a single loop radius is a simplification of their result.

The same law at other fields, with the same 10.4 cm loop:
  case                                           f (Hz)      B (T)     E (V/m)   vs threshold
  magnetophosphene threshold                     20.00    8.1e-03       0.053    1.00e+00
  power line at 1 m, 60 Hz                       60.00    1.0e-06    1.95e-05    3.69e-04
  Schumann fundamental, section 13                7.83    1.0e-12    2.55e-12    4.81e-11
  Schumann 2nd mode                              14.30    1.0e-12    4.66e-12    8.78e-11
  brain's own field at the scalp (MEG)           10.00    1.0e-13    3.26e-13    6.14e-12
  hypothetical 40 Hz field at MEG strength       40.00    1.0e-13     1.3e-12    2.46e-11

The Schumann fundamental falls short of the measured threshold by a factor of 2.08e+10.
To close that gap by frequency alone, since E is linear in f, the field would
have to oscillate at about 4.16e+11 Hz, which is far outside any
rhythm a brain produces and far above where tissue stops following a field at all.
So the shortfall cannot be argued away by picking a different brain rhythm.

What this does and does not show. It does not show that a weak field has no
effect: the phosphene threshold is a threshold for one coarse conscious report,
not for every physical consequence. It shows that any theory invoking an external
field at picotesla strength must say what couples to it, because induction at that
strength delivers a field roughly ten orders of magnitude below the weakest effect
on experience anyone has measured.

It also does not touch the brain's own electric field inside the skull, and that
distinction matters for section 4. The rows above start from a magnetic flux density
measured outside the head and induce a field from it. The brain's endogenous local
field potentials are electric fields in tissue, of order volts per metre, which is
already above the 53 mV/m threshold rather than below it. So a theory built on the
brain's own field in situ is not constrained by this calculation at all; a theory
built on an external magnetic field at picotesla strength is. The MEG rows above are
the field that leaks out, not the field the tissue sits in.

Falsifier: a replicated perceptual or behavioural effect of an applied field at
picotesla strength, with a sham-exposure control and the exposure measured at the
head, would show that the induced-field route is not the binding constraint.
```

![induced electric field: the one route a weak oscillating field has](../figures/31_measured_correlations/04_induction_threshold.png)

*Limits:* One loop radius stands in for a whole head; the source's own models give brain fields 10 to 70 per cent above the standard's value. The detection block takes a single current dipole at 3 cm, so the range it gives is the order of magnitude and not a figure for any particular sensor geometry; a real array sees a sum of dipoles that partly cancel, which shortens the range rather than lengthening it. The body's thermal floor applies next to a body and the device's own floor further away, and the two differ by 1.6, so both are shown. Averaging is treated as white, which it is not below about 1 Hz.

</details>

<details>
<summary><b>Level 5: <code>05_effect_size_and_power.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - two large unreplicated effects, and what it would take to confirm them.
Status: [Established] for the published results, [Proposed here] for everything inferred about replication.

Two results bear directly on the quantum theories in sections 1 to 6, and both
are large, small and unreplicated.

1. Xenon isotopes. Li et al. (2018) gave mice four stable isotopes of xenon
   with the same polarisability, 3.60 cubic angstroms, and so the same
   expected anaesthetic potency on any ordinary account. The two isotopes with
   non-zero nuclear spin were markedly weaker. The paper reports two rows of
   figures for loss of righting reflex ED50, with 80 mice in four groups of 20.
   What was measured, with 0.50 % isoflurane present throughout because xenon
   alone is too weak at one atmosphere: 15 +- 4 % for Xe-132 (spin 0), 16 +- 5 %
   for Xe-134 (spin 0), 22 +- 5 % for Xe-129 (spin 1/2), 23 +- 7 % for Xe-131
   (spin 3/2). What was then calculated for xenon on its own, and what the
   paper and everyone citing it quote: 70 +- 4, 72 +- 5, 99 +- 5 and 105 +- 7 %.
2. Microtubule stabilisation. Khan et al. (2024) gave male rats epothilone B
   subcutaneously, a drug that binds and stabilises microtubules and crosses into
   the brain, and found that 0.75 mg/kg delayed loss of the righting reflex under
   4 % isoflurane by 69 seconds, Cohen's d 1.9. The authors report that repeated
   exposure to isoflurane could not account for the delay.

The toy does four things. It recovers the conversion between the xenon paper's
two rows, which turns out to be one constant across all four isotopes and to
imply a value for isoflurane's own potency that can be checked against the
literature. It shows that the published uncertainties were carried across that
conversion unchanged, so the row everyone quotes cannot be read the way its
error bars invite. It converts both rows to effect sizes under both readings of
the published "+-" and prices a replication for each, because the four answers
span a factor of ninety and the study should not hide that. And it says what the
power calculation cannot tell you, which is the part that matters most here.

Nothing here disputes the direction of the effect, which is the same in the
measured row as in the calculated one. What changes is how large it is and how
big a replication has to be, and the honest answer to the second is a range.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# Li et al. (2018), Anesthesiology 129(2). Reported as mean +- the paper's spread.
# XENON is the row the paper headlines: ED50 calculated for xenon on its own.
XENON = [
    ("Xe-132", 0.0, 70.0, 4.0),
    ("Xe-134", 0.0, 72.0, 5.0),
    ("Xe-129", 0.5, 99.0, 5.0),
    ("Xe-131", 1.5, 105.0, 7.0),
]
# XENON_MEASURED is what the mice were actually given: the same four isotopes
# with 0.50 % isoflurane present, in the same order.
XENON_MEASURED = [
    ("Xe-132", 0.0, 15.0, 4.0),
    ("Xe-134", 0.0, 16.0, 5.0),
    ("Xe-129", 0.5, 22.0, 5.0),
    ("Xe-131", 1.5, 23.0, 7.0),
]
ISOFLURANE_PRESENT = 0.50   # %, present in every xenon measurement
XENON_N_TOTAL = 80
XENON_GROUPS = 4
POLARISABILITY = 3.60     # cubic angstroms, identical across the four isotopes

# Khan et al. (2024), eNeuro 11(8).
EPOTHILONE_D = 1.9
EPOTHILONE_DELAY_S = 69.0

Z_ALPHA_2 = 1.959963985   # two-sided alpha = 0.05
Z_BETA_80 = 0.841621234   # 80 % power
Z_BETA_90 = 1.281551566   # 90 % power


def cohens_d(m1, s1, m2, s2):
    """Standardised mean difference with a pooled standard deviation (equal group sizes)."""
    pooled = np.sqrt((s1 ** 2 + s2 ** 2) / 2.0)
    return abs(m2 - m1) / pooled


def sd_from_sem(sem, n):
    """If the published +- was a standard error, recover the standard deviation."""
    return sem * np.sqrt(n)


def group_means(rows):
    """Mean ED50 of the spin-zero isotopes and of the spin-bearing ones."""
    zero = [r[2] for r in rows if r[1] == 0.0]
    spin = [r[2] for r in rows if r[1] > 0.0]
    return float(np.mean(zero)), float(np.mean(spin))


def pooled_spread(rows, as_sem=False, n=None):
    """Pool the four published spreads, optionally reading each as a standard error."""
    spreads = [sd_from_sem(r[3], n) if as_sem else r[3] for r in rows]
    return float(np.sqrt(np.mean(np.square(spreads))))


def row_effect_size(rows, as_sem=False, n=None):
    """Standardised difference between the spin-zero and spin-bearing isotopes."""
    m0, m1 = group_means(rows)
    return (m1 - m0) / pooled_spread(rows, as_sem=as_sem, n=n)


def conversion_factors():
    """The calculated row divided by the measured row, isotope by isotope."""
    return [a[2] / m[2] for a, m in zip(XENON, XENON_MEASURED)]


def implied_isoflurane_ed50(factor):
    """What the conversion factor says isoflurane's own LORR ED50 must be.

    Inhaled anaesthetics add by fraction of their own ED50. If 0.50 % isoflurane
    supplies a fraction f of isoflurane's ED50, xenon has to supply the rest, so
    the xenon requirement measured in the mixture is (1 - f) of what xenon alone
    would need, and the conversion factor is 1 / (1 - f).
    """
    f = 1.0 - 1.0 / factor
    return f, ISOFLURANE_PRESENT / f


def n_per_group(d, z_beta=Z_BETA_80):
    """Per-group sample size for a two-sample comparison, normal approximation.

    n = 2 (z_alpha/2 + z_beta)^2 / d^2, rounded up, never below 2. This is the
    textbook approximation and is optimistic for very small n, where the t
    distribution matters.
    """
    raw = 2.0 * (Z_ALPHA_2 + z_beta) ** 2 / d ** 2
    return max(2, int(np.ceil(raw)))


def main(quick=False):
    per_group = XENON_N_TOTAL // XENON_GROUPS
    print(f"Xenon isotopes: same polarisability {POLARISABILITY} cubic angstroms,"
          f" {XENON_N_TOTAL} mice in {XENON_GROUPS} groups of {per_group}")
    print("  isotope   nuclear spin   ED50 (%)   published +-")
    for name, spin, ed50, spread in XENON:
        print(f"  {name:8s} {spin:12.1f}   {ed50:8.1f}   {spread:11.1f}")

    spin0 = [x for x in XENON if x[1] == 0.0]
    spinful = [x for x in XENON if x[1] > 0.0]
    m0 = float(np.mean([x[2] for x in spin0]))
    m1 = float(np.mean([x[2] for x in spinful]))
    print(f"\n  mean ED50, spin-zero isotopes: {m0:.1f} %")
    print(f"  mean ED50, isotopes with spin: {m1:.1f} %")
    print(f"  difference: {m1 - m0:.1f} percentage points, in the direction the spin"
          " hypothesis predicts")

    print(f"\nWhat the mice were actually given, with {ISOFLURANE_PRESENT:.2f} %"
          " isoflurane present throughout:")
    print("  isotope   nuclear spin   ED50 (%)   published +-")
    for name, spin, ed50, spread in XENON_MEASURED:
        print(f"  {name:8s} {spin:12.1f}   {ed50:8.1f}   {spread:11.1f}")

    print("\nThe conversion between the two rows, isotope by isotope:")
    factors = conversion_factors()
    for (name, _, ma, sa), (_, _, mm, sm), r in zip(XENON, XENON_MEASURED, factors):
        print(f"  {name:8s} {mm:5.1f} -> {ma:6.1f}   factor {r:.4f}"
              f"   spread {sm:.1f} -> {sa:.1f}")
    factor = float(np.mean(factors))
    spread_f = max(factors) - min(factors)
    print(f"  mean factor {factor:.4f}, and it varies by only {spread_f:.4f}"
          f" ({100.0 * spread_f / factor:.1f} % of the mean) across the four isotopes,")
    print("  so the second row is the first row multiplied by one constant.")

    frac, iso_ed50 = implied_isoflurane_ed50(factor)
    print(f"\n  By additivity that constant means {ISOFLURANE_PRESENT:.2f} % isoflurane"
          f" supplied {100.0 * frac:.1f} % of")
    print(f"  isoflurane's own ED50, so isoflurane's LORR ED50 in these mice was"
          f" {iso_ed50:.3f} %,")
    print("  which sits inside the range reported for mice and makes the conversion"
          " credible.")

    print("\n  But the published spreads are identical in the two rows, to the decimal"
          " point,")
    print("  while the means grow by that factor. Scaling them with the means would"
          " have given:")
    for (name, _, _, sa), (_, _, _, sm) in zip(XENON, XENON_MEASURED):
        print(f"  {name:8s} published +-{sa:.1f}, propagated +-{sm * factor:.1f}")
    print("  So the error bars on the row everyone quotes belong to the measurement"
          " before")
    print("  the conversion, and cannot be read as the spread of the calculated value.")

    print("\nEffect size, spin-zero isotopes against spin-bearing ones, four readings:")
    print("  row                          +- read as          d     per group, 80 % power")
    readings = []
    for row_label, rows in (("measured, with isoflurane", XENON_MEASURED),
                            ("calculated, xenon alone", XENON)):
        for spread_label, as_sem in (("standard deviation", False),
                                     ("standard error", True)):
            d = row_effect_size(rows, as_sem=as_sem, n=per_group)
            readings.append((row_label, spread_label, d))
            print(f"  {row_label:28s} {spread_label:18s} {d:6.3f} {n_per_group(d):12d}")
    ds = [r[2] for r in readings]
    print(f"  The four readings span a factor of {max(ds) / min(ds):.1f}, and the"
          " replication price with them.")
    print("  The honest statement is the range: somewhere between"
          f" {min(n_per_group(d) for d in ds)} and"
          f" {max(n_per_group(d) for d in ds)} mice per group,")
    print(f"  against the {per_group} the paper used. The two readings of the measured"
          " row are the")
    print("  ones to quote, because that row is the one that was measured.")

    print("\nWhat a replication would need, per group, at two-sided alpha = 0.05:")
    print("  effect                                     d        80 % power   90 % power")
    d_measured_sd = row_effect_size(XENON_MEASURED, as_sem=False)
    d_measured_sem = row_effect_size(XENON_MEASURED, as_sem=True, n=per_group)
    cases = [
        ("xenon measured, +- a standard deviation", d_measured_sd),
        ("xenon measured, +- a standard error", d_measured_sem),
        (f"epothilone B delay of righting reflex, {EPOTHILONE_DELAY_S:.0f} s", EPOTHILONE_D),
    ]
    for label, d in cases:
        print(f"  {label:40s} {d:6.2f}   {n_per_group(d):10d}   {n_per_group(d, Z_BETA_90):10d}")

    print("\n  Two of the three are small, which is the point worth taking away for"
          " those two:")
    print("  the published sample sizes are not their weakness, and a replication would"
          " not")
    print("  need a big study either. The third case is the warning. If the xenon"
          " paper's")
    print("  +- are standard errors of fitted ED50 values, which is the usual convention"
          " for")
    print("  an ED50, then the comparison that was actually measured needs"
          f" {n_per_group(d_measured_sem)} mice per")
    print("  group rather than 20, and the published study was underpowered for it.")

    print("\nWhat the power calculation cannot tell you, and what actually limits these:")
    print("  1. Neither result has been reproduced by an independent group. Power says")
    print("     nothing about that. A large effect in one laboratory is exactly the shape")
    print("     a systematic error takes, and small studies are where such errors hide.")
    print("  2. Both measure loss of the righting reflex in a rodent, which is")
    print("     responsiveness, not reportable experience. Toy 1 of this section shows")
    print("     those two come apart in people, under ketamine and in REM sleep.")
    print("  3. Epothilone B has effects besides stabilising microtubules, so the result")
    print("     constrains the mechanism less tightly than it first appears. The rats were")
    print("     all male, so the result does not speak to the other sex at all.")
    print("  4. The epothilone paper's own conclusion reaches further than its data: a delay")
    print("     in losing the righting reflex is consistent with microtubules being one")
    print("     target of the anaesthetic, and does not by itself show that experience is a")
    print("     quantum state of microtubules. Section 1 keeps that distinction.")
    print("  So the honest summary is: two striking results, each cheap to test again,")
    print("  neither tested again. That is why sections 1 to 6 keep their status labels.")

    print("\nFalsifier: an independent laboratory running the xenon isotope comparison,")
    print("blinded to isotope, reporting the measured ED50 values in the mixture rather")
    print("than only the calculated ones, saying whether its +- are deviations or errors,")
    print(f"and finding no difference between the spin-zero and spin-bearing isotopes."
          f" Size it")
    print(f"for the worst reading, {n_per_group(d_measured_sem)} mice per group, because"
          " the published study cannot")
    print("tell you which reading is right.")

    fig, axes = plt.subplots(1, 2, figsize=(9, 4.0))
    ax = axes[0]
    xs = [x[1] for x in XENON]
    ys = [x[2] for x in XENON]
    errs = [x[3] for x in XENON]
    colours = ["tab:blue" if x[1] == 0 else "tab:red" for x in XENON]
    ax.errorbar(xs, ys, yerr=errs, fmt="none", ecolor="0.5", capsize=3)
    for x, y, c, name in zip(xs, ys, colours, [x[0] for x in XENON]):
        ax.plot([x], [y], "o", color=c, ms=7)
        ax.annotate(name, (x, y), textcoords="offset points", xytext=(7, 4), fontsize=7)
    ax.set_xlabel("nuclear spin")
    ax.set_ylabel("ED50 for loss of righting reflex (%)")
    ax.set_xlim(-0.3, 1.9)
    ax.set_title("same polarisability, different spin", fontsize=9)

    ax = axes[1]
    labels = [c[0].replace("xenon measured, +- a ", "xenon, ") for c in cases]
    labels = [l.replace("epothilone B delay of righting reflex", "epothilone B") for l in labels]
    n80 = [n_per_group(c[1]) for c in cases]
    n90 = [n_per_group(c[1], Z_BETA_90) for c in cases]
    yy = np.arange(len(cases))
    ax.barh(yy - 0.2, n80, height=0.35, label="80 % power", color="tab:green")
    ax.barh(yy + 0.2, n90, height=0.35, label="90 % power", color="tab:purple")
    for i, (a_, b_) in enumerate(zip(n80, n90)):
        ax.text(a_ + 0.3, i - 0.2, str(a_), va="center", fontsize=7)
        ax.text(b_ + 0.3, i + 0.2, str(b_), va="center", fontsize=7)
    ax.axvline(per_group, color="k", ls="--", lw=1)
    ax.text(per_group, len(cases) - 0.4, f" published group size ({per_group})", fontsize=7)
    ax.set_yticks(yy)
    ax.set_yticklabels(labels, fontsize=7)
    ax.set_xlabel("animals per group a replication would need")
    ax.legend(fontsize=7, loc="lower right")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 31/05 -v`:

```text
Xenon isotopes: same polarisability 3.6 cubic angstroms, 80 mice in 4 groups of 20
  isotope   nuclear spin   ED50 (%)   published +-
  Xe-132            0.0       70.0           4.0
  Xe-134            0.0       72.0           5.0
  Xe-129            0.5       99.0           5.0
  Xe-131            1.5      105.0           7.0

  mean ED50, spin-zero isotopes: 71.0 %
  mean ED50, isotopes with spin: 102.0 %
  difference: 31.0 percentage points, in the direction the spin hypothesis predicts

What the mice were actually given, with 0.50 % isoflurane present throughout:
  isotope   nuclear spin   ED50 (%)   published +-
  Xe-132            0.0       15.0           4.0
  Xe-134            0.0       16.0           5.0
  Xe-129            0.5       22.0           5.0
  Xe-131            1.5       23.0           7.0

The conversion between the two rows, isotope by isotope:
  Xe-132    15.0 ->   70.0   factor 4.6667   spread 4.0 -> 4.0
  Xe-134    16.0 ->   72.0   factor 4.5000   spread 5.0 -> 5.0
  Xe-129    22.0 ->   99.0   factor 4.5000   spread 5.0 -> 5.0
  Xe-131    23.0 ->  105.0   factor 4.5652   spread 7.0 -> 7.0
  mean factor 4.5580, and it varies by only 0.1667 (3.7 % of the mean) across the four isotopes,
  so the second row is the first row multiplied by one constant.

  By additivity that constant means 0.50 % isoflurane supplied 78.1 % of
  isoflurane's own ED50, so isoflurane's LORR ED50 in these mice was 0.641 %,
  which sits inside the range reported for mice and makes the conversion credible.

  But the published spreads are identical in the two rows, to the decimal point,
  while the means grow by that factor. Scaling them with the means would have given:
  Xe-132   published +-4.0, propagated +-18.2
  Xe-134   published +-5.0, propagated +-22.8
  Xe-129   published +-5.0, propagated +-22.8
  Xe-131   published +-7.0, propagated +-31.9
  So the error bars on the row everyone quotes belong to the measurement before
  the conversion, and cannot be read as the spread of the calculated value.

Effect size, spin-zero isotopes against spin-bearing ones, four readings:
  row                          +- read as          d     per group, 80 % power
  measured, with isoflurane    standard deviation  1.306           10
  measured, with isoflurane    standard error      0.292          185
  calculated, xenon alone      standard deviation  5.782            2
  calculated, xenon alone      standard error      1.293           10
  The four readings span a factor of 19.8, and the replication price with them.
  The honest statement is the range: somewhere between 2 and 185 mice per group,
  against the 20 the paper used. The two readings of the measured row are the
  ones to quote, because that row is the one that was measured.

What a replication would need, per group, at two-sided alpha = 0.05:
  effect                                     d        80 % power   90 % power
  xenon measured, +- a standard deviation    1.31           10           13
  xenon measured, +- a standard error        0.29          185          247
  epothilone B delay of righting reflex, 69 s   1.90            5            6

  Two of the three are small, which is the point worth taking away for those two:
  the published sample sizes are not their weakness, and a replication would not
  need a big study either. The third case is the warning. If the xenon paper's
  +- are standard errors of fitted ED50 values, which is the usual convention for
  an ED50, then the comparison that was actually measured needs 185 mice per
  group rather than 20, and the published study was underpowered for it.

What the power calculation cannot tell you, and what actually limits these:
  1. Neither result has been reproduced by an independent group. Power says
     nothing about that. A large effect in one laboratory is exactly the shape
     a systematic error takes, and small studies are where such errors hide.
  2. Both measure loss of the righting reflex in a rodent, which is
     responsiveness, not reportable experience. Toy 1 of this section shows
     those two come apart in people, under ketamine and in REM sleep.
  3. Epothilone B has effects besides stabilising microtubules, so the result
     constrains the mechanism less tightly than it first appears. The rats were
     all male, so the result does not speak to the other sex at all.
  4. The epothilone paper's own conclusion reaches further than its data: a delay
     in losing the righting reflex is consistent with microtubules being one
     target of the anaesthetic, and does not by itself show that experience is a
     quantum state of microtubules. Section 1 keeps that distinction.
  So the honest summary is: two striking results, each cheap to test again,
  neither tested again. That is why sections 1 to 6 keep their status labels.

Falsifier: an independent laboratory running the xenon isotope comparison,
blinded to isotope, reporting the measured ED50 values in the mixture rather
than only the calculated ones, saying whether its +- are deviations or errors,
and finding no difference between the spin-zero and spin-bearing isotopes. Size it
for the worst reading, 185 mice per group, because the published study cannot
tell you which reading is right.
```

![two large unreplicated effects, and what it would take to confirm them](../figures/31_measured_correlations/05_effect_size_and_power.png)

*Limits:* Effect sizes assume equal group sizes, and the published plus-or-minus is carried both ways because the paper's own reading is not in hand. The conversion between the two xenon rows is recovered from the printed means alone, so it reproduces what the paper did only if the paper used additivity, which its abstract does not say. Replication sizes use the normal approximation, which is optimistic below about ten per group.

</details>
