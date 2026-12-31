## 9. Consciousness-first theories

**Status: Speculative.** These are metaphysical frameworks; the mathematical parts (Hoffman's agent kernels) are well defined, but no experiment yet distinguishes them from physicalism.

### Plain summary

These views turn the usual question around. Instead of asking how matter produces mind, they take consciousness as the basic thing and ask how the appearance of a physical world arises from it.

- **Hoffman's conscious realism and interface theory.** Evolution shapes perception for fitness, not truth, so spacetime and objects are a species-specific "user interface", not reality itself. Reality is a network of interacting conscious agents, each a loop of perceiving, deciding and acting (Hoffman & Prakash 2014; Hoffman, Singh & Prakash 2015).
- **Kastrup's analytic idealism.** There is one universal consciousness. Individual minds are dissociated parts of it, like the alters of a person with dissociative identity disorder; the body is what a dissociated mind looks like from outside (Kastrup 2018).
- **Cosmopsychism.** The universe as a whole is the basic subject, and smaller subjects are derived from it. This swaps panpsychism's combination problem (section 7) for a "decombination" problem (Shani 2015; Nagasawa & Wager 2016).
- **Russellian monism.** Physics captures only the structure of matter; its intrinsic nature may be experiential (Russell 1927; Eddington 1928). This is the common ground of panpsychism and idealism.
- **Wheeler's participatory universe.** "It from bit": physical things get their existence from the yes-or-no answers that observation elicits (Wheeler 1990). Wheeler did not say that only human minds count as observers.

### Core formula

Hoffman and Prakash define a conscious agent by three Markov kernels between experiences $X$, actions $G$ and a world $W$:

$$P: W\to X,\qquad D: X\to G,\qquad A: G\to W,\qquad E = D\ A\ P\quad(\text{experience-to-experience kernel})$$

- $P$ (perceive), $D$ (decide), $A$ (act): matrices whose rows are probability distributions.
- The order is $DAP$ and not $PDA$: with row-stochastic kernels acting on a row vector, a distribution over experiences passes through $D$ to actions, $A$ to the world and $P$ back to experiences. $PDA$ composes to a world-to-world kernel instead, and gives $\pi=(0.519,0.481)$ with $h=0.967$, which is not what the toy computes.
- The stationary vector $\pi$ of $E$ ($\pi E=\pi$) gives the long-run distribution of experiences; the entropy rate $h=-\sum_i\pi_i\sum_j E_{ij}\log_2E_{ij}$ gives how much new experience arrives per step.

In toy 9.1 the stationary distribution is (0.563, 0.437) and the entropy rate 0.956 bits per step, matched by simulating 20,000 loops. Two agents "join" by making each one's world the other's experience; the mutual information between them falls from 1.585 bits to 0 as noise is added (toy 9.2).

The fitness-beats-truth argument (Hoffman, Singh & Prakash 2015) compares a perceptual strategy that reports the true resource quantity with one tuned to payoff. When payoff is a non-monotonic function of the quantity, the payoff strategy wins: toy 9.3 gets average payoffs 0.530 versus 0.375 and drives the truth strategy below 1 % of the population in 27 generations. The toy is the worst case for truth: its two colours split exactly at the best quantity, so seeing "more" says nothing about payoff and the truth strategy does no better than a blind pick (0.375 is the average payoff).

### Extrapolated properties

- **[S]** Physical particles would be stable patterns in the dynamics of agent networks. Hoffman and Prakash conjecture that a kernel with period $d$ corresponds to a particle with momentum $h/d$; toy 9.4 shows only the mathematical part (eigenvalues near $e^{2\pi ik/d}$), not the physics.
- **[S]** Separate minds are dissociated regions of one mind; the number of minds changes as associations fade (toy 9.5: 4 minds when the between-community weight $b\le10^{-2}$, 1 mind when $b\ge1.8\times10^{-2}$).
- **[S]** Spacetime is emergent, which these authors link to the same idea in quantum gravity (section 12).

### Predictions and falsifiers

- **[S]** Interface theory predicts that no perceptual category matches the objective world, and that physics' basic objects will turn out to be derived. Hoffman and colleagues map the dynamics of conscious agents onto the decorated permutations that label the "amplituhedron" of particle physics, as a route to spacetime emerging from more basic structures (Hoffman, Prakash & Prentner 2023); no specific experiment yet.
- **[S]** Analytic idealism predicts no measurable departure from physics, so its support must come from parsimony and from facts about dissociation.
- **[S]** Any framework here would be in trouble if a fully physical theory derived experience, or if the mathematics of agent networks proved unable to reproduce quantum theory and relativity.

### Evidence for

- **Preprint.** **[S]** Barrett, Seth and colleagues, writing as critics of parts of IIT, argue that the panpsychism IIT implies (substrates of proto-consciousness everywhere) is philosophically defensible (2026, arXiv:2604.11482 [preprint]), which gives Russellian and cosmopsychist views a respectable neighbour in neuroscience.
- **Peer-reviewed.** **[E]** The evolutionary game results are mathematical and robust within their assumptions.
- **Peer-reviewed.** **[C]** Dissociative identity disorder shows that one brain can host apparently separate streams of experience (Strasburger & Waldvogel 2015, a case where visual cortex activity tracked which identity was present).

### Criticism

- Experiments and analyses that give observers no special role in quantum mechanics (Yu & Nikolić 2011, arXiv:1009.2404; local-friendliness tests on quantum computers, section 3) remove one traditional motivation for consciousness-first readings of physics, although they do not refute idealism, which predicts no difference.
- A 2026 preprint shows a learning agent given only quantum-probe data rebuilding the light-cone structure of spacetime in its memory (LeMaitre & Perche 2026, arXiv:2611.03596 [preprint]). This fits the interface idea that spacetime is a structure an agent constructs, but the agent and the field it probes are ordinary physics, so it equally supports a physicalist reading; it does not mention Hoffman.
- The fitness-beats-truth argument assumes that payoff is a non-monotonic function of the truth; where they are aligned, truth-tracking perception is favoured, and critics say science itself shows our perception is not wholly misleading.
- If physics is only an interface, it is unclear why it is so precise and so universal across species.
- Idealism must explain why the universal mind follows mathematical laws and why it dissociates.

### Further in

**What this section left out.** The sharpest recent mathematics of the family, and a mistake in it.

- **Preprint.** **[C]** Hoffman, Prakash and Chattopadhyay (2024 [preprint], read through a reading tool) define a smaller mind as one that watches a larger one: it takes a step only when the larger passes through its own few states. Minds then form an order under a rule much like logic. They conjecture that the smaller mind's rate of news is never above the larger's.
- **[E]** **The conjecture is false as stated.** Three states settle it. Let 1 and 2 always lead to 3, and let 3 toss a coin between 1 and 2. The whole gets half a bit a step, because every second step is certain. The part living in 1 and 2 only gets a full bit a step. Among 20,000 random chains the part beats the whole in 19 %. What holds instead is that the part's *share of the time* times its rate is never above the whole's rate (toy 84.5). The authors' own institute has since published the same correction, with another example (*Trace Logic and Theory of Computation*, section 6.6, a working paper).

**Strongest case.** It starts from the only thing nobody can doubt and doesn't have to conjure it from something else.

**Worst problem.** Eleven of the twelve recent results weighed in toy 85.5 say nothing about it. It gives up being wrong in order not to be wrong.

**One term further.** Toy 84.5 turns the corrected law into a statement about slivers. **[P]**

**Beside the author's picture.** The best fit of the eleven: eight of nine points. The ninth is the author's own. Here consciousness is *all* of the fundamental. For the author it is a small sliver of it. That one difference is enough that the author's picture should not be filed under this heading.

**A nearer neighbour.** Algom and colleagues (2026, *Neuroscience of Consciousness*, abstract read) revive Spinoza. There is one substance, and mind and matter are two of its sides. They tie it to brains poised at a tipping point. One thing beneath, with mind and matter as faces of it, is closer to the author than anything else found. It differs in that Spinoza's mind is a complete side, running all the way through, and not a sliver.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6, read as how experience appears: physics is the interface, not the reality behind it | none, provided agents do not change physical outcomes | The programme has to recover these constraints from its own agent dynamics, which it has not yet done in full. |

### In light of the others

**What only this view says.** Consciousness is fundamental and physics describes how it appears (Kastrup's idealism) or the interface it uses (Hoffman's conscious agents). The hard problem does not arise in it, as it does not in illusionism (section 27) for the opposite reason; the problem it gets instead is decombination: why one mind appears as many separate brains, and why each view comes from one place and one moment.

**What it shares.** IIT (section 2) treats experience as intrinsic, gives the boundary rule (exclusion) both this view and panpsychism need, and Barrett, Seth and colleagues, though critics of parts of IIT, argue that the panpsychism it implies is defensible. Panpsychism (section 7) shares Russellian monism; toy 9.5 is the panpsychist fusion toys (7.3 and 7.5) run in reverse. Section 6 agrees that perception is a model. Kastrup's dissociation strength plays the role of the coupling $\kappa$ of section 15. Telepathy becomes re-association inside one mind (section 13), and Hoffman's interface is mechanism M6 plus a selection step (section 18). Section 21 takes the same starting point to many universes. Section 23 gives decombination a geometric picture (one higher object meeting our space as separate slices), and section 24 treats the self as one observable face of a larger mind and asks what traces the rest would leave.

**Where it conflicts.** Section 7: decombination against combination. Section 19: the cosmic web exchanges signals far too rarely to be one mind, so a cosmic subject would need its unity from the fundamental level these views posit. Local-friendliness work and Yu and Nikolić remove one quantum motivation for it (section 3). It does not need the anomalies of sections 13 and 20; if they existed they would fit it more easily than physicalist views, and their absence does not refute it.

### Toys

<!-- TOYS 09 -->
