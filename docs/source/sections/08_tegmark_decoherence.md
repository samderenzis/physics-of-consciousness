## 8. Tegmark: decoherence numbers and consciousness as a state of matter

**Status: Established** for the decoherence estimates (their order of magnitude is widely accepted; the exact prefactors are debated); **Speculative** for the proposed principles of "perceptronium".

### Plain summary

Max Tegmark did two things. In 2000 he estimated how fast quantum superpositions in the brain would decohere by bumping into their surroundings, and found times of about $10^{-13}$ to $10^{-20}$ s, far shorter than the 1 to 100 ms of neural dynamics (Tegmark 2000). That is the strongest physical objection to quantum-brain theories (sections 1 and 3). In 2015 he proposed treating consciousness as a state of matter, "perceptronium", that must meet several principles at once: store lots of information, process it, be independent enough of its surroundings, and be integrated (Tegmark 2015). He showed that integration and independence pull in opposite directions, and that how a system is split into "self" and "world" is itself a choice that physics does not make for us (the factorization problem).

### Core formula

For a neuron in a superposition of firing and not firing, the $N$ displaced ions are scattered by other ions; Tegmark's estimate (Tegmark 2000, arXiv:quant-ph/9907009, his eq. 10) is

$$\tau_{\text{dec}}\approx\frac{\sqrt{m\ (k_BT)^3}}{N\ g^2\ q^4\ n}$$

- $m$: mass of the scattering ion; $k_B T$: thermal energy; $N$: number of ions in superposition.
- $g=1/(4\pi\varepsilon_0)$: Coulomb constant; $q$: elementary charge; $n$: density of nearby ions.

With Tegmark's numbers (sodium ions, 310 K, $N=10^6$, $n=0.0002\ n_{\mathrm{H_2O}}$ with his rounded water density $n_{\mathrm{H_2O}}\approx10^{29}\ \text{m}^{-3}$, so $n\approx2\times10^{25}\ \text{m}^{-3}$) the toy gets $5\times10^{-20}$ s (toy 8.1). The true water density, $3.3\times10^{28}\ \text{m}^{-3}$, would give $n\approx6.7\times10^{24}\ \text{m}^{-3}$ and about $1.5\times10^{-19}$ s, which changes nothing below. Tegmark quotes about $10^{-20}$ s, and about $10^{-13}$ s for a microtubule kink, against $10^{-3}$ to $10^{-1}$ s (1 to 100 ms) for neural dynamics. Any superposition is fragile once its spatial separation $\Delta x$ exceeds the thermal wavelength $\lambda_{\text{th}}=\hbar/\sqrt{2mk_BT}$; beyond that the decoherence rate saturates at the total scattering rate (toy 8.3, water molecules at 4, 77 and 310 K). That saturated rate is an input rather than a result: toy 8.3 is given $10^{13}$ collisions per second as an order-of-magnitude figure for liquid water, so the $10^{-13}$ s it reports at 1 nm is $1/\gamma$ by construction and matches Tegmark's microtubule figure because that is the number that went in. It checks the saturation picture, not that figure.

The formula also fixes how the estimate answers to temperature. At fixed ion density the only temperature in it is $k_BT$, so $\tau_{\text{dec}}\propto T^{3/2}$: the Coulomb cross-section falls as $(k_BT)^{-2}$ while the thermal speed rises as $\sqrt{k_BT}$, and cooling therefore *shortens* this coherence time (toy 8.1, **Derived here**). That matters for section 31, where cooling is one of the measured cutoffs on consciousness.

### Extrapolated properties

- **[E]** Brains are classical at the level of neurons, so if consciousness depends on quantum states they must be specially protected; weakly coupled nuclear spins are the best candidates (section 12). Toy 8.2 shows the general mechanism: a qubit coupled to more environment spins loses coherence faster, with a Gaussian decay whose rate grows with the summed coupling.
- **[C]** No decoherence channel in warm tissue answers to temperature steeply enough to be what cooling switches off. Tegmark's own channel gives $d\ln\tau/d\ln T=+3/2$, and a channel limited by the thermal occupation of any mode below about 6 THz gives $-1$, so the two commonest kinds pull opposite ways and both by an exponent of order one. Cooling from 37 to 17.8 °C, the measured temperature of electrocerebral silence, changes either coherence time by a factor of 1.1 while cerebral oxygen consumption falls 9.0-fold (toy 8.1, **Derived here**; the temperatures and the $Q_{10}$ values are section 31's measurements).
- **[C]** What cooling does answer to is chemistry. A rate with a measured $Q_{10}$ is an Arrhenius rate $\propto e^{-E_a/k_BT}$ whose own log-log slope in temperature is $E_a/k_BT$. The three published $Q_{10}$ values for cerebral oxygen consumption give $E_a=0.54$, 0.64 and 1.12 eV and slopes of 22.2, 24.5 and 44.3, that is 15 to 30 times the steepest decoherence slope above (toy 8.1, **Derived here**). Those three ratios use the central $Q_{10}$ values. Only the 13 to 7 °C value is published with a spread, $Q_{10}=2.19\pm0.59$, and carried through it gives $E_a=0.32$ to 0.71 eV and slopes of 13.3 to 28.9, so that interval's ratio runs 8.9 to 19.3 rather than sitting at 14.8; the 4.53 for 27 to 14 °C is quoted without an uncertainty. Taking every interval and that spread together the ratio runs 9 to 30: an order of magnitude or more in each one, but not the uniform 15 to 30 the central values alone suggest. A $Q_{10}$ reported over an interval fixes $E_a/k_B=\ln Q_{10}\ T_\text{low}T_\text{high}/10$ from its endpoints. Every decoherence slope here is the slope of an energy of order $k_BT$ itself, 0.027 eV; these are the energies of bond rearrangement.
- **[S]** A conscious system needs to be integrated but also partly independent of its surroundings; stronger coupling to the outside first lowers independence (toy 8.4: autonomy 1.00 to 0.79).
- **[S]** Which subsystem counts as "the observer" depends on how one factorises the total Hilbert space. Natural splits minimise the interaction between parts (toy 8.5: the natural split has a cross-coupling of 0.05 against a random median of 0.78).

### Predictions and falsifiers

- **[E]** Any claimed quantum effect relevant to consciousness must show coherence times near neural timescales in warm tissue. Measuring such times directly would refute the objection. **Sized here:** the gap is this section's own central figure and the falsifier had not stated it. Tegmark's $10^{-13}$ to $10^{-20}$ s against 1 to 100 ms of neural dynamics is 10 orders of magnitude at the most favourable reading of both and 19 at the least, so a measurement refutes the objection only if it closes at least 10 (**Derived here**).
- **[C]** Photosynthesis and bird navigation are the two places where quantum effects in warm biology have been claimed to matter (section 12). If either turns out to rely on coherence lasting far longer than a decoherence estimate for its own environment gives, the method behind the estimates needs revising, not only their inputs.
- **[C]** The temperature argument above is falsified by either of two measurements: a decoherence channel in tissue whose coherence time has an effective exponent of 13 or more in temperature, which is the shallowest the measured $Q_{10}$ values allow once the one published uncertainty is carried through, or a demonstration that the step a given quantum proposal needs in order to prepare or read its state has an activation energy well below the 0.3 to 1.1 eV those same values imply on that reading. A proposal can also answer it rather than refute it, by conceding that cooling kills the chemistry that serves the coherent state rather than the coherence; that answer costs it the claim that the quantum step is where consciousness lives, since the temperature data then bear only on the classical machinery.
- **[S]** The perceptronium principles predict that systems lacking any one of them (for example, a highly integrated but memory-less system) are not conscious; this is not yet testable.

### Evidence for

- **Textbook.** **[E]** The decoherence estimates are standard physics and agree with experiment for comparable systems.
- **Replicated.** **[E]** The best-studied claim of long-lived coherence in warm biology shrank when re-measured. Quantum beating in a photosynthetic protein, first reported at 77 K, was read as long-lived electronic coherence (Engel et al. 2007); photon-echo spectra of the same protein at room temperature in water showed electronic coherence decaying in about 60 fs (Duan et al. 2017). That is about the same as the microtubule estimate here and far longer than the neuron one, and it supports the general picture that warm, wet systems lose electronic coherence within femtoseconds to picoseconds.
- **Peer-reviewed.** **[C]** Hagan, Hameroff and Tuszynski (2002) argued for longer times ($10^{-5}$ to $10^{-4}$ s) by changing assumptions about the superposition separation, charge versus dipole sources, the dielectric constant, Debye screening and ordered water; the debate is about inputs, not the physics.

### Criticism

- Tegmark's estimate assumes a memoryless (Markovian) environment. A 2026 single-author preprint argues that a bath with a correlation time $\tau_c$ gives quadratic short-time decay and a decoherence time growing like $\sqrt{\tau_c}$; for neuronal cytoplasm ($\tau_c\sim10^{-14}$ to $10^{-13}$ s) this changes nothing, while for microtubules it depends on a memory time nobody has measured (Dewan 2026, arXiv:2601.07689 [preprint]). Treat as a preprint needing checking.
- **The temperature rule itself is disputed.** Hagan, Hameroff and Tuszynski (2002, abstract read) objected that a coherence time which grows with heat goes against what is seen in real coherent systems, and took it as a sign that Tegmark's formula doesn't fit here. So "cooling shortens this time" holds for his formula alone. The argument from cooling in this section survives, because it allows either direction and needs only that the change is small.
- Defenders of Orch OR argue Tegmark modelled the wrong superposition (a whole soliton rather than electrons or nuclear spins).
- The perceptronium principles are proposals without a derivation of which principles are necessary.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6. This section supplies F4. | none | None. The decoherence estimates are the physics that sections 1 and 3 must answer. |

### In light of the others

**What only this view says.** Hard numbers: brain superpositions decohere in $10^{-13}$ to $10^{-20}$ s, against 1 to 100 ms for neural dynamics, so the brain is classical where it matters. It is also the only section that states the factorization problem: why the world splits into a subject and the rest at all.

**What it shares.** The integration principle with IIT (section 2). The factorization problem is section 3's observer split, and the boundary of section 6's blanket (see "Recurring unexplained structure"). Section 12's protected quantum biology (radical pairs, nuclear spins) is the search for exceptions.

**What the measured cutoffs add.** Section 31 reports four physical quantities with measured cutoffs on consciousness. Temperature is the one that bears directly on this section, because a coherence time has a temperature dependence of its own and it can be compared with the measured one. The comparison runs against the quantum sections twice over: the exponents differ by roughly an order of magnitude or more, 9 to 30 once the one published $Q_{10}$ uncertainty is carried through, and the sign of the decoherence effect depends on which channel dominates, so a quantum proposal cannot say which way cooling should push it without first naming its channel and that channel's exponent. Asking for that number is a concrete demand this section can make of sections 1, 3 and 12. The brain's energy budget makes the same case from the other side. From the measured oxygen cost of a spike, one spike with its synaptic consequences is about $2\times10^{10}$ times $k_BT$ (section 19, toy 19.4), so the signals this section argues are classical are not merely above thermal noise but ten orders of magnitude above it. A proposal that puts the work in a quantum degree of freedom is therefore asking the brain to read something $10^{10}$ times fainter than what it is built to carry, which is a second, independent reason the read-out step is the hard part.

**Where it conflicts.** Section 1: the main objection to Orch OR, disputed by Hagan, Hameroff and Tuszynski's longer estimates. Section 3: decoherence removes the need for a conscious collapse. Section 12: Fisher's nuclear spins could escape the estimate, and Player and Hore's bound shows the question is still open.

**Added in version 1.10.0.** Section 56 notes the one way out that has a number on it. A state behind an energy gap lives longer as it is cooled, the reverse of the $T^{3/2}$ rule above, and a gap of 1.09 eV would give 25 ms at body heat. No tissue is known to have one.

### Toys

<!-- TOYS 08 -->
