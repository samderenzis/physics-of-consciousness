## 19. Biology meets cosmology: the same thing in different physics, or only a likeness?

**Status: mixed, and labelled line by line.** The network measures, criticality tests, renormalisation, thermodynamic bounds and computing limits are **Established** methods. The cosmic web and brain data come from published work. Whether any parallel reflects one mechanism at two scales is **Contested** or **Speculative**, and the verdicts in the table below are the analysis of this study.

### Plain summary

Pictures of the cosmic web and of a slice of brain tissue look strikingly alike: bright knots joined by thin filaments around dark gaps. The idea this section examines is stronger than "they look alike": that the processes behind mind and behind cosmic structure may be one thing appearing in different physics, or that one is part of the other.

Physics has one precise meaning for "the same thing in different physics": **universality**. A boiling liquid near its critical point and a magnet near its Curie point have completely different atoms and forces, yet share the same exponents, because both flow to the same fixed point under coarse-graining. That gives a clear standard. A parallel between brain and cosmos is a **shared mechanism** if it holds for the same reason at both scales and predicts the same numbers that were not tuned to agree. It is a **surface likeness** if it appears in any system built the same way, or if the numbers only agree after choices were made.

Measured against that standard, eight parallels come out like this. Two are real shared mechanisms, but general ones: both brains and cosmic structures are **dissipative structures** that persist by passing energy through, and **observation selection** (the anthropic principle) really does tie the existence of observers to the constants of cosmology. One is a genuine Darwinian mechanism proposed for cosmology (Smolin's selection among universes), untested in its consciousness version. The rest, including the cosmic web picture, are mostly surface likenesses or shared mathematics, and one hard number counts against a cosmic mind of the brain's kind: a brain integrates its parts about $10^{10}$ times in a lifetime, while a light signal can cross a cosmic filament only about 1,400 times at most in the age of the universe.

### The standard: shared mechanism or surface likeness

A parallel passes as a shared mechanism only if all four hold:

1. **[P]** **Same cause.** The pattern arises from the same kind of dynamics at both scales (for example, both are branching processes tuned to a critical point), not merely the same shape.
2. **[P]** **Right null.** It beats the null model that any system built the same way would meet. For networks made from nearby points, the null is a random geometric graph, not a random graph with no geometry.
3. **[P]** **Untuned numbers.** Exponents or ratios agree without being chosen to agree.
4. **[P]** **A new prediction.** The mechanism says something at one scale that was first found at the other.

### Core formulas

| Parallel | Formula | Toy |
|---|---|---|
| Network statistics | $\langle k\rangle$, $C=\dfrac{\text{triangles at }i}{k_i(k_i-1)/2}$, $C_{\rm ER}=\langle k\rangle/n$ | 19.1 |
| Criticality | $P(S)\propto S^{-\tau},\ P(T)\propto T^{-\alpha},\ \langle S\rangle(T)\propto T^{\gamma},\ \gamma=\dfrac{\alpha-1}{\tau-1}$ | 19.2 |
| Renormalisation | $\mathrm{Var}\Big(\sum_{i\in K}x_i\Big)\propto K^{\tilde\alpha}$, $\ 1\le\tilde\alpha\le2$ | 19.3 |
| Dissipation | $\Phi_m=P/m$; $\ \ln\dfrac{\pi(\mathrm{I}\to\mathrm{II})}{\pi(\mathrm{II}\to\mathrm{I})}\le\beta_{\rm th}\langle Q\rangle+\Delta s_{\rm int}$ | 19.4 |
| Computing limits | $\dot N_{\rm ops}\le\dfrac{2E}{\pi\hbar}$, $\ E_{\rm erase}\ge k_BT\ln2$ | 19.5 |
| Cosmic selection | offspring universes $\propto N_{\rm BH}(\text{constants})$ | 19.5 |
| Horizons and blankets | $S_{\rm dS}=\dfrac{\pi c^5}{G\hbar H^2}$; Markov blanket: $\mu\perp\eta\mid b$ | text |

**The symbols, in plain words.** $\langle k\rangle$ is the average number of links a node has and $C$ the fraction of a node's neighbours that are themselves linked; $\tau$ and $\alpha$ are the slopes of avalanche size and duration, with $\gamma$ the slope relating one to the other; $\tilde\alpha$ is how the variance of a block of $K$ pooled units grows with $K$; $\Phi_m$ is power per unit mass; $\dot N_{\rm ops}$ is operations a second and $E$ the energy available to them; $\beta_{\rm th}=1/k_BT$ is the inverse temperature, in J$^{-1}$, against $\langle Q\rangle$ the average heat in J, and it carries the subscript because section 16 writes $\beta$ for a thermal time, $\hbar/k_BT_H$, measured in seconds.

### The eight parallels, one by one

The verdict on each parallel is in the [summary of verdicts](#summary-of-verdicts) that follows; the evidence for each is here.

<details>
<summary>The eight parallels, with sources and toy results (about 1,500 words)</summary>

**1. The cosmic web and neuronal networks.** Vazza & Feletti (2020) compared slices of human cerebellum and cortex (stained for neurofilaments) with slices of a cosmological simulation. The human brain has about $8.6\times10^{10}$ neurons; the observable universe holds an estimated $2.6\times10^{12}$ galaxies, of which up to about $5\times10^{10}$ are as massive as the Milky Way or more. The density power spectra of cerebellum and dark matter agree over nearly two decades of scale (about 0.01 to 1.6 mm against 1 to 100 Mpc). Graphs built by linking nearby density peaks have mean degree about 1.9 to 3.7 (cerebellum), 4.6 to 5.4 (cortex) and 3.8 to 4.1 (cosmic web), and clustering coefficients peaking at 0.1 to 0.4, far above a random graph. They estimate the memory capacity of both at a few petabytes. The authors list their own caveats: one linking length, small samples, and the fact that proximity graphs miss the brain's long-range connections.

Toy 19.1 repeats the construction on a Zel'dovich cosmic web, a model tissue slice (cell bodies that cannot overlap, gathered in loose columns) and plain random points. With the same linking length, all three give clustering of 0.50 to 0.58, against 0.019 for a random graph with no geometry. So most of the "far above random" result comes from linking nearby points at all. The cosmic and neural sets differ from random points mainly in how clumped they are, which many processes produce. And what a network does depends on its traffic, not its shape: toy 19.5 finds that a signal at light speed crosses a 10 Mpc filament about 423 times in the age of the universe at the filament's present size, or about 1,400 times when its smaller past is counted, and at the speed galaxies actually move, less than once, while a brain runs about $2.5\times10^{10}$ brain-wide cycles in 80 years. **Verdict: a surface likeness of shape, with no shared dynamics.**

**2. Criticality and scale-free dynamics.** Cortical activity comes in "avalanches" whose sizes and durations follow power laws close to $\tau=3/2$ and $\alpha=2$ (Beggs & Plenz 2003), the values of a critical branching process, and the brain seems to tune itself near that point. Cosmic structure also shows power laws: galaxy pairs are correlated as $\xi(r)\propto r^{-1.8}$ over a wide range, and the primordial fluctuations are nearly scale-invariant, $n_s\approx0.965$ (Planck 2018). But the causes differ. Newtonian gravity has no built-in length, so clustering it drives is scale-free without any tuning, and inflation's near scale invariance comes from a slowly rolling field. Toy 19.2 shows why a power law alone proves little: only a critical branching process gives $\tau=1.50$, $\alpha=1.93$ and $\gamma=1.93$ together (theory 1.5, 2, 2); a mixture of sub-critical processes gives heavy tails too ($\tau=2.12$, $\alpha=2.99$) that roughly obey the scaling relation, but with exponents that belong to no critical class. Even in the brain, power laws can arise without criticality (Touboul & Destexhe 2017). The exponents themselves are harder to pin down than the pair quoted above. Fontenele et al. (2019) found that cortical avalanche exponents change with the state of the cortex, fall on a line rather than at one point when results from different setups are put together, and indicate a universality class other than mean-field directed percolation. Carvalho et al. (2020) then reproduced that spread inside the mean-field class by doing to a simulation what an experiment does to a brain: observing a small fraction of the units and choosing a time bin. Toy 19.2 repeats that step. The same exactly critical process, seen through 1 % of its units, fits to $\tau=1.86$ and $\alpha=2.11$ where the full view gives 1.49 and 1.72, a drift of about 0.4 in each, and a bin wider than the gaps between events merges the whole record into a single avalanche (**Recomputed here**). A measured exponent is therefore a property of the brain and of the array together, and what survives that is how the exponents move as the observed fraction and the bin width are varied, not any one triple of numbers. **Verdict: shared vocabulary, different mechanisms. A shared mechanism would predict cosmic cascades in time with the brain's exponents; nothing of that kind has been measured.**

**3. Renormalisation and universality.** The same coarse-graining procedure can be run on neurons and on galaxies. Meshulam et al. (2019) found that coarse-grained hippocampal activity scales with a non-trivial exponent, a sign of scale invariance in a real brain; large-scale structure is analysed with an effective field theory that is itself a renormalisation of small-scale physics (Carrasco, Hertzberg & Senatore 2012). Toy 19.3 runs one procedure on three inputs: a neural population with the $1/n$ covariance spectrum reported in visual cortex (Stringer et al. 2019) gives $\tilde\alpha=1.23$, counts in cells of a Zel'dovich web give 1.45, and independent noise gives 1.03. The cosmic value moves from 1.27 to 1.53 as the assumed initial spectrum changes from $k^{-1}$ to $k^{-3}$, so a match can be made by choice. **Verdict: shared mathematics, the right language for the question, and no evidence yet of a shared fixed point. This is the most precise test available: compute exponents from untuned data at both scales and see whether they fall in one universality class.**

**4. Dissipative structures.** Prigogine showed that ordered structures can arise and persist far from equilibrium by dissipating energy, and England (2013) bounded how irreversibly a driven system can build structure by the heat it sheds. Galaxies, stars, weather, cells and brains are all dissipative structures in this sense. Chaisson's free-energy rate density, power per unit mass, rises along the sequence (toy 19.4): 0.8 erg s$^{-1}$ g$^{-1}$ for the Milky Way's stars, 1.9 for the Sun, about 75 for Earth's climate and 900 for plants (Chaisson's values), $1.4\times10^4$ for a resting human body and $1.5\times10^5$ for a human brain, the densest energy flow in the list. In total the Sun sheds $10^{25}$ times more than a brain, so if consciousness tracked energy flow it would have to be the density, not the total. Within one brain, conscious level does follow metabolic rate across most states (awake, dreaming, deep sleep, anaesthesia, vegetative state), but a generalised seizure uses more energy than waking and brings no experience. A single metabolic threshold sorts 86 % of the states in the toy. **Verdict: a real shared mechanism, but a general one. Every complex structure is dissipative; dissipation is necessary for a brain to be conscious and not sufficient.**

**How far the brain sits above the thermodynamic floor.** The same budget answers a question that recurs through this study: whether a brain is anywhere near a physical limit on handling information. Attwell and Laughlin (2001) measured that one extra action potential per cortical neuron per second raises oxygen consumption by 145 mL O$_2$ per 100 g of grey matter per hour. Oxidising glucose yields about 478 kJ per mole of O$_2$, so one spike with its synaptic consequences costs $8.6\times10^{-11}$ to $1.7\times10^{-10}$ J, for $10^8$ down to $5\times10^7$ neurons per gram. Landauer's quantum at body temperature is $k_BT\ln2=2.97\times10^{-21}$ J, or 0.0185 eV. One spike is therefore $3\times10^{10}$ to $6\times10^{10}$ times the cost of erasing one bit, and $2\times10^{10}$ times $k_BT$, so thermal noise cannot flip it (toy 19.4, **Derived here**). The brain's 20 W would pay for $7\times10^{21}$ bit erasures a second at the floor and buys about $10^{11}$ spikes a second instead. The floor is real and it is nowhere near binding. That leaves the uses of the bound in sections 13, 19 and 22 untouched, because those say only that a record costs something, and it rules out the separate claim that a brain is a thermodynamically or quantum-limited computer, which it is not by ten orders of magnitude.

**5. The free energy principle and horizons.** Friston's free energy principle (section 6) describes any system separated from its surroundings by a Markov blanket: internal states $\mu$ are independent of external states $\eta$ given the blanket $b$, and the system behaves as if it minimised variational free energy. Fields, Friston, Glazebrook & Levin (2022, arXiv:2112.15242) showed that a generic quantum system interacting with its environment through a holographic screen satisfies a version of this principle, which links the blanket to the same kind of boundary that holography and black hole physics use (sections 16 and 18). Cosmology has its own boundary: a universe dominated by dark energy has an event horizon with entropy $S_{\rm dS}=\pi c^5/(G\hbar H^2)$, about $10^{122}$ (Gibbons & Hawking 1977). But a blanket in Friston's sense has **sensory states** through which the outside reaches in, and this horizon works one way only: light and matter can cross it going out, and nothing from beyond it ever gets back. **Verdict: a formal analogy with a real paper behind it. A shared mechanism would predict that the cosmic horizon has sensory states and does inference; it has neither in the usual cosmology.** What does survive the comparison is narrower than a blanket: a horizon and a point of view both have an edge that depends on where the viewer stands and that cannot be noticed from inside (section 49).

**6. Cosmological natural selection.** Smolin (1992) proposed that each black hole gives birth to a new universe with slightly changed constants, so that universes making many black holes come to dominate, as organisms leaving many offspring do. It is the one parallel here that is literally the same mechanism, Darwinian selection, running on different physics. Toy 19.5 evolves a population of universes on a two-constant landscape: the mean number of black holes per universe rises from 17 to 33, and at the fittest universe every one of 36 small changes to its constants lowers the count. That is Smolin's prediction for our universe. His specific consequence, that neutron stars should not exceed about 1.6 solar masses, is in tension with pulsars of about two solar masses (Demorest et al. 2010; Antoniadis et al. 2013). Brown, Lee & Rho (2008), who supported the bound through kaon condensation, wrote that a neutron star near two solar masses would seriously challenge it, and such stars have since been found. Extensions that give life or intelligence a role in making universes (Gardner's "selfish biocosm", Vidal) are **Speculative** and untested. **Verdict: a real mechanism at both scales, whose cosmological form is testable and under strain. On its own it says nothing about consciousness.**

**7. Information capacity.** Lloyd (2002) bounded what the universe could have computed: at most about $10^{120}$ operations since the Big Bang on about $10^{90}$ bits. Toy 19.5 recomputes these as $1.9\times10^{121}$ operations (Margolus–Levitin on the energy within $ct$) and $3.9\times10^{88}$ bits of radiation entropy. A brain's limits are $7.3\times10^{50}$ operations per second (Margolus–Levitin on its rest energy) and $6.7\times10^{21}$ bit erasures per second (Landauer at 20 W and body temperature); it actually runs about $2.4\times10^{15}$ synaptic events per second, each costing about $3\times10^6$ times the Landauer minimum. **Verdict: no shared mechanism, but a useful comparison.** Capacity is not integration: what a network can bind into one state is limited by how often its parts can exchange signals, and that is where the cosmos falls far short of a brain (parallel 1). The same bound does bite somewhere else in this study, and hard. Section 2's integrated information has to be searched over subsets and bipartitions, which costs $3^n/2-2^n+1/2$ pairs, so Lloyd's $10^{120}$ operations buy an exact value for 252 nodes at best, and 151 if a repertoire is charged per partition, against $8.6\times10^{10}$ neurons (toy 2.3, **Derived here**). Used on the brain's own energy budget the bound shows only that the brain is nowhere near any physical limit; used on a proposed measure of the brain it rules the measure out.

**8. Observers and the constants: the anthropic principle.** The existence of observers constrains which cosmological parameters can be observed (Carter 1974). Weinberg (1987) used this to set an anthropic upper bound on the cosmological constant, a decade before a small positive value was measured. This is a real and productive intersection of the biology of observers with cosmology, and it needs no new physics: it is a selection effect, like the post-selection in section 18. **Verdict: a real shared mechanism of a logical kind. It ties observers to the cosmos without making either part of the other.**

</details>

### Summary of verdicts

| Parallel | What is alike | Same mechanism? | What a shared mechanism would predict | Test | Status |
|---|---|---|---|---|---|
| Cosmic web and neurons | knots, filaments, degree, clustering | no, shape only | similar traffic and integration | compare against random geometric nulls; compare signal crossings | **[C]** |
| Criticality | power laws | no | brain-like cascade exponents in cosmic dynamics | all three exponents plus scaling relation from time series | **[S]** |
| Renormalisation | scale invariance | unknown | one universality class | exponents from untuned data at both scales | **[S]** |
| Dissipative structures | order from energy flow | **yes, general** | conscious level tracks energy flow density | seizure and other dissociations (already fails as sufficient) | **[E]** |
| FEP and horizons | a boundary that hides the inside | analogy | sensory states at the horizon | none possible in standard cosmology | **[P]** |
| Cosmic selection | Darwinian selection | **yes, proposed** | constants at a local peak of black-hole production | maximum neutron star mass; perturbing constants | **[S]** |
| Information capacity | huge bit budgets | no | comparable integration rates | signal crossings per lifetime | **[P]** |
| Anthropic selection | observers constrain constants | **yes, logical** | constants compatible with observers | already confirmed for the cosmological constant | **[C]** |

### Extrapolated properties: what it would mean for consciousness

- **[P]** **Is the cosmos a mind like a brain?** On any view where consciousness depends on causal integration (IIT, section 2; global workspace, section 5), integration needs repeated two-way exchange between parts. The cosmic web has had about 423 light-speed exchanges across a single filament in 13.8 billion years at today's size, and about 1,400 counted in comoving units, since the filament was smaller in the past, and accelerating expansion is now cutting regions off from each other for good. A cosmic subject of the brain's kind would have had at most about 1,400 "moments" and is losing its parts. That does not refute cosmopsychism (sections 7 and 9), but it means a cosmic mind cannot be built from the cosmic web's physical integration the way a brain's experience is built from neural integration. If it exists, its unity has to come from somewhere else, for example from the fundamental level idealism posits.
- **[P]** **Is the brain a part of the cosmos in a special way?** Yes in two general senses: it is among the densest dissipative structures known (parallel 4), and its existence as an observer selects which cosmos can be seen (parallel 8). Neither makes the brain a miniature of the universe.
- **[P]** **Where a deeper link could still be found.** The renormalisation test (parallel 3) is the one place where "the same thing in different physics" can be made exact. If neural activity and cosmic structure turned out to share a fixed point from untuned data, that would be a genuine discovery about both.

### Predictions and falsifiers

- **[P]** **Shared universality:** exponents from neural recordings and from survey data fall in one class without tuning. The "differ by more than their errors" form is priced in toy 19.2 and does not survive it: at 80,000 avalanches the error on $\tau$ is 0.002, while seeing 1 % of one and the same critical process through an array moves $\tau$ from 1.49 to 1.86, which is 118 times that error, and 1.86 sits nearer the sub-critical value of 1.94 than the critical 1.50. So two electrodes on one critical brain would fail this falsifier, and the states it is meant to tell apart are 0.32 to 0.61 apart in $\tau$, so the array's own shift of 0.38 covers the closest of them and falls just short of the next. An equivalence form needs a margin wider than the array's own effect, and the narrowest such margin, 0.40, costs 47 avalanches an arm and admits the super-critical state outright. An array's shift can also add to a state's or cancel it. More data cannot rescue either form, because what has to be beaten is the coverage of the electrode rather than the sampling error. What survives is the narrower claim: with coverage and bin width held fixed and swept the same way in both datasets, the exponents should move together, and are falsified if they move apart.
- **[S]** **Cosmic criticality:** cascades in time with $\tau=3/2$, $\alpha=2$, $\gamma=2$ in some cosmic process where any part can set off any other (merger trees), or $\tau=1.27$ and $\alpha=1.45$ in one that spreads to neighbours across a flat disc (bursts of star formation), since the same rule gives different exponents in two dimensions (toy 50.4). Which pair applies has to be fixed beforehand. Falsified by exponents that match neither or a broken relation.
- **[P]** **Consciousness as dissipation density:** conscious level tracks energy flow density in all states. Already falsified as a sufficient condition by generalised seizures.
- **[S]** **Cosmological natural selection:** every small change of a fundamental constant lowers black hole production; no neutron star much above about 1.6 solar masses. Under strain from two-solar-mass pulsars.
- **[P]** **Cosmic web as mind:** brain-like integration rates. Falsified by signal crossing counts (toy 19.5).
- **[P]** **The exponents must behave under observation.** If cortical power laws come from critical branching, refitting the same recording with fewer channels and wider bins should move the exponents the way subsampling moves them in toy 19.2, while the scaling relation keeps holding at each setting, since according to PubMed it is a relation between the exponents rather than any single exponent that fixes a universality class (Rybarsch & Bornholdt 2014, [10.1371/journal.pone.0093090](https://doi.org/10.1371/journal.pone.0093090), abstract read). Falsified if the fitted exponents stay flat as the observed fraction is cut, which would point to a heavy tail with no critical cascade behind it. The data for this test already exist in every published array recording.

### Evidence for

- **Peer-reviewed.** **[C]** Quantitative agreement in density spectra and network statistics between cerebellum and the cosmic web over nearly two decades of scale (Vazza & Feletti 2020).
- **Replicated.** **[E]** Scale invariance shows up in both: neuronal avalanches and coarse-grained hippocampal activity in brains, and near scale-invariant primordial fluctuations and power-law clustering in cosmology.
- **Peer-reviewed.** **[E]** Cortical avalanche exponents are not one fixed pair. Fontenele et al. (2019) report that they shift with cortical state, that results from different setups fall on a line, and that they point away from mean-field directed percolation.
- **Peer-reviewed.** **[C]** Much of that spread can come from the measurement rather than the brain. Carvalho et al. (2020) reproduce the experimental relation from subsampling and bin width inside the mean-field class, and toy 19.2 recomputes the same drift here, about 0.4 in each exponent at 1 % observation (**Recomputed here**). This cuts against reading any single published exponent as a measured property of cortex.
- **Textbook.** **[E]** Thermodynamics gives a real common frame: both are far-from-equilibrium dissipative structures, and Chaisson's energy-flow ladder runs from galaxies to brains.
- **Derived here.** **[E]** The brain's own energy budget puts a number on how classical its signalling is: from Attwell and Laughlin's (2001) measured oxygen cost, one spike with its synaptic consequences is about $10^{10}$ times $k_BT$ and about $10^{10}$ times Landauer's quantum (toy 19.4, **Derived here**). Nothing in a brain runs near a thermodynamic limit. The same budget bites the other way as a limit on how much of the brain can work at once: according to PubMed, Lennie (2003) concludes from the cost of a single spike that the number of neurons substantially active at any moment is small, possibly under 1 per cent ([10.1016/s0960-9822(03)00135-0](https://doi.org/10.1016/s0960-9822(03)00135-0), abstract read). So a theory that needs most of the cortex participating in one state has an energy problem before it has a physics problem.
- **Peer-reviewed.** **[C]** The anthropic upper bound on the cosmological constant shows that observer-cosmos links can be productive.

### Criticism

- Similar spectra can come from structures with different phases, and the cosmic web comparison was exploratory, with one linking length and a few slices (the authors' own caveats).
- Power laws are cheap: many mechanisms produce them (toy 19.2; Touboul & Destexhe 2017).
- Shared mathematics (renormalisation, information theory, free energy) is shared because the mathematics is general, which is not evidence of a shared mechanism.
- The traffic problem: cosmic structure cannot exchange signals often enough to integrate in the way brains do (toy 19.5).
- Cosmological natural selection rests on an unknown quantum-gravity bounce and has a prediction under strain.

### Constraint ledger

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6. Universality and coarse-graining are established physics. | none | None. The section separates shared mechanisms from surface likenesses without new physics. |

### In light of the others

**What only this view says.** A strict standard for "the same thing in different physics" (universality) and a verdict on eight brain-cosmos parallels: two real but general shared mechanisms (dissipation and observer selection), one proposed Darwinian one (Smolin), and a traffic count against a cosmic mind of the brain's kind.

**What it shares.** Parallel 5 stretches section 6's free energy principle to cosmological boundaries, and the missing sensory states are the sticking point. Cosmopsychism and idealism (sections 7 and 9) are the views that most need a mind-cosmos link; this section finds it cannot be the cosmic web's own integration. Smolin's selection runs on the black holes of section 16. Horizons, holographic screens and post-selection appear in both this section and section 18, and the anthropic principle is the same logic as the post-selection warning there. Criticality here is one face of the recurring threshold in the synthesis.

**Where it conflicts.** Section 7's and section 9's cosmic mind, if it is meant to be built like a brain. Section 21's multiverse reading leans on inflation and the landscape that this section's anthropic parallel uses, but it adds a receiver this section finds no trace of.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_cosmic_web_vs_neural_graph.py`](../toys/19_biology_meets_cosmology/01_cosmic_web_vs_neural_graph.py) | the cosmic web and a neural tissue slice as graphs, with the right null. |
| 2 | [`02_criticality_test.py`](../toys/19_biology_meets_cosmology/02_criticality_test.py) | is it critical, or only a power law? The same test at any scale. |
| 3 | [`03_coarse_graining_both_scales.py`](../toys/19_biology_meets_cosmology/03_coarse_graining_both_scales.py) | one renormalisation procedure, run on a neural population and on the cosmic web. |
| 4 | [`04_dissipation_ladder.py`](../toys/19_biology_meets_cosmology/04_dissipation_ladder.py) | energy flow through stars, galaxies, bodies and brains, against conscious level. |
| 5 | [`05_capacity_and_cosmic_selection.py`](../toys/19_biology_meets_cosmology/05_capacity_and_cosmic_selection.py) | how much a brain and a universe can compute, and selection among universes. |

<details>
<summary><b>Level 1: <code>01_cosmic_web_vs_neural_graph.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - the cosmic web and a neural tissue slice as graphs, with the right null.
Status: [Established] (labels as in the README's label table).

ESTABLISHED METHODS, applied to the comparison of Vazza & Feletti (2020,
Frontiers in Physics 8, 525731). They built graphs from density peaks in
slices of cerebellum and cortex and of a cosmological simulation, linked
peaks closer than a fixed length, and found similar mean degree
(cerebellum 1.9-3.7, cortex 4.6-5.4, cosmic web 3.8-4.1) and clustering
(peaks at C = 0.1-0.4), far above a non-spatial random (Erdos-Renyi) graph.

This toy repeats the construction on three 2D point sets:
  * a cosmic web from the Zel'dovich approximation, x = q - D grad(phi),
    with a Gaussian random potential (nodes = density peaks);
  * a "neural slice": cell bodies placed with a hard-core exclusion
    (somata cannot overlap) and gathered in loose columns;
  * a spatial null: Poisson points (a random geometric graph);
and compares each with the non-spatial Erdos-Renyi null of the same mean
degree. The point: most of the shared statistics come from building a
graph out of nearby points, which any spatial point set does; the right
null for "same mechanism" is the random geometric graph, not Erdos-Renyi.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402


def zeldovich(g, n=128, slope=-2.0, kcut=20.0, D=1.0):
    """2D Zel'dovich displacement of a particle grid; returns particle positions in [0,1)^2."""
    k = np.fft.fftfreq(n, d=1.0 / n)
    kx, ky = np.meshgrid(k, k, indexing="ij")
    k2 = kx ** 2 + ky ** 2
    k2[0, 0] = 1.0
    amp = np.sqrt(k2 ** (slope / 2) * np.exp(-k2 / kcut ** 2))
    amp[0, 0] = 0.0
    delta = np.fft.ifft2(amp * (g.normal(size=(n, n)) + 1j * g.normal(size=(n, n)))).real
    delta /= delta.std()
    dk = np.fft.fft2(delta)
    phik = -dk / (4 * np.pi ** 2 * k2)                  # laplacian(phi) = delta (box units)
    psx = np.fft.ifft2(-1j * 2 * np.pi * kx * phik).real
    psy = np.fft.ifft2(-1j * 2 * np.pi * ky * phik).real
    q = (np.indices((n, n)) + 0.5) / n
    scale = D / (np.std(np.hypot(psx, psy)) * n)        # rms displacement D grid cells
    x = (q[0] - scale * psx) % 1.0
    y = (q[1] - scale * psy) % 1.0
    return np.c_[x.ravel(), y.ravel()]


def density(pts, m=128, smooth=1.0):
    H, _, _ = np.histogram2d(pts[:, 0], pts[:, 1], bins=m, range=[[0, 1], [0, 1]])
    if smooth:
        k = np.fft.fftfreq(m)
        kx, ky = np.meshgrid(k, k, indexing="ij")
        H = np.fft.ifft2(np.fft.fft2(H) * np.exp(-0.5 * (kx ** 2 + ky ** 2) * (2 * np.pi * smooth) ** 2)).real
    return H


def peaks(H, thresh):
    m = H.shape[0]
    nb = [np.roll(np.roll(H, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0)]
    is_pk = (H > np.max(nb, axis=0)) & (H > thresh)
    ii, jj = np.nonzero(is_pk)
    return (np.c_[ii, jj] + 0.5) / m


def neural_slice(g, n_target):
    """Somata in loose columns with hard-core exclusion."""
    centres = g.random((max(4, n_target // 25), 2))
    pts = []
    rmin = 0.35 / np.sqrt(n_target)
    tries = 0
    while len(pts) < n_target and tries < 200 * n_target:
        tries += 1
        c = centres[g.integers(len(centres))] if g.random() < 0.7 else g.random(2)
        p = (c + g.normal(0, 0.06, 2)) % 1.0
        if pts:
            d = np.abs(np.array(pts) - p)
            d = np.minimum(d, 1 - d)
            if np.min(np.hypot(d[:, 0], d[:, 1])) < rmin:
                continue
        pts.append(p)
    return np.array(pts)


def adjacency(pts, ell):
    d = np.abs(pts[:, None, :] - pts[None, :, :])
    d = np.minimum(d, 1 - d)                             # periodic box
    r = np.hypot(d[..., 0], d[..., 1])
    A = (r < ell) & ~np.eye(len(pts), dtype=bool)
    return A.astype(float)


def stats(A):
    k = A.sum(1)
    tri = np.einsum("ij,jk,ki->i", A, A, A) / 2
    pairs = k * (k - 1) / 2
    C = np.mean(np.where(pairs > 0, tri / np.maximum(pairs, 1), 0.0))
    n = len(A)
    nbrs = [np.nonzero(A[i])[0] for i in range(n)]
    lens = []
    for s in range(0, n, max(1, n // 60)):
        dist = -np.ones(n, int)
        dist[s] = 0
        front = [s]
        while front:
            nxt = []
            for u in front:
                for v in nbrs[u]:
                    if dist[v] < 0:
                        dist[v] = dist[u] + 1
                        nxt.append(v)
            front = nxt
        lens.extend(dist[dist > 0])
    giant = len(lens) / (len(range(0, n, max(1, n // 60))) * (n - 1))
    return k.mean(), k.std(), C, (np.mean(lens) if lens else np.nan), giant


def spectrum_slope(pts, m=128):
    H = density(pts, m, smooth=0)
    H = H / H.mean() - 1
    P = np.abs(np.fft.fft2(H)) ** 2
    k = np.fft.fftfreq(m, d=1.0 / m)
    kk = np.hypot(*np.meshgrid(k, k, indexing="ij")).ravel()
    bins = np.logspace(0.3, 1.5, 9)
    idx = np.digitize(kk, bins)
    Pk = np.array([P.ravel()[idx == i].mean() for i in range(1, len(bins))])
    kc = np.sqrt(bins[1:] * bins[:-1])
    return np.polyfit(np.log(kc), np.log(Pk), 1)[0], kc, Pk


def build(quick=False, seed=19):
    g = rng(seed)
    web = zeldovich(g, n=96 if quick else 160, D=1.6)
    H = density(web, 128, smooth=1.0)
    nodes_web = peaks(H, np.percentile(H, 75))
    n = len(nodes_web)
    sets = {"cosmic web (Zel'dovich peaks)": nodes_web,
            "neural slice (somata, columns)": neural_slice(g, n),
            "spatial null (Poisson points)": g.random((n, 2))}
    return sets, web


def main(quick=False):
    sets, web = build(quick)
    n = len(next(iter(sets.values())))
    ell = 1.25 / np.sqrt(n)                              # linking length: 1.25 mean spacings
    print(f"{n} nodes per set; linking length {ell:.4f} box = 1.25 mean spacings")
    print(f"{'set':34s} {'<k>':>5s} {'sd(k)':>6s} {'C':>6s} {'path':>6s} {'reach':>6s} {'P(k) slope':>10s}")
    rows = {}
    for name, pts in sets.items():
        kbar, ksd, C, path, reach = stats(adjacency(pts, ell))
        sl = spectrum_slope(pts)[0]
        rows[name] = (kbar, C)
        print(f"{name:34s} {kbar:5.2f} {ksd:6.2f} {C:6.3f} {path:6.2f} {reach:6.1%} {sl:10.2f}")
    kmean = np.mean([r[0] for r in rows.values()])
    print(f"{'Erdos-Renyi, same n and <k>':34s} {kmean:5.2f} {np.sqrt(kmean):6.2f} {kmean / n:6.3f}   (C = <k>/n)")
    print("all three spatial sets sit far above Erdos-Renyi in clustering; the cosmic and neural sets")
    print("differ from the Poisson null mainly through how clumped their points are, which many processes produce")
    fig, ax = plt.subplots(1, 4, figsize=(15, 4))
    ax[0].plot(web[:, 0], web[:, 1], ",", alpha=0.4)
    ax[0].set(title="Zel'dovich cosmic web (particles)", xticks=[], yticks=[])
    for a, (name, pts) in zip(ax[1:], sets.items()):
        A = adjacency(pts, ell)
        i, j = np.nonzero(np.triu(A))
        for u, v in zip(i, j):
            if np.all(np.abs(pts[u] - pts[v]) < 0.5):
                a.plot(*np.c_[pts[u], pts[v]], "k-", lw=0.4)
        a.plot(pts[:, 0], pts[:, 1], ".", ms=3)
        a.set(title=name, xticks=[], yticks=[])
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
```

Output of `python run_toys.py 19/01 -v`:

```text
317 nodes per set; linking length 0.0702 box = 1.25 mean spacings
set                                  <k>  sd(k)      C   path  reach P(k) slope
cosmic web (Zel'dovich peaks)       6.40   2.84  0.572   9.54  86.2%      -0.16
neural slice (somata, columns)      6.43   3.40  0.500   8.64  71.0%      -0.42
spatial null (Poisson points)       4.93   2.31  0.577  12.40  91.7%      -0.07
Erdos-Renyi, same n and <k>         5.92   2.43  0.019   (C = <k>/n)
all three spatial sets sit far above Erdos-Renyi in clustering; the cosmic and neural sets
differ from the Poisson null mainly through how clumped their points are, which many processes produce
```

![the cosmic web and a neural tissue slice as graphs, with the right null](../figures/19_biology_meets_cosmology/01_cosmic_web_vs_neural_graph.png)

*Limits:* Synthetic point sets for both the cosmic web and the tissue; no survey or connectome data.

</details>

<details>
<summary><b>Level 2: <code>02_criticality_test.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - is it critical, or only a power law? The same test at any scale.
Status: [Established] (labels as in the README's label table).

ESTABLISHED STATISTICAL PHYSICS (branching processes; neuronal avalanches,
Beggs & Plenz 2003; crackling-noise scaling, Sethna, Dahmen & Myers 2001).
At the critical point of a branching process (mean offspring m = 1):
    P(S) ~ S^-tau,  tau = 3/2       (avalanche size)
    P(T) ~ T^-alpha, alpha = 2      (avalanche duration)
    <S>(T) ~ T^gamma, gamma = (alpha - 1)/(tau - 1) = 2   (scaling relation)
A power law in sizes alone is weak evidence: mixing many sub-critical
processes with different rates also gives heavy tails, and the scaling
relation can hold roughly away from the critical point too. The test is
all three exponents together: they must take the values of a known
universality class AND obey the relation.
The toy runs avalanches at m = 0.9, 1.0 and 1.1 (capped), and a mixture
of sub-critical processes with m drawn at random, fits tau, alpha and
gamma for each, and checks the scaling relation. The same three numbers
are what a claim that "the cosmos is critical like the brain" would have
to show, from dynamics (cascades in time), not from a static clustering
power law such as the galaxy correlation function xi(r) ~ r^-1.8.

RECOMPUTED HERE (second block). An electrode array sees a small fraction
of the neurons and a chosen time bin, and an avalanche is then defined as
a run of consecutive non-empty bins. The toy takes the exactly critical
process (m = 1), observes each event with probability p, rebins the
record, and refits the three exponents. Nothing about the system changes;
only the observation does. The apparent exponents move away from 3/2 and
2, which is why measured cortical exponents spread over a range and why
Fontenele et al. (2019) read them as a universality class other than
mean-field, while Carvalho et al. (2020) reproduce that spread from
subsampling and bin width inside the mean-field class. A measured
exponent is therefore a joint property of the brain and the electrode,
and only its behaviour as p and the bin width are varied can separate
the two.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402


def avalanches(g, m_values, cap=10 ** 5, tmax=10 ** 4):
    S, T = [], []
    for m in m_values:
        active, size, t = 1, 1, 0
        while active and t < tmax and size < cap:
            active = g.poisson(m * active)
            size += active
            t += 1
        S.append(size)
        T.append(t)
    return np.array(S), np.array(T)


def mle(x, xmin):
    x = x[x >= xmin]
    return 1 + len(x) / np.sum(np.log(x / (xmin - 0.5))), len(x)


def gamma_fit(S, T, tmin=10, tmax=300):
    sel = (T >= tmin) & (T <= tmax)
    ts = np.unique(T[sel])
    means = np.array([S[T == t].mean() for t in ts])
    return np.polyfit(np.log(ts), np.log(means), 1)[0]


def critical_stream(g, n_av, m=1.0, tmax=2000):
    """Concatenate many avalanches of one branching process into a record."""
    out = []
    for _ in range(n_av):
        active, t = 1, 0
        while active and t < tmax:
            out.append(active)
            active = int(g.poisson(m * active))
            t += 1
        out.append(0)
    return np.array(out, dtype=np.int64)


def observed_avalanches(stream, g, p=1.0, binw=1):
    """What an array that sees a fraction p of events, binned at binw, records."""
    obs = g.binomial(stream, p) if p < 1.0 else stream
    if binw > 1:
        k = (len(obs) // binw) * binw
        obs = obs[:k].reshape(-1, binw).sum(axis=1)
    S, T, s, t = [], [], 0, 0
    for v in obs:
        if v:
            s += int(v)
            t += 1
        elif t:
            S.append(s)
            T.append(t)
            s = t = 0
    if t:
        S.append(s)
        T.append(t)
    return np.array(S), np.array(T)


# Section 19's own falsifier says the exponents are falsified if they "differ by more
# than their errors". That phrasing is priced here, and it does not survive the pricing.
Z_STRICT = 2.5758293035489004      # one-sided 0.005
Z_POWER80_TOST = 1.2815515655446004  # 80 % power for an equivalence test, where both
#                                      one-sided tests have to pass


def exponent_error(tau, n):
    """Standard error of the maximum-likelihood exponent: (tau - 1) / sqrt(n)."""
    return (tau - 1.0) / np.sqrt(n)


def avalanches_for_margin(margin, tau=1.5, za=Z_STRICT, zb=Z_POWER80_TOST):
    """Avalanches an arm to call two exponents the same to within a margin.

    Each exponent has standard error (tau - 1) / sqrt(n), so the difference of two
    has (tau - 1) * sqrt(2 / n), and an equivalence test needs the margin to clear
    (za + zb) of those, which gives n = 2 ((tau - 1)(za + zb) / margin)^2.
    """
    if margin <= 0:
        return 0
    return max(2, int(np.ceil(2.0 * (((tau - 1.0) * (za + zb)) / margin) ** 2)))


def falsifier_block(rows, states):
    """What "differ by more than their errors" costs, and why it tests the electrode.

    rows: the array rows, as (seen fraction, avalanches, tau).
    states: the whole-system cases, as (name, tau).
    """
    print("\nwhat this section's own falsifier would do with these numbers")
    for seen, n, tau in rows:
        print(f"    seeing {seen * 100:6.2f} % : {n:6d} avalanches, tau = {tau:.2f},"
              f" its own error +-{exponent_error(tau, n):.4f}")
    full, sub = rows[0], rows[-1]
    shift = abs(sub[2] - full[2])
    spread = np.sqrt(exponent_error(full[2], full[1]) ** 2
                     + exponent_error(sub[2], sub[1]) ** 2)
    print(f"    The array alone moves tau by {shift:.2f} on one and the same critical")
    print(f"    process, which is {shift / spread:.0f} times the error the falsifier")
    print("    compares against. So two electrodes on one critical brain would fail it.")
    print("    Distances between the states the test is meant to tell apart:")
    critical = dict(states)["m = 1.00 (critical)"]
    for name, tau in states:
        if name != "m = 1.00 (critical)":
            print(f"      critical to {name:34s} {abs(tau - critical):.2f}")
    print(f"    The array's own shift of {shift:.2f} is as large as those distances, and"
          f" the")
    print(f"    1 % reading of {sub[2]:.2f} sits nearer the sub-critical value than the")
    print("    critical one. An equivalence test would need a margin wider than the")
    print("    array's effect, and the narrowest such margin is wider than the closest")
    print("    gap between states, though not than the widest:")
    for margin in (0.40, 0.35, 0.10, 0.05):
        print(f"      margin {margin:.2f}: {avalanches_for_margin(margin):>6d} avalanches"
              f" an arm")
    print("    Cheap in trials, useless in meaning. The falsifier cannot be rescued by")
    print("    more data, because the nuisance it has to beat is the coverage of the")
    print("    electrode and not the sampling error. Only the sweep this toy ends on,")
    print("    how the exponents move as p and the bin vary, tests the system itself.")
    return shift, spread, [avalanches_for_margin(m) for m in (0.40, 0.35, 0.10, 0.05)]


def main(quick=False):
    g = rng(1903)
    n = 20000 if quick else 100000
    cases = {"m = 0.90 (sub-critical)": np.full(n, 0.9),
             "m = 1.00 (critical)": np.full(n, 1.0),
             "m = 1.10 (super-critical, capped)": np.full(n, 1.1),
             "mixture, m ~ U(0, 0.98)": g.uniform(0, 0.98, n)}
    print(f"{'case':36s} {'tau':>6s} {'alpha':>6s} {'gamma':>6s} {'(alpha-1)/(tau-1)':>18s}")
    out = {}
    states = []
    for name, ms in cases.items():
        S, T = avalanches(g, ms)
        tau, _ = mle(S, 10)
        alpha, _ = mle(T, 10)
        gam = gamma_fit(S, T)
        out[name] = (S, T)
        states.append((name, tau))
        print(f"{name:36s} {tau:6.2f} {alpha:6.2f} {gam:6.2f} {(alpha - 1) / (tau - 1):18.2f}")
    print("critical theory: tau = 1.50, alpha = 2.00, gamma = 2.00, and the relation holds;")
    print("only m = 1 gives that set; the mixture has heavy tails and roughly obeys the relation, but with")
    print("exponents of no critical class, and the super-critical case breaks the relation")
    n_av = 20000 if quick else 80000
    stream = critical_stream(g, n_av)
    print()
    print("the same m = 1 process, seen through an array (RECOMPUTED HERE):")
    print(f"{'seen fraction p':>15s} {'bin':>4s} {'avalanches':>11s} "
          f"{'tau':>6s} {'alpha':>6s} {'gamma':>6s} {'(alpha-1)/(tau-1)':>18s}")
    views = [(1.0, 1), (0.10, 1), (0.01, 1), (1.0, 4), (0.10, 4), (0.01, 8)]
    drift = {}
    counts = {}
    for p_see, binw in views:
        S, T = observed_avalanches(stream, g, p=p_see, binw=binw)
        if len(S) < 200:
            print(f"{p_see:15.2f} {binw:4d} {len(S):11d}   a bin wider than the gaps "
                  f"merges the record into {len(S)} avalanche(s)")
            continue
        tau, _ = mle(S, 2)
        alpha, _ = mle(T, 2)
        gam = gamma_fit(S, T, tmin=2, tmax=60)
        drift[(p_see, binw)] = (tau, alpha, gam)
        counts[(p_see, binw)] = len(S)
        print(f"{p_see:15.2f} {binw:4d} {len(S):11d} {tau:6.2f} {alpha:6.2f} "
              f"{gam:6.2f} {(alpha - 1) / (tau - 1):18.2f}")
    full = drift[(1.0, 1)]
    worst = max(drift.values(), key=lambda v: abs(v[0] - full[0]))
    print(f"the process is critical in every row; seeing 1 % of it moves tau by "
          f"{abs(worst[0] - full[0]):.2f} and alpha by {abs(worst[1] - full[1]):.2f}")
    print("so an exponent measured on an array is a property of the brain AND the array;")
    print("the test that survives this is how the exponents move as p and the bin are varied")
    rows = [(seen, counts[(seen, 1)], drift[(seen, 1)][0]) for seen in (1.0, 0.10, 0.01)
            if (seen, 1) in drift]
    shift, spread, needs = falsifier_block(rows, states)
    print()
    print(f"[figure] the array moves tau by {shift:.2f}, which is {shift / spread:.0f}"
          f" times the error this section's falsifier compares against,")
    print(f"         and the narrowest margin that still absorbs it, {0.40:.2f}, costs"
          f" {needs[0]} avalanches an arm and admits the closest state")

    fig, ax = plt.subplots(1, 3, figsize=(15, 4))
    for name, (S, T) in out.items():
        bins = np.logspace(0, 5, 30)
        h, e = np.histogram(S, bins=bins, density=True)
        c = np.sqrt(e[1:] * e[:-1])
        ax[0].loglog(c[h > 0], h[h > 0], ".-", label=name)
        sel = (T >= 2) & (T <= 300)
        ts = np.unique(T[sel])
        ax[1].loglog(ts, [S[T == t].mean() for t in ts], ".", label=name)
    s = np.logspace(0.5, 4, 10)
    ax[0].loglog(s, 0.3 * s ** -1.5, "k:", label="S^-3/2")
    ax[0].set(xlabel="avalanche size S", ylabel="P(S)", title="Sizes")
    ax[0].legend(fontsize=7)
    t = np.logspace(0.3, 2.4, 10)
    ax[1].loglog(t, t ** 2, "k:", label="T^2")
    ax[1].set(xlabel="duration T", ylabel="mean size", title="Scaling relation <S>(T)")
    ax[1].legend(fontsize=7)
    labels = [f"p={k[0]:.2f}, bin={k[1]}" for k in drift]
    ax[2].plot([v[0] for v in drift.values()], [v[1] for v in drift.values()], "o")
    for lab, v in zip(labels, drift.values()):
        ax[2].annotate(lab, (v[0], v[1]), fontsize=6,
                       textcoords="offset points", xytext=(4, 3))
    ax[2].plot([1.5], [2.0], "k*", ms=12, label="mean-field 3/2, 2")
    ax[2].set(xlabel="fitted tau (size)", ylabel="fitted alpha (duration)",
              title="Same critical process,\ndifferent observation")
    ax[2].legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
```

Output of `python run_toys.py 19/02 -v`:

```text
case                                    tau  alpha  gamma  (alpha-1)/(tau-1)
m = 0.90 (sub-critical)                1.94   2.95   1.56               2.08
m = 1.00 (critical)                    1.50   1.93   1.93               1.85
m = 1.10 (super-critical, capped)      1.18   1.61   3.96               3.35
mixture, m ~ U(0, 0.98)                2.12   2.99   1.82               1.78
critical theory: tau = 1.50, alpha = 2.00, gamma = 2.00, and the relation holds;
only m = 1 gives that set; the mixture has heavy tails and roughly obeys the relation, but with
exponents of no critical class, and the super-critical case breaks the relation

the same m = 1 process, seen through an array (RECOMPUTED HERE):
seen fraction p  bin  avalanches    tau  alpha  gamma  (alpha-1)/(tau-1)
           1.00    1       80000   1.49   1.72   1.76               1.47
           0.10    1      107038   1.76   1.99   1.38               1.30
           0.01    1      104085   1.86   2.11   1.30               1.29
           1.00    4           1   a bin wider than the gaps merges the record into 1 avalanche(s)
           0.10    4       28324   1.54   1.84   1.77               1.55
           0.01    8       15384   1.64   1.91   1.59               1.42
the process is critical in every row; seeing 1 % of it moves tau by 0.38 and alpha by 0.39
so an exponent measured on an array is a property of the brain AND the array;
the test that survives this is how the exponents move as p and the bin are varied

what this section's own falsifier would do with these numbers
    seeing 100.00 % :  80000 avalanches, tau = 1.49, its own error +-0.0017
    seeing  10.00 % : 107038 avalanches, tau = 1.76, its own error +-0.0023
    seeing   1.00 % : 104085 avalanches, tau = 1.86, its own error +-0.0027
    The array alone moves tau by 0.38 on one and the same critical
    process, which is 118 times the error the falsifier
    compares against. So two electrodes on one critical brain would fail it.
    Distances between the states the test is meant to tell apart:
      critical to m = 0.90 (sub-critical)            0.43
      critical to m = 1.10 (super-critical, capped)  0.32
      critical to mixture, m ~ U(0, 0.98)            0.61
    The array's own shift of 0.38 is as large as those distances, and the
    1 % reading of 1.86 sits nearer the sub-critical value than the
    critical one. An equivalence test would need a margin wider than the
    array's effect, and the narrowest such margin is wider than the closest
    gap between states, though not than the widest:
      margin 0.40:     47 avalanches an arm
      margin 0.35:     61 avalanches an arm
      margin 0.10:    744 avalanches an arm
      margin 0.05:   2976 avalanches an arm
    Cheap in trials, useless in meaning. The falsifier cannot be rescued by
    more data, because the nuisance it has to beat is the coverage of the
    electrode and not the sampling error. Only the sweep this toy ends on,
    how the exponents move as p and the bin vary, tests the system itself.

[figure] the array moves tau by 0.38, which is 118 times the error this section's falsifier compares against,
         and the narrowest margin that still absorbs it, 0.40, costs 47 avalanches an arm and admits the closest state
```

![is it critical, or only a power law? The same test at any scale](../figures/19_biology_meets_cosmology/02_criticality_test.png)

*Limits:* Synthetic data from critical and non-critical models; tests the method, not real systems. The subsampling block observes each event independently with probability p, which is a stand-in for an electrode array and not a model of one: real arrays sample whole neurons and sample them with a spatial bias. The exponents are fitted over a short range (sizes and durations from 2), so even the full view fits to 1.49 and 1.72 rather than the theoretical 1.5 and 2, which is itself part of the point.

</details>

<details>
<summary><b>Level 3: <code>03_coarse_graining_both_scales.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - one renormalisation procedure, run on a neural population and on the cosmic web.
Status: [Established] (labels as in the README's label table).

ESTABLISHED METHOD (real-space coarse-graining of neural activity,
Meshulam, Gauthier, Brody, Tank & Bialek 2019, Phys. Rev. Lett. 123,
178103, arXiv:1812.11904). Repeatedly pair each variable with the one it
is most correlated with and add the pair; after l rounds each new
variable is a sum of K = 2^l originals. For z-scored inputs
    Var(sum of K) ~ K^alpha_tilde,
with alpha_tilde = 1 for independent variables and 2 for perfectly
correlated ones. Meshulam et al. found a non-trivial value (1.4 +/- 0.06
for 1485 cells, arXiv:1812.11904) in mouse hippocampus, a sign of scale invariance.

This is the precise sense in which "the same thing appears in different
physics": a universality class. Systems with different microscopic
physics share exponents when they flow to the same fixed point. The toy
runs the identical procedure on
  * a neural population whose covariance spectrum falls as 1/n (the
    power law reported in mouse visual cortex, Stringer et al. 2019);
  * counts in cells of a Zel'dovich cosmic web, one sample per random
    universe;
  * independent noise (control),
and reports alpha_tilde for each. Equal exponents would be a reason to
look for a shared fixed point; unequal ones say the likeness is not one.
"""
import importlib.util
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "web01", os.path.join(os.path.dirname(os.path.abspath(__file__)), "01_cosmic_web_vs_neural_graph.py"))
web01 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(web01)


def coarse_grain(X, levels):
    """X: variables x samples. Returns list of (K, mean variance of K-sums)."""
    Z = (X - X.mean(1, keepdims=True)) / X.std(1, keepdims=True)
    cur = Z.copy()
    out = [(1, cur.var(1).mean())]
    for lvl in range(1, levels + 1):
        C = np.corrcoef(cur)
        np.fill_diagonal(C, -np.inf)
        free = np.ones(len(cur), bool)
        order = np.dstack(np.unravel_index(np.argsort(-C, axis=None), C.shape))[0]
        new = []
        for i, j in order:
            if i < j and free[i] and free[j]:
                new.append(cur[i] + cur[j])
                free[i] = free[j] = False
                if not free.any():
                    break
        cur = np.array(new)
        out.append((2 ** lvl, cur.var(1).mean()))
    return out


def neural_population(g, N, T):
    lam = 1.0 / np.arange(1, N + 1)                       # covariance eigenvalues ~ 1/n
    Q, _ = np.linalg.qr(g.normal(size=(N, N)))
    Z = g.normal(size=(N, T)) * np.sqrt(lam)[:, None]
    return Q @ Z + 0.3 * g.normal(size=(N, T))


def cosmic_cells(g, cells, T, n=64, slope=-2.0):
    X = np.empty((cells * cells, T))
    for t in range(T):
        pts = web01.zeldovich(g, n=n, slope=slope, D=1.6)
        H, _, _ = np.histogram2d(pts[:, 0], pts[:, 1], bins=cells, range=[[0, 1], [0, 1]])
        X[:, t] = H.ravel()
    return X


def fit(rows, kmax=32):
    K = np.array([r[0] for r in rows])
    V = np.array([r[1] for r in rows])
    sel = (K >= 2) & (K <= kmax)
    return np.polyfit(np.log(K[sel]), np.log(V[sel]), 1)[0]


def main(quick=False):
    g = rng(1931)
    N, T = 256, (1500 if quick else 4000)
    data = {"neural population (1/n spectrum)": neural_population(g, N, T),
            "cosmic web, counts in 16x16 cells": cosmic_cells(g, 16, 600 if quick else 1500),
            "independent noise (control)": g.normal(size=(N, T))}
    levels = 6
    res = {}
    print(f"{'system':36s} " + " ".join(f"K={2 ** l:<3d}" for l in range(levels + 1)) + "  alpha_tilde")
    for name, X in data.items():
        rows = coarse_grain(X, levels)
        a = fit(rows)
        res[name] = (rows, a)
        print(f"{name:36s} " + " ".join(f"{v:5.1f}" for _, v in rows) + f"  {a:9.2f}")
    print("references: 1.00 for independent variables, 2.00 for perfectly correlated ones")
    print("how much the cosmic exponent depends on the assumed initial spectrum P(k) ~ k^n:")
    for sl in (-1.0, -2.0, -3.0):
        a = fit(coarse_grain(cosmic_cells(g, 16, 300 if quick else 800, slope=sl), levels))
        print(f"  n = {sl:+.0f}: alpha_tilde = {a:.2f}")
    print("a match between two exponents is only evidence of a shared fixed point if neither was tuned")
    fig, ax = plt.subplots(figsize=(6, 4.5))
    for name, (rows, a) in res.items():
        ax.loglog([r[0] for r in rows], [r[1] for r in rows], "o-", label=f"{name}: {a:.2f}")
    K = np.array([1, 64])
    ax.loglog(K, K, "k:", lw=1, label="slope 1")
    ax.loglog(K, K ** 2.0, "k--", lw=1, label="slope 2")
    ax.set(xlabel="cluster size K", ylabel="variance of K-sum", title="Same coarse-graining at two scales")
    ax.legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
```

Output of `python run_toys.py 19/03 -v`:

```text
system                               K=1   K=2   K=4   K=8   K=16  K=32  K=64   alpha_tilde
neural population (1/n spectrum)       1.0   2.2   4.8  11.1  26.4  66.6 155.4       1.23
cosmic web, counts in 16x16 cells      1.0   3.0   8.7  24.3  65.7 161.8 326.8       1.45
independent noise (control)            1.0   2.1   4.3   8.9  18.2  36.6  72.5       1.03
references: 1.00 for independent variables, 2.00 for perfectly correlated ones
how much the cosmic exponent depends on the assumed initial spectrum P(k) ~ k^n:
  n = -1: alpha_tilde = 1.27
  n = -2: alpha_tilde = 1.43
  n = -3: alpha_tilde = 1.53
a match between two exponents is only evidence of a shared fixed point if neither was tuned
```

![one renormalisation procedure, run on a neural population and on the cosmic web](../figures/19_biology_meets_cosmology/03_coarse_graining_both_scales.png)

*Limits:* Synthetic neural population and synthetic density field; one coarse-graining rule.

</details>

<details>
<summary><b>Level 4: <code>04_dissipation_ladder.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - energy flow through stars, galaxies, bodies and brains, against conscious level.
Status: [Established] (labels as in the README's label table).

ESTABLISHED THERMODYNAMICS (dissipative structures, Prigogine; free-energy
rate density, Chaisson 2001; dissipation-driven adaptation, England 2013,
arXiv:1209.1179). Ordered structures that persist far from equilibrium do
so by passing energy through. Chaisson's measure is
    Phi_m = (power through the system) / (its mass)   [erg s^-1 g^-1],
and England's bound for a driven system going from state I to state II,
    ln[ pi(I->II) / pi(II->I) ] <= beta * <Q> + Delta s_int,
says that how irreversibly a structure is made is limited by the heat it
sheds. This is a real shared mechanism: galaxies, stars, cells and brains
are all dissipative structures in the same thermodynamic sense.
The toy computes Phi_m from power and mass for a galaxy, the Sun, a
human body and a human brain (and quotes Chaisson's values for two
systems that need his own bookkeeping), and then asks whether conscious
level tracks dissipation in the one system where both can be measured:
the brain's glucose use across states (PET values: Maquet et al. 1990 for
sleep, Alkire et al. 1995 for propofol; the vegetative-state value follows
the 40 to 50 % of normal reviewed by Laureys et al. 2004, and the seizure
value is a rough guess with no source).

DERIVED HERE (third block). The same budget sets how far the brain runs
above the thermodynamic floor for handling information. Attwell &
Laughlin (2001) state that one extra action potential per cortical neuron
per second raises oxygen consumption by 145 mL O2 per 100 g of grey
matter per hour. Oxidising glucose yields about 478 kJ per mole of O2
(2870 kJ per mole of glucose over six moles of O2), so that rate fixes
the energy of one spike once a neuron density is assumed. Against it
stands Landauer's quantum, k_B T ln2 = 0.0185 eV at 37 C. The ratio is
the answer to a question the study keeps meeting: is the brain anywhere
near a thermodynamic limit on computation? It is not, by about ten orders
of magnitude, and the same ratio says thermal noise cannot flip a spike.
This weakens no argument that uses the bound as a floor (sections 13, 19
and 22 use it to say a record costs something, which stands); it rules
out claims that the brain is thermodynamically or quantum-limited.
The 145 mL figure is the whole cost of one more spike per second,
including the postsynaptic effects of glutamate, which are 34 % of the
grey-matter budget in the same paper. So this number is larger than the
figure usually quoted for the axonal spike alone, about 3e-11 J from
that paper's count of ATP molecules, by a factor of a few. Both are ten
orders of magnitude above the floor, which is all the argument needs.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, np, plt, savefig  # noqa: E402

LSUN, MSUN = 3.828e26, 1.989e30
O2_PER_SPIKE_RATE = 145.0        # mL O2 / 100 g grey matter / h per 1 spike/neuron/s (Attwell & Laughlin 2001)
MOLAR_VOLUME = 22414.0           # mL per mol, ideal gas at STP
J_PER_MOL_O2 = 4.78e5            # J per mol O2 oxidising glucose
NEURONS_PER_G = (5.0e7, 1.0e8)   # rodent grey matter, assumed range
T_BODY = 310.0  # K, body temperature, the shared value
P_BRAIN = 20.0                   # W, as in the ladder above
W_PER_KG_TO_CGS = 1e4                                   # 1 W/kg = 1e7 erg/s / 1e3 g


def ladder():
    rows = [
        ("Milky Way (stellar light / stellar mass)", 2.5e10 * LSUN, 6e10 * MSUN, "computed"),
        ("Sun", LSUN, MSUN, "computed"),
        ("Earth's climate system", None, None, "Chaisson: about 75"),
        ("plants (photosynthesis)", None, None, "Chaisson: about 900"),
        ("human body at rest", 100.0, 70.0, "computed"),
        ("human brain", 20.0, 1.35, "computed"),
    ]
    quoted = {"Earth's climate system": 75.0, "plants (photosynthesis)": 900.0}
    out = []
    for name, P, m, how in rows:
        val = quoted[name] if P is None else P / m * W_PER_KG_TO_CGS
        out.append((name, val, how, P))
    return out


def energy_per_spike(neurons_per_g):
    """Joules per action potential, from the measured oxygen cost of one spike per second."""
    ml_per_g_per_s = O2_PER_SPIKE_RATE / 100.0 / 3600.0
    j_per_g_per_s = ml_per_g_per_s / MOLAR_VOLUME * J_PER_MOL_O2
    return j_per_g_per_s / neurons_per_g


def landauer(T=T_BODY):
    """Minimum energy to erase one bit."""
    return KB * T * np.log(2.0)


def floor_block():
    lo, hi = (energy_per_spike(n) for n in sorted(NEURONS_PER_G, reverse=True))
    eL = landauer()
    print()
    print("how far above the thermodynamic floor the brain runs (DERIVED HERE):")
    print(f"  one spike and its synaptic consequences cost {lo:.2e} to {hi:.2e} J "
          f"(for {NEURONS_PER_G[1]:.0e} down to {NEURONS_PER_G[0]:.0e} neurons per gram)")
    print(f"  erasing one bit costs k_B T ln2 = {eL:.2e} J = {eL / 1.602176634e-19:.4f} eV at 37 C")
    print(f"  so one spike is {lo / eL:.1e} to {hi / eL:.1e} times the cost of one bit erasure")
    print(f"  the brain's {P_BRAIN:.0f} W would pay for {P_BRAIN / eL:.1e} erasures per second at the floor, "
          f"against {P_BRAIN / hi:.1e} spikes per second at the measured cost")
    print(f"  and one spike is {lo / (KB * T_BODY):.1e} to {hi / (KB * T_BODY):.1e} times k_B T, so thermal noise cannot flip one")
    print("  the floor is real but nowhere near binding: a brain is not a thermodynamically limited computer,")
    print("  and nothing here changes the use of the bound as a floor in sections 13, 19 and 22")
    assert abs(energy_per_spike(2.0e8) / energy_per_spike(1.0e8) - 0.5) < 1e-12
    assert abs(landauer() / (KB * T_BODY) - np.log(2.0)) < 1e-12
    return lo, hi, eL


def main(quick=False):
    rows = ladder()
    print(f"{'system':42s} {'Phi_m (erg/s/g)':>16s}  {'total power (W)':>16s}  source")
    for name, val, how, P in rows:
        print(f"{name:42s} {val:16.3g}  {('%.3g' % P) if P else '':>16s}  {how}")
    sun = [r for r in rows if r[0] == "Sun"][0]
    brain = [r for r in rows if r[0] == "human brain"][0]
    print(f"per gram the brain sheds {brain[1] / sun[1]:.1e} times more than the Sun; in total the Sun sheds "
          f"{sun[3] / brain[3]:.1e} times more")
    states = [("awake", 1.00, 1), ("REM sleep (dreaming)", 1.04, 1), ("deep (N3) sleep", 0.56, 0),
              ("propofol anaesthesia", 0.45, 0), ("vegetative state", 0.50, 0),
              ("generalised seizure", 1.50, 0), ("brain death", 0.0, 0)]
    print("brain glucose use relative to awake (sleep and propofol from PET studies; vegetative state and seizure rough) and whether experience is reported:")
    for s, f, c in states:
        print(f"  {s:24s} {f:4.2f}  {'experience reported' if c else 'usually none reported'}")
    f = np.array([s[1] for s in states])
    c = np.array([s[2] for s in states])
    thr = np.linspace(0, 1.6, 161)
    acc = [max(np.mean((f >= t) == c), np.mean((f < t) == c)) for t in thr]
    print(f"best single metabolic threshold classifies {max(acc):.0%} of these states; the seizure is the")
    print("standing counterexample: more dissipation, no experience. Dissipation is needed, not sufficient.")
    lo, hi, eL = floor_block()
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    names = [r[0] for r in rows]
    ax[0].barh(range(len(rows)), [np.log10(r[1]) for r in rows])
    ax[0].set(yticks=range(len(rows)), yticklabels=names, xlabel="log10 Phi_m (erg/s/g)",
              title="Free-energy rate density")
    ax[1].scatter(f, c, s=60)
    for s, x, y in states:
        ax[1].annotate(s, (x, y), fontsize=7, rotation=30)
    ax[1].set(xlabel="glucose use relative to awake", yticks=[0, 1], yticklabels=["no", "yes"],
              title="Conscious level and dissipation")
    fig.tight_layout()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
```

Output of `python run_toys.py 19/04 -v`:

```text
system                                      Phi_m (erg/s/g)   total power (W)  source
Milky Way (stellar light / stellar mass)              0.802          9.57e+36  computed
Sun                                                    1.92          3.83e+26  computed
Earth's climate system                                   75                    Chaisson: about 75
plants (photosynthesis)                                 900                    Chaisson: about 900
human body at rest                                 1.43e+04               100  computed
human brain                                        1.48e+05                20  computed
per gram the brain sheds 7.7e+04 times more than the Sun; in total the Sun sheds 1.9e+25 times more
brain glucose use relative to awake (sleep and propofol from PET studies; vegetative state and seizure rough) and whether experience is reported:
  awake                    1.00  experience reported
  REM sleep (dreaming)     1.04  experience reported
  deep (N3) sleep          0.56  usually none reported
  propofol anaesthesia     0.45  usually none reported
  vegetative state         0.50  usually none reported
  generalised seizure      1.50  usually none reported
  brain death              0.00  usually none reported
best single metabolic threshold classifies 86% of these states; the seizure is the
standing counterexample: more dissipation, no experience. Dissipation is needed, not sufficient.

how far above the thermodynamic floor the brain runs (DERIVED HERE):
  one spike and its synaptic consequences cost 8.59e-11 to 1.72e-10 J (for 1e+08 down to 5e+07 neurons per gram)
  erasing one bit costs k_B T ln2 = 2.97e-21 J = 0.0185 eV at 37 C
  so one spike is 2.9e+10 to 5.8e+10 times the cost of one bit erasure
  the brain's 20 W would pay for 6.7e+21 erasures per second at the floor, against 1.2e+11 spikes per second at the measured cost
  and one spike is 2.0e+10 to 4.0e+10 times k_B T, so thermal noise cannot flip one
  the floor is real but nowhere near binding: a brain is not a thermodynamically limited computer,
  and nothing here changes the use of the bound as a floor in sections 13, 19 and 22
```

![energy flow through stars, galaxies, bodies and brains, against conscious level](../figures/19_biology_meets_cosmology/04_dissipation_ladder.png)

*Limits:* Order-of-magnitude energy rates from standard values. The thermodynamic-floor block divides a measured oxygen cost by an assumed neuron density, so its per-spike energy carries that assumption and is the whole cost of a spike including its postsynaptic effects, several times the figure usually quoted for the axonal spike alone; the oxidative yield of 478 kJ per mole of O2 is the textbook value for glucose and the measurement is rodent grey matter applied to a human 20 W budget.

</details>

<details>
<summary><b>Level 5: <code>05_capacity_and_cosmic_selection.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - how much a brain and a universe can compute, and selection among universes.
Status: [Speculative] (labels as in the README's label table).

(a) ESTABLISHED BOUNDS. Margolus-Levitin: a system of energy E performs at
    most 2E/(pi hbar) elementary operations per second. Landauer: erasing
    one bit at temperature T costs at least k T ln 2. Lloyd (2002,
    Phys. Rev. Lett. 88, 237901, arXiv:quant-ph/0110141) applied the first
    to the universe within the horizon: about 10^120 operations since the
    Big Bang on about 10^90 bits. The toy recomputes these and sets the
    brain beside them, and counts how many times a signal can cross a
    brain and a cosmic-web filament in their lifetimes: the integration
    a network can achieve is limited by its signal speed, not its size.

(b) SPECULATIVE THEORY, Smolin's cosmological natural selection (1992):
    each black hole makes a new universe with slightly changed constants,
    so universes that make many black holes come to dominate. A toy
    population of universes with two "constants" evolves on a black-hole
    landscape; it climbs to a local maximum, where nearly every small
    change of a constant lowers the black-hole count. That is Smolin's
    falsifiable prediction for our universe; his specific consequence,
    that neutron stars cannot exceed about 1.6 solar masses, is in tension
    with 2-solar-mass pulsars (Demorest et al. 2010; Antoniadis et al.
    2013). Brown, Lee & Rho (2008, PRL 101, 091101), who backed the bound
    with kaon condensation, wrote that a star near 2 solar masses would
    seriously challenge it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, HBAR, KB, np, plt, savefig, rng  # noqa: E402

YR = 3.156e7
MPC = 3.086e22


def capacities():
    H0 = 67.7e3 / MPC
    rho_c = 3 * H0 ** 2 / (8 * np.pi * G)
    t_u = 13.8e9 * YR
    R = C * t_u
    E = rho_c * C ** 2 * 4 / 3 * np.pi * R ** 3
    ops_u = 2 * E * t_u / (np.pi * HBAR)
    s_gamma = 2.89e9                                         # entropy density of the microwave
    #                                                        background and the cosmic neutrinos
    #                                                        together, k_B per m^3; photons alone
    #                                                        are 1.48e9
    bits_u = s_gamma * 4 / 3 * np.pi * R ** 3 / np.log(2)
    m_b, P_b, T_b = 1.35, 20.0, 310.0
    ml_b = 2 * m_b * C ** 2 / (np.pi * HBAR)
    land_b = P_b / (KB * T_b * np.log(2))
    syn_b = 8.6e10 * 4.0 * 7e3                                # neurons x rate (Hz) x synapses
    print("(a) operations and limits")
    print(f"    universe within c t: E = {E:.2e} J; Margolus-Levitin ops since the Big Bang {ops_u:.1e}; "
          f"radiation entropy {bits_u:.1e} bits")
    print(f"    brain: ML limit {ml_b:.1e} ops/s; Landauer limit at 20 W {land_b:.1e} bit erasures/s; "
          f"synaptic events about {syn_b:.1e}/s")
    print(f"    the brain runs {syn_b / land_b:.0e} of its Landauer limit and {syn_b / ml_b:.0e} of its ML limit")
    life = 80 * YR
    cyc_brain = 10.0 * life                                   # ~10 brain-wide cycles per second
    fil = 10 * MPC
    cyc_light = t_u / (fil / C)
    cyc_dyn = t_u / (fil / 3e5)
    print("    signal crossings in a lifetime:")
    print(f"      brain, ~10 brain-wide cycles per second for 80 years: {cyc_brain:.1e}")
    print(f"      10 Mpc filament, at light speed over the age of the universe: {cyc_light:.0f}")
    print(f"      10 Mpc filament, at galaxy speeds (300 km/s): {cyc_dyn:.2f}")
    r_comoving = 4.40e26                                      # m, comoving radius of the
    #                                                         observable universe, as section 32
    print(f"      10 Mpc filament, counted in comoving units, since the filament was smaller"
          f" in the past: {r_comoving / fil:.0f}")
    return {"ops_u": ops_u, "bits_u": bits_u, "ml_b": ml_b, "land_b": land_b,
            "syn_b": syn_b, "life": life, "cyc_brain": cyc_brain,
            "cyc_light": cyc_light, "cyc_dyn": cyc_dyn}


def bh_count(p):
    x, y = p[..., 0], p[..., 1]
    return (40 * np.exp(-((x - 0.3) ** 2 + (y - 0.6) ** 2) / 0.02)
            + 25 * np.exp(-((x - 0.75) ** 2 + (y - 0.25) ** 2) / 0.01) + 0.5)


def evolve(g, gens=60, cap=400, sigma=0.02):
    pop = g.random((cap, 2))
    hist = []
    for _ in range(gens):
        kids = g.poisson(bh_count(pop))
        parents = np.repeat(pop, kids, axis=0)
        if len(parents) > cap:
            parents = parents[g.choice(len(parents), cap, replace=False)]
        pop = np.clip(parents + g.normal(0, sigma, parents.shape), 0, 1)
        hist.append(bh_count(pop).mean())
    return pop, np.array(hist)


def main(quick=False):
    cap = capacities()
    g = rng(1992)
    pop, hist = evolve(g, gens=30 if quick else 60)
    print("(b) cosmological natural selection on a toy black-hole landscape")
    print(f"    mean black holes per universe: generation 1 {hist[0]:.1f}, last {hist[-1]:.1f} (peaks 40.5 and 25.5)")
    best = pop[np.argmax(bh_count(pop))]
    dirs = np.array([[np.cos(a), np.sin(a)] for a in np.linspace(0, 2 * np.pi, 36, endpoint=False)])
    lower = np.mean(bh_count(best + 0.03 * dirs) < bh_count(best))
    print(f"    fittest universe at constants ({best[0]:.3f}, {best[1]:.3f}); "
          f"{lower:.0%} of small changes to its constants lower the count")
    fig, ax = plt.subplots(1, 3, figsize=(16.2, 4))
    bars = [("universe,\nMargolus-Levitin,\nsince the Big Bang", cap["ops_u"], "tab:purple"),
            ("brain ceiling,\nMargolus-Levitin,\nover 80 years", cap["ml_b"] * cap["life"], "0.6"),
            ("brain ceiling,\nLandauer at 20 W,\nover 80 years", cap["land_b"] * cap["life"], "0.6"),
            ("brain actual,\nsynaptic events,\nover 80 years", cap["syn_b"] * cap["life"], "tab:blue")]
    ax[2].barh([b[0] for b in bars], [np.log10(b[1]) for b in bars],
               color=[b[2] for b in bars])
    for y, (_, v, _c) in enumerate(bars):
        ax[2].text(np.log10(v) + 1.5, y, f"{v:.0e}", va="center", fontsize=8)
    ax[2].set(xlabel="log10 operations", xlim=(0, 130),
              title="What a brain and a universe can compute")
    ax[2].tick_params(axis="y", labelsize=6)
    xx, yy = np.meshgrid(np.linspace(0, 1, 200), np.linspace(0, 1, 200))
    ax[0].contourf(xx, yy, bh_count(np.dstack([xx, yy])), 20, cmap="viridis")
    ax[0].plot(pop[:, 0], pop[:, 1], "w.", ms=2)
    ax[0].set(xlabel="constant 1", ylabel="constant 2", title="Universes after selection")
    ax[1].plot(hist)
    ax[1].set(xlabel="generation", ylabel="mean black holes per universe", title="Climbing to a local peak")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
```

Output of `python run_toys.py 19/05 -v`:

```text
(a) operations and limits
    universe within c t: E = 7.21e+69 J; Margolus-Levitin ops since the Big Bang 1.9e+121; radiation entropy 3.9e+88 bits
    brain: ML limit 7.3e+50 ops/s; Landauer limit at 20 W 6.7e+21 bit erasures/s; synaptic events about 2.4e+15/s
    the brain runs 4e-07 of its Landauer limit and 3e-36 of its ML limit
    signal crossings in a lifetime:
      brain, ~10 brain-wide cycles per second for 80 years: 2.5e+10
      10 Mpc filament, at light speed over the age of the universe: 423
      10 Mpc filament, at galaxy speeds (300 km/s): 0.42
      10 Mpc filament, counted in comoving units, since the filament was smaller in the past: 1426
(b) cosmological natural selection on a toy black-hole landscape
    mean black holes per universe: generation 1 17.0, last 33.0 (peaks 40.5 and 25.5)
    fittest universe at constants (0.299, 0.600); 100% of small changes to its constants lower the count
```

![how much a brain and a universe can compute, and selection among universes](../figures/19_biology_meets_cosmology/05_capacity_and_cosmic_selection.png)

*Limits:* Order-of-magnitude bounds; cosmic selection is a schematic model, not a calculation.

</details>
