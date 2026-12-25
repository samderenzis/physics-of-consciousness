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
- **[C]** Weak, phase-matched external fields should alter perception or decisions; the field needed should match the brain's endogenous field strength (roughly 1 mV/mm or less).
- **[C]** Disrupting field coupling without disrupting synapses should disrupt consciousness. Toy 4.3 prices it from both edges. A field above 1 mV/mm is such an intervention, and reaching it in a human brain needs 4 to 6 mA at the scalp, while conventional tACS and tDCS use 1 to 2 mA, so the usual dose falls short by a factor of 2 to 6 and a null below 4 mA tests the protocol rather than the theory. A second intracranial measurement puts the requirement lower: in ten epilepsy patients, 2 mA produced cortical fields reaching 0.8 V/m, which the authors call the lower limit of effectiveness in animal studies, so 1 mV/mm would take 2.5 mA, 1.6 to 2.4 times less than the first figure (Huang et al. 2017, abstract read). The likely reason is peak against target, since a peak somewhere in cortex is easier to reach than a stated field at a chosen place. Both readings are given because the conclusion survives either: a conventional 2 mA protocol falls short on both. The other edge cuts this theory: at a dose that does arrive, the field is changing spike timing directly, which every theory that cares about spiking also predicts, so a positive result is ambiguous as well. What separates them is the shape of the dose response, with the spiking change held fixed while the field's geometry is varied, and awareness expected to follow the geometry. That experiment has not been run, and this falsifier as it was written does not ask for it.

### Evidence for

- **Replicated.** **[E]** Ephaptic coupling is real: weak extracellular fields of the size the brain produces can entrain spike timing in cortical slices, most strongly below about 8 Hz (Anastassiou et al. 2011), and slow periodic activity in a mouse hippocampal slice crossed a complete cut at unchanged speed, failing only when the gap was widened to about 400 µm (Chiang et al. 2019). Modelling of auditory brainstem neurons finds field coupling "small but not negligible": millivolt-scale extracellular potentials shift spike thresholds and timing (Goldwyn & Rinzel 2016, arXiv:1508.01741). Toy 4.3 shows the mechanism: two leaky integrate-and-fire neurons whose spike-time offset falls from 13.6 ms to 0.8 ms as field coupling rises.
- **Peer-reviewed.** **[E]** In ferret neocortical slices, weak sinusoidal and naturalistic fields within the range of in vivo field strengths enhanced and entrained the slow oscillation, and a field fed back from the network's own activity changed that activity, direct evidence of a loop between neurons and their own field (Fröhlich & McCormick 2010).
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
  protocol reaching 1 mV/mm after all.

What this settles. The mixed record of weak transcranial stimulation is what this arithmetic
predicts, so it is not evidence either way: a null result below about 4 mA tests the protocol
and not the theory. It also tells anyone who wants to run the test what to build, which is the
intersectional short pulse method the same paper describes, or any other way of putting 4 to
6 mA into the cortex without burning the scalp. Until something does, prediction 2 stands
untested rather than failed, and this section's status stays where it is.

### Why the threshold sits where it does

The 1 mV/mm figure reads as a quirk of one experiment until you ask what sets it. A neuron is
a measuring instrument, and no instrument resolves a signal below its own noise. The lowest
floor there is comes from Johnson-Nyquist noise across the membrane's resistance,
$V_{\mathrm{rms}}=\sqrt{4k_BTRB}$.

- **Derived here.** **[E]** Across 100 M$\Omega$ in a 100 Hz band at 310 K that is 13.1 $\mu$V,
  and the gradient whose drop across a 10 µm soma equals it is 1.31 mV/mm (toy 4.3). Read
  mV/mm and V/m as the same number, because both are $10^{-3}$ V over $10^{-3}$ m.
- **Derived here.** **[C]** Over the textbook spread of input resistance (50 to 300 M$\Omega$),
  membrane bandwidth (30 to 300 Hz) and soma size (10 to 30 µm), the thermal gradient runs
  0.17 to 3.93 mV/mm, geometric mean 0.81. The measured threshold sits inside that range, near
  its middle. An intracellular recording in rat cortex and $k_BT$ with textbook values land
  within a factor of a few of each other, by two routes that share no assumptions.
- **Peer-reviewed.** **[E]** Thermal noise is the floor only in principle. Channel noise, from
  the random gating of ion channels, is the dominant electrical noise in CNS neurons, and
  Johnson and shot noise are reported three orders of magnitude below it by Faisal, Selen &
  Wolpert (2008), according to PubMed ([DOI](https://doi.org/10.1038/nrn2258)), summarising the channel-noise review it points to
  ([DOI](https://doi.org/10.1016/S0166-2236(99)01521-0)). The floor a real neuron has to clear
  is therefore above the thermal one, not at it.
- **Peer-reviewed.** **[E]** Nothing downstream recovers a signal that arrives below the floor.
  The data-processing inequality holds that no later stage, even a noiseless one, extracts more
  information than its input carries, and the same review draws that conclusion for perceptual
  thresholds in so many words (same source).

What this settles. The threshold is a property of neural tissue and not of the stimulator, so
better electrodes will not lower it, and the 4 to 6 mA price above is not a temporary
engineering problem. It also makes this section's own position uncomfortable rather than
refuted: the endogenous field, at roughly 1 mV/mm or less, sits at the *thermal* floor, and the
bullet above says the floor a real neuron has to clear is higher than that one. How much higher
turns on whether the three orders of magnitude is a ratio of variances or of amplitudes, which
the source does not settle here: read as variances it puts the channel-noise floor near 40 mV/mm,
and as amplitudes near 1,300 mV/mm. Either way the field is below the floor rather than at it, by
a factor of about forty on the kinder reading. Until v1.3.0 this page said it sat at the floor,
which took the thermal figure for the real one and contradicted the bullet directly above it. A
mechanism operating below the floor is weaker than marginal. It
is not ruled out, because a signal at the floor still shifts a threshold crossing some of the
time, which is what toy 4.1 and the stochastic-resonance literature describe. But it cannot be
comfortable, and any version of this theory that needs the field to carry much influence is
asking it to do something the arithmetic does not allow.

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
  noise that averages independently. Cortex has neither. It works at the 10 µm scale, and
  its noise is correlated between neighbours through shared channels, shared extracellular
  space and recurrent connections, so it builds up with the number of neurons rather than
  cancelling as the square root. Falsifier: an anatomical structure in the human head with an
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

**What it shares.** The noise floor derived above is shared with section 22, which uses it on an arriving signal rather than an endogenous one, so the two sections conflict on what a field can do at a distance while resting on the same arithmetic. Synchrony is predicted by both CEMI and GNW (section 5), and the Kuramoto locking of toy 4.4 is the same onset law as section 14's stripes and section 15's throat (see "Recurring unexplained structure"). It gives physically what IIT's $\Phi$ gives abstractly (section 2).

**Where it conflicts.** Section 2: for IIT the field is one more causal substrate, and what counts is $\Phi$, not field strength. Section 5: for GNW synchrony is a sign of broadcast, not the seat of experience. Section 13: dipole fields fall off as $1/r^3$, which rules out field telepathy. [Section 22](#22-if-telepathy-worked-instantly-at-any-distance-what-physics-would-need) prices every carrier known to physics, this field among them, and the fall-off is what costs this one its reach: the same field that could bind a brain cannot reach the next room.

### Toys

<!-- TOYS 04 -->
