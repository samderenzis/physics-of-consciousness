## 4. Electromagnetic field theories (CEMI)

**Status: Contested.** Ephaptic coupling (neurons influencing each other through the brain's own electric field) is **Established**. The claim that this field is consciousness is **Contested** at best.

### Plain summary

Every firing neuron moves charge, and the brain as a whole produces an electromagnetic field that EEG and MEG record. Johnjoe McFadden's conscious electromagnetic information (CEMI) field theory (2002, 2020) proposes that consciousness is the information in this field: neurons that fire in synchrony add their fields coherently, and that integrated field both is the experience and feeds back on neurons. Susan Pockett proposed a related identity theory, that consciousness is identical with certain spatiotemporal patterns of the brain's electromagnetic field (Pockett 2000). The appeal is that a field is naturally unified, so the binding problem gets a physical answer.

### Core formula

The field of a current dipole $\mathbf p$ at distance $r$ in direction $\hat{\mathbf u}$, in a medium of conductivity $\sigma$, summed over neurons:

$$\mathbf E(\mathbf r)=\frac{1}{4\pi\sigma}\sum_k\frac{3(\mathbf p_k\cdot\hat{\mathbf u}_k)\hat{\mathbf u}_k-\mathbf p_k}{r_k^3}$$

and the amplitude of $N$ oscillating sources with phases $\phi_k$,

$$A_N=\Big|\sum_{k=1}^{N}e^{i\phi_k}\Big|\ \approx\ \begin{cases}N & \text{synchronous}\\ \sqrt N & \text{random phases}\end{cases}$$

- $\sigma$: tissue conductivity, 0.3 S/m for grey matter; $\mathbf p_k$: current dipole moment of neuron $k$, in A m; $r_k$: distance. A neural source is a current dipole and not a charge dipole, and putting A m into the $1/4\pi\varepsilon_0$ form does not even give V/m, which is the error this page carried until v1.3.0.
- $A_N$: summed field amplitude; for $N=10^6$ synchrony gives a thousandfold stronger field (toy 4.1 shows the same $N$ against $\sqrt N$ scaling up to $N\approx3\times10^4$).

Synchrony itself can arise through the field. Toy 4.4 uses the Kuramoto model, in which oscillators with spread of natural frequencies $\sigma$ (Gaussian) lock above a coupling $K_c=2\sigma\sqrt{2\pi}/\pi$; with $\sigma=1$ the toy finds the order parameter rising from 0.05 below $K_c=1.596$ to 0.98 at strong coupling.

### Extrapolated properties

- **[C]** Conscious content would be carried by synchronous, field-generating activity; asynchronous firing, however intense, would be unconscious.
- **[C]** Two neural coalitions would compete through their fields, and a weak external field tuned to the right frequency and phase could tip the competition (toy 4.5 flips the winner only for an in-phase pulse at the resonant 46 Hz; an anti-phase pulse or one at 38 Hz does nothing).
- **[C]** Machines with the same computation but no integrated field would not be conscious.

### Predictions and falsifiers

- **[C]** Conscious perception should correlate with long-range synchrony more than with firing rate (McFadden 2020).
- **[C]** Weak, phase-matched external fields should alter perception or decisions; the field needed should match the brain's endogenous field strength (about 1 mV/mm, and 2 to 4 mV/mm at the peaks of the slow oscillation in anaesthetised ferret cortex, Fröhlich & McCormick 2010).
- **[C]** Disrupting field coupling without disrupting synapses should disrupt consciousness. Toy 4.3 prices it from both edges. A field above 1 mV/mm is such an intervention, and reaching it in a human brain needs 4 to 6 mA at the scalp, while conventional tACS and tDCS use 1 to 2 mA, so the usual dose falls short by a factor of 2 to 6 and a null below 4 mA tests the protocol rather than the theory. A second intracranial measurement puts the requirement lower: in ten epilepsy patients, 2 mA produced cortical fields reaching 0.8 V/m, which the authors call the lower limit of effectiveness in animal studies, so 1 mV/mm would take 2.5 mA, 1.6 to 2.4 times less than the first figure (Huang et al. 2017, abstract read). The likely reason is peak against target, since a peak somewhere in cortex is easier to reach than a stated field at a chosen place. Both readings are given because the conclusion survives either: a conventional 2 mA protocol falls short on both. The other edge cuts this theory: at a dose that does arrive, the field is changing spike timing directly, which every theory that cares about spiking also predicts, so a positive result is ambiguous as well. What separates them is the shape of the dose response, with the spiking change held fixed while the field's geometry is varied, and awareness expected to follow the geometry. That experiment has not been run, and this falsifier as it was written does not ask for it.
- **[C]** The brain's own field should act on its own neurons at its own strength, which is the step everything else here needs. The test is to take the field away and leave the synapses alone: record from cortex, play back an equal and opposite field, and watch the rhythm. In ferret slices, feedback of that kind cut the field's peak from 0.95 to 0.46 mV/mm and made the lengths of the rhythm's active and silent phases vary 11 % more (Fröhlich & McCormick 2010, 8 slices). **Refuted** if the same halving in an intact, awake cortex leaves spike timing and the rhythm's regularity unchanged in a sample that would have shown that 11 % at 80 % power. This tests whether the field matters at all, and scalp stimulation does not test it.

### Evidence for

- **Replicated.** **[E]** Ephaptic coupling is real: weak extracellular fields of the size the brain produces can entrain spike timing in cortical slices, most strongly below about 8 Hz (Anastassiou et al. 2011), and slow periodic activity in a mouse hippocampal slice crossed a complete cut at unchanged speed, failing only when the gap was widened to about 400 µm (Chiang et al. 2019). Modelling of auditory brainstem neurons finds field coupling "small but not negligible": millivolt-scale extracellular potentials shift spike thresholds and timing (Goldwyn & Rinzel 2016, arXiv:1508.01741). Toy 4.3 shows the mechanism: two leaky integrate-and-fire neurons whose spike-time offset falls from 13.6 ms to 0.8 ms as field coupling rises.
- **Peer-reviewed.** **[E]** In ferret neocortical slices, weak sinusoidal and naturalistic fields within the range of in vivo field strengths enhanced and entrained the slow oscillation, and a field fed back from the network's own activity changed that activity, direct evidence of a loop between neurons and their own field (Fröhlich & McCormick 2010). The full text gives the sizes: a field recorded in a living brain and played to the slices worked from 0.5 mV/mm and not at 0.25, against a natural peak of 2 to 4 mV/mm in the living animal.
- **Replicated.** **[E]** Conscious perception does correlate with long-range gamma synchrony in many studies, though this is also what GNW predicts (section 5).

### What the decisive test actually requires

Prediction 2 is the one that could settle this section, and it has a price in milliamps.
Vöröslakos et al. (2018) measured both halves of it in the same study, according to PubMed
([DOI](https://doi.org/10.1038/s41467-018-02928-3)).

- **Peer-reviewed.** **[E]** At least 1 mV/mm is needed to change neuronal spiking and
  subthreshold currents, measured with intracellular and extracellular recordings in rats.
- **Peer-reviewed.** **[E]** Applying current to the shaved scalp instead of under it lost
  80 $\pm$ 5 % of it, and the loss did not depend on the intensity: 2.14 mV/mm per mA
  transcutaneously against 17.01 mV/mm per mA subcutaneously, in 20 preparations each.
- **Peer-reviewed.** **[E]** In human cadavers the same comparison put the requirement at 4 to
  6 mA applied at the scalp to reach 1 mV/mm in brain tissue, and in living volunteers more
  than 4.5 mA was needed before occipital alpha amplitude moved reliably.
- **Derived here.** **[E]** Taking the loss as intensity independent, as the measurement found
  it, a conventional 1 mA protocol delivers 0.17 to 0.25 mV/mm and a 2 mA protocol 0.33 to
  0.50 mV/mm: between a sixth and a half of the threshold, a shortfall of 2 to 6 times (toy
  4.3). Falsifier: an intracerebral measurement in a living human showing a conventional
  protocol reaching 1 mV/mm after all. This one is about the dose, and says nothing about
  whether the brain's own field is strong enough.

What this settles. The mixed record of weak transcranial stimulation is what this arithmetic
predicts, so it is not evidence either way: a null result below about 4 mA tests the protocol
and not the theory, where the measure is single-cell spiking. For a network rhythm the margin is
thinner. Ferret slices began to respond between 0.25 and 0.5 mV/mm, and a 2 mA protocol delivers
0.33 to 0.50, so a well-powered null on a rhythm at 2 mA would count for more than one on spiking. It also tells anyone who wants to run the test what to build, which is the
intersectional short pulse method the same paper describes, or any other way of putting 4 to
6 mA into the cortex without burning the scalp. Until something does, prediction 2 stands
untested rather than failed, and this section's status stays where it is.

### Why the threshold sits where it does

The 1 mV/mm figure reads as a quirk of one experiment until you ask what sets it. A neuron is
a measuring instrument, and no instrument resolves a signal below its own noise in a single
look. Comparing the two needs a conversion: how far a field of 1 mV/mm moves the voltage across
a neuron's membrane. This page guessed that until 26 December 2026, by taking the drop across a
10 µm cell body, which is 0.01 mV. It has been measured, and the answer is about twelve times
larger, because a neuron is not a ball: its dendrites run for hundreds of micrometres and the
whole cell collects the field along them.

- **Peer-reviewed.** **[E]** A steady field of 1 mV/mm along the cell moves the soma of a rat
  CA1 pyramidal neuron by 0.12 $\pm$ 0.05 mV (Bikson et al. 2004), according to PubMed
  ([DOI](https://doi.org/10.1113/jphysiol.2003.055772)), and of a CA3 one by 0.18 mV (Deans,
  Powell & Jefferys 2007, [DOI](https://doi.org/10.1113/jphysiol.2007.137711)). In deep-layer
  ferret neocortex 2 mV/mm moved it 0.49 $\pm$ 0.12 mV, which is 0.245 mV for each mV/mm
  (Fröhlich & McCormick 2010, [DOI](https://doi.org/10.1016/j.neuron.2010.06.005)), and the most
  sensitive layer 5 cell in rat motor cortex reached 0.49 (Radman et al. 2009,
  [DOI](https://doi.org/10.1016/j.brs.2009.03.007)). All of these are slices and steady fields.
  At 50 to 60 Hz the coupling falls to about 0.4 of its steady value (Deans et al. 2007).
- **Derived here.** **[E]** The lowest floor there is comes from Johnson-Nyquist noise across the
  membrane's resistance, $V_{\mathrm{rms}}=\sqrt{4k_BTRB}$. Across 100 M$\Omega$ in a 100 Hz band
  at 310 K that is 13.1 $\mu$V, which at the CA1 coupling is a field of 0.11 mV/mm (toy 4.3). Over
  the textbook spread of input resistance (50 to 300 M$\Omega$) and membrane bandwidth (30 to
  300 Hz), and the $\pm$0.05 on the coupling, it runs 0.03 to 0.56 mV/mm. So a field of 1 mV/mm
  is about nine times above the thermal floor, not at it.
- **Peer-reviewed.** **[E]** Thermal noise is the floor only in principle. Channel noise, from
  the random gating of ion channels, is the dominant electrical noise in CNS neurons, and
  Johnson and shot noise are reported three orders of magnitude below it by Faisal, Selen &
  Wolpert (2008), according to PubMed ([DOI](https://doi.org/10.1038/nrn2258)), summarising the channel-noise review it points to
  ([DOI](https://doi.org/10.1016/S0166-2236(99)01521-0)). The review does not say
  whether the three orders compare variances or amplitudes.
- **Peer-reviewed.** **[E]** The noise itself has been measured. At the soma of layer 4 to 5
  pyramidal cells in slices of rat neocortex the membrane voltage wanders with a standard
  deviation of 0.19 mV at -75 mV and 0.54 mV at -55 mV, from every source together (Jacobson et
  al. 2005), according to PubMed ([DOI](https://doi.org/10.1113/jphysiol.2004.080903)). In waking
  mice the wobble falls from 1.86 to 0.21 mV when the local network is silenced, in five cells
  (Fernandez, Rahsepar & White 2018), so the quiet floor is close to the slice figure and most of
  a waking cell's wobble is ordinary input.
- **Derived here.** **[C]** That measurement settles which reading of the three orders these cells
  allow. Read as amplitudes, channel noise alone would be 13.1 mV, 24 to 69 times everything
  measured. Read as variances it is 0.41 mV, inside the measured range (toy 4.3).
- **Derived here.** **[C]** The brain's own field is then close to one cell's noise, and which side
  it falls on depends on whose measurements are used. At the 1 mV/mm this page uses and the CA1
  coupling it moves the soma 0.12 mV, which is 3.4 times below the channel-noise figure (2.4 to
  5.9 over the $\pm$0.05) and 1.6 to 4.5 times below the measured noise. But the field has been
  measured in the visual cortex of anaesthetised ferrets, at an average peak of 2.29 mV/mm
  (Fröhlich & McCormick 2010), and at the ferret coupling that moves the soma 0.56 mV, which is
  1.0 to 3.0 times the measured noise (toy 4.3). That is the slow oscillation, the largest rhythm
  cortex makes; at 50 to 60 Hz the weaker coupling would widen the 3.4 to 8.6.
- **Peer-reviewed.** **[E]** Networks respond to fields that one cell cannot resolve. Played a
  field recorded from a living brain, the ferret slices began to respond between 0.25 and 0.5
  mV/mm (Fröhlich & McCormick 2010, read in full), although a constant field of 0.5 or 1 mV/mm did
  nothing in the same slices. In rat hippocampus a 50 Hz field of 1 V/m peak to peak shifted
  spike timing in 71 % of slices and 0.5 V/m in 20 %, a shift of about 70 $\mu$V at the soma that
  its authors describe as below the noise of a single neuron (Deans et al. 2007).
- **Argument.** **[E]** One cell's noise is therefore a limit on one look and not a wall. The
  data-processing inequality says no later stage extracts more information than its input
  carries; it does not say that a signal smaller than the noise carries none. Averaging recovers
  it, and a shortfall of 3.4 takes 12 independent looks, spread over time or over cells
  (toy 4.3). Noise shared between neighbours raises that number.

What this settles. The measured threshold for spiking, 1 mV/mm, does sit where a neuron's own
noise is: the measured noise is 1.6 to 4.5 mV/mm at the CA1 coupling and 0.8 to 2.2 at the ferret
one. What sets it is ion channels and synapses, not $k_BT$. This page used to say that the threshold
fell in the middle of the thermal range, an agreement between two routes that share no
assumptions, and that agreement was made by the 10 µm guess and is withdrawn. The threshold is
still a property of tissue and not of the stimulator, so better electrodes will not lower it.

It also changes this section's own position, in the theory's favour. Until 26 December 2026 this
page said the brain's own field was below the real floor by about forty times on the kinder
reading, and that any version of the theory needing the field to carry much influence was asking
for something the arithmetic did not allow. Both statements are withdrawn. The field is
within a factor of a few of one cell's noise, on one side or the other, and networks have been
seen to respond at two to four times less than the 1 mV/mm used here. So the physical step the
theory needs, that the field can act back on the neurons making it, is open and has slice evidence
behind it. What the theory adds, that the field is where experience happens, gains nothing from
this: any theory that cares about spike timing can use the same coupling.

### What a dedicated organ buys, and what cortex lacks

Biology does better than 1 mV/mm, which looks at first like a refutation of the floor. It is
not: it shows what beating the floor costs.

- **Peer-reviewed.** **[E]** Dogfish and blue sharks made feeding responses to dipole fields at
  sea, and stingrays oriented to uniform fields in training experiments, at voltage gradients
  of 5 nV/cm, as Kalmijn (1982) reports, according to PubMed
  ([DOI](https://doi.org/10.1126/science.7134985)). That is
  $5\times10^{-7}$ mV/mm, two million times below the gradient cortex needs.
- **Derived here.** **[C]** The organ's geometry does most of the work. A 10 cm ampullary canal
  turns 5 nV/cm into 50 nV, which is still 262 times under one cell's 13.1 $\mu$V of thermal
  noise, so about 68,500 independent samples are needed. A 100 Hz band over a one-second
  response supplies 100 of them in time, leaving about 700 receptor cells to average over,
  which an ampulla has (toy 4.3).
- **[C]** So a field detector needs two things: a long conductive antenna with a direction, and
  noise that averages independently. Cortex has little of either. A cell collects a field over
  about 0.12 mm, 833 times less than the canal (toy 4.3), and its noise is correlated between
  neighbours through shared extracellular space and recurrent connections, so pooling stops
  helping long before it would for independent cells. Slice networks do beat the single cell, by a
  factor of 2 to 4 and not by a million. Falsifier: an anatomical structure in the human head with an
  ampulla's geometry, which human anatomy is mapped well enough to have found.

This is why biology built a separate organ instead of listening with the brain, and it is the
arithmetic any field-based proposal has to answer, including the one in section 22. It also
says what to do with the single-photon case. Retinal rods do respond to one quantum, with a
quantal event of about 1 pA and a quantum efficiency near 0.5, according to PubMed (Baylor, Lamb
& Yau 1979). So biology does reach a physical limit, but only in a dedicated organ with an
amplification cascade and a large metabolic bill, not as a side effect of tissue that is doing
something else.

### Criticism

- Correlation with synchrony does not show that the field, rather than the synchronised neurons, carries the experience.
- Transcranial magnetic stimulation imposes far stronger fields than the brain's own, yet produces experiences only by making neurons fire, not by directly altering the "field of consciousness".
- The decisive human test (prediction 2) is hard to run: in rats and human cadavers about 75 % of scalp-applied current was lost in soft tissue and skull, and at least 1 mV/mm was needed to affect neuronal spiking (Vöröslakos et al. 2018). Conventional transcranial stimulation falls short of the field the test needs by a factor of 2 to 6, worked out in [what the decisive test actually requires](#what-the-decisive-test-actually-requires), so a null result with it would not count against CEMI.
- Many artificial devices create structured electromagnetic fields; the theory needs a principled reason why theirs are not conscious.
- A 2025 review notes that CEMI still lacks a mathematical model of its own and proposes information-theoretic tests of whether the brain's field carries classical or quantum correlations between distant neurons (Gassab et al., arXiv:2501.03241).
- The field explains binding only if one already accepts that an integrated physical field is an integrated experience, which is the hard problem restated.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6. The field is the brain's own; it is local and falls off as known (F6), and its feedback on neurons is ordinary ephaptic coupling. | none | None in physics. The identity of the field with experience is a philosophical claim, tested through field-perturbation experiments. |

### In light of the others

**What only this view says.** The unity of experience is the physical unity of the brain's electromagnetic field. It is the only view that locates experience in a field rather than in neurons or abstract causal structure, and so the only one predicting that external fields of the right shape could change experience directly, and that a digital computer without such a field is not conscious whatever it computes.

**What it shares.** The measured 1 mV/mm threshold and the noise behind it are shared with section 22, which uses it on an arriving signal rather than an endogenous one, so the two sections conflict on what a field can do at a distance while resting on the same arithmetic. Synchrony is predicted by both CEMI and GNW (section 5), and the Kuramoto locking of toy 4.4 is the same onset law as section 14's stripes and section 15's throat (see "Recurring unexplained structure"). It gives physically what IIT's $\Phi$ gives abstractly (section 2).

**Where it conflicts.** Section 2: for IIT the field is one more causal substrate, and what counts is $\Phi$, not field strength. Section 5: for GNW synchrony is a sign of broadcast, not the seat of experience. Section 13: dipole fields fall off as $1/r^3$, which rules out field telepathy. [Section 22](#22-if-telepathy-worked-instantly-at-any-distance-what-physics-would-need) prices every carrier known to physics, this field among them, and the fall-off is what costs this one its reach: the same field that could bind a brain cannot reach the next room.

### Toys

<!-- TOYS 04 -->
