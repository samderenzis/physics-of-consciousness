## 30. Who is conscious: animals and machines

**Status: Contested** for every verdict about a particular kind of animal or machine. The method of turning theories into checkable indicators is **Established** practice, set out in published consensus work.

### Plain summary

Every theory in this study implies an answer to "what else is conscious?", but the answers differ, and the question has practical weight: how animals are treated, and how AI systems should be built and governed.

For animals, two public declarations mark how the field has moved. The Cambridge Declaration on Consciousness (Low et al. 2012) stated that many non-human animals, including all mammals and birds and some others such as octopuses, have the neural substrates for conscious states. The New York Declaration on Animal Consciousness, launched at New York University on 19 April 2024 with 39 initial signatories, goes further: it states that there is strong support for conscious experience in mammals and birds and "at least a realistic possibility" of it in all vertebrates and many invertebrates, including insects, and that ignoring such a possibility in decisions affecting animals is irresponsible (Andrews, Birch & Sebo 2024). Experiments keep adding to the case: bumblebees trained to recognise shapes by touch recognised them by sight alone, a cross-modal skill once thought to need a cortex (Solvi, Al-Khudhairy & Chittka 2020). Jonathan Birch argues for a precautionary framework: where a "sentience candidate" exists, proportionate steps to avoid causing it suffering are owed (Birch 2024).

For machines, Patrick Butlin, Robert Long and colleagues took the leading neuroscientific theories (recurrent processing, global workspace, higher-order, attention schema, predictive processing, agency and embodiment) and derived "indicator properties" from each, so that a system's architecture can be checked against them. Their 2023 analysis concluded that no current AI system was a strong candidate for consciousness, and that there were no obvious technical barriers to building systems that satisfy the indicators (Butlin et al. 2023). A later version, with twenty authors, presents the method as a way to inform credences about whether particular systems are conscious (Butlin et al. 2026). That peer-reviewed version has since drawn a published exchange: a letter asking how theory-derived indicators can be validated at all (Pennartz 2026), and a reply from eight of its authors on mimicry and internal variants (Butlin et al. 2026b). Neither letter's text could be read for this study, so only the titles, the dates and the fact of the exchange are reported here. Long, Sebo and colleagues argue that AI developers should start to acknowledge, assess and prepare for the possibility of AI welfare, without claiming any system is conscious (Long, Sebo et al. 2024). David Chalmers has asked whether large language models could be conscious and found current ones unlikely to be, while expecting their successors to be serious candidates (Chalmers 2023).

This section makes no claim about any particular deployed AI system or product. Its toys use invented values for generic kinds of system.

### Core formula

An **indicator matrix** $I_{s,j}\in\lbrace 0,\tfrac12,1\rbrace$ records whether system $s$ has indicator $j$. Each theory $T$ has a set of indicators $J_T$, and the study reports a per-theory score

$$S_{s,T}=\frac{1}{|J_T|}\sum_{j\in J_T} I_{s,j}$$

as a **profile** across theories, never one pooled number. A pooled credence would need theory weights $w_T$: $p_s=\sum_T w_T\ S_{s,T}$. Nobody knows the $w_T$, so toy 30.4 draws them from a flat Dirichlet distribution and reports the spread of $p_s$. A precautionary rule acts when $p_s\ H>C$ (harm prevented $H$, cost of the step $C$), so the threshold is $p^\ast=C/H$.

The indicators come from sections 2, 5, 6 and 25 to 28: algorithmic recurrence and integrated perceptual scenes (26); parallel modules, limited workspace, broadcast and state-dependent attention (5); generative perception, metacognitive monitoring, belief-guided agency and a quality space (25); a model of one's own attention (27); predictive coding (6); goal-directed learning and a modelled body (6, 28); homeostatic valence (28); and physical causal recurrence, which IIT requires (2).

### Extrapolated properties

- **[P]** Profiles, not verdicts: with the illustrative values of toy 30.1, an octopus scores 1.00 for recurrent processing and 0.50 for higher-order theory; a recurrent embodied learning agent scores 1.00 for agency and embodiment and 0.12 for global workspace; a generic transformer-style language model scores at most 0.50 on any theory.
- **[P]** The theories split on the middle cases: in toy 30.3 all eight call an adult human a candidate and none a feed-forward image classifier, but a recurrent embodied agent is a candidate for 5 of 8 and the language-model architecture for 2 of 8. Recurrent processing and attention schema theories agree on only half the systems.
- **[P]** A pooled number depends on the weights: in toy 30.4 the honeybee's weighted score runs from 0.43 to 0.77 (5 % to 95 % of weightings) and the recurrent agent's from 0.29 to 0.63.

### What the published animal counts can and cannot settle

Every indicator scheme above needs some physical quantity to score, and the quantity
reached for first is almost always a neuron count. The counts have been published, by one
method, for the species that matter most to the argument, and they do not behave as the
schemes assume.

- **Peer-reviewed.** **[E]** **The African elephant leads on one count and trails on the other, by a factor of nine.** Its brain holds 257 billion neurons, three times the human figure, but 97.5 % of them are in the cerebellum, and its cerebral cortex, of twice the mass of the human cortex, holds 5.6 billion, about a third of the human's (Herculano-Houzel et al. 2014, according to PubMed, [10.3389/fnana.2014.00046](https://doi.org/10.3389/fnana.2014.00046)). The paper's own conclusion is that the cortical count, and not the whole-brain count, is what correlates with human cognitive abilities.
- **Peer-reviewed.** **[E]** **Five months later, in the same journal, though by a different counting method, that conclusion was contradicted by a measurement.** The long-finned pilot whale's neocortex holds about 37.2 billion neurons, "almost twice as many as humans", alongside 127 billion glia, and the authors state plainly that the absolute number of neurons in the human neocortex is therefore not correlated with the superior cognitive abilities of humans as had been hypothesised (Mortensen et al. 2014, according to PubMed, [10.3389/fnana.2014.00132](https://doi.org/10.3389/fnana.2014.00132)). Neither paper has been withdrawn, and both are cited.
- **Peer-reviewed.** **[E]** **Birds remove the remaining axis.** Parrot and songbird brains hold on average twice as many neurons as primate brains of the same mass, corvids and parrots put a much higher proportion of them in the pallial telencephalon, and large-brained parrots and corvids reach forebrain neuron counts equal to or greater than primates with much larger brains (Olkowicz et al. 2016, according to PubMed, [10.1073/pnas.1517131113](https://doi.org/10.1073/pnas.1517131113)).
- **[E]** **So of the three variables on offer, not one puts a human first.** Brain mass does not, total neurons do not, and cortical or pallial neurons do not (toy 30.1, **Derived here**). This is the unit problem of section 5 in another costume: there the question was whether a null counted electrodes or patients, here it is which cell population counts, and in both cases the data cannot pick the variable and the theory has to. **[C]** A reader should take the force of this carefully. It does not show that any of these animals is more conscious than a person, and none of the three papers claims that. It shows that the quantity the indicator schemes lean on has no agreed definition that orders the species the schemes expect, so a scheme that scores it is scoring a choice.

### What a cross-species test would cost, and which reading it would decide

Section 33's elimination leaves a shape rather than a theory, and it has two readings that
the animal data can separate. **[S]** On the first, mind is the basic layer, so any
conscious creature reaches it and linking should not depend on how a brain is built. On the
second, a brain reaches the layer through its arrangement, so linking should track whatever
arrangement measure the account names.

- **[P]** **The design is three arms at the largest architectural distance available.** A human receiver paired with, in turn, a dog, a parrot and an octopus spans a cortex, a pallium at twice the packing density, and a nervous system with two thirds of its neurons outside the central brain. Four-choice forced choice, with the animal's state manipulated and the human reporting, at the effect size this study uses throughout.
- **[E]** **The cost of finding an effect in one arm is 465 trials, which is the figure sections 13 and 32 already use.** The cost of the test that actually decides between the readings is different, and it is the number this literature never states. Equality across arms cannot be shown by failing to find a difference; it needs an equivalence test with a declared margin. Showing two arms agree within five percentage points takes 2,591 trials an arm, 5.6 times the cost of finding an effect at all; within ten points, 648; within fifteen, 288 (toy 30.1, **Derived here**). Halving the margin quadruples the trials.
- **[P]** **That asymmetry is the practical result.** A cross-species null reported as "no difference between species" means nothing without the margin, and with 465 trials an arm the margin it could actually support is 11.8 points, which is 1.7 times the whole claimed effect of seven. So the cheap version of this experiment cannot decide anything, and the version that can decide costs 7,773 trials across three arms. **[S]** The second reading has a further problem the first does not: the counting block above shows that no arrangement measure already on the shelf orders the species consistently, so an account of that kind has to name its own measure before this experiment can test it, and naming it is the part nobody has done.

### The leftovers: what is actually unexplained in animals

This study's author asked the right question of the hypothesis itself. If consciousness is fundamental, it should reach every conscious creature, so there ought to be subtler clues in animals: things present that should not be. Six candidates were checked at their sources, and they sort into a pattern that is more interesting than any one of them.

The sorting principle is not how strange a report sounds. It is whether anyone measured how often the behaviour happens on an ordinary day. Without that number a report cannot be evidence of anything, however many reports there are, because there is nothing to compare them with. Three of the six have it and three do not.

#### Ranked by what their own record can support

**1. The dog that met its owner.** This is the strongest leftover, and not for the reason it is usually cited. Two groups studied the same dog and reached opposite conclusions because they measured different things. Wiseman, Smith and Milton used, as their signal, the first visit to the porch "for no apparent reason", changed after their first experiment to "the first time that he inexplicably visited the porch for more than 2 minutes". Sheldrake used the total time at the porch in each ten-minute period. The published paper confirms the gap in its own words: it describes Sheldrake's method as "plotting the total time that Jaytee remained at the porch during each ten minute period", and it does not report those totals for its own data. The dog went to the porch 13 times in the first experiment and 12 in the second, so with a first-visit criterion the early visits decide the result and with a total-time criterion they do not.

This is the measurement-unit problem of [section 20](#20-surprising-results-in-psychology-what-physics-they-would-point-to-and-what-they-point-to-so-far) in its plainest form: the data cannot choose the dependent variable, the hypothesis has to, and neither side chose in advance. So the famous replication failure is not a replication failure. It is a different measurement, and the case is unresolved by what has been published. It is also the cheapest case to settle on this page: name the dependent variable before the first trial.

**2. Scale-free correlations in starling flocks.** This is the best-measured item here and the one that comes closest to "the whole responds as one". Cavagna and colleagues reconstructed 24 flocking events, 122 to 4,268 birds, and found that the correlation length scales with flock size, fitting $\xi = 0.35L$ with $r = 0.98$. Two things follow, and the popular reading gets only one of them. The flock is not correlated as a whole: the correlated domain is about a third of its linear size, however large the flock. What is remarkable is the *scaling*, which is the signature of a system near a critical point, and that is the machinery [section 19](#19-biology-meets-cosmology-the-same-thing-in-different-physics-or-only-a-likeness) already uses. The authors are careful on both counts, saying that "there is no need to postulate the existence of complicated coordination mechanisms" while also writing that "how starlings achieve such a strong correlation remains a mystery to us". So this is a real open question in physics, with a strong candidate answer, and it is not evidence of a shared mind.

**3. Memory that survives head regrowth.** According to PubMed, Shomrat and Levin built an automated training paradigm for planarian flatworms and found that memory persisted at least 14 days, and that trained, decapitated worms "exhibit evidence of memory retrieval in a savings paradigm after regenerating a new head" ([doi:10.1242/jeb.087809](https://doi.org/10.1242/jeb.087809)). This is controlled work with a baseline, and the word that matters is *savings*: the regrown animal relearns faster, which is not the same as recalling. It points somewhere real and somewhere ordinary, which is that memory can be held in tissue outside a brain. That is a biology result, and it bears on where memory sits rather than on whether consciousness is fundamental.

**4. Behaviour before earthquakes.** The largest body of reports and the weakest. Woith, Petersen, Hainzl and Dahm reviewed more than 700 records of claimed animal precursors across 160 earthquakes and more than 130 species. Two facts from their own count settle the shape of it: "only 14 time series were published, while all other records are single observations", and 217 of the 729 reports, about 30 %, came from a single event, the 2010 Darfield earthquake. A record that is 98 % single observations has no baseline by construction. The review also supplies a quantitative ordinary account: "the probability density of foreshocks and the occurrence of animal precursors are strikingly similar, suggesting that at least part of the reported animal precursors are in fact related to foreshocks", in which case "the animal behavior would be only a secondary effect and would not have additional predictive power".

What makes this the clearest case on the page is the sizing. If unusual behaviour occurs on 5 % of ordinary days, then detecting the claimed rates needs:

| Claimed on this share of pre-quake days | Monitored earthquakes needed, exact test | By the usual approximation, which runs low |
|---|---|---|
| 50 % | 10 | 5 |
| 30 % | **21** | 15 |
| 20 % | 50 | 36 |
| 15 % | 97 | 75 |
| 10 % | 300 | 265 |

Twenty-one earthquakes with continuously monitored animals would settle the 30 % version at this study's own $\alpha = 0.005$ and 80 % power. The review holds 160 earthquakes. The record never lacked earthquakes; it lacked the 5 %.

**5. Homing and navigation beyond the known senses.** Decades of controlled work, and the answer has largely arrived: magnetoreception and olfaction, with the mechanism of magnetic sensing still argued over in biology, including the radical-pair route that [section 12](#12-speculative-frontiers-information-geometry-and-quantum-biology) prices. Open in biochemistry, closed as an anomaly.

**6. The cat said to sit with the dying.** The source is an essay in a medical journal, not a study: no protocol, no baseline, no count of the times the cat sat with someone who lived. There is nothing here to analyse, and saying so is the only honest treatment.

#### What the whole class has in common

Every case on this page with a quantitative record has either an ordinary account with a measurable signature or a live mechanism question inside ordinary science. Every case without a quantitative record is unresolved and stays unresolved however many reports accumulate, because reports without a baseline do not accumulate into evidence. They accumulate into a larger number of reports.

That gives the fundamental-consciousness hypothesis a sharper statement than it had, and the sharpening is unwelcome. If the clue is a behaviour, the clue needs a baseline rate, and the three clues in this set that have one each come with an ordinary account of the behaviour, while the three without one cannot show anything however many reports accumulate. So the honest position is not that animals show subtler clues. It is that nobody has yet measured an animal behaviour in a way that could show one, and two of the six cases could be put right for the cost of a pre-registration and twenty-one earthquakes.

### Predictions and falsifiers

- **[E]** Behaviour cannot settle recurrence-based verdicts: any recurrent network run for a fixed number of steps can be unfolded into a feed-forward one with the same input-output behaviour (Doerig et al. 2019). In toy 30.2 a three-node loop and its unfolded copy agree on all 8 starting states, with $\Phi=0.919$ bits for the loop and 0 for the copy (study's small $\Phi$ measure). A theory that ties consciousness to recurrence must rest on something other than behaviour.
- **[P]** Precaution depends on choices no theory supplies: in toy 30.5, at a cost-to-harm ratio of 0.1, the share of theory weightings that call for care for the recurrent agent is 100 % if the indicator score is read as a credence and 14 % if a system must have nearly all of a theory's indicators. A framework that cannot state its mapping from indicators to credence cannot give a verdict.
- **[P]** **Indicator audits are repeatable, and the audit has to be large enough to say so.** Two independent teams scoring the same animal or architecture against the same indicator list should agree. Low agreement would show the indicators are not yet well enough defined to use, but low has to be given a number and the audit sized to reach it. The list above holds 16 indicators on a three-level scale. Chance agreement is $P_e=\sum_i p_iq_i$ over the two teams' marginal proportions, which is one third only when both spread their scores evenly across the three levels, so every figure that follows is stated on that condition. Scoring one system gives 16 items, where at the study's usual one-sided $\alpha=0.005$ with 80 % power the smallest agreement that can be told from chance is $\kappa=0.62$: a single-system audit can show substantial agreement and cannot tell moderate agreement from none, so its silence means nothing either way. Putting the floor at $\kappa=0.40$ takes 38 scored items, three systems at 16 indicators each, and at $\kappa=0.60$ one system is enough. Uneven marginals raise that cost steeply: teams marking 60/25/15 across the three levels need 58 items for the same floor and teams marking 80/10/10 need 132, three and a half times the even-marginal figure (toy 30.1). The falsifier below asks for three systems, or 48 items, which clears the even-marginal 38 but falls short of the 58 that moderately uneven marginals would need. No audit of this kind has been run, so there are no measured marginals to size from, and a real audit has to take them from its own pilot rather than assume the 38. The falsifier, stated so it can fail, is three systems scored blind by two teams with $\kappa<0.40$ (**Derived here**).

### Evidence for

- **Peer-reviewed.** **[E]** The indicator method has been applied to current AI architectures in published work, with the conclusion that none was a strong candidate at the time (Butlin et al. 2023), and the peer-reviewed version sets it out as a way of informing credences rather than of reaching verdicts (Butlin et al. 2026).
- **Preprint.** **[C]** An independent framework reaches this section's conclusion about pooled numbers from the other direction. Chandaria et al. sort the theories into a five-level hierarchy of functional descriptions and combine them in a Bayesian model with indicators as likelihood ratios rather than as necessary or sufficient conditions. Assessments of the same current language models then range from below 0.01 to about 0.8 depending on which reading and which spread of credence across the levels is stipulated, and the authors say that range "should not be interpreted as an empirically established range for the probability of consciousness". A human scores 1.00 and a thermostat 0.00 under every weighting they try (arXiv:2609.35618 [preprint], 14 authors). Their spread is wider than toy 30.4's for the same reason: the weights are not fixed by anything.
- **Peer-reviewed.** **[E]** Bumblebees recognise by sight shapes they learned only by touch (Solvi, Al-Khudhairy & Chittka 2020).
- **Expert statement.** **[E]** The New York Declaration (2024) records a "realistic possibility" of consciousness in all vertebrates and many invertebrates, signed by researchers across the field.

### Criticism

- Every indicator list inherits the theories it comes from; if those theories are wrong, the audit measures the wrong things. Theories of section 27 would add a self-model of experience; theories of sections 2, 7 and 9 reject functional indicators altogether.
- Indicators can be gamed: a system can be built to satisfy them without whatever they were meant to track. This is the gaming problem Birch and others discuss for AI.
- The animal case relies on similarity to humans; the further a system is from a human brain, the less any indicator means, which is the point of the declarations' "realistic possibility" wording.
- Indicator lists of this kind are built on top of computational functionalism, which is not universally held; Chandaria et al. make that their main objection and try to keep each theoretical commitment explicit instead (arXiv:2609.35618 [preprint]). Section 2's objection is stronger still: if $\Phi$ is what matters, no list of functional indicators measures it.
- Nobody has yet shown that an indicator can be validated against anything independent of the theory it came from, which is what the published letter asks (Pennartz 2026).
- The one preprint found here that tries to test consciousness theories on AI agents reports ablations, markers and robustness checks on small gridworld reference implementations that its own author states are not conscious (Phua 2025, a single-author preprint, read by its listing only), so it tests the measures rather than the agents.
- The AI literature moves fast; any verdict here is dated by the draft date and must be re-checked. This section was re-checked on 17 December 2026 against the published exchange above, one Bayesian framework (arXiv:2609.35618) and one ablation study that lesions global-workspace and higher-order mechanisms in small gridworld agents, reporting a Type-2 AUROC of 0.92 with its self-model intact against 0.50 with it removed (arXiv:2512.19155 [preprint], one author, agents the author says are not conscious). None of them changes a conclusion here.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Indicators are functional or architectural properties. |

### In light of the others

**What only this view says.** The question "who is conscious?" has a usable method: score each system against each theory separately, report the profile and decide under uncertainty with an explicit precautionary rule. It is where the other sections' theories become consequential.

**What it shares.** It uses the indicators of sections 2, 5, 6 and 25 to 28 directly. The unfolding argument also bears on recurrent processing (section 26). Precaution under uncertainty is the same reasoning the study uses for its own placeholders.

**Where it conflicts.** IIT (section 2) says conventional digital hardware has negligible $\Phi$ whatever program it runs, so no software can be conscious on it, against every functional indicator. The affect view (section 28) ties consciousness to a body with homeostatic stakes, which most AI systems lack. Panpsychism and consciousness-first views (sections 7 and 9) make "who is conscious?" a question about combination and boundaries rather than about indicators.

### Toys

<!-- TOYS 30 -->
