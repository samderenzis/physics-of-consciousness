## 34. Older ideas of mind, refined into something testable

**Status: mixed, and marked line by line.** What each thinker said is **Established** as history and sourced to a primary text or an authoritative secondary one. What became of it in the laboratory is **Established** where a measurement settled it. The refinements, the prices and the trial counts worked out here are **Proposed here**. Section 11 covers the ideas whose physics was abandoned; this section covers ideas whose physics was never really stated, and asks what each would have to say to be checkable. Four of the five toys turn an old argument into a number, and in three of the four the number changes what the argument shows.

### Plain summary

A guess made before the instruments existed is not thereby wrong. It is unfinished. The useful question is not whether Leibniz or Hebb was right, but which part of each claim a measurement could now reach, and what the measurement says.

Three patterns run through the fifteen ideas below.

Some were refined and absorbed, so completely that their origin is forgotten. Helmholtz's unconscious inference is the free energy principle. Hebb's rule is spike-timing-dependent plasticity. Fechner's law is the measured psychophysics of section 31. In each case a vague mechanism became a quantity, and the quantity was measured.

Some were refuted in their strong form and kept in their weak one. Lashley's equipotentiality is wrong, and his distributed storage is right. Pribram's whole-brain hologram is wrong, and his Gabor atom is measured. Koehler's cortical field was dismissed by an experiment that this section shows tested its surface well and its depth hardly at all.

Some have never been made quantitative at all, and that is the real objection to them. Whitehead's occasions of experience, Bohm's implicate order and Spinoza's two attributes each describe a world without predicting anything that would differ if the description were false.

| Idea | Who and when | What it said | What was wrong or missing | Refined into | Where |
|---|---|---|---|---|---|
| Hylomorphism | Aristotle, *De Anima*, c. 350 BC | soul is the form of a living body, not a thing added to it | no account of why some organisations feel like anything | substrate independence: if mind is organisation, the same organisation elsewhere is conscious | [30. Who is conscious](30-animals-and-machines.md#30-who-is-conscious-animals-and-machines) |
| Dual-aspect monism | Spinoza, *Ethics*, 1677 | one substance, thought and extension as two attributes of it | no observation differs between one substance and two | Russellian monism, which at least locates the gap in physics' silence about intrinsic nature | [9. Consciousness-first](09-consciousness-first.md#9-consciousness-first-theories), [11. Abandoned physics](11-abandoned-physics.md#11-abandoned-and-fringe-physics-that-touched-on-mind) |
| The mill | Leibniz, *Monadology*, 1714 | enlarge a thinking machine and walk in, and you see only parts pushing parts | treats the walker's bandwidth as unlimited, so the failure looks like a fact about mechanism | an observation-bandwidth gap that can be sized | toy 1 |
| Psychophysics | Fechner, 1860 | a law from stimulus to sensation, as the bridge between mind and matter | the logarithm is the wrong function | Stevens' power law, and the measured correlations | [31. Measured correlations](31-measured-correlations.md#31-measured-correlations-which-physical-quantities-track-conscious-states), [11. Abandoned physics](11-abandoned-physics.md#11-abandoned-and-fringe-physics-that-touched-on-mind) |
| The specious present | James, *Principles*, 1890 | the felt present has a width, and the stream is continuous | no number, and no way to separate the width of the present from the width of a report | the measured conscious moment, and the ignition time that fills it | [5. Global workspace](05-global-workspace.md#5-global-neuronal-workspace-gnw), [26. Recurrent processing](26-recurrent-processing.md#26-recurrent-processing-theory) |
| Unconscious inference | Helmholtz, 1867 | perception is inference from sensations to their likeliest cause | no formalism, so no prediction | the free energy principle, with a quantity to minimise | [6. Free energy](06-free-energy.md#6-the-free-energy-principle-and-predictive-processing) |
| Duration | Bergson, 1889 | lived time is not clock time and cannot be cut into instants | the lived moment is divisible, and the division has been measured | the gap between the conscious moment, about 0.3 s, and what a clock can split, about 10 ns, which is seven orders wide | [33. Which universe](33-which-universe.md#33-if-the-whole-package-were-true-which-universe-would-it-have-to-be) |
| Process philosophy | Whitehead, *Process and Reality*, 1929 | reality is occasions of experience, not enduring substances | no quantity anywhere in it | nothing yet, and that is the finding | [7. Panpsychism](07-panpsychism.md#7-panpsychism-and-the-combination-problem) |
| Structural knowledge | Russell 1927, Eddington 1928 | physics gives structure only; the intrinsic nature may be mental | silent about what would differ if it were false | Russellian monism, and the combination problem as its cost | [9. Consciousness-first](09-consciousness-first.md#9-consciousness-first-theories) |
| Cell assemblies | Hebb, *The Organization of Behavior*, 1949 | cells that take part in firing a cell strengthen their connection to it | the order of firing only implied, and no way down, so it saturates | the measured timing window, which made the order exact and supplied the way down | toy 5 |
| Mass action | Lashley 1929, 1951 | memory is distributed and cortex is equipotential | equipotentiality is wrong: damage gives localised loss | distributed storage with specialised areas | toy 2, toy 3 |
| Field isomorphism | Koehler, 1920s to 1940s | the brain represents a figure as a field whose shape matches the percept | no depth, no component and no threshold, so nobody could say what the test that killed it had to reach | the cemi field, which states all three | toy 2, [4. Electromagnetic field theories](04-cemi-field.md#4-electromagnetic-field-theories-cemi) |
| Dualist interactionism | Eccles, with Beck, 1992 | intention biases quantal transmitter release, which costs no energy | the energy objection is not the problem, and the prediction does not separate it from physiology | a release-probability shift that is measurable but not diagnostic | toy 4 |
| Implicate order | Bohm, 1980 | an enfolded whole, with mind and matter as aspects of one unfolding | its one quantitative part reproduces standard quantum theory exactly, so adds no test | nothing testable about mind; the mechanics survives as an interpretation | [3. Observer-based quantum mechanics](03-observer-quantum.md#3-observer-based-quantum-mechanics) |
| Holonomic brain | Pribram, 1991 | the cortex stores by something like holography | the strong form predicts no scotoma, and lesions give scotomata | the local Gabor code, measured, with redundancy | toy 3 |

### Core formula

Three of the toys share a shape: an old argument asserts that something cannot be done, and the refinement asks at what rate it could be done. Where the old argument names no rate, the comparison is between a demand and a measured capacity,

$$\text{verdict} = \log_{10}\left(\frac{\text{demand}}{\text{measured capacity}}\right)$$

and the argument survives only if the ratio is large for a reason the theory itself supplies.

For Koehler's field the question is instead what a boundary condition does to a field at depth. A perfect conductor on the pial surface is an equipotential, so by the method of images a unit current source at depth $d$ gives, at lateral offset $\rho$ and depth $z$,

$$\phi(\rho, z) = \frac{1}{\sqrt{\rho^2 + (z-d)^2}} - \frac{1}{\sqrt{\rho^2 + (z+d)^2}}$$

up to $1/(4\pi\sigma)$, and the two components of $-\nabla\phi$ behave in opposite ways, which is the result the 1951 experiment needed and nobody computed.

For Hebb's rule the refinement is the measured window itself, with the sign set by the order and the size by the current strength,

$$\Delta w = A_+ e^{-\Delta t/\tau}\ (1-w)\quad\text{if }\Delta t > 0,\qquad \Delta w = -A_- e^{\Delta t/\tau}\ w\quad\text{if }\Delta t < 0$$

where $\Delta t$ is the postsynaptic spike time minus the presynaptic one and $\tau \approx 20$ ms. Hebb's own rule is the case with no sign and no ceiling, and the two differ in whether a fixed point exists.

### Empirical support

- **Peer-reviewed.** **[E]** **The Gabor form was measured, twice.** Marcelja 1980 reported that "both measured receptive fields and measured spatial frequency tuning curves conform closely to the functional form of Gabor elementary signals" in cortical simple cells. Daugman 1985 showed that the theoretical lower limit of joint uncertainty in space, spatial frequency and orientation "is achieved by an optimal 2D filter family" built from Gabor's signals, and that "the 2D receptive-field profiles of simple cells in mammalian visual cortex are well described by members of this optimal 2D filter family". Toy 3 reproduces the bound and finds the Gaussian window sitting on it to within the arithmetic of the grid.
- **Peer-reviewed.** **[E]** **The timing window was measured.** Bi and Poo 1998 found in cultured hippocampal neurons that potentiation required postsynaptic spiking within about 20 ms after presynaptic activation and depression within about 20 ms before, that potentiation appeared only at synapses of relatively low initial strength, and concluded that "Hebb's rule may need to incorporate a quantitative consideration of spike timing that reflects the narrow and asymmetric window".
- **Peer-reviewed.** **[E]** **The quantal step Eccles built on is real.** Beck and Eccles 1992 state that exocytosis is quantal and occurs "with a probability much less than 1", and model it as a tunnelling process; their proposal is that "voluntary actions become effective by momentary increases of the probability of vesicular emission in the thousands of synapses on each pyramidal cell".
- **Peer-reviewed.** **[E]** **The 1951 experiment happened as described.** Lashley, Chow and Semmes 1951 examined the electrical field theory of cerebral integration directly, and Sperry, Miner and Myers 1955 followed with sub-pial slicing and tantalum wire implants in visual cortex. Hunt and MacIver's 2026 historical review states that Lashley and colleagues placed "metallic conductors (gold foil strips and pins) directly in the visual cortex of monkeys", intending "to disrupt any electrical field effects by creating a Faraday cage effect", found no loss of visual function, and concluded that "the action of electric currents, as postulated by field theory, is not an important factor in cerebral integration".
- **Peer-reviewed.** **[E]** **V1 has room to oversample.** Giannaris and Rosene 2012, by design-based stereology across the whole of macaque V1, report an average of 416 million neurons. Sadun and Wang's 2011 review states that each human optic nerve carries about 1.2 million axons. The two counts are from different species, so toy 3 reads their ratio as an order of magnitude and not as a measurement.
- **Argument.** **[E]** **Lesions give scotomata.** A hole at a definite position in the visual field is the signature of a localised code and not of a delocalised one, and it is the oldest observation in clinical neuro-ophthalmology. It is reported here as the structural fact that decides between Pribram's two versions, not as a new result.

### Extrapolated properties

- **Derived here.** **[P]** **Leibniz's mill is 182 m on a side, and the walker is 24 trillion observations behind.** Toy 1 builds the mill from the brain's own numbers: $1.5\times10^{14}$ synapses at 4 Hz is $6\times10^{14}$ events a second, and a brass linkage of 1 cm per part gives a cube 181.7 m on a side, crossed on foot in 130 s. The state is $6\times10^{12}$ bits; one snapshot of it, read out at the 10 bits a second a person can report, takes 19,000 years, while the mill turns over every 25 ms. So the walker is behind by a factor of $2.4\times10^{13}$, and seeing the state whole once a gamma cycle would need 240,000 Gbit/s.
- **Derived here.** **[P]** **The failure is bandwidth, not mechanism.** Leibniz's conclusion is right about what a visitor sees and wrong about why. Nothing in the argument turns on the parts being mechanical: any object whose state changes faster than an observer can read it is opaque in the same way, and the gap is thirteen orders. His own answer, that no amount of looking would help, is what makes the argument unfalsifiable rather than false, because it declines to name a bandwidth at which the mill would become legible.
- **Derived here.** **[P]** **The 1951 gold foil shorted only the top 7 per cent of the cortex's depth.** Toy 2 computes the image-method field. The tangential component, the one a conductor removes and the one a figure's pattern would run in, is down to 7.9 per cent at 20 µm below the foil and back to half at 167 µm, which is 6.7 per cent of a 2.5 mm cortical thickness. At 1.00 mm, the depth of layer 5 somata, it is at 99 per cent of its no-foil value.
- **Derived here.** **[P]** **The foil strengthened the component that matters most.** The normal component, aligned with pyramidal apical dendrites, is not removed at all. It is at 195 per cent of its no-foil value at 20 µm and 113 per cent at 1.00 mm, because field lines have to meet a conductor at a right angle. The gold-to-grey-matter conductivity ratio is $1.5\times10^{8}$ to $4.5\times10^{8}$, so the foil was a fine conductor; being a fine conductor is not the same as being a cage.
- **Proposed here.** **[P]** **So the foil refuted the surface version only.** A field account that puts the work at any depth below 0.17 mm predicts exactly what the foil showed. But foil was not all there was. A later review says that one monkey had gold strips over the surface and a second had about a dozen gold pins pushed into a small patch of visual cortex on each side, and that both saw about as well as before; Sperry's tantalum pins in cats came out the same way (Pockett 2013). So a conductor through the depth of the cortex has been tried, thinly. What nobody has done is show that the metal really disturbed the currents, which the review says Lashley did not check, or fill enough of the depth to short a field out. The refined claim, which section 4 makes, states a depth, a component and a threshold, and is open to that stronger test: conductors through the full cortical thickness, close enough together to matter, with the field measured before and after. That is the same shielding logic section 62 applies to a telepathic carrier, and the threshold it has to cross is section 4's measured 1 mV/mm, which is a property of tissue.
- **Derived here.** **[P]** **No window but the Gaussian reaches the uncertainty floor.** Toy 3 measures the joint product for six window shapes. The Gaussian sits on the floor of 0.5 to within $10^{-16}$; a raised cosine is 1.03 times above it, a triangle 1.10, a Lorentzian 1.40, an exponential 1.42, and a boxcar has no finite bandwidth at all, its width growing as the square root of the grid resolution. A cell with a sharp receptive-field border is not a slightly worse Gabor atom; it is off the scale.
- **Derived here.** **[P]** **A localised code cannot tile at the critical rate.** Toy 3's frame test finds the Gabor system singular at one atom per sample, well conditioned at four, and perfect at sixteen. The singular case gets no conditioning figure, because a singular matrix has none that is finite: a computer prints whatever its rounding leaves, and that differs from one machine to the next. What the test establishes is a singularity, against 6.47 at two atoms per sample and 1.09 at four, and those two are stable. So a cortex using localised atoms has to carry several times more channels than the bare count, and the measured expansion from nerve to cortex clears that requirement with orders to spare. A hologram needs no expansion, because a delocalised atom tiles at the critical rate without trouble.
- **Derived here.** **[P]** **Eccles's interaction is free, by ten orders.** Toy 4 charges the bias at Landauer's bound as if it were information written into the brain. Moving a release probability from 0.25 to 0.26 is $3.8\times10^{-4}$ bits; across $1.5\times10^{14}$ synapses at 4 Hz that is $2.3\times10^{11}$ bits a second, or $6.8\times10^{-10}$ W at 310 K, which is $3.4\times10^{-11}$ of the brain's 20 W. The textbook objection to interactionism has no force.
- **Derived here.** **[P]** **Hebb's rule as written has no fixed point.** Toy 5 runs both rules on the same spike trains. With nothing locked to the postsynaptic cell, the rule as Hebb stated it still grows, and its gain scales with the running time by a factor of 2.00 when the time is doubled, which is what having no fixed point means. The measured rule settles instead: over the same doubling it moves by a factor of 1.05, drifting from a starting weight of 0.35 to 0.458 with nothing locked, toward the halfway mark where its two halves cancel, and climbing to 0.863 at four fifths locked, never past 1. That balance point is the stability the original lacked.
- **Derived here.** **[P]** **The 20 ms window is a distance.** At the slowest measured conduction velocity in section 5, 1.31 m/s, the window reaches 2.6 cm, which is 15 per cent of a brain's length. At the fastest, 12.92 m/s, it reaches 25.8 cm, or 1.5 brain lengths. So which pairs of regions can learn by timing at all is set by how fast the axon between them conducts, and the two measured extremes differ by a factor of ten.

### The reducing valve, and what a developing brain does to it

One older idea belongs here that the table above leaves out, and it is the one this study's
telepathy sections lean on without saying so. Bergson's *Matter and Memory* (1896) treats the
brain as selecting from a wider field rather than producing experience, and Huxley's *The
Doors of Perception* (1954) puts the same thought as a "reducing valve", crediting C. D.
Broad. Section 29's entropic-brain work is its modern descendant on the pharmacological side.
Its developmental side has not been looked at here, and that is where it becomes decidable,
because the filter tightening is something anatomists have measured.

- **Peer-reviewed.** **[E]** Synapses are overproduced in infancy and then eliminated, and the
  elimination is heterochronous across regions: in auditory cortex it has ended by age 12, and
  in prefrontal cortex it extends to midadolescence, with peak density reached near 3 months
  in auditory cortex and after 15 months in prefrontal, according to PubMed
  ([DOI](https://doi.org/10.1002/(sici)1096-9861(19971020)387:2<167::aid-cne1>3.0.co;2-z)).
- **Peer-reviewed.** **[E]** White matter keeps maturing well past that. In 103 subjects aged
  5 to 32 scanned at least twice, 221 scans in all, all 10 major tracts showed nonlinear
  trajectories; projection and commissural tracts were mostly complete by late adolescence,
  while association tracts went on maturing after it, according to PubMed
  ([DOI](https://doi.org/10.1523/JNEUROSCI.5302-10.2011)).
- **Derived here.** **[E]** Those two put three filter-tightening milestones about 20 years
  apart, at roughly 12, 16 and past 30. So the idea has to name the tissue that does the
  filtering before it predicts an age at which anything should change, and no version of it
  names one. That is a gap in the idea, not in the data.
- **Derived here.** **[E]** Named or not, the strong reading is cheap to test. Taking the
  0.32 hit rate the positive reviews report as the adult figure and a filter wide open in
  childhood as 0.50, an age-graded comparison needs 173 trials an age band at the study's
  own alpha of 0.005 and 80 per cent power, which is a seventh of the 1,198 trials the 1999
  meta-analysis already holds (toy 34.4). At 0.40 it needs 840, and by 0.35 it needs 5,781.
- **Argument.** **[E]** So the oldest idea in this area has a decisive test that costs less
  than what has already been spent, and the record this study relies on carries no age
  breakdown at all. Showing instead that the rate does not change with age is the dearer
  arm, and here the margin has to be chosen with care, because the whole claimed effect is
  only 7 points over chance. A 10-point margin is 1.43 times that effect and a 7-point
  margin is exactly it, so neither would show anything; only the 5-point margin is
  informative, and it costs 2,591 trials a band, which the existing record does not reach.

### The same idea across evolution, where its own literature disagrees

- **Peer-reviewed.** **[C]** DeSilva and colleagues reported in 2021 that a fall in human brain
  size was "surprisingly recent, occurring in the last 3,000 years", from 985 dated skull
  volumes (the reassessment below counts 987 specimens). Replying in 2023, they say within the past
  5,000 to 3,000 years. They tied it to population growth and cooperative
  intelligence by analogy with eusocial insects.
- **Peer-reviewed.** **[E]** Villmoare and Grabowski reassessed the same material in 2022 and
  report that it "fails to find a decrease in human brain size over the last few thousands of
  years", with a slope over the last 300 ka of $2.78\times10^{-5}\pm8.89\times10^{-5}$ in
  their cranial size units, "not significantly different from 0 with a p-value of 0.754", and
  conclude that size "has been remarkably stable over the last 300 ka".
- **Peer-reviewed.** **[C]** DeSilva and colleagues replied in 2023, reaffirming the
  reduction while granting that "the Holocene portion of our dataset is skewed primarily
  towards modern humans", which "may skew our estimate of when brain reduction occurred
  towards more recent periods", and that reduction probably "occurred at different rates in
  different areas during the Holocene".
- **Derived here.** **[E]** Taking the reassessment's own numbers, the true rate lies between
  $-1.46\times10^{-4}$ and $+2.02\times10^{-4}$ a year at 95 per cent, which over 3,000
  years is $-0.439$ to $+0.606$ of their size units and over 10,000 years $-1.46$ to
  $+2.02$. The interval straddles zero, so no fall is established by it, and the point
  estimate is positive, pointing the other way from the claim though not significantly.
- **Argument.** **[E]** What this study can say is therefore narrow and worth saying plainly.
  A recent fall in human brain size is sometimes offered as evidence that something was lost,
  and it cannot carry that weight, because the two sides of its own literature disagree about
  whether the fall happened and agree that the dataset at issue is the same one. The two
  figures cannot even be set side by side from what was read here, since one is a standard
  deviation in millilitres and the other a slope in a size variable (check 39).

### The Tree of Life, and what converting it into physics does and does not buy [S]

This study's author asked for the Tree of Life literature examined and then, sharpening it, for the Tree converted into physics principles rather than only interpreted. The tradition's own account comes first, then what others have tried, then the translation, which is ours and labelled so throughout. The order matters: a tradition that has been read for five centuries deserves to be stated in its own terms before anyone reaches for an analogy.

**What the tradition says.** In the Lurianic account recorded by Hayyim Vital in *Etz Chaim*, creation begins not with an act but with a withdrawal. Scholem calls it "the tsimtsum, or self-limitation, of God": the infinite, Ein Sof, contracts to leave room for something other than itself. Into that room light is emanated through ten *sefirot*, and in Luria's telling the vessels meant to hold that light could not, so they shattered, which Scholem names "the shevirah, or breaking of the vessels", with a "flaw" entering the world through it. What follows is *tikkun*, which Scholem describes as the "harmonious correction and mending of the flaw". The ten sefirot are arranged in three columns with twenty-two paths between them, in four descending worlds.

**What others have tried.** Less than one would expect. The best-known attempt is Daniel Matt's, and it is explicitly a set of resonances rather than a mapping: he pairs Ein Sof with the quantum vacuum because "this vacuum is anything but empty", tzimtzum with the vacuum's residual minimum energy, the "concealed point" with the singularity, and the shattering of the vessels with broken symmetry, writing that these are "distinct theories" whose "resonance is intriguing". His article contains no equations, offers no prediction, and does not mention the sefirot at all. Matveyev's 2010 reading of early Ashkenazic Kabbalah as integer partitions, graph theory and generative grammars is the closest thing to a formal treatment, and it is mathematics rather than physics. Kreska's three-page note treats tzimtzum as a boundary condition. A search turned up no peer-reviewed network analysis of the diagram, and no formal mapping of the paths, the worlds or the shattering. So what follows appears to be the first quantitative treatment of the figure, which is a modest claim about a small calculation.

**The translation, element by element, ours and speculative.** Ein Sof becomes the ground this study's section 36 already calls the greater whole, with the same difficulty: a ground that is beyond description predicts nothing, so the translation buys nothing by itself. Tzimtzum becomes a boundary condition rather than an event, which is the one element that already has a physics counterpart in good standing, since the no-boundary proposal is exactly a statement about the state at the edge rather than a first cause. The four worlds become a coarse-graining hierarchy, where each level is a description of the one below with detail discarded, and that is a translation with teeth, because coarse-graining is defined by what it throws away and a cascade of four stages predicts four distinct scales. Shevirat ha-kelim becomes a phase transition, where a state that cannot hold its order breaks into domains, and the scattered sparks become the defects such a transition leaves behind.

**The one element that can be measured.** The diagram is a graph, so its three-pillar balance is either an exact symmetry or it is not. Toy 34.4 computes it: the figure has ten nodes and twenty-two edges, the exchange of left and right pillars leaves it unchanged, its whole symmetry group has order 2 so that exchange is the only symmetry it has, and the nodes the exchange fixes are exactly the middle pillar. That is precisely what a physicist means by a parity symmetry and its invariant subspace, so the tradition's language of balance between two columns with a third between them is not loose talk; it describes a structure that is there.

Then the second half, which goes the other way. Of 3,000 random graphs with the same ten nodes and twenty-two edges, 478 have some symmetry, which is 15.9 per cent, or one graph in 6.3. So a symmetry of this kind is not rare, and the measurement supports the translation of the language without supporting any claim that the figure encodes physics. The honest summary is that the diagram's balance is real and ordinary.

**Where the translation forces a choice the tradition does not make.** Three places, and naming them is the useful part. A coarse-graining reading of the four worlds has to say what is discarded at each step, and the tradition says the worlds differ in concealment rather than in detail, which is not the same thing. A phase-transition reading of the shattering has to give it a control parameter and a critical value, and the tradition gives a reason instead, that the vessels were unequal to the light. And a graph reading treats the paths as undirected, while the tradition's paths carry direction and an order of emanation, so the measurement above is of a figure the translation has already simplified. Each of those is a case where physics asks a question the tradition was not answering, which is the usual result when two different kinds of account are laid over one another, and it is worth stating rather than smoothing over.

### Predictions and falsifiers

- **Proposed here.** **[P]** **The depth-spanning conductor.** Conductors through the full cortical thickness, spaced closely enough to short the field and with the field measured to prove it, should abolish whatever a field account attributes to the tangential component, while a surface foil should not. The dozen pins of 1951 lean against the field account here, weakly, because nobody measured what they did to the field. Falsified if a surface foil and a depth-spanning conductor produce the same behavioural result, which would mean the shunt depth computed in toy 2 is not where the work is.
- **Proposed here.** **[P]** **The oversampling requirement.** Any cortical area using localised minimum-uncertainty atoms must carry more independent channels than its input, by a factor of at least 2 and comfortably 4. Falsified by an area with measured Gabor-like fields whose channel count does not exceed its input count.
- **Proposed here.** **[P]** **The reach of Hebbian learning.** Two regions connected only by fibres whose conduction time exceeds the 20 ms window should not form associations by spike timing. Falsified by a measured timing-dependent association between regions whose connecting fibres are too slow to bring the spikes inside the window.
- **Proposed here.** **[P]** **The release-probability shift.** Two blocks at one synapse, 44,373 trials each at an alpha of 0.005 and 80 per cent power, differing in nothing but whether the animal is about to make the movement that cell serves. For each block that is 1.23 hours of recording at 10 Hz, 12.3 hours at 1 Hz and 5.1 days at 0.1 Hz. It has never been run.
- **Argument.** **[P]** **But that last test settles nothing about dualism.** A shift would be predicted equally by neuromodulation, presynaptic inhibition and attention, all of them physical. So the trouble with Eccles's theory is not that its prediction is too small to measure. Its prediction is measurable, and a positive result belongs to the physiology as readily as to the mind. The refined version has to say what intention would do that modulation cannot: a different dependence on timing, on the cell's state, or on which synapses move together. Until it says that, the refined theory makes no prediction that separates it from ordinary physiology, the trial count buys nothing, and this is reported as the section's main negative finding.
- **Speculative.** **[S]** **The legibility threshold.** If Leibniz's intuition is really about bandwidth, then an observer with enough of it should find a brain legible, and there is no threshold at which the mill becomes transparent in any account that makes the gap about mechanism instead. Decided in principle by any technique that reads a large fraction of a brain's state at its own turnover rate, which is $10^{5}$ beyond present methods.

### Criticism

- The toys that price an old argument all compare a demand against a capacity, and a comparison of that kind is only as good as the capacity. Toy 1 uses 10 bits a second for human report, which section 32 sources and which is a report limit rather than an awareness limit; if awareness is wider than report, the mill gap narrows, though not by thirteen orders.
- Toy 2's image method assumes a perfect conductor, a flat surface and a point source in a uniform medium. Real cortex is folded, anisotropic and layered, and the foil had edges. The depth at which the shunt dies would move with those, and the direction of the two components would not.
- The oversampling argument in toy 3 uses a one-dimensional frame on a 64-point grid as a stand-in for a two-dimensional cortical code. The qualitative result, that a localised atom cannot tile at the critical rate, is a theorem; the factor of four is this grid's number and not the cortex's.
- Toy 3's expansion factor mixes macaque V1 with the human optic nerve. It is reported as an order of magnitude for that reason, and a same-species count would be better.
- Toy 4's Landauer charge is generous to the theory rather than fair to it: Beck and Eccles argue that no energy is needed at all, so charging them anything is already conceding more than they ask. The point of the calculation is that the objection fails even at its strongest.
- Nothing here establishes that any of these thinkers would accept the refinement. Hebb did not propose a timing window, and Koehler did not propose a depth. The claim is only that the refinement is what the idea would have to become to be checked.
- Two of the five primary sources, Lashley 1951 and Sperry 1955, were read by title and citation alone, with no abstract available in the index used. Their content is taken from Hunt and MacIver's 2026 review and Pockett's 2013 one, and that dependence is listed in the open checks.
- **The 1951 null cannot be priced here, and the reason is worth stating.** This study prices its other nulls by their denominators: 1,198 trials for the 1999 ganzfeld, 25 readings for the 2005 mediumship test, 655 electrodes and 31 patients for the 2025 adversarial test (sections 13, 18 and 5). The foil experiment's denominator is its animals, and the paper is read by title only here, so open check 25 records it. A review puts it at two monkeys, one with foil and one with pins (Pockett 2013), which is far too few to rule out a small loss. The rest of what this section can say is geometric: the foil shorted about the top 7 per cent of the cortex's depth and strengthened the component aligned with the apical dendrites, so the question of how large a behavioural deficit the experiment could have detected is still open, and a reader should not take "no effect was found" to mean no effect of any size would have shown.

### Constraint ledger

| held fixed | what it rules out here | what survives |
|---|---|---|
| F1 no-signalling | not engaged | all fifteen |
| F2 relativistic causality | not engaged | all fifteen |
| F3 energy and Landauer | nothing: Eccles's bias costs $6.8\times10^{-10}$ W | interactionism, on energy grounds |
| F4 decoherence timescales | not engaged by the quantal-release step, which is chemical | Beck and Eccles's tunnelling picture |
| F5 Born-rule statistics | a bias on release probability is a bias on a chemical rate, not on a Born weight | the mechanism, at the cost of its quantum framing |
| F6 field fall-off | Koehler's field at the pial surface, and nothing deeper | the cemi field at depth |
| the uncertainty bound | every window but the Gaussian, as an optimal joint code | the Gabor atom |
| frame stability | a localised code at one atom per sample | the same code with redundancy four |
| a fixed point | Hebb's rule as written | the measured window |
| diagnosticity | Eccles's prediction as evidence for dualism | Eccles's prediction as a measurement |

### In light of the others

Section 11 is the neighbour and the division between them is simple: section 11 holds ideas whose physics was tested and failed, and this section holds ideas whose physics was never stated sharply enough to test. Fechner, Russell and Eddington appear in both, and section 11 is where their fates are recorded.

[4. Electromagnetic field theories](04-cemi-field.md#4-electromagnetic-field-theories-cemi) is the refined form of Koehler, and toy 2 is the reason the refinement is not already refuted. Section 4's own open question, whether a field no larger than one cell's own noise does enough work in an awake cortex, is untouched by anything here: the 1951 experiment barely reached that question.

[6. The free energy principle](06-free-energy.md#6-the-free-energy-principle-and-predictive-processing) is Helmholtz finished, and it is the one case in the table where the refinement is complete and uncontested as history, whatever one thinks of the theory.

[5. Global workspace](05-global-workspace.md#5-global-neuronal-workspace-gnw) and [26. Recurrent processing](26-recurrent-processing.md#26-recurrent-processing-theory) carry the measured version of James's specious present, and toy 5's reach calculation uses section 5's conduction velocities, so the Hebbian result and the workspace result rest on the same measurements.

[30. Who is conscious](30-animals-and-machines.md#30-who-is-conscious-animals-and-machines) is where Aristotle's claim becomes a question with an answer, because substrate independence is exactly the hylomorphic thesis stated so that a machine can test it.

[27. Illusionism and the meta-problem](27-illusionism-meta-problem.md#27-illusionism-and-the-meta-problem) is where Leibniz's mill still bites, and toy 1 does not settle it. Sizing the mill explains why a visitor sees nothing; it does not explain why there is something it is like to be the mill. The bandwidth result removes one bad reason for the hard problem and leaves the problem.

[32. Witnessing past and present](32-witnessing-past-and-present.md#32-if-knowing-reached-past-events-and-the-distant-present-what-record-would-be-read) and [33. Which universe](33-which-universe.md#33-if-the-whole-package-were-true-which-universe-would-it-have-to-be) share toy 1's structure: a demand compared against the 10 bits a second a person can report. Three independent arguments in this study now turn on that one figure, which is why it is in the shared-quantity registry.

[3. Observer-based quantum mechanics](03-observer-quantum.md#3-observer-based-quantum-mechanics) is where Bohm's mechanics lives, and the point made here is narrow: Bohmian mechanics reproduces standard quantum predictions by construction, so the implicate order adds no test about mind even though the mechanics is a serious interpretation.

**Where it conflicts.** With [section 35](35-where-consciousness-came-from.md#35-where-consciousness-came-from-three-clocks-two-shapes-and-what-would-settle-it), whose clocks look for consciousness arriving as a brain develops. The filter idea refined here has the brain narrowing something that was there already, so it reads the same clocks as an opening and not a start.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_leibniz_mill_sized.py`](../toys/34_older_ideas_refined/01_leibniz_mill_sized.py) | Leibniz's mill, built to scale, and what the walker could see. |
| 2 | [`02_kohler_field_and_the_foil.py`](../toys/34_older_ideas_refined/02_kohler_field_and_the_foil.py) | Koehler's cortical field, and what the 1951 gold foil actually did. |
| 3 | [`03_pribram_hologram_to_gabor.py`](../toys/34_older_ideas_refined/03_pribram_hologram_to_gabor.py) | Pribram's hologram, refined to the Gabor code that was measured. |
| 4 | [`04_eccles_interaction_priced.py`](../toys/34_older_ideas_refined/04_eccles_interaction_priced.py) | Eccles's dualist interactionism, priced in bits, watts and trials. |
| 5 | [`05_hebb_rule_to_stdp.py`](../toys/34_older_ideas_refined/05_hebb_rule_to_stdp.py) | Hebb's rule, refined by the window that was measured fifty years later. |

<details>
<summary><b>Level 1: <code>01_leibniz_mill_sized.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - Leibniz's mill, built to scale, and what the walker could see.
Status: [Proposed here] for the sizing and the bandwidth gap; the brain's own counts are
[Established] and sourced in section 2.

In the Monadology (1714, section 17) Leibniz asks us to imagine a machine whose
structure produces thought and feeling, enlarged until one could walk inside it
"as into a mill". On entering, he says, "we should only find pieces working upon
one another, and never anything by which to explain a perception". The argument
is still made in the same shape: you can see the mechanism or the experience,
never both, so the mechanism cannot be the experience.

The argument has never been given a size. This toy gives it one, because the
size decides what the walker could see. Take the brain's synaptic events a
second, implement each by a mechanical part working at a mechanical rate, and
ask three things.

    How big is the mill?
    How long does it take to walk across?
    How much of its state can a visitor take in while inside?

The third question is the one that settles it, and the study already has the
number it needs: a person gets about 10 bits a second out, whatever they are
looking at (section 32). A mill that changes faster than a visitor can read is
a mill in which the visitor sees parts, and would see parts whatever the parts
were doing, because nothing about perception is being tested.

The output is the size table, the walk, and the reading gap.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

SYNAPSES = 1.5e14          # synapses in a human brain, the usual order (section 2)
MEAN_RATE = 4.0            # Hz, a mean cortical firing rate in the measured range
WALK_SPEED = 1.4           # m/s, an ordinary walking pace
REPORT_RATE = 10.0         # bits a second a person can report (section 32)
GAMMA_CYCLE = 0.025        # s, one gamma cycle, the fastest the state is said to turn over
YEAR = 3.156e7             # s

# Each row is a way of building one part: how fast it works and how much room it takes.
BUILDS = [
    ("brass linkage, 1 cm cube", 100.0, 1.0e-6),
    ("fast linkage, 1 mm cube", 100.0, 1.0e-9),
    ("slow linkage, 1 cm cube", 10.0, 1.0e-6),
    ("relay, 1 kHz, 1 cm cube", 1000.0, 1.0e-6),
]


def events_per_second(synapses=SYNAPSES, rate=MEAN_RATE):
    """Synaptic events a second: the work the mill has to reproduce."""
    return synapses * rate


def mill_size(parts, volume_per_part):
    """Volume of the mill, and the side of a cube holding it."""
    volume = parts * volume_per_part
    return volume, volume ** (1.0 / 3.0)


def size_block():
    ev = events_per_second()
    print(f"synaptic events a second to reproduce: {ev:.2e}"
          f"  ({SYNAPSES:.1e} synapses at {MEAN_RATE:.0f} Hz)")
    print(f"\n{'build':26s} {'parts':>10s} {'volume (m^3)':>13s} {'cube side (m)':>14s} "
          f"{'walk across':>12s}")
    rows = []
    for name, f_mech, vol in BUILDS:
        parts = ev / f_mech
        volume, side = mill_size(parts, vol)
        walk = side / WALK_SPEED
        print(f"{name:26s} {parts:10.2e} {volume:13.2e} {side:14.4g} {walk:9.0f} s")
        rows.append((name, parts, side, walk))
    print("the mill is a building, not a planet: at a centimetre a part and a hundred working")
    print("strokes a second it is a cube under 200 m on a side, and a walk across takes minutes")
    return rows


def reading_block():
    """What a visitor could take in while inside, against what the mill is doing."""
    ev = events_per_second()
    parts = ev / 100.0
    state_bits = parts                      # one bit a part, the most generous reading
    seconds = state_bits / REPORT_RATE
    behind = seconds / GAMMA_CYCLE
    print(f"\nwhat the walker could see")
    print(f"  the mill's state, at one bit a part: {state_bits:.2e} bits")
    print(f"  a visitor gets {REPORT_RATE:.0f} bits a second out, so one snapshot takes"
          f" {seconds:.3e} s = {seconds / YEAR:.3e} years")
    print(f"  the mill turns its state over every {GAMMA_CYCLE * 1e3:.0f} ms, so the visitor")
    print(f"  is behind by a factor of {behind:.3e}")
    print(f"  put the other way: in one gamma cycle the visitor reads"
          f" {REPORT_RATE * GAMMA_CYCLE:.2f} bits of {state_bits:.1e}")
    assert behind > 1e12, "the gap should be twelve orders or more"
    print("so the walker sees parts. That is what a 13-order reading gap looks like from inside,")
    print("and it would look the same in a mill that did nothing at all, which is why the")
    print("observation settles nothing about whether the mechanism is the perception")
    return state_bits, seconds, behind


def what_would_change_it():
    """How much bandwidth a visitor would need to see a whole state inside one cycle."""
    ev = events_per_second()
    state_bits = ev / 100.0
    needed = state_bits / GAMMA_CYCLE
    print(f"\nwhat it would take to see the state whole, once a cycle:"
          f" {needed:.2e} bits a second")
    print(f"  that is {needed / REPORT_RATE:.1e} times human report, and"
          f" {needed / 1e9:.2e} Gbit/s, which is engineering rather than metaphysics")
    print("  the refined claim is therefore a prediction, not an intuition: a visitor given that")
    print("  bandwidth either reports the perception or does not, and nobody has said which")
    print("  Leibniz's own answer is that no bandwidth helps, and that is what makes his version")
    print("  of the argument unfalsifiable rather than wrong")
    return needed


def main(quick=False):
    print(toy_title(__file__))
    rows = size_block()
    state_bits, seconds, behind = reading_block()
    needed = what_would_change_it()

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4.2))
    names = [r[0].split(",")[0] for r in rows]
    sides = [r[2] for r in rows]
    ax.barh(names, sides, color="steelblue")
    ax.set_xscale("log")
    ax.set_xlabel("cube side (m)")
    ax.set_title("How big the mill has to be")
    for y, s in enumerate(sides):
        ax.text(s * 1.1, y, f"{s:.3g} m", va="center", fontsize=8)

    labels = ["human report", "seeing the state\nonce a cycle"]
    rates = [REPORT_RATE, needed]
    bx.bar(labels, rates, color=["darkorange", "seagreen"])
    bx.set_yscale("log")
    bx.set_ylabel("bits a second")
    bx.set_title(f"The reading gap: {behind:.1e}")
    for x, r in enumerate(rates):
        bx.text(x, r * 1.5, f"{r:.2e}", ha="center", fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 34/01 -v`:

```text
Leibniz's mill, built to scale, and what the walker could see
synaptic events a second to reproduce: 6.00e+14  (1.5e+14 synapses at 4 Hz)

build                           parts  volume (m^3)  cube side (m)  walk across
brass linkage, 1 cm cube     6.00e+12      6.00e+06          181.7       130 s
fast linkage, 1 mm cube      6.00e+12      6.00e+03          18.17        13 s
slow linkage, 1 cm cube      6.00e+13      6.00e+07          391.5       280 s
relay, 1 kHz, 1 cm cube      6.00e+11      6.00e+05          84.34        60 s
the mill is a building, not a planet: at a centimetre a part and a hundred working
strokes a second it is a cube under 200 m on a side, and a walk across takes minutes

what the walker could see
  the mill's state, at one bit a part: 6.00e+12 bits
  a visitor gets 10 bits a second out, so one snapshot takes 6.000e+11 s = 1.901e+04 years
  the mill turns its state over every 25 ms, so the visitor
  is behind by a factor of 2.400e+13
  put the other way: in one gamma cycle the visitor reads 0.25 bits of 6.0e+12
so the walker sees parts. That is what a 13-order reading gap looks like from inside,
and it would look the same in a mill that did nothing at all, which is why the
observation settles nothing about whether the mechanism is the perception

what it would take to see the state whole, once a cycle: 2.40e+14 bits a second
  that is 2.4e+13 times human report, and 2.40e+05 Gbit/s, which is engineering rather than metaphysics
  the refined claim is therefore a prediction, not an intuition: a visitor given that
  bandwidth either reports the perception or does not, and nobody has said which
  Leibniz's own answer is that no bandwidth helps, and that is what makes his version
  of the argument unfalsifiable rather than wrong
```

![Leibniz's mill, built to scale, and what the walker could see](../figures/34_older_ideas_refined/01_leibniz_mill_sized.png)

*Limits:* The mill's size depends on the part size and switching rate chosen, which are stand-ins and not engineering figures; the 10 bits a second is a report limit, so a wider awareness than report would narrow the gap, though not by thirteen orders; the state is counted as one bit per synaptic event, which is an upper bound on what a snapshot would need to carry

</details>

<details>
<summary><b>Level 2: <code>02_kohler_field_and_the_foil.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - Koehler's cortical field, and what the 1951 gold foil actually did.
Status: [Proposed here] for the shunt depths; the image method, the 1951 experiment and the
conductivities are [Established] and sourced.

Gestalt psychology said the brain represents a figure as a field: not a code in
cells but a continuous electrical pattern whose shape matches the percept's.
Koehler called this isomorphism. It was taken to have been refuted in 1951,
when Lashley, Chow and Semmes laid gold foil on the visual cortex of one monkey
and pushed gold pins into that of another, expecting to short out any such
field, and found no loss of visual function. Sperry, Miner and Myers followed in 1955 with sub-pial
slicing and tantalum wires, with the same outcome. Field accounts of the cortex
were dropped for forty years, and have come back as section 4's cemi field.

This toy asks what a conductor on the pial surface does to a field generated by
a source inside the tissue below it, because that is the question the 1951
design turned on and nobody put a number on it. A perfect conductor is a
surface of constant potential, so the field has to meet it at a right angle:
the method of images puts a negative image source at the mirror depth, and the
two together give the field everywhere in the tissue.

Two components come apart, and they behave in opposite ways.

    tangential  along the cortical surface, the component a figure's pattern
                would run in, and the one a conductor shorts
    normal      across the cortical sheet, the component aligned with
                pyramidal apical dendrites, and the one a conductor doubles

The output is the depth profile of each, the depth at which the shunt has half
recovered, and what fraction of cortical thickness that is.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

SOURCE_DEPTH = 1.25e-3     # m, a source at mid-cortical depth
OFFSET = 5.0e-4            # m, the lateral offset the field is read at
CORTEX = 2.5e-3            # m, cortical thickness, the usual order
SIGMA_GOLD = 4.52e7        # S/m, gold at 20 C (resistivity 2.21e-8 ohm m)
SIGMA_GREY = (0.1, 0.3)    # S/m, grey matter, the range the literature gives
THRESHOLD = 1.0            # mV/mm, the field that changes spiking (section 4)


def potential(rho, z, d, with_conductor):
    """Potential of a unit point current source at depth d, up to 1/(4 pi sigma).

    With the conductor, the negative image at mirror depth makes the plane an
    equipotential, which is what a conductor is.
    """
    out = 1.0 / np.sqrt(rho ** 2 + (z - d) ** 2)
    if with_conductor:
        out = out - 1.0 / np.sqrt(rho ** 2 + (z + d) ** 2)
    return out


def components(z, d=SOURCE_DEPTH, rho=OFFSET, h=1.0e-7):
    """Tangential and normal field magnitudes, with the conductor and without."""
    out = {}
    for wc in (True, False):
        e_norm = -(potential(rho, z + h, d, wc) - potential(rho, z - h, d, wc)) / (2 * h)
        e_tang = -(potential(rho + h, z, d, wc) - potential(rho - h, z, d, wc)) / (2 * h)
        out[wc] = (abs(e_tang), abs(e_norm))
    return out


def ratios(z):
    c = components(z)
    return (c[True][0] / c[False][0], c[True][1] / c[False][1])


def conductivity_block():
    lo, hi = SIGMA_GOLD / SIGMA_GREY[1], SIGMA_GOLD / SIGMA_GREY[0]
    print(f"gold {SIGMA_GOLD:.2e} S/m against grey matter {SIGMA_GREY[0]} to {SIGMA_GREY[1]} S/m:"
          f" a ratio of {lo:.2e} to {hi:.2e}")
    print("so the foil is an equipotential to better than a part in a hundred million, and the")
    print("question is not whether it is a good conductor but how far its influence reaches")
    assert lo > 1e8, "the contrast should be eight orders or more"
    return lo, hi


def depth_block():
    depths = np.array([0.02, 0.05, 0.1, 0.16, 0.25, 0.5, 1.0, 1.5, 2.0, 2.5]) * 1e-3
    print(f"\nfield left under the foil, as a percentage of the no-foil value")
    print(f"  source at {SOURCE_DEPTH * 1e3:.2f} mm, read {OFFSET * 1e3:.1f} mm to the side")
    print(f"{'depth (mm)':>11s} {'tangential':>12s} {'normal':>10s}")
    for z in depths:
        t, n = ratios(z)
        print(f"{z * 1e3:11.2f} {t * 100:11.1f} % {n * 100:9.1f} %")
    return depths


def recovery_depth():
    """Depth at which the tangential field is back to half its no-foil value."""
    zs = np.linspace(1.0e-6, 1.0e-3, 4000)
    ts = np.array([ratios(z)[0] for z in zs])
    k = int(np.argmax(ts >= 0.5))
    z_half = zs[k]
    print(f"\nthe tangential field is back to half at {z_half * 1e6:.0f} micrometres,"
          f" which is {z_half / CORTEX * 100:.1f} % of cortical thickness")
    # Read the deep comparison a quarter of a millimetre above the source, not at it:
    # at the source depth itself the no-foil normal field passes through zero as it
    # changes sign, so the ratio there is a division by zero and means nothing.
    z_deep = SOURCE_DEPTH - 2.5e-4
    deep_t, deep_n = ratios(z_deep)
    print(f"  at {z_deep * 1e3:.2f} mm, the depth of layer 5 somata, the tangential field is"
          f" {deep_t * 100:.0f} % of its no-foil value and the normal field {deep_n * 100:.0f} %")
    print("  the normal component is not removed at all: right under the foil it is nearly")
    print("  doubled, because field lines have to enter a conductor at a right angle, and that")
    print("  is the component running along pyramidal apical dendrites")
    assert z_half < 3.0e-4, "the shunt should die within a third of a millimetre"
    assert ratios(1.0e-5)[1] > 1.5, "the normal field should be enhanced at the surface"
    return z_half, deep_t, deep_n


def what_it_means(z_half):
    frac = z_half / CORTEX
    print(f"\nwhat the 1951 result can and cannot support")
    print(f"  it more than halved the tangential field in the top {frac * 100:.0f} % of the cortex's depth")
    print(f"  and left at least half of it standing in the other {(1 - frac) * 100:.0f} %, nearly all of it"
          " below half a millimetre")
    print(f"  a field account that puts the work at any depth below"
          f" {z_half * 1e3:.2f} mm predicts exactly what was seen")
    print("  so the foil refuted the surface version and was read as refuting all of them")
    print("  the refined claim states a depth and a component, which makes it testable by")
    print(f"  conductors through the full {CORTEX * 1e3:.1f} mm. About a dozen pins were tried in 1951, with")
    print("  no loss of sight and no check that they disturbed the field; closely spaced ones,")
    print("  with the field measured, are the experiment still owed")
    print(f"  the threshold the shunt has to cross is section 4's {THRESHOLD:.0f} mV/mm, which is")
    print("  a property of tissue, so a weaker field is not rescued by a better conductor")


def main(quick=False):
    print(toy_title(__file__))
    conductivity_block()
    depth_block()
    z_half, deep_t, deep_n = recovery_depth()
    what_it_means(z_half)

    zs = np.linspace(5.0e-6, CORTEX, 300 if quick else 1200)
    tang = np.array([ratios(z)[0] for z in zs]) * 100
    norm = np.array([ratios(z)[1] for z in zs]) * 100

    fig, ax = plt.subplots(figsize=(7.6, 4.4))
    ax.plot(zs * 1e3, tang, color="steelblue", label="tangential (along the sheet)")
    ax.plot(zs * 1e3, norm, color="indianred", label="normal (across the sheet)")
    ax.axhline(100, color="grey", lw=0.8, ls=":")
    ax.axvline(z_half * 1e3, color="seagreen", lw=0.9, ls="--",
               label=f"half recovered, {z_half * 1e6:.0f} um")
    ax.set(xlabel="depth below the foil (mm)",
           ylabel="per cent of the no-foil field",
           title="What a conductor on the pia does to a field made below it")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 34/02 -v`:

```text
Koehler's cortical field, and what the 1951 gold foil actually did
gold 4.52e+07 S/m against grey matter 0.1 to 0.3 S/m: a ratio of 1.51e+08 to 4.52e+08
so the foil is an equipotential to better than a part in a hundred million, and the
question is not whether it is a good conductor but how far its influence reaches

field left under the foil, as a percentage of the no-foil value
  source at 1.25 mm, read 0.5 mm to the side
 depth (mm)   tangential     normal
       0.02         7.9 %     195.1 %
       0.05        18.7 %     188.1 %
       0.10        33.9 %     177.6 %
       0.16        48.5 %     166.6 %
       0.25        64.6 %     153.0 %
       0.50        87.9 %     128.3 %
       1.00        98.6 %     112.8 %
       1.50        99.2 %      91.2 %
       2.00        97.9 %      91.1 %
       2.50        95.5 %      86.5 %

the tangential field is back to half at 167 micrometres, which is 6.7 % of cortical thickness
  at 1.00 mm, the depth of layer 5 somata, the tangential field is 99 % of its no-foil value and the normal field 113 %
  the normal component is not removed at all: right under the foil it is nearly
  doubled, because field lines have to enter a conductor at a right angle, and that
  is the component running along pyramidal apical dendrites

what the 1951 result can and cannot support
  it more than halved the tangential field in the top 7 % of the cortex's depth
  and left at least half of it standing in the other 93 %, nearly all of it below half a millimetre
  a field account that puts the work at any depth below 0.17 mm predicts exactly what was seen
  so the foil refuted the surface version and was read as refuting all of them
  the refined claim states a depth and a component, which makes it testable by
  conductors through the full 2.5 mm. About a dozen pins were tried in 1951, with
  no loss of sight and no check that they disturbed the field; closely spaced ones,
  with the field measured, are the experiment still owed
  the threshold the shunt has to cross is section 4's 1 mV/mm, which is
  a property of tissue, so a weaker field is not rescued by a better conductor
```

![Koehler's cortical field, and what the 1951 gold foil actually did](../figures/34_older_ideas_refined/02_kohler_field_and_the_foil.png)

*Limits:* The image method assumes a perfect conductor on a flat, infinite surface with a point source in a uniform isotropic medium; real cortex is folded, anisotropic and layered, the foil had edges, and the source is a current dipole rather than a monopole; the depth at which the shunt dies would move with each of those, while the opposite signs of the two components would not

</details>

<details>
<summary><b>Level 3: <code>03_pribram_hologram_to_gabor.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - Pribram's hologram, refined to the Gabor code that was measured.
Status: [Established] for the uncertainty bound and the measured receptive fields;
[Proposed here] for the frame test and the oversampling requirement.

Karl Pribram's holonomic brain theory said the cortex stores and recalls by
something like holography: the image is spread as a transform across the tissue,
so that any piece of it can reconstruct the whole, blurred. It was built on
Dennis Gabor's work, and Gabor invented holography, so the lineage is direct.
The theory was dismissed because the strong form is wrong, and that threw out
the part that turned out to be right.

The part that turned out right is the Gabor function itself. Gabor showed in
1946 that a signal cannot be sharp in position and in frequency at once, and
that one shape sits exactly at the floor of that trade-off: a Gaussian times a
sinusoid. Marcelja reported in 1980 that measured cortical simple cell receptive
fields "conform closely to the functional form of Gabor elementary signals", and
Daugman showed in 1985 that the two-dimensional version attains the theoretical
lower limit of joint uncertainty and describes real cortical fields.

So the cortex does use Gabor atoms. It does not use a hologram. This toy
separates the two, because they differ in exactly one respect that experiment
can see: whether an atom is localized.

    hologram       atoms are pure sinusoids, spread over the whole field, so
                   every cell carries something about every point
    Gabor code      atoms are patches, so a cell carries one place and one scale

The output measures the uncertainty product for six windows, shows that a
hard-edged field has no finite bandwidth at all, and runs the frame test that
makes a structural prediction the hologram does not: a localized code must
carry more channels than the critical count.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

FLOOR = 0.5                # the Gabor limit for dx * dk, with k in radians
CARRIER = 4.0              # rad per unit length, the atom's spatial frequency
V1_NEURONS = 4.16e8        # macaque V1, design-based stereology (Giannaris 2012)
NERVE_AXONS = 1.2e6        # human optic nerve axons, a review's figure (Sadun 2011)


def widths(f, x):
    """Second-moment width in space and in angular frequency."""
    p = np.abs(f) ** 2
    p = p / p.sum()
    xbar = (x * p).sum()
    dx = np.sqrt(((x - xbar) ** 2 * p).sum())
    k = 2 * np.pi * np.fft.fftfreq(len(x), d=x[1] - x[0])
    q = np.abs(np.fft.fft(f)) ** 2
    q = q / q.sum()
    kbar = (k * q).sum()
    dk = np.sqrt(((k - kbar) ** 2 * q).sum())
    return dx, dk


def windows(x):
    return {
        "gaussian (Gabor)": np.exp(-x ** 2 / 2.0),
        "raised cosine": np.where(np.abs(x) <= 2.0, 0.5 * (1 + np.cos(np.pi * x / 2.0)), 0.0),
        "triangular": np.clip(1 - np.abs(x) / 2.0, 0, None),
        "lorentzian": 1.0 / (1 + (x / 0.8) ** 2),
        "exponential": np.exp(-np.abs(x) / 0.8),
        "boxcar": (np.abs(x) <= 1.2).astype(float),
    }


def uncertainty_block(n=8192, span=80.0):
    x = np.linspace(-span / 2, span / 2, n, endpoint=False)
    carrier = np.exp(1j * CARRIER * x)
    print("the joint uncertainty product, measured from each window's own moments")
    print(f"{'window':>18s} {'dx':>8s} {'dk (rad)':>10s} {'product':>9s} {'over the floor':>16s}")
    out = {}
    for name, w in windows(x).items():
        dx, dk = widths(w * carrier, x)
        out[name] = dx * dk
        print(f"{name:>18s} {dx:8.4f} {dk:10.4f} {dx * dk:9.4f} {dx * dk / FLOOR:15.2f}x")
    gab = out["gaussian (Gabor)"]
    print(f"  the floor is {FLOOR}, and the Gaussian sits on it"
          f"{', to rounding' if abs(gab - FLOOR) < 1e-9 else f' to within {abs(gab - FLOOR):.1e}'}")
    print("  no other shape reaches it, so a cortex that wanted the best joint code at all")
    print("  would have to use this one, which is what was measured thirty years later")
    assert abs(gab - FLOOR) < 1e-4, "the Gaussian window should sit on the floor"
    assert min(v for k, v in out.items() if k != "gaussian (Gabor)") > FLOOR
    return out


def boxcar_block():
    print("\na hard-edged receptive field has no finite bandwidth at all")
    print(f"{'grid points':>12s} {'dk (rad)':>10s}")
    vals = []
    for n in (2048, 4096, 8192, 16384, 32768):
        x = np.linspace(-40.0, 40.0, n, endpoint=False)
        f = (np.abs(x) <= 1.2).astype(float) * np.exp(1j * CARRIER * x)
        dk = widths(f, x)[1]
        vals.append(dk)
        print(f"{n:12d} {dk:10.3f}")
    print("  the width does not settle: it grows as the square root of the resolution, which")
    print("  is what a divergent second moment looks like on a finite grid")
    print("  so a cell with a sharp border is not a slightly worse Gabor atom, it is off the")
    print("  scale, and the measured fields have smooth borders")
    assert vals[-1] > 3 * vals[0], "the boxcar bandwidth should keep growing"
    return vals


def frame_block(size=64, sigma=2.5):
    """How well a lattice of Gabor atoms can represent an arbitrary signal."""
    n = np.arange(size)
    wrapped = np.minimum((n - size // 2) % size, (size // 2 - n) % size)
    g = np.exp(-wrapped ** 2 / (2 * sigma ** 2))
    print("\nhow many atoms a localized code needs, on a grid of 64 points")
    print(f"{'spacing':>18s} {'atoms per point':>16s} {'conditioning':>14s}")
    rows = []
    for a, b in [(8, 8), (8, 4), (4, 4), (4, 2), (2, 2)]:
        atoms = []
        for s in range(0, size, a):
            gs = np.roll(g, s - size // 2)
            for m in range(0, size, b):
                atoms.append(gs * np.exp(2j * np.pi * m * n / size))
        sv = np.linalg.svd(np.array(atoms).T, compute_uv=False)
        ratio = (sv.max() / max(sv.min(), 1e-300)) ** 2
        red = len(atoms) / size
        rows.append((red, ratio))
        shown = "singular (> 1e10)" if ratio > 1e10 else f"{ratio:.3g}"
        print(f"{f'{a} by {b}':>18s} {red:16.0f} {shown:>14s}")
    crit = rows[0][1]
    print("  at one atom per point the system is singular, which means")
    print("  that no stable reconstruction exists: a well-localized atom cannot tile space and")
    print("  frequency at the critical rate, and the computation shows it without being told")
    print("  The singular row deliberately prints no value, and this is a correction of")
    print("  25 December 2026. A singular matrix has no finite conditioning, so any number")
    print("  printed there reports the smallest singular value the machine's arithmetic")
    print("  happened to produce: the run that built version 1.0.0 printed 2.4e+34 and the")
    print("  next rebuild printed 4.7e+33 from identical input, a factor of 5 apart. The")
    print("  study quoted the first of those to two significant figures. Printing a")
    print("  threshold instead keeps this toy's output the same on every machine, which")
    print("  the build's own drift check needs and did not have.")
    print(f"  two atoms per point brings it to {rows[1][1]:.2f} and four to {rows[2][1]:.3f}")
    print("  so a Gabor code has to carry several times more channels than the bare count")
    assert crit > 1e10, "the critical lattice should come out singular"
    assert rows[2][1] < 1.2, "four-fold redundancy should be well conditioned"
    return rows


def consequences(rows):
    need = rows[2][0]
    print("\nwhat each version predicts, and which one the anatomy and the clinic match")
    print(f"  the hologram needs no expansion at all, because a delocalized atom tiles at the")
    print("  critical rate without trouble: that is the one case where the frame stays stable")
    print(f"  the Gabor code needs about {need:.0f} atoms per input sample, from the test above")
    expansion = V1_NEURONS / NERVE_AXONS
    print(f"  the cortex has room: {V1_NEURONS:.2e} V1 neurons against"
          f" {NERVE_AXONS:.1e} optic nerve axons")
    print(f"  is a factor of {expansion:.0f}, which clears the requirement"
          f" {expansion / need:.0f} times over")
    print("  these two counts come from different species, so read the factor as an order of")
    print("  magnitude and not as a measurement; the requirement is cleared either way")
    print("  the decisive difference is damage, and it has already been run. A hologram puts")
    print("  something about every point in every cell, so losing cells blurs the whole field")
    print("  and takes no part of it away. A Gabor code puts one place in each cell, so losing")
    print("  a patch of cells takes that place away entirely. Cortical damage gives a scotoma,")
    print("  a hole at a definite position, which is the local code's signature and not the")
    print("  hologram's, and that is why the strong form is gone and the atom remains")
    print("  the refined claim is therefore narrow and already supported: the cortex uses the")
    print("  minimum-uncertainty atom, locally, with redundancy. The part of Pribram worth")
    print("  keeping is the transform, and the part to drop is the word whole")
    assert expansion > need, "the measured expansion should clear the derived requirement"
    return expansion


def main(quick=False):
    print(toy_title(__file__))
    products = uncertainty_block(n=2048 if quick else 8192)
    boxcar_block()
    rows = frame_block()
    consequences(rows)

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.2))
    names = list(products)
    vals = [products[k] / FLOOR for k in names]
    colours = ["seagreen"] + ["steelblue"] * (len(names) - 2) + ["indianred"]
    ax.barh(range(len(names)), vals, color=colours)
    ax.axvline(1.0, color="black", lw=0.9, ls="--", label="the Gabor floor")
    ax.set(yticks=range(len(names)), xlabel="joint uncertainty, in units of the floor",
           title="Only one window shape sits on the floor")
    ax.set_yticklabels(names, fontsize=8)
    ax.legend(fontsize=8)

    reds = [r[0] for r in rows]
    rats = [max(r[1], 1.0) for r in rows]
    bx.plot(reds, rats, "o-", color="steelblue")
    bx.set(xscale="log", yscale="log", xlabel="atoms per input sample",
           ylabel="conditioning (1 is perfect)",
           title="A localized code cannot tile at the critical rate")
    bx.axhline(1.0, color="grey", lw=0.8, ls=":")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 34/03 -v`:

```text
Pribram's hologram, refined to the Gabor code that was measured
the joint uncertainty product, measured from each window's own moments
            window       dx   dk (rad)   product   over the floor
  gaussian (Gabor)   0.7071     0.7071    0.5000            1.00x
     raised cosine   0.5658     0.9069    0.5131            1.03x
        triangular   0.6325     0.8665    0.5480            1.10x
        lorentzian   0.7898     0.8839    0.6981            1.40x
       exponential   0.5657     1.2544    0.7096            1.42x
            boxcar   0.6907    10.8947    7.5247           15.05x
  the floor is 0.5, and the Gaussian sits on it, to rounding
  no other shape reaches it, so a cortex that wanted the best joint code at all
  would have to use this one, which is what was measured thirty years later

a hard-edged receptive field has no finite bandwidth at all
 grid points   dk (rad)
        2048      5.469
        4096      7.691
        8192     10.895
       16384     15.390
       32768     21.754
  the width does not settle: it grows as the square root of the resolution, which
  is what a divergent second moment looks like on a finite grid
  so a cell with a sharp border is not a slightly worse Gabor atom, it is off the
  scale, and the measured fields have smooth borders

how many atoms a localized code needs, on a grid of 64 points
           spacing  atoms per point   conditioning
            8 by 8                1 singular (> 1e10)
            8 by 4                2           6.47
            4 by 4                4           1.09
            4 by 2                8           1.09
            2 by 2               16              1
  at one atom per point the system is singular, which means
  that no stable reconstruction exists: a well-localized atom cannot tile space and
  frequency at the critical rate, and the computation shows it without being told
  The singular row deliberately prints no value, and this is a correction of
  25 December 2026. A singular matrix has no finite conditioning, so any number
  printed there reports the smallest singular value the machine's arithmetic
  happened to produce: the run that built version 1.0.0 printed 2.4e+34 and the
  next rebuild printed 4.7e+33 from identical input, a factor of 5 apart. The
  study quoted the first of those to two significant figures. Printing a
  threshold instead keeps this toy's output the same on every machine, which
  the build's own drift check needs and did not have.
  two atoms per point brings it to 6.47 and four to 1.089
  so a Gabor code has to carry several times more channels than the bare count

what each version predicts, and which one the anatomy and the clinic match
  the hologram needs no expansion at all, because a delocalized atom tiles at the
  critical rate without trouble: that is the one case where the frame stays stable
  the Gabor code needs about 4 atoms per input sample, from the test above
  the cortex has room: 4.16e+08 V1 neurons against 1.2e+06 optic nerve axons
  is a factor of 347, which clears the requirement 87 times over
  these two counts come from different species, so read the factor as an order of
  magnitude and not as a measurement; the requirement is cleared either way
  the decisive difference is damage, and it has already been run. A hologram puts
  something about every point in every cell, so losing cells blurs the whole field
  and takes no part of it away. A Gabor code puts one place in each cell, so losing
  a patch of cells takes that place away entirely. Cortical damage gives a scotoma,
  a hole at a definite position, which is the local code's signature and not the
  hologram's, and that is why the strong form is gone and the atom remains
  the refined claim is therefore narrow and already supported: the cortex uses the
  minimum-uncertainty atom, locally, with redundancy. The part of Pribram worth
  keeping is the transform, and the part to drop is the word whole
```

![Pribram's hologram, refined to the Gabor code that was measured](../figures/34_older_ideas_refined/03_pribram_hologram_to_gabor.png)

*Limits:* The conditioning printed for the critical lattice is not a figure: the matrix is singular, so the value reports the machine's own floating-point floor and differed by a factor of 5 between the run that built version 1.0.0 and the next rebuild. Only its order of magnitude, and the stable 6.47 and 1.09 beside it, mean anything. The frame test is one-dimensional on a 64-point grid and stands in for a two-dimensional cortical code, so the redundancy of four is this grid's number and not the cortex's, though the singularity at the critical rate is a theorem; the expansion factor mixes macaque V1 neuron counts with human optic nerve axon counts, so it is read as an order of magnitude only

</details>

<details>
<summary><b>Level 4: <code>04_eccles_interaction_priced.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - Eccles's dualist interactionism, priced in bits, watts and trials.
Status: [Proposed here] for the price and the trial count; the quantal release mechanism is
[Established] and sourced to Beck and Eccles 1992. The maturation milestones and the
contested brain-size slope are [Established] as their sources report them, and the test
costs are [Derived here].

John Eccles spent his last years defending the one position almost nobody else
would: that a non-physical mind acts on the brain. The standard objection was
that this breaks conservation of energy, and Eccles's answer, worked out with
the physicist Friedrich Beck, was that it need not, because the brain already
has a step that runs on probability rather than on force. Transmitter release
is quantal and fires with a probability well under one, and Beck and Eccles
modelled it as a tunnelling process. Their proposal was that intention shifts
that probability a little, across the thousands of synapses on a pyramidal
cell, and that no energy has to be delivered to shift a probability.

This toy takes that at its word and charges for it anyway, at Landauer's bound,
as if every biased release were a bit written into the brain. Then it asks how
many trials it would take to see the shift at one synapse.

The result is not the one the textbook objection expects, and it is also not a
rescue. It moves the theory's problem from one place to another.

A second block takes the other old idea that bears on this study: the brain as a filter
on a wider consciousness, which is Bergson's in 1896 and Huxley's "reducing valve" in
1954. Development is where it is decidable, because the filter tightening is measured.
The block sets the three published maturation milestones against each other, prices the
age-graded test the idea implies, and reads the same idea across evolution, where the
claim of a recent fall in brain size is contested in its own literature.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title, KB  # noqa: E402

P_BASE = 0.25              # baseline release probability, well under one as reported
P_SHIFT = 0.26             # the biased probability, a four per cent relative change
SYNAPSES = 1.5e14          # synapses in a human brain, the usual order (section 2)
MEAN_RATE = 4.0            # Hz, a mean cortical firing rate in the measured range
BODY_T = 310.0             # K
BRAIN_W = 20.0             # W, the brain's whole power budget
Z_ALPHA = 2.575829         # one-sided alpha of 0.005, the study's standard
Z_BETA = 0.841621          # 80 per cent power
RATES = (10.0, 1.0, 0.1)   # Hz, stimulation rates paired recordings actually use

# The other old idea that priced out: the brain as a filter on a wider consciousness
# (Bergson 1896, Huxley's "reducing valve" 1954). Development is its decisive test, because
# pruning and myelination are the filter tightening, and both are measured.
MILESTONES = [
    ("auditory cortex, synapse elimination ended by", 12.0),
    ("prefrontal cortex, synapse elimination into midadolescence", 16.0),
    ("association tracts, still maturing past adolescence", 32.0),
]
ADULT_RATE = 0.32      # the hit rate the positive ganzfeld reviews report
CHANCE_RATE = 0.25     # four alternatives
GANZFELD_N = 1198      # trials in the 1999 meta-analysis this study already uses
CHILD_RATES = (0.50, 0.45, 0.40, 0.37, 0.35)
EQUIV_MARGINS = (0.10, 0.07, 0.05)
Z_ALPHA_2 = 1.959964   # two-sided alpha of 0.05, for the brain-size interval
Z_HALF_BETA = 1.281552  # 80 per cent power at true equality, as in toy 30.1
# Villmoare & Grabowski (2022), Frontiers in Ecology and Evolution 10, article 963568:
# a reassessment of DeSilva et al. (2021) on the same 987 fossil and museum specimens.
HOLOCENE_SLOPE = 2.78e-5       # their cranial size units a year, over the last 300 ka
HOLOCENE_SLOPE_ERR = 8.89e-5
HOLOCENE_P = 0.754


def n_two_proportions(p1, p2, z_a=Z_ALPHA, z_b=Z_BETA):
    """Per-arm trials to tell two hit rates apart."""
    pbar = 0.5 * (p1 + p2)
    num = (z_a * np.sqrt(2 * pbar * (1 - pbar))
           + z_b * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return int(np.ceil(num / (p1 - p2) ** 2))


def n_for_agreement(p, margin, z_a=Z_ALPHA, z_b=Z_HALF_BETA):
    """Per-arm trials to show two age bands agree within a margin."""
    return int(np.ceil(2 * p * (1 - p) * (z_a + z_b) ** 2 / margin ** 2))


def filter_block():
    """What the reducing-valve idea owes, and what its own test would cost."""
    print("The reducing valve, and the one measurement that would settle it")
    print("  The idea is that a brain filters a wider consciousness, so loosening the filter")
    print("  lets more through. Development is where it is testable, because the filter")
    print("  tightening is measured: synapses are overproduced and then eliminated, and")
    print("  white matter keeps maturing for two decades after that starts.")
    print("\n  milestone                                                      age")
    for name, age in MILESTONES:
        print(f"  {name:58s} {age:5.1f}")
    spread = MILESTONES[-1][1] - MILESTONES[0][1]
    print(f"  The three run {spread:.0f} years apart, so the model has to name its tissue before")
    print("  it predicts an age at all. No version of it names one.")

    print(f"\n  What an age-graded test costs, against the adult rate of {ADULT_RATE:.2f}:")
    print("  child rate assumed     gap     trials an age band   the 1,198-trial record is")
    rows = []
    for pc in CHILD_RATES:
        n = n_two_proportions(pc, ADULT_RATE)
        rows.append((pc, n))
        print(f"  {pc:10.2f}        {pc - ADULT_RATE:10.2f}   {n:14,d}   {GANZFELD_N / n:10.2f} times it")
    strong = rows[0][1]
    assert strong < GANZFELD_N, "the strong reading must cost less than the record already holds"
    print(f"\n  So the strong reading, a filter wide open in childhood, needs {strong} trials an")
    print(f"  age band, and the record already holds {GANZFELD_N / strong:.1f} times that, spent in this")
    print("  literature without recording anyone's age. The weak readings are the expensive ones.")

    whole = ADULT_RATE - CHANCE_RATE
    print("\n  And the other arm, since no difference is not agreement:")
    for m in EQUIV_MARGINS:
        print(f"    agreement within {m:.2f}: {n_for_agreement(ADULT_RATE, m):,d} trials an age band"
              f"   ({m / whole:.2f} of the whole claimed effect)")
    print(f"  The whole claimed effect is {whole:.2f} over chance, so even the tightest margin")
    print("  priced here is most of it. Showing the rate does not change with age costs more")
    print("  than finding that it does, as it did for the species comparison in section 30.")
    assert min(CHILD_RATES) > CHANCE_RATE, "every assumed child rate must beat chance"

    print("\n  The same idea read across evolution, where the claim is contested in its own")
    print("  literature. One side reports a drop of about a standard deviation in the last")
    print("  10,000 years; the reassessment of the same material reports a slope of")
    print(f"  {HOLOCENE_SLOPE:+.3g} +/- {HOLOCENE_SLOPE_ERR:.3g} a year over 300 ka, p = {HOLOCENE_P:.3f}.")
    hi = HOLOCENE_SLOPE + Z_ALPHA_2 * HOLOCENE_SLOPE_ERR
    lo = HOLOCENE_SLOPE - Z_ALPHA_2 * HOLOCENE_SLOPE_ERR
    print(f"  That puts the true rate between {lo:+.3g} and {hi:+.3g} a year at 95 per cent, which")
    print(f"  over 3,000 years is {lo * 3000:+.3g} to {hi * 3000:+.3g} and over 10,000 years")
    print(f"  {lo * 10000:+.3g} to {hi * 10000:+.3g}, in their own size units.")
    assert lo < 0.0 < hi, "the reassessment's interval must straddle zero"
    print("  Two things follow. The interval straddles zero, so no decrease is established by")
    print("  it, and the point estimate is positive, pointing the other way from the claim")
    print("  though not significantly. And the units are a cranial size variable, not")
    print("  millilitres, so this cannot be set beside the standard-deviation figure without")
    print("  the spread in the same units, which was not read (check 39).")
    return rows, spread




def relative_entropy(p, q):
    """Bits a receiver needs to tell a p-coin from a q-coin, per toss."""
    return p * np.log2(p / q) + (1 - p) * np.log2((1 - p) / (1 - q))


def landauer_j():
    return KB * BODY_T * np.log(2.0)


def cost_block():
    bits = relative_entropy(P_SHIFT, P_BASE)
    print(f"biasing one release from p = {P_BASE} to p = {P_SHIFT}")
    print(f"  that is {relative_entropy(P_SHIFT, P_BASE):.3e} bits of steering, per attempt")
    print(f"  which is {bits * 1e6:.1f} millionths of a bit: a nudge, not a message")

    attempts = SYNAPSES * MEAN_RATE
    rate_bits = attempts * bits
    print(f"\n  across the whole brain, {SYNAPSES:.1e} synapses at {MEAN_RATE:.0f} Hz is"
          f" {attempts:.2e} attempts a second")
    print(f"  steering every one of them costs {rate_bits:.2e} bits a second")

    j = landauer_j()
    watts = rate_bits * j
    print(f"\n  at Landauer's bound, {j:.3e} J a bit at {BODY_T:.0f} K, that is {watts:.2e} W")
    print(f"  against the brain's own {BRAIN_W:.0f} W, a fraction of {watts / BRAIN_W:.1e},"
          f" short by {np.log10(BRAIN_W / watts):.0f} orders")
    print("  so the energy objection has no force. Even charged as information, and charged")
    print("  for every synapse in the head at once, the interaction is free at the brain's")
    print("  own scale. Whatever is wrong with this theory, it is not the energy")
    assert watts / BRAIN_W < 1e-9, "the cost should be many orders under the budget"
    return bits, rate_bits, watts


def trials_block():
    """Trials to see the shift at one synapse, by the study's own power formula."""
    n = n_two_proportions(P_SHIFT, P_BASE)
    print(f"\nseeing the shift at one synapse, at the study's alpha of 0.005 and 80 per cent"
          f" power")
    print(f"  {n:,} trials an arm, both rates being measured, as in section 32's two-arm counts")
    print(f"{'stimulation':>14s} {'recording time':>16s}")
    for r in RATES:
        hours = n / r / 3600.0
        unit = f"{hours:.2f} hours" if hours < 48 else f"{hours / 24:.1f} days"
        print(f"{f'{r:g} Hz':>14s} {unit:>16s}")
    print("  an arm. Paired recordings run in this range, so the two arms together take")
    print("  between an afternoon and ten days at a single synapse")
    assert 4.4e4 < n < 4.5e4, "the trial count should land near forty-four thousand"
    return n


def what_it_settles(n):
    print("\nwhat a result would and would not show")
    print(f"  the experiment is two blocks at one synapse, {n:,} trials each, differing in")
    print("  nothing but whether the animal is about to make the movement that cell serves")
    print("  it has never been run, and nothing but patience stands in the way")
    print("  but a shift would not show a non-physical mind, because every ordinary")
    print("  mechanism predicts the same shift: neuromodulation, presynaptic inhibition and")
    print("  attention all change release probability, and all are physical")
    print("  so the theory's trouble is not that its prediction is too small to measure.")
    print("  Its prediction is measurable and its trouble is that a positive result belongs")
    print("  to the physiology as readily as to the mind. A theory is unfalsifiable when")
    print("  nothing can tell it from its rival, and that is the case here, in the one place")
    print("  where Beck and Eccles made it quantitative")
    print("  the refined version has to say what intention would do that modulation cannot:")
    print("  a different dependence on timing, on the cell's state, or on which synapses move")
    print("  together. Until it says that, the trial count above buys nothing")


# The author asked whether the Tree of Life can be converted into physics principles rather
# than only interpreted. One element of it can be measured rather than argued about: the
# diagram is a graph, so its three-pillar "balance" is either an exact symmetry or it is not,
# and either way the answer is a calculation. The Kircher arrangement is used, ten sefirot
# and the twenty-two paths. What the tradition means by the diagram is a separate matter,
# stated in the section; this block measures the figure and nothing else.
TREE_EDGES = ((1, 2), (1, 3), (1, 6), (2, 3), (2, 4), (2, 6), (3, 5), (3, 6),
              (4, 5), (4, 6), (4, 7), (5, 6), (5, 8), (6, 7), (6, 8), (6, 9),
              (7, 8), (7, 9), (7, 10), (8, 9), (8, 10), (9, 10))
TREE_NODES = 10
PILLAR_SWAP = {1: 1, 2: 3, 3: 2, 4: 5, 5: 4, 6: 6, 7: 8, 8: 7, 9: 9, 10: 10}


def edge_set(edges):
    return {tuple(sorted(e)) for e in edges}


def is_invariant(edges, perm):
    """Does this relabelling leave the graph the same?"""
    es = edge_set(edges)
    return {tuple(sorted((perm[a], perm[b]))) for a, b in es} == es


def automorphisms(edges, n=TREE_NODES):
    """How many relabellings leave the graph unchanged, counting the identity."""
    import itertools
    es = edge_set(edges)
    degree = {i: 0 for i in range(1, n + 1)}
    for a, b in es:
        degree[a] += 1
        degree[b] += 1
    by_degree = {}
    for node, d in degree.items():
        by_degree.setdefault(d, []).append(node)
    originals = list(by_degree.values())
    pools = [list(itertools.permutations(group)) for group in originals]
    found = 0
    for combo in itertools.product(*pools):
        perm = {}
        for group, shuffled in zip(originals, combo):
            perm.update(dict(zip(group, shuffled)))
        if is_invariant(edges, perm):
            found += 1
    return found


def tree_of_life_block(samples=3000, seed=7):
    """Measure the diagram as a graph, and say how special the measurement makes it."""
    import itertools
    import random as _random
    adjacency = np.zeros((TREE_NODES, TREE_NODES))
    for a, b in TREE_EDGES:
        adjacency[a - 1, b - 1] = adjacency[b - 1, a - 1] = 1.0
    degree = adjacency.sum(axis=1)
    laplacian = np.diag(degree) - adjacency
    spectrum = np.sort(np.linalg.eigvalsh(adjacency))
    connectivity = float(np.sort(np.linalg.eigvalsh(laplacian))[1])
    symmetric = is_invariant(TREE_EDGES, PILLAR_SWAP)
    order = automorphisms(TREE_EDGES)
    fixed = sorted(k for k, v in PILLAR_SWAP.items() if k == v)

    _random.seed(seed)
    pairs = list(itertools.combinations(range(1, TREE_NODES + 1), 2))
    with_symmetry = 0
    for _ in range(samples):
        drawn = _random.sample(pairs, len(TREE_EDGES))
        if automorphisms(drawn) > 1:
            with_symmetry += 1
    share = with_symmetry / samples

    print("\nthe Tree of Life measured as a graph, which is the one part that can be")
    print(f"    {TREE_NODES} nodes, {len(TREE_EDGES)} edges, the busiest node carrying"
          f" {int(degree.max())} of them")
    print(f"    the left-right pillar exchange leaves the figure unchanged:"
          f" {'yes' if symmetric else 'no'}")
    print(f"    its whole symmetry group has order {order}, so that exchange is the only"
          f" symmetry there is,")
    print(f"    and the nodes it fixes are exactly the middle pillar, {fixed}")
    print(f"    adjacency spectrum runs {spectrum[0]:.3f} to {spectrum[-1]:.3f};"
          f" algebraic connectivity {connectivity:.4f}")
    print(f"    Of {samples:,} random graphs with the same {TREE_NODES} nodes and"
          f" {len(TREE_EDGES)} edges, {with_symmetry:,}")
    print(f"    have some symmetry, which is {share * 100:.1f} per cent, so one graph in"
          f" {1.0 / share:.1f} does.")
    print("    The honest reading is in two halves. The three-pillar balance is a real")
    print("    symmetry rather than a figure of speech: the exchange is exact and its fixed")
    print("    axis is exactly the middle pillar, which is what a physicist means by a parity")
    print("    symmetry and its invariant subspace. But a symmetry of that kind is not rare")
    print("    enough to be evidence of anything, since about one random graph in six has")
    print("    one, so the measurement supports the translation of the language and not any")
    print("    claim that the figure encodes physics.")
    return order, share, connectivity, float(degree.max())


def main(quick=False):
    print(toy_title(__file__))
    filter_block()
    print()
    bits, rate_bits, watts = cost_block()
    n = trials_block()
    order, share, conn, hub = tree_of_life_block()
    what_it_settles(n)

    shifts = np.linspace(0.251, 0.33, 60 if quick else 400)
    bits_each = np.array([relative_entropy(p, P_BASE) for p in shifts])
    trials = np.array([n_two_proportions(p, P_BASE) for p in shifts])

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.2))
    ax.plot(shifts, bits_each * SYNAPSES * MEAN_RATE * landauer_j(), color="steelblue")
    ax.axhline(BRAIN_W, color="indianred", lw=1.0, ls="--", label=f"the brain's {BRAIN_W:.0f} W")
    ax.set(yscale="log", xlabel="biased release probability",
           ylabel="watts to steer every synapse",
           title="The interaction costs nothing the brain would notice")
    ax.legend(fontsize=8)

    bx.plot(shifts, trials, color="seagreen")
    bx.axvline(P_SHIFT, color="grey", lw=0.9, ls=":", label=f"p = {P_SHIFT}")
    bx.set(yscale="log", xlabel="biased release probability",
           ylabel="trials an arm to see it",
           title="And it is measurable at one synapse")
    bx.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 34/04 -v`:

```text
Eccles's dualist interactionism, priced in bits, watts and trials
The reducing valve, and the one measurement that would settle it
  The idea is that a brain filters a wider consciousness, so loosening the filter
  lets more through. Development is where it is testable, because the filter
  tightening is measured: synapses are overproduced and then eliminated, and
  white matter keeps maturing for two decades after that starts.

  milestone                                                      age
  auditory cortex, synapse elimination ended by               12.0
  prefrontal cortex, synapse elimination into midadolescence  16.0
  association tracts, still maturing past adolescence         32.0
  The three run 20 years apart, so the model has to name its tissue before
  it predicts an age at all. No version of it names one.

  What an age-graded test costs, against the adult rate of 0.32:
  child rate assumed     gap     trials an age band   the 1,198-trial record is
        0.50              0.18              173         6.92 times it
        0.45              0.13              326         3.67 times it
        0.40              0.08              840         1.43 times it
        0.37              0.05            2,110         0.57 times it
        0.35              0.03            5,781         0.21 times it

  So the strong reading, a filter wide open in childhood, needs 173 trials an
  age band, and the record already holds 6.9 times that, spent in this
  literature without recording anyone's age. The weak readings are the expensive ones.

  And the other arm, since no difference is not agreement:
    agreement within 0.10: 648 trials an age band   (1.43 of the whole claimed effect)
    agreement within 0.07: 1,322 trials an age band   (1.00 of the whole claimed effect)
    agreement within 0.05: 2,591 trials an age band   (0.71 of the whole claimed effect)
  The whole claimed effect is 0.07 over chance, so even the tightest margin
  priced here is most of it. Showing the rate does not change with age costs more
  than finding that it does, as it did for the species comparison in section 30.

  The same idea read across evolution, where the claim is contested in its own
  literature. One side reports a drop of about a standard deviation in the last
  10,000 years; the reassessment of the same material reports a slope of
  +2.78e-05 +/- 8.89e-05 a year over 300 ka, p = 0.754.
  That puts the true rate between -0.000146 and +0.000202 a year at 95 per cent, which
  over 3,000 years is -0.439 to +0.606 and over 10,000 years
  -1.46 to +2.02, in their own size units.
  Two things follow. The interval straddles zero, so no decrease is established by
  it, and the point estimate is positive, pointing the other way from the claim
  though not significantly. And the units are a cranial size variable, not
  millilitres, so this cannot be set beside the standard-deviation figure without
  the spread in the same units, which was not read (check 39).

biasing one release from p = 0.25 to p = 0.26
  that is 3.814e-04 bits of steering, per attempt
  which is 381.4 millionths of a bit: a nudge, not a message

  across the whole brain, 1.5e+14 synapses at 4 Hz is 6.00e+14 attempts a second
  steering every one of them costs 2.29e+11 bits a second

  at Landauer's bound, 2.967e-21 J a bit at 310 K, that is 6.79e-10 W
  against the brain's own 20 W, a fraction of 3.4e-11, short by 10 orders
  so the energy objection has no force. Even charged as information, and charged
  for every synapse in the head at once, the interaction is free at the brain's
  own scale. Whatever is wrong with this theory, it is not the energy

seeing the shift at one synapse, at the study's alpha of 0.005 and 80 per cent power
  44,373 trials an arm, both rates being measured, as in section 32's two-arm counts
   stimulation   recording time
         10 Hz       1.23 hours
          1 Hz      12.33 hours
        0.1 Hz         5.1 days
  an arm. Paired recordings run in this range, so the two arms together take
  between an afternoon and ten days at a single synapse

the Tree of Life measured as a graph, which is the one part that can be
    10 nodes, 22 edges, the busiest node carrying 8 of them
    the left-right pillar exchange leaves the figure unchanged: yes
    its whole symmetry group has order 2, so that exchange is the only symmetry there is,
    and the nodes it fixes are exactly the middle pillar, [1, 6, 9, 10]
    adjacency spectrum runs -2.414 to 4.737; algebraic connectivity 1.2805
    Of 3,000 random graphs with the same 10 nodes and 22 edges, 478
    have some symmetry, which is 15.9 per cent, so one graph in 6.3 does.
    The honest reading is in two halves. The three-pillar balance is a real
    symmetry rather than a figure of speech: the exchange is exact and its fixed
    axis is exactly the middle pillar, which is what a physicist means by a parity
    symmetry and its invariant subspace. But a symmetry of that kind is not rare
    enough to be evidence of anything, since about one random graph in six has
    one, so the measurement supports the translation of the language and not any
    claim that the figure encodes physics.

what a result would and would not show
  the experiment is two blocks at one synapse, 44,373 trials each, differing in
  nothing but whether the animal is about to make the movement that cell serves
  it has never been run, and nothing but patience stands in the way
  but a shift would not show a non-physical mind, because every ordinary
  mechanism predicts the same shift: neuromodulation, presynaptic inhibition and
  attention all change release probability, and all are physical
  so the theory's trouble is not that its prediction is too small to measure.
  Its prediction is measurable and its trouble is that a positive result belongs
  to the physiology as readily as to the mind. A theory is unfalsifiable when
  nothing can tell it from its rival, and that is the case here, in the one place
  where Beck and Eccles made it quantitative
  the refined version has to say what intention would do that modulation cannot:
  a different dependence on timing, on the cell's state, or on which synapses move
  together. Until it says that, the trial count above buys nothing
```

![Eccles's dualist interactionism, priced in bits, watts and trials](../figures/34_older_ideas_refined/04_eccles_interaction_priced.png)

*Limits:* Charging the interaction at Landauer's bound concedes more than Beck and Eccles ask, since they argue no energy is needed; the relative entropy prices distinguishing the biased coin from the unbiased one, which is an information cost and not a mechanism; the trial count is for two measured blocks and assumes independent trials at one synapse, which paired-pulse depression and run-down would spoil. The filter block's adult hit rate of 0.32 is the figure the positive reviews report, not a measurement of this study's, and the child rates are assumptions, since the idea names none: the table shows the cost against each rather than predicting one. The three milestones are ages at which published studies say a process ends, and an age is not a filter setting; nothing here shows that pruning or myelination filters anything. The brain-size interval is read off the reassessment's own slope and error, in its own size units, which cannot be converted to millilitres from what was read (check 39).

</details>

<details>
<summary><b>Level 5: <code>05_hebb_rule_to_stdp.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - Hebb's rule, refined by the window that was measured fifty years later.
Status: [Established] for the measured timing window; [Proposed here] for the simulation and
the reach it implies.

Donald Hebb proposed in 1949 that when one cell repeatedly takes part in firing
another, the connection between them strengthens. It is the most successful
guess in the history of the subject, and as written it cannot work. The order of
firing is only implied, by the words about taking part, and the usual reading
counts any near-coincidence the same; and it has no way down, so connections
can only grow. A network built from it saturates.

What fixed it was a measurement. Bi and Poo reported in 1998 that in cultured
hippocampal neurons the sign depends on order: potentiation when the
postsynaptic cell spikes within about 20 ms after the presynaptic one,
depression when it spikes within about 20 ms before. They also found that
potentiation appeared only at synapses of relatively low initial strength, and
concluded that "Hebb's rule may need to incorporate a quantitative
consideration of spike timing that reflects the narrow and asymmetric window".

This toy runs Hebb's rule as he wrote it against the rule as it was measured,
on the same spike trains, and then takes the 20 ms seriously as a physical
number: a window that narrow, crossed at a nerve's own speed, sets a distance.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

WINDOW = 0.020             # s, the measured half-window either side of coincidence
TAU = 0.020                # s, the exponential constant of that window
A_PLUS = 0.0045            # potentiation step at a weak synapse
A_MINUS = 0.0045           # depression step at a strong one
POST_RATE = 10.0           # Hz, the postsynaptic cell, held fixed to isolate the rule
PRE_RATE = 10.0            # Hz, each input
DURATION = 200.0           # s of simulated time
LAG = 0.005                # s, the lead a correlated input takes over the post spike
W_START = 0.35             # starting weight, as a fraction of the maximum
BRAIN_LENGTH = 0.17        # m, front to back, the usual order
SLOW_V = 1.31              # m/s, the slowest measured conduction velocity (section 5)
FAST_V = 12.92             # m/s, the fastest measured conduction velocity (section 5)


def trains(correlation, duration, post_times):
    """Pre-synaptic spikes, a given fraction of them locked ahead of the post cell."""
    n_total = int(PRE_RATE * duration)
    n_locked = int(round(correlation * n_total))
    n_locked = min(n_locked, len(post_times))
    # Offsets keep these draws independent of the postsynaptic train, which uses rng().
    locked = post_times[rng(1).choice(len(post_times), n_locked, replace=False)] - LAG
    free = rng(2).uniform(0.0, duration, n_total - n_locked)
    return np.sort(np.concatenate([locked, free]))


def pair_offsets(pre, post):
    """Every pre-post offset inside the window, as post time minus pre time."""
    out = []
    lo = np.searchsorted(pre, post - WINDOW, side="left")
    hi = np.searchsorted(pre, post + WINDOW, side="right")
    for t, a, b in zip(post, lo, hi):
        if b > a:
            out.append(t - pre[a:b])
    return np.concatenate(out) if out else np.zeros(0)


def hebb_as_written(offsets):
    """Any near-coincidence strengthens, whatever the order, with no ceiling."""
    return W_START + A_PLUS * len(offsets)


def hebb_as_measured(offsets):
    """The measured window: sign from the order, size from the current strength."""
    w = W_START
    for dt in offsets:
        if dt > 0:
            w += A_PLUS * np.exp(-dt / TAU) * (1.0 - w)
        else:
            w -= A_MINUS * np.exp(dt / TAU) * w
    return w


def run_block(duration):
    post = np.sort(rng().uniform(0.0, duration, int(POST_RATE * duration)))
    cors = np.array([0.0, 0.05, 0.1, 0.2, 0.4, 0.8])
    print(f"the same spike trains under both rules, {duration:.0f} s at {PRE_RATE:.0f} Hz")
    print(f"{'input locked to post':>21s} {'as Hebb wrote it':>18s} {'as measured':>13s}")
    written, measured = [], []
    for c in cors:
        pre = trains(c, duration, post)
        off = pair_offsets(pre, post)
        w1, w2 = hebb_as_written(off), hebb_as_measured(off)
        written.append(w1)
        measured.append(w2)
        print(f"{f'{c * 100:.0f} per cent':>21s} {w1:18.2f} {w2:13.3f}")
    print(f"  Hebb's rule as written grows even at nothing locked, because an unordered")
    print(f"  coincidence counts as much as an ordered one and nothing pulls back:"
          f" it reaches {written[0]:.2f}")
    print(f"  the measured rule drifts from its starting weight of {W_START:.2f} to"
          f" {measured[0]:.3f} when nothing")
    print(f"  is locked, and climbs with the locked fraction to {measured[-1]:.3f},"
          f" and it cannot pass 1")
    assert written[0] - W_START > 5 * abs(measured[0] - W_START), "the unrefined rule should grow without correlation"
    assert measured[-1] < 1.0, "the measured rule should stay bounded"
    assert measured[-1] > measured[0], "the measured rule should still learn correlation"
    return cors, np.array(written), np.array(measured)


def no_fixed_point(duration):
    """Double the running time and see which rule notices."""
    print(f"\nthe same test run for twice as long, {duration:.0f} s against"
          f" {duration * 2:.0f} s, at nothing locked")
    vals = {}
    for d in (duration, duration * 2):
        post = np.sort(rng().uniform(0.0, d, int(POST_RATE * d)))
        off = pair_offsets(trains(0.0, d, post), post)
        vals[d] = (hebb_as_written(off), hebb_as_measured(off))
        print(f"  {d:5.0f} s   as written {vals[d][0]:8.2f}   as measured {vals[d][1]:.3f}")
    r_w = (vals[duration * 2][0] - W_START) / max(vals[duration][0] - W_START, 1e-12)
    print(f"  the written rule's gain doubles with the time, a factor of {r_w:.2f}, so it has")
    per_s = (vals[duration * 2][0] - W_START) / (duration * 2)
    print(f"  no fixed point: run it for an hour and it is near {per_s * 3600:.0f}, for a day near"
          f" {round(per_s * 86400, -2):,.0f},")
    print("  and every synapse in the network ends up at the ceiling together")
    r_m = vals[duration * 2][1] / vals[duration][1]
    print(f"  the measured rule does not grow with the time at all: a factor of {r_m:.2f}"
          f" against")
    print(f"  the written rule's {r_w:.2f}, so it has a fixed point and the written rule has none.")
    print("  On uncorrelated spikes its two halves cancel at half strength, so weights drift")
    print("  there and stay, which is the stability Hebb's version lacked")
    assert r_m < 1.2, r_m
    assert 1.6 < r_w < 2.4, "the written rule's gain should scale with the running time"
    assert abs(vals[duration * 2][1] - vals[duration][1]) < 0.15
    return vals


def reach_block():
    """What a 20 ms window means as a distance, at measured conduction speeds."""
    print(f"\nwhat the {WINDOW * 1e3:.0f} ms window is worth as a distance")
    print(f"{'fibre':>22s} {'speed':>9s} {'reach':>10s} {'of a brain':>12s}")
    for name, v in (("slowest measured", SLOW_V), ("fastest measured", FAST_V)):
        d = v * WINDOW
        print(f"{name:>22s} {f'{v:.2f} m/s':>9s} {f'{d * 100:.1f} cm':>10s}"
              f" {d / BRAIN_LENGTH * 100:11.0f} %")
    print(f"  so on the slowest fibres a Hebbian pair has to sit within"
          f" {SLOW_V * WINDOW * 100:.1f} cm of each other,")
    print(f"  and on the fastest it can span {FAST_V * WINDOW / BRAIN_LENGTH:.1f} brain lengths")
    print("  that is a prediction, not an assumption: which pairs of regions can learn by")
    print("  timing at all is set by how fast the axon between them conducts, and the two")
    print("  measured extremes differ by a factor of ten in reach")
    print("  it also says what long-range association needs. A connection longer than the")
    print("  reach of its own fibre cannot be learned this way, so either the fibre is fast")
    print("  and myelinated or the learning is not Hebbian, and which it is can be looked at")
    assert SLOW_V * WINDOW < BRAIN_LENGTH < FAST_V * WINDOW
    return SLOW_V * WINDOW, FAST_V * WINDOW


def main(quick=False):
    print(toy_title(__file__))
    dur = 40.0 if quick else DURATION
    cors, written, measured = run_block(dur)
    no_fixed_point(dur)
    reach_block()

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.0, 4.2))
    ax.plot(cors * 100, written, "o-", color="indianred", label="as Hebb wrote it")
    ax.plot(cors * 100, measured, "o-", color="steelblue", label="as Bi and Poo measured it")
    ax.axhline(1.0, color="grey", lw=0.8, ls=":", label="the measured ceiling")
    ax.set(yscale="log", xlabel="per cent of input locked ahead of the post cell",
           ylabel="weight after the run",
           title="One rule saturates, the other learns")
    ax.legend(fontsize=8)

    dts = np.linspace(-3 * TAU, 3 * TAU, 200 if quick else 800)
    curve = np.where(dts > 0, A_PLUS * np.exp(-dts / TAU), -A_MINUS * np.exp(dts / TAU))
    bx.plot(dts * 1e3, curve, color="seagreen")
    bx.axhline(0.0, color="black", lw=0.8)
    bx.axvspan(-WINDOW * 1e3, 0, color="indianred", alpha=0.12, label="post leads: weaker")
    bx.axvspan(0, WINDOW * 1e3, color="steelblue", alpha=0.12, label="post follows: stronger")
    bx.set(xlabel="post spike minus pre spike (ms)", ylabel="change in weight",
           title="The window that fixed the rule")
    bx.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 34/05 -v`:

```text
Hebb's rule, refined by the window that was measured fifty years later
the same spike trains under both rules, 200 s at 10 Hz
 input locked to post   as Hebb wrote it   as measured
           0 per cent               3.80         0.458
           5 per cent               4.28         0.521
          10 per cent               4.73         0.589
          20 per cent               5.61         0.662
          40 per cent               7.39         0.775
          80 per cent              10.98         0.863
  Hebb's rule as written grows even at nothing locked, because an unordered
  coincidence counts as much as an ordered one and nothing pulls back: it reaches 3.80
  the measured rule drifts from its starting weight of 0.35 to 0.458 when nothing
  is locked, and climbs with the locked fraction to 0.863, and it cannot pass 1

the same test run for twice as long, 200 s against 400 s, at nothing locked
    200 s   as written     3.80   as measured 0.458
    400 s   as written     7.25   as measured 0.482
  the written rule's gain doubles with the time, a factor of 2.00, so it has
  no fixed point: run it for an hour and it is near 62, for a day near 1,500,
  and every synapse in the network ends up at the ceiling together
  the measured rule does not grow with the time at all: a factor of 1.05 against
  the written rule's 2.00, so it has a fixed point and the written rule has none.
  On uncorrelated spikes its two halves cancel at half strength, so weights drift
  there and stay, which is the stability Hebb's version lacked

what the 20 ms window is worth as a distance
                 fibre     speed      reach   of a brain
      slowest measured  1.31 m/s     2.6 cm          15 %
      fastest measured 12.92 m/s    25.8 cm         152 %
  so on the slowest fibres a Hebbian pair has to sit within 2.6 cm of each other,
  and on the fastest it can span 1.5 brain lengths
  that is a prediction, not an assumption: which pairs of regions can learn by
  timing at all is set by how fast the axon between them conducts, and the two
  measured extremes differ by a factor of ten in reach
  it also says what long-range association needs. A connection longer than the
  reach of its own fibre cannot be learned this way, so either the fibre is fast
  and myelinated or the learning is not Hebbian, and which it is can be looked at
```

![Hebb's rule, refined by the window that was measured fifty years later](../figures/34_older_ideas_refined/05_hebb_rule_to_stdp.png)

*Limits:* The postsynaptic train is held fixed to isolate the plasticity rule, so no feedback onto the post cell is modelled and the runaway shown is the rule's own and not a network's; the step sizes are illustrative, and the reach calculation treats conduction delay as distance over velocity with no synaptic or dendritic delay added, which would shorten every reach

</details>
