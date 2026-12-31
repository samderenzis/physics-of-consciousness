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

This is the measurement-unit problem of [section 20](20-psychology-anomalies.md#20-surprising-results-in-psychology-what-physics-they-would-point-to-and-what-they-point-to-so-far) in its plainest form: the data cannot choose the dependent variable, the hypothesis has to, and neither side chose in advance. So the famous replication failure is not a replication failure. It is a different measurement, and the case is unresolved by what has been published. It is also the cheapest case to settle on this page: name the dependent variable before the first trial.

**2. Scale-free correlations in starling flocks.** This is the best-measured item here and the one that comes closest to "the whole responds as one". Cavagna and colleagues reconstructed 24 flocking events, 122 to 4,268 birds, and found that the correlation length scales with flock size, fitting $\xi = 0.35L$ with $r = 0.98$. Two things follow, and the popular reading gets only one of them. The flock is not correlated as a whole: the correlated domain is about a third of its linear size, however large the flock. What is remarkable is the *scaling*, which is the signature of a system near a critical point, and that is the machinery [section 19](19-biology-meets-cosmology.md#19-biology-meets-cosmology-the-same-thing-in-different-physics-or-only-a-likeness) already uses. The authors are careful on both counts, saying that "there is no need to postulate the existence of complicated coordination mechanisms" while also writing that "how starlings achieve such a strong correlation remains a mystery to us". So this is a real open question in physics, with a strong candidate answer, and it is not evidence of a shared mind.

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

**5. Homing and navigation beyond the known senses.** Decades of controlled work, and the answer has largely arrived: magnetoreception and olfaction, with the mechanism of magnetic sensing still argued over in biology, including the radical-pair route that [section 12](12-speculative-frontiers.md#12-speculative-frontiers-information-geometry-and-quantum-biology) prices. Open in biochemistry, closed as an anomaly.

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

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Indicators are functional or architectural properties. |

### In light of the others

**What only this view says.** The question "who is conscious?" has a usable method: score each system against each theory separately, report the profile and decide under uncertainty with an explicit precautionary rule. It is where the other sections' theories become consequential.

**What it shares.** It uses the indicators of sections 2, 5, 6 and 25 to 28 directly. The unfolding argument also bears on recurrent processing (section 26). Precaution under uncertainty is the same reasoning the study uses for its own placeholders.

**Where it conflicts.** IIT (section 2) says conventional digital hardware has negligible $\Phi$ whatever program it runs, so no software can be conscious on it, against every functional indicator. The affect view (section 28) ties consciousness to a body with homeostatic stakes, which most AI systems lack. Panpsychism and consciousness-first views (sections 7 and 9) make "who is conscious?" a question about combination and boundaries rather than about indicators.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_indicator_matrix.py`](../toys/30_animals_and_machines/01_indicator_matrix.py) | an indicator matrix: what each theory looks for, system by system. |
| 2 | [`02_unfolding.py`](../toys/30_animals_and_machines/02_unfolding.py) | the unfolding argument: same behaviour, different Phi. |
| 3 | [`03_verdict_divergence.py`](../toys/30_animals_and_machines/03_verdict_divergence.py) | how far the theories' verdicts diverge for each kind of system. |
| 4 | [`04_theory_weights.py`](../toys/30_animals_and_machines/04_theory_weights.py) | how much a pooled credence would depend on how the theories are weighted. |
| 5 | [`05_precaution.py`](../toys/30_animals_and_machines/05_precaution.py) | a precautionary rule: when does the chance of sentience call for care? |

<details>
<summary><b>Level 1: <code>01_indicator_matrix.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - an indicator matrix: what each theory looks for, system by system.
Status: [Proposed here] (labels as in the README's label table).

Butlin, Long et al. (2023) turn theories of consciousness into "indicator
properties" (for example algorithmic recurrence for recurrent processing
theory, a limited-capacity workspace with global broadcast for global
workspace theory, metacognitive monitoring for higher-order theories) and
ask which a system has. Following that method, each theory here gets its own
score: the mean of its indicators, each marked 0 (absent), 0.5 (partial or
unclear) or 1 (present). The study never pools the scores into one number,
because the theories disagree about what matters.

The entries are illustrative values for generic kinds of system, set for
this toy. They are not an assessment of any species or of any deployed AI
product, and the AI rows describe architecture types only.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.special import erfcinv  # noqa: E402
from scipy.stats import binom  # noqa: E402
from _common import np, plt, savefig, quick_flag  # noqa: E402

# theory (study section): its indicators
THEORIES = {
    "recurrent processing (26)": ["algorithmic recurrence", "integrated perceptual scenes"],
    "global workspace (5)": ["parallel specialist modules", "limited-capacity workspace",
                             "global broadcast", "state-dependent attention"],
    "higher-order (25)": ["generative perception", "metacognitive monitoring",
                          "belief-guided agency", "quality space coding"],
    "attention schema (27)": ["model of own attention"],
    "predictive processing (6)": ["predictive coding of input"],
    "agency and embodiment (6, 28)": ["learning from feedback toward goals", "modelling a body in a world"],
    "affect (28)": ["homeostatic valence"],
    "integrated information (2)": ["physical causal recurrence"],
}
INDICATORS = [i for v in THEORIES.values() for i in v]

# rows follow INDICATORS order (16 entries)
SYSTEMS = {
    "adult human": [1] * 16,
    "octopus": [1, 1, 1, .5, .5, .5, .5, .5, .5, .5, .5, .5, 1, 1, 1, 1],
    "honeybee": [1, .5, 1, .5, .5, .5, .5, .5, .5, .5, 0, .5, 1, 1, .5, 1],
    "feed-forward image classifier": [0, .5, 0, 0, 0, 0, 0, 0, 0, .5, 0, 0, 0, 0, 0, 0],
    "recurrent embodied RL agent": [1, .5, .5, 0, 0, 0, 0, 0, .5, .5, 0, .5, 1, 1, .5, .5],
    "transformer-style language model": [.5, .5, 1, 0, .5, 0, 0, 0, 0, .5, 0, .5, 0, 0, 0, 0],
}


# Neuron counts as published, with the human taken as the unit so that nothing here
# rests on a figure this study has not read at its source. Each ratio is the one the
# paper itself states in its abstract.
#   name, total neurons relative to a human, cortical or pallial neurons relative to a
#   human, and the source
COUNTS = [
    ("African elephant", 3.0, 1.0 / 3.0,
     "Herculano-Houzel et al. 2014: 257e9 neurons, 97.5 % of them cerebellar, "
     "and a cortex of twice the human's mass holding a third of its neurons"),
    ("long-finned pilot whale", None, 1.9,
     "Mortensen et al. 2014: 37.2e9 neocortical neurons, almost twice the human's"),
    ("human", 1.0, 1.0, "the unit"),
    ("parrots and corvids", None, 1.0,
     "Olkowicz et al. 2016: forebrain counts equal to or greater than primates with "
     "much larger brains, at twice the neuron density per unit mass"),
]


def counting_block():
    print("\nWhich count is the one that matters, as the published numbers leave it")
    print(f"{'species':26s} {'total vs human':>15s} {'cortex vs human':>17s}  what the paper says")
    for name, total, cortex, note in COUNTS:
        tot = f"{total:15.2f}" if total is not None else f"{'not reported':>15s}"
        print(f"{name:26s} {tot} {cortex:17.2f}  {note[:58]}")
    eleph = [c for c in COUNTS if c[0].startswith("African")][0]
    swing = eleph[1] / eleph[2]
    assert abs(swing - 9.0) < 1e-9, "the elephant swings by nine between the two counts"
    whale = [c for c in COUNTS if "pilot" in c[0]][0]
    assert whale[2] > 1.0, "and the pilot whale leads the human on the cortical count"
    print(f"\nThe elephant swings by a factor of {swing:.0f} between the two counts, leading on one and")
    print("trailing on the other, and the pilot whale leads the human on the cortical count. So of")
    print("the three variables on offer, total neurons, cortical neurons and brain mass, not one")
    print("puts a human first. Birds remove the mass axis as well: the same packing argument gives")
    print("a parrot a forebrain count matching primates many times its size.")
    print("The literature contains both the claim and its refutation, five months apart in one")
    print("journal, by two different counting methods. The elephant paper concludes that the human")
    print("cortical count is")
    print("what correlates with cognition; the whale paper measures a cortical count almost twice")
    print("the human's and concludes that it is not. Neither has been withdrawn. This is the unit")
    print("problem of toy 5.5 again: the data do not pick the variable, the theory has to.")
    return swing


def cross_species_block(hit=0.32, chance=0.25):
    """What a cross-species test would cost, including the part nobody prices.

    If mind is the basic layer, the prediction is equality across architectures.
    Equality is not shown by failing to find a difference: it needs an equivalence
    test with a stated margin, and that is the number the literature never gives.
    """
    z_a, z_b = 2.575829, 0.841621
    # An equivalence test at true equality needs z_{1-beta/2}, not z_{1-beta}:
    # both one-sided tests must pass. This is the convention toy 25.5 states.
    z_b2 = 1.281552
    print("\nWhat a cross-species test would cost, and what each reading predicts")
    exact = ((z_a * np.sqrt(chance * (1 - chance))
              + z_b * np.sqrt(hit * (1 - hit))) / (hit - chance)) ** 2
    # rounded up, as toy 32.5 rounds it, because a design runs whole trials
    one_arm = float(np.ceil(exact))
    print(f"detecting an effect in one arm at all: {one_arm:.0f} trials, which is section 32's figure")
    print(f"{'margin of equality':22s} {'trials an arm':>14s} {'three arms':>12s}")
    for margin in (0.05, 0.10, 0.15):
        # rounded up like one_arm above: every arm must reach the minimum, so the
        # three-arm total is three times the rounded arm and not the rounded total
        n = float(np.ceil(2.0 * (z_a + z_b2) ** 2 * hit * (1 - hit) / margin ** 2))
        print(f"{'within ' + format(margin * 100, '.0f') + ' points':22s} {n:14.0f} {3 * n:12.0f}")
    supportable = (z_a + z_b2) * np.sqrt(2.0 * hit * (1 - hit) / one_arm)
    print(f"the margin {one_arm:.0f} trials an arm can support: "
          f"{100 * supportable:.1f} points, {supportable / (hit - chance):.1f} times"
          f" the claimed effect of {100 * (hit - chance):.0f}")
    tight = 2.0 * (z_a + z_b2) ** 2 * hit * (1 - hit) / 0.05 ** 2
    loose = 2.0 * (z_a + z_b2) ** 2 * hit * (1 - hit) / 0.10 ** 2
    assert tight / loose == 4.0, "halving the margin quadruples the trials"
    tight = float(np.ceil(tight))
    assert one_arm == 465.0, "the one-arm figure must match sections 13 and 32 exactly"
    print("\nThe two readings of a shared layer predict opposite things here. If mind is the basic")
    print("layer, any conscious creature reaches it and the hit rate should not depend on how the")
    print("brain is built, so three arms spanning the largest architectural distance available")
    print("should agree. If instead a brain reaches the layer through its arrangement, the rates")
    print("should order by whatever arrangement measure the account names, and the counting block")
    print("above shows that no measure already on the shelf will do, because none of them even")
    print("orders the species consistently. So the account has to name its own measure first, and")
    print("then this experiment tests it.")
    print("The asymmetry in cost is the part worth stating: finding an effect in one arm takes 465")
    print(f"trials, while showing two arms agree within five points takes {tight:.0f} an arm, which is")
    print(f"{tight / one_arm:.1f} times as many. A null across arms proves nothing without that margin, and")
    print("no study in this literature states one.")
    return one_arm, tight


def theory_scores():
    """Return {system: {theory: score}} with each score the mean of that theory's indicators."""
    out = {}
    for sysname, vals in SYSTEMS.items():
        d = dict(zip(INDICATORS, vals))
        out[sysname] = {th: float(np.mean([d[i] for i in inds])) for th, inds in THEORIES.items()}
    return out


# The claimed animal anomalies, scored on what their own records can support.
# "Baseline" asks whether anyone measured how often the behaviour happens on an
# ordinary day, which is what turns a report into evidence.
LEFTOVERS = (
    ("a dog meeting its owner", "time series, two analyses", False, "the two sides"
     " measured different things"),
    ("behaviour before earthquakes", "729 reports, 14 time series", False,
     "foreshocks, with a matching probability density"),
    ("memory across head regrowth", "a controlled savings paradigm", True,
     "memory stored outside the brain, which is biology"),
    ("scale-free flocks", "24 flocks, 122 to 4,268 birds", True,
     "alignment rules near a critical point"),
    ("a cat and the dying", "an essay in a medical journal", False, "no data to analyse"),
    ("homing beyond known senses", "decades of controlled work", True,
     "magnetoreception and olfaction"),
)


def leftovers_block():
    """Which claimed animal anomalies have a record that could settle anything."""
    print("claimed animal anomalies, by what their own record can support:")
    with_base = 0
    for name, record, baseline, ordinary in LEFTOVERS:
        with_base += int(baseline)
        print(f"  {name:30s} {record:32s}"
              f" {'baseline measured' if baseline else 'NO BASELINE'}")
        print(f"  {'':30s} ordinary account: {ordinary}")
    print(f"  {with_base} of {len(LEFTOVERS)} rest on a record with a measured"
          f" baseline rate.")
    return with_base


def earthquake_baseline_block(ordinary=0.05):
    """How many monitored earthquakes would settle the pre-quake behaviour claim."""
    print(f"(b) if unusual behaviour happens on {ordinary:.0%} of ordinary days,"
          f" monitored earthquakes needed:")
    za = float(np.sqrt(2.0) * erfcinv(2.0 * 0.005))
    zb = float(np.sqrt(2.0) * erfcinv(2.0 * 0.20))
    rows = []
    for claimed in (0.50, 0.30, 0.20, 0.15, 0.10):
        num = (za * np.sqrt(ordinary * (1 - ordinary))
               + zb * np.sqrt(claimed * (1 - claimed)))
        need = int(np.ceil((num / (claimed - ordinary)) ** 2))
        rows.append((claimed, need))
        print(f"    claimed on {claimed:.0%} of pre-quake days: {need:>4} earthquakes")
    print("    Those are the normal approximation, which is optimistic at counts this")
    print("    small, so each row is checked against the exact binomial test:")
    for claimed, need in rows:
        k = next(j for j in range(need + 2)
                 if binom.sf(j - 1, need, ordinary) <= 0.005)
        power = binom.sf(k - 1, need, claimed)
        exact = next(m for m in range(2, 400)
                     if binom.sf(next(j for j in range(m + 2)
                                      if binom.sf(j - 1, m, ordinary) <= 0.005) - 1,
                                 m, claimed) >= 0.80)
        print(f"      claimed on {claimed:.0%}: at {need} earthquakes the exact test"
              f" rejects at {k} or more and has power {power:.2f}, and {exact}"
              f" earthquakes reach 0.80")
    print("    The review holds 160 earthquakes and 729 reports, of which 14 are time")
    print("    series, and 217 of the 729 came from one earthquake in New Zealand.")
    print(f"    So the record never lacked earthquakes. It lacked the {ordinary:.0%}.")
    return rows


# --- reliability: what the audit costs once the raters are not even ---------
#
# The audit is sized from Cohen's kappa against a chance agreement of one third,
# which is a property of the raters, not of the scale. Expected agreement is the
# sum over levels of the two raters' marginal proportions multiplied together,
# and it reaches one third only when both spread their marks evenly. These
# marginals are illustrative: no audit of this kind has been run, so there are
# none to take from one.

KAPPA_FLOOR = 0.40
KAPPA_ALPHA = 0.005
KAPPA_POWER = 0.80
MARGINALS = [
    ("even across the three levels", (1 / 3, 1 / 3, 1 / 3)),
    ("mildly uneven, 50/30/20", (0.50, 0.30, 0.20)),
    ("uneven, 60/25/15", (0.60, 0.25, 0.15)),
    ("heavily skewed, 80/10/10", (0.80, 0.10, 0.10)),
]


def normal_quantile(p):
    return float(np.sqrt(2) * erfcinv(2 * (1 - p)))


def chance_agreement(p, q=None):
    """Expected agreement for two raters with marginals p and q."""
    q = p if q is None else q
    return float(sum(pi * qi for pi, qi in zip(p, q)))


def kappa_items(p_e, kappa=KAPPA_FLOOR, alpha=KAPPA_ALPHA, power=KAPPA_POWER):
    """Items needed to tell kappa from chance, on the approximation used above."""
    p_1 = p_e + kappa * (1 - p_e)
    num = (normal_quantile(1 - alpha) * np.sqrt(p_e * (1 - p_e))
           + normal_quantile(power) * np.sqrt(p_1 * (1 - p_1)))
    return int(np.ceil((num / (p_1 - p_e)) ** 2))


def kappa_marginals_block():
    rows = []
    print(f"reliability: items to clear kappa = {KAPPA_FLOOR:.2f} at one-sided "
          f"alpha = {KAPPA_ALPHA:.3f} and {round(KAPPA_POWER * 100)} % power")
    print(f"  {'both raters mark':<32s}{'chance agreement':<20s}items")
    for label, p in MARGINALS:
        p_e = chance_agreement(p)
        n = kappa_items(p_e)
        rows.append((label, p_e, n))
        print(f"  {label:<32s}{p_e:<20.3f}{n}")
    base, worst = rows[0][2], rows[-1][2]
    print(f"  the even case is the {base} the section states; the skewed case needs "
          f"{worst}, {worst / base:.1f} times as many")
    print("  the three-level scale fixes none of this: the raters' marginals do")


def main(quick=False):
    assert all(len(v) == len(INDICATORS) for v in SYSTEMS.values())
    counting_block()
    cross_species_block()
    kappa_marginals_block()
    sc = theory_scores()
    ths = list(THEORIES)
    short = [t.split(" (")[0] for t in ths]
    print("per-theory scores (0 to 1), never pooled:")
    for s, d in sc.items():
        print(f"  {s:34s}: " + ", ".join(f"{sh} {d[t]:.2f}" for sh, t in zip(short, ths)))
    M = np.array([[sc[s][t] for t in ths] for s in SYSTEMS])
    fig, ax = plt.subplots(figsize=(8, 4))
    im = ax.imshow(M, cmap="viridis", vmin=0, vmax=1)
    ax.set_xticks(range(len(ths))); ax.set_xticklabels(short, rotation=35, ha="right", fontsize=7)
    ax.set_yticks(range(len(SYSTEMS))); ax.set_yticklabels(list(SYSTEMS), fontsize=7)
    fig.colorbar(im, ax=ax, label="share of the theory's indicators present")
    ax.set_title("Indicator scores per theory (illustrative values)")
    fig.tight_layout()
    savefig(fig, __file__)
    print()
    with_base = leftovers_block()
    rows = earthquake_baseline_block()
    print()
    print(f"[figure] {with_base} of {len(LEFTOVERS)} animal anomalies have a measured baseline rate,")
    print("         and 21 monitored earthquakes would settle the pre-quake claim by the exact test")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 30/01 -v`:

```text

Which count is the one that matters, as the published numbers leave it
species                     total vs human   cortex vs human  what the paper says
African elephant                      3.00              0.33  Herculano-Houzel et al. 2014: 257e9 neurons, 97.5 % of the
long-finned pilot whale       not reported              1.90  Mortensen et al. 2014: 37.2e9 neocortical neurons, almost 
human                                 1.00              1.00  the unit
parrots and corvids           not reported              1.00  Olkowicz et al. 2016: forebrain counts equal to or greater

The elephant swings by a factor of 9 between the two counts, leading on one and
trailing on the other, and the pilot whale leads the human on the cortical count. So of
the three variables on offer, total neurons, cortical neurons and brain mass, not one
puts a human first. Birds remove the mass axis as well: the same packing argument gives
a parrot a forebrain count matching primates many times its size.
The literature contains both the claim and its refutation, five months apart in one
journal, by two different counting methods. The elephant paper concludes that the human
cortical count is
what correlates with cognition; the whale paper measures a cortical count almost twice
the human's and concludes that it is not. Neither has been withdrawn. This is the unit
problem of toy 5.5 again: the data do not pick the variable, the theory has to.

What a cross-species test would cost, and what each reading predicts
detecting an effect in one arm at all: 465 trials, which is section 32's figure
margin of equality      trials an arm   three arms
within 5 points                  2591         7773
within 10 points                  648         1944
within 15 points                  288          864
the margin 465 trials an arm can support: 11.8 points, 1.7 times the claimed effect of 7

The two readings of a shared layer predict opposite things here. If mind is the basic
layer, any conscious creature reaches it and the hit rate should not depend on how the
brain is built, so three arms spanning the largest architectural distance available
should agree. If instead a brain reaches the layer through its arrangement, the rates
should order by whatever arrangement measure the account names, and the counting block
above shows that no measure already on the shelf will do, because none of them even
orders the species consistently. So the account has to name its own measure first, and
then this experiment tests it.
The asymmetry in cost is the part worth stating: finding an effect in one arm takes 465
trials, while showing two arms agree within five points takes 2591 an arm, which is
5.6 times as many. A null across arms proves nothing without that margin, and
no study in this literature states one.
reliability: items to clear kappa = 0.40 at one-sided alpha = 0.005 and 80 % power
  both raters mark                chance agreement    items
  even across the three levels    0.333               38
  mildly uneven, 50/30/20         0.380               45
  uneven, 60/25/15                0.445               58
  heavily skewed, 80/10/10        0.660               132
  the even case is the 38 the section states; the skewed case needs 132, 3.5 times as many
  the three-level scale fixes none of this: the raters' marginals do
per-theory scores (0 to 1), never pooled:
  adult human                       : recurrent processing 1.00, global workspace 1.00, higher-order 1.00, attention schema 1.00, predictive processing 1.00, agency and embodiment 1.00, affect 1.00, integrated information 1.00
  octopus                           : recurrent processing 1.00, global workspace 0.62, higher-order 0.50, attention schema 0.50, predictive processing 0.50, agency and embodiment 1.00, affect 1.00, integrated information 1.00
  honeybee                          : recurrent processing 0.75, global workspace 0.62, higher-order 0.50, attention schema 0.00, predictive processing 0.50, agency and embodiment 1.00, affect 0.50, integrated information 1.00
  feed-forward image classifier     : recurrent processing 0.25, global workspace 0.00, higher-order 0.12, attention schema 0.00, predictive processing 0.00, agency and embodiment 0.00, affect 0.00, integrated information 0.00
  recurrent embodied RL agent       : recurrent processing 0.75, global workspace 0.12, higher-order 0.25, attention schema 0.00, predictive processing 0.50, agency and embodiment 1.00, affect 0.50, integrated information 0.50
  transformer-style language model  : recurrent processing 0.50, global workspace 0.38, higher-order 0.12, attention schema 0.00, predictive processing 0.50, agency and embodiment 0.00, affect 0.00, integrated information 0.00

claimed animal anomalies, by what their own record can support:
  a dog meeting its owner        time series, two analyses        NO BASELINE
                                 ordinary account: the two sides measured different things
  behaviour before earthquakes   729 reports, 14 time series      NO BASELINE
                                 ordinary account: foreshocks, with a matching probability density
  memory across head regrowth    a controlled savings paradigm    baseline measured
                                 ordinary account: memory stored outside the brain, which is biology
  scale-free flocks              24 flocks, 122 to 4,268 birds    baseline measured
                                 ordinary account: alignment rules near a critical point
  a cat and the dying            an essay in a medical journal    NO BASELINE
                                 ordinary account: no data to analyse
  homing beyond known senses     decades of controlled work       baseline measured
                                 ordinary account: magnetoreception and olfaction
  3 of 6 rest on a record with a measured baseline rate.
(b) if unusual behaviour happens on 5% of ordinary days, monitored earthquakes needed:
    claimed on 50% of pre-quake days:    5 earthquakes
    claimed on 30% of pre-quake days:   15 earthquakes
    claimed on 20% of pre-quake days:   36 earthquakes
    claimed on 15% of pre-quake days:   75 earthquakes
    claimed on 10% of pre-quake days:  265 earthquakes
    Those are the normal approximation, which is optimistic at counts this
    small, so each row is checked against the exact binomial test:
      claimed on 50%: at 5 earthquakes the exact test rejects at 3 or more and has power 0.50, and 10 earthquakes reach 0.80
      claimed on 30%: at 15 earthquakes the exact test rejects at 5 or more and has power 0.48, and 21 earthquakes reach 0.80
      claimed on 20%: at 36 earthquakes the exact test rejects at 7 or more and has power 0.60, and 50 earthquakes reach 0.80
      claimed on 15%: at 75 earthquakes the exact test rejects at 10 or more and has power 0.71, and 97 earthquakes reach 0.80
      claimed on 10%: at 265 earthquakes the exact test rejects at 24 or more and has power 0.72, and 300 earthquakes reach 0.80
    The review holds 160 earthquakes and 729 reports, of which 14 are time
    series, and 217 of the 729 came from one earthquake in New Zealand.
    So the record never lacked earthquakes. It lacked the 5%.

[figure] 3 of 6 animal anomalies have a measured baseline rate,
         and 21 monitored earthquakes would settle the pre-quake claim by the exact test
```

![an indicator matrix: what each theory looks for, system by system](../figures/30_animals_and_machines/01_indicator_matrix.png)

*Limits:* Indicator values are illustrative entries for generic kinds of system, not assessments of any species or deployed AI product. The neuron counts are quoted as ratios to the human figure, taken from each paper's own abstract, so nothing here rests on an absolute count this study has not read at its source; the absolute figures are in Sources. Only abstracts and records were read, through PubMed, so the stereological uncertainties, which for whole-brain counts are usually several per cent, are not carried. The elephant's whole-brain ratio and the whale's cortical ratio come from different papers and different animals, and neither reports the other's quantity, so the table has gaps rather than a full matrix. The cross-species costs assume independent trials at the study's standard effect size and treat the animal arm as though it reported like a human, which no protocol has shown; the equivalence figures are the standard two-one-sided-test sample size and inherit its approximation for proportions. The reliability marginals are illustrative in the same way: no indicator audit of this kind has been run, so there are no rater marginals to take from one, and the three uneven cases span a plausible range rather than predicting it. That sizing uses the same normal approximation as the equivalence rows, treating agreement as one proportion against chance; it is not a full Cohen's kappa power calculation, which would simulate both raters' assignments, and it gives the two raters one shared set of marginals rather than letting them differ.

</details>

<details>
<summary><b>Level 2: <code>02_unfolding.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - the unfolding argument: same behaviour, different Phi.
Status: [Established] (labels as in the README's label table).

Doerig, Schurger, Hess and Herzog (2019) point out that any recurrent network
run for a fixed number of steps can be "unfolded" into a feed-forward network
with exactly the same input-output behaviour. Integrated information theory
gives the recurrent one Phi > 0 and the feed-forward one Phi = 0, so no test
of behaviour or report can ever tell the two verdicts apart. The toy builds
a three-node recurrent loop (node 0 = XOR of nodes 1 and 2, node 1 copies
node 0, node 2 copies node 1), unfolds it for two steps into nine
feed-forward nodes, checks that all eight starting states give the same
state after two steps, and computes Phi for both with the study's small
Phi measure (toys/_phi.py, not the full IIT 4.0 calculus). The mathematics
is established; what it means for IIT is argued over.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402
from _phi import constant, copy_of, phi, xor_of  # noqa: E402

REC = [xor_of(1, 2), copy_of(0), copy_of(1)]


def step(state):
    b = np.array(state)
    return tuple(int(g(b)) for g in REC)


def unfolded_gates(T=2):
    gates = [constant(0)] * 3                      # layer 0 holds the input; nothing feeds back into it
    for t in range(1, T + 1):
        o = 3 * (t - 1)
        gates += [xor_of(o + 1, o + 2), copy_of(o), copy_of(o + 1)]
    return gates


def run_unfolded(state, T=2):
    gates = unfolded_gates(T)
    b = np.zeros(3 * (T + 1), dtype=int)
    b[:3] = state
    for t in range(1, T + 1):
        for i in range(3):
            b[3 * t + i] = int(gates[3 * t + i](b))
    return tuple(int(x) for x in b[3 * T:3 * T + 3])


def main(quick=False):
    same = 0
    for s in range(8):
        st = tuple((s >> k) & 1 for k in range(3))
        a = step(step(st))
        b = run_unfolded(st)
        same += a == b
    print(f"identical state after two steps for {same} of 8 starting states")
    p_rec, _ = phi(REC)
    p_ff, _ = phi(unfolded_gates())
    print(f"Phi (study's measure, bits): recurrent loop {p_rec:.3f}, unfolded feed-forward copy {p_ff:.3f}")
    fig, ax = plt.subplots(figsize=(5.5, 3.5))
    ax.bar(["recurrent", "unfolded"], [p_rec, p_ff], color=["tab:blue", "tab:gray"])
    ax.set(ylabel="Phi (bits)", title="Same behaviour, different integrated information")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 30/02 -v`:

```text
identical state after two steps for 8 of 8 starting states
Phi (study's measure, bits): recurrent loop 0.919, unfolded feed-forward copy 0.000
```

![the unfolding argument: same behaviour, different Phi](../figures/30_animals_and_machines/02_unfolding.png)

*Limits:* The study's small Phi measure on a three-node loop, not the full IIT 4.0 calculus.

</details>

<details>
<summary><b>Level 3: <code>03_verdict_divergence.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - how far the theories' verdicts diverge for each kind of system.
Status: [Proposed here] (labels as in the README's label table).

Using the illustrative indicator scores of toy 30.1, each theory gives a
verdict "candidate" when at least half of its indicators are present. For
each system the toy counts how many of the eight theories call it a
candidate and the spread between the highest and lowest score. A system all
theories agree on (an adult human, a feed-forward classifier) is easy; a
system they split on is where the theories, not the system, need testing.
The toy also reports how often each pair of theories agrees across the six
systems.
"""
import os
import sys
import importlib.util

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "indicators", os.path.join(os.path.dirname(os.path.abspath(__file__)), "01_indicator_matrix.py"))
_ind = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ind)


def main(quick=False):
    sc = _ind.theory_scores()
    ths = list(_ind.THEORIES)
    short = [t.split(" (")[0] for t in ths]
    counts = []
    for s, d in sc.items():
        v = np.array([d[t] for t in ths])
        yes = int((v >= 0.5).sum())
        counts.append(yes)
        print(f"{s:34s}: candidate for {yes} of {len(ths)} theories; scores range {v.min():.2f} to {v.max():.2f}")
    V = np.array([[sc[s][t] >= 0.5 for t in ths] for s in sc])
    agree = (V[:, :, None] == V[:, None, :]).mean(0)
    i, j = np.unravel_index(np.argmin(agree + np.eye(len(ths))), agree.shape)
    print(f"least-agreeing pair: {short[i]} and {short[j]}, same verdict on {agree[i, j]:.0%} of systems")
    print(f"mean pairwise agreement {agree[np.triu_indices(len(ths), 1)].mean():.0%}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.barh(list(sc), counts, color="tab:blue")
    ax.set(xlabel="theories that call it a candidate (of 8)", title="Where the theories split")
    ax.tick_params(axis="y", labelsize=7)
    fig.tight_layout()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 30/03 -v`:

```text
adult human                       : candidate for 8 of 8 theories; scores range 1.00 to 1.00
octopus                           : candidate for 8 of 8 theories; scores range 0.50 to 1.00
honeybee                          : candidate for 7 of 8 theories; scores range 0.00 to 1.00
feed-forward image classifier     : candidate for 0 of 8 theories; scores range 0.00 to 0.25
recurrent embodied RL agent       : candidate for 5 of 8 theories; scores range 0.00 to 1.00
transformer-style language model  : candidate for 2 of 8 theories; scores range 0.00 to 0.50
least-agreeing pair: recurrent processing and attention schema, same verdict on 50% of systems
mean pairwise agreement 80%
```

![how far the theories' verdicts diverge for each kind of system](../figures/30_animals_and_machines/03_verdict_divergence.png)

*Limits:* Verdicts use a 0.5 threshold on the illustrative scores of toy 30.1.

</details>

<details>
<summary><b>Level 4: <code>04_theory_weights.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - how much a pooled credence would depend on how the theories are weighted.
Status: [Proposed here] (labels as in the README's label table).

A single "probability of consciousness" for a system would need a weight
for each theory. Nobody knows those weights. The toy draws the weights from
a flat Dirichlet distribution (every weighting equally likely), forms the
weighted average of the per-theory scores of toy 30.1 for each draw, and
reports the 5 % to 95 % range of the result. A wide range is the reason the
study reports a profile per theory and never one pooled number.
"""
import os
import sys
import importlib.util

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "indicators", os.path.join(os.path.dirname(os.path.abspath(__file__)), "01_indicator_matrix.py"))
_ind = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ind)


def main(quick=False):
    sc = _ind.theory_scores()
    ths = list(_ind.THEORIES)
    g = rng(3004)
    W = g.dirichlet(np.ones(len(ths)), 2000 if quick else 20000)
    ranges = {}
    for s, d in sc.items():
        v = np.array([d[t] for t in ths])
        p = W @ v
        lo, hi = np.percentile(p, [5, 95])
        ranges[s] = (lo, np.median(p), hi)
        print(f"{s:34s}: weighted score 5-95 % range {lo:.2f} to {hi:.2f} (median {np.median(p):.2f}); "
              f"with all weight on one theory it could be anywhere from {v.min():.2f} to {v.max():.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    names = list(ranges)
    for k, n in enumerate(names):
        lo, md, hi = ranges[n]
        ax.plot([lo, hi], [k, k], color="tab:blue", lw=3)
        ax.plot(md, k, "ko", ms=4)
    ax.set_yticks(range(len(names))); ax.set_yticklabels(names, fontsize=7)
    ax.set(xlabel="weighted score", xlim=(0, 1), title="A pooled number depends on the weights chosen")
    fig.tight_layout()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 30/04 -v`:

```text
adult human                       : weighted score 5-95 % range 1.00 to 1.00 (median 1.00); with all weight on one theory it could be anywhere from 1.00 to 1.00
octopus                           : weighted score 5-95 % range 0.63 to 0.89 (median 0.77); with all weight on one theory it could be anywhere from 0.50 to 1.00
honeybee                          : weighted score 5-95 % range 0.43 to 0.77 (median 0.61); with all weight on one theory it could be anywhere from 0.00 to 1.00
feed-forward image classifier     : weighted score 5-95 % range 0.01 to 0.10 (median 0.04); with all weight on one theory it could be anywhere from 0.00 to 0.25
recurrent embodied RL agent       : weighted score 5-95 % range 0.29 to 0.63 (median 0.45); with all weight on one theory it could be anywhere from 0.00 to 1.00
transformer-style language model  : weighted score 5-95 % range 0.08 to 0.32 (median 0.18); with all weight on one theory it could be anywhere from 0.00 to 0.50
```

![how much a pooled credence would depend on how the theories are weighted](../figures/30_animals_and_machines/04_theory_weights.png)

*Limits:* Theory weights from a flat Dirichlet distribution; any other prior gives other ranges.

</details>

<details>
<summary><b>Level 5: <code>05_precaution.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - a precautionary rule: when does the chance of sentience call for care?
Status: [Proposed here] (labels as in the README's label table).

Birch (2024) argues for precaution toward "sentience candidates": where there
is a realistic possibility of sentience, proportionate steps are owed. A
simple decision version: take a protective step when p x H > C, where p is
the credence that the system can suffer, H the harm prevented if it can and
C the cost of the step. So the threshold is p* = C / H. With p uncertain
(toy 30.4), the toy reports, for each system and several cost-to-harm
ratios, the share of theory weightings under which precaution is called
for. Nobody knows how an indicator score maps to a credence, so it uses two
mappings: lenient (p equals the weighted score) and strict (p equals the
score to the fourth power, so a system needs nearly all of a theory's
indicators). The values are illustrative and describe kinds of system, not
any species or deployed product; the point is the shape of the decision.
"""
import os
import sys
import importlib.util

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

_spec = importlib.util.spec_from_file_location(
    "indicators", os.path.join(os.path.dirname(os.path.abspath(__file__)), "01_indicator_matrix.py"))
_ind = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ind)


def main(quick=False):
    sc = _ind.theory_scores()
    ths = list(_ind.THEORIES)
    g = rng(3005)
    W = g.dirichlet(np.ones(len(ths)), 2000 if quick else 20000)
    ratios = [0.01, 0.1, 0.3, 0.6]
    table = {}
    for name, power in [("lenient", 1), ("strict", 4)]:
        print(f"{name} mapping (p = score^{power}): share of theory weightings that call for care, "
              f"at cost/harm {', '.join(f'{r:g}' for r in ratios)}")
        for s, d in sc.items():
            p = (W @ np.array([d[t] for t in ths])) ** power
            row = [float(np.mean(p > r)) for r in ratios]
            table[(name, s)] = row
            print(f"  {s:34s}: " + ", ".join(f"{x:.0%}" for x in row))
    print("the verdict for the middle rows turns on the mapping and the cost ratio, which no theory supplies")
    fig, ax = plt.subplots(1, 2, figsize=(9, 4), sharey=True)
    for k, name in enumerate(["lenient", "strict"]):
        for s in sc:
            ax[k].plot(ratios, table[(name, s)], "o-", label=s)
        ax[k].set_xscale("log")
        ax[k].set(xlabel="cost of the protective step / harm prevented", title=f"{name} mapping")
    ax[0].set_ylabel("share of weightings that call for care")
    ax[1].legend(fontsize=6)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 30/05 -v`:

```text
lenient mapping (p = score^1): share of theory weightings that call for care, at cost/harm 0.01, 0.1, 0.3, 0.6
  adult human                       : 100%, 100%, 100%, 100%
  octopus                           : 100%, 100%, 100%, 99%
  honeybee                          : 100%, 100%, 100%, 55%
  feed-forward image classifier     : 94%, 6%, 0%, 0%
  recurrent embodied RL agent       : 100%, 100%, 94%, 8%
  transformer-style language model  : 100%, 89%, 7%, 0%
strict mapping (p = score^4): share of theory weightings that call for care, at cost/harm 0.01, 0.1, 0.3, 0.6
  adult human                       : 100%, 100%, 100%, 100%
  octopus                           : 100%, 100%, 62%, 8%
  honeybee                          : 99%, 70%, 9%, 0%
  feed-forward image classifier     : 0%, 0%, 0%, 0%
  recurrent embodied RL agent       : 91%, 14%, 0%, 0%
  transformer-style language model  : 5%, 0%, 0%, 0%
the verdict for the middle rows turns on the mapping and the cost ratio, which no theory supplies
```

![a precautionary rule: when does the chance of sentience call for care?](../figures/30_animals_and_machines/05_precaution.png)

*Limits:* Two arbitrary mappings from indicator score to credence; cost-to-harm ratios are illustrative.

</details>
