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
| Hylomorphism | Aristotle, *De Anima*, c. 350 BC | soul is the form of a living body, not a thing added to it | no account of why some organisations feel like anything | substrate independence: if mind is organisation, the same organisation elsewhere is conscious | [30. Who is conscious](#30-who-is-conscious-animals-and-machines) |
| Dual-aspect monism | Spinoza, *Ethics*, 1677 | one substance, thought and extension as two attributes of it | no observation differs between one substance and two | Russellian monism, which at least locates the gap in physics' silence about intrinsic nature | [9. Consciousness-first](#9-consciousness-first-theories), [11. Abandoned physics](#11-abandoned-and-fringe-physics-that-touched-on-mind) |
| The mill | Leibniz, *Monadology*, 1714 | enlarge a thinking machine and walk in, and you see only parts pushing parts | treats the walker's bandwidth as unlimited, so the failure looks like a fact about mechanism | an observation-bandwidth gap that can be sized | toy 1 |
| Psychophysics | Fechner, 1860 | a law from stimulus to sensation, as the bridge between mind and matter | the logarithm is the wrong function | Stevens' power law, and the measured correlations | [31. Measured correlations](#31-measured-correlations-which-physical-quantities-track-conscious-states), [11. Abandoned physics](#11-abandoned-and-fringe-physics-that-touched-on-mind) |
| The specious present | James, *Principles*, 1890 | the felt present has a width, and the stream is continuous | no number, and no way to separate the width of the present from the width of a report | the measured conscious moment, and the ignition time that fills it | [5. Global workspace](#5-global-neuronal-workspace-gnw), [26. Recurrent processing](#26-recurrent-processing-theory) |
| Unconscious inference | Helmholtz, 1867 | perception is inference from sensations to their likeliest cause | no formalism, so no prediction | the free energy principle, with a quantity to minimise | [6. Free energy](#6-the-free-energy-principle-and-predictive-processing) |
| Duration | Bergson, 1889 | lived time is not clock time and cannot be cut into instants | the lived moment is divisible, and the division has been measured | the gap between the conscious moment, about 0.3 s, and what a clock can split, about 10 ns, which is seven orders wide | [33. Which universe](#33-if-the-whole-package-were-true-which-universe-would-it-have-to-be) |
| Process philosophy | Whitehead, *Process and Reality*, 1929 | reality is occasions of experience, not enduring substances | no quantity anywhere in it | nothing yet, and that is the finding | [7. Panpsychism](#7-panpsychism-and-the-combination-problem) |
| Structural knowledge | Russell 1927, Eddington 1928 | physics gives structure only; the intrinsic nature may be mental | silent about what would differ if it were false | Russellian monism, and the combination problem as its cost | [9. Consciousness-first](#9-consciousness-first-theories) |
| Cell assemblies | Hebb, *The Organization of Behavior*, 1949 | cells that take part in firing a cell strengthen their connection to it | the order of firing only implied, and no way down, so it saturates | the measured timing window, which made the order exact and supplied the way down | toy 5 |
| Mass action | Lashley 1929, 1951 | memory is distributed and cortex is equipotential | equipotentiality is wrong: damage gives localised loss | distributed storage with specialised areas | toy 2, toy 3 |
| Field isomorphism | Koehler, 1920s to 1940s | the brain represents a figure as a field whose shape matches the percept | no depth, no component and no threshold, so nobody could say what the test that killed it had to reach | the cemi field, which states all three | toy 2, [4. Electromagnetic field theories](#4-electromagnetic-field-theories-cemi) |
| Dualist interactionism | Eccles, with Beck, 1992 | intention biases quantal transmitter release, which costs no energy | the energy objection is not the problem, and the prediction does not separate it from physiology | a release-probability shift that is measurable but not diagnostic | toy 4 |
| Implicate order | Bohm, 1980 | an enfolded whole, with mind and matter as aspects of one unfolding | its one quantitative part reproduces standard quantum theory exactly, so adds no test | nothing testable about mind; the mechanics survives as an interpretation | [3. Observer-based quantum mechanics](#3-observer-based-quantum-mechanics) |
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

[4. Electromagnetic field theories](#4-electromagnetic-field-theories-cemi) is the refined form of Koehler, and toy 2 is the reason the refinement is not already refuted. Section 4's own open question, whether a field no larger than one cell's own noise does enough work in an awake cortex, is untouched by anything here: the 1951 experiment barely reached that question.

[6. The free energy principle](#6-the-free-energy-principle-and-predictive-processing) is Helmholtz finished, and it is the one case in the table where the refinement is complete and uncontested as history, whatever one thinks of the theory.

[5. Global workspace](#5-global-neuronal-workspace-gnw) and [26. Recurrent processing](#26-recurrent-processing-theory) carry the measured version of James's specious present, and toy 5's reach calculation uses section 5's conduction velocities, so the Hebbian result and the workspace result rest on the same measurements.

[30. Who is conscious](#30-who-is-conscious-animals-and-machines) is where Aristotle's claim becomes a question with an answer, because substrate independence is exactly the hylomorphic thesis stated so that a machine can test it.

[27. Illusionism and the meta-problem](#27-illusionism-and-the-meta-problem) is where Leibniz's mill still bites, and toy 1 does not settle it. Sizing the mill explains why a visitor sees nothing; it does not explain why there is something it is like to be the mill. The bandwidth result removes one bad reason for the hard problem and leaves the problem.

[32. Witnessing past and present](#32-if-knowing-reached-past-events-and-the-distant-present-what-record-would-be-read) and [33. Which universe](#33-if-the-whole-package-were-true-which-universe-would-it-have-to-be) share toy 1's structure: a demand compared against the 10 bits a second a person can report. Three independent arguments in this study now turn on that one figure, which is why it is in the shared-quantity registry.

[3. Observer-based quantum mechanics](#3-observer-based-quantum-mechanics) is where Bohm's mechanics lives, and the point made here is narrow: Bohmian mechanics reproduces standard quantum predictions by construction, so the implicate order adds no test about mind even though the mechanics is a serious interpretation.

**Where it conflicts.** With [section 35](#35-where-consciousness-came-from-three-clocks-two-shapes-and-what-would-settle-it), whose clocks look for consciousness arriving as a brain develops. The filter idea refined here has the brain narrowing something that was there already, so it reads the same clocks as an opening and not a start.

### Toys

<!-- TOYS 34 -->
