## 3. Observer-based quantum mechanics

**Status: Speculative.** These are interpretations of quantum mechanics plus, in a few cases, proposals that consciousness causes collapse. Standard quantum predictions are not in question; what they mean is.

### Plain summary

Quantum mechanics predicts the probabilities of measurement outcomes with extraordinary accuracy, but it does not say what a measurement is. John von Neumann (1932) showed that the boundary between the measured system and the "observer" can be moved anywhere along the chain of apparatus, nerves and brain without changing the predictions. London and Bauer (1939) and later Eugene Wigner (1961) suggested the chain ends in the observer's consciousness, which causes collapse. Modern relatives include QBism, where the quantum state is an agent's degree of belief and the Born rule is a rule of rational betting (Fuchs, Mermin & Schack 2014), and collapse models in which the collapse rate depends on a measure of consciousness (Chalmers & McQueen 2021).

### Core formula

The Born rule gives outcome probabilities, and QBism rewrites it as a constraint linking an agent's expectations for an actual measurement $D$ to those for a reference measurement $H$ (a symmetric informationally complete measurement in dimension $d$):

$$P(D_j)=\sum_{i=1}^{d^2}\Big[(d+1)\,P(H_i)-\frac{1}{d}\Big]\,P(D_j\mid H_i)$$

The consciousness-weighted collapse model used in toy 3.5 adds dephasing in the basis of "conscious states":

$$\frac{d\rho}{dt}=-\frac{i}{\hbar}[H,\rho]+\gamma\,(\sigma_z\rho\,\sigma_z-\rho),\qquad \gamma=\lambda\,(\Delta\Phi)^2$$

- $P(H_i)$, $P(D_j\mid H_i)$: the agent's probabilities for the reference outcomes and for $D$ given each.
- $\rho$, $H$: density matrix and Hamiltonian; $\sigma_z$: the operator that distinguishes the two conscious states.
- $\gamma$: collapse rate, in s$^{-1}$; $\Delta\Phi$: difference in integrated information between the branches, in bits; $\lambda$: free parameter, in s$^{-1}$ bit$^{-2}$. The bit is a convention here rather than a physical dimension, in the way a second is: it is carried in the notation so that the units of $\lambda$ record which measure of integrated information was used. Normalising $\Delta\Phi$ against a stated reference would make $\lambda$ a plain rate, at the cost of a second free scale, so it is not done here.

For strong collapse ($\gamma\gg\Omega$) the transitions between conscious states slow down (quantum Zeno effect). The coherence decays at $2\gamma$, so each transition occurs at rate $W=\Omega^2/4\gamma$ in the rate equation $\dot p=W(1-2p)$, and the population difference decays at $2W=\Omega^2/2\gamma$. Toy 3.5 measures it: with $\gamma=16$ the system first reaches 25 % occupation at $t=22.2$, against the analytic $\ln2/2W=2\gamma\ln2/\Omega^2=22.2$. The estimate fails when $\gamma$ is not large ($\gamma=0.25$ would give 0.35 against a simulated 1.16), so the toy prints it only for $\gamma\ge2\Omega$.

### Extrapolated properties

- **[S]** Unobserved systems would stay in superposition until a conscious system interacts with them, so physics before the first observers would be indeterminate.
- **[S]** If collapse rate grows with $\Delta\Phi$, brains would collapse their own superpositions almost instantly, freezing transitions between experiences through the Zeno effect (toys 3.4-3.5). Chalmers and McQueen note that this makes the simplest versions of their model fail.
- **[S]** In QBism there is no observer-independent quantum state; every state belongs to an agent. Consciousness is presupposed rather than explained.

### What it shares with the telepathy sections [S]

This section and section 22 both touch the same measured constraint: how far the probabilities of quantum outcomes may depart from the Born rule. The three-slit experiment bounds the normalised three-path term below a hundredth of the two-path term (Sinha et al. 2010; $\kappa=0.0034\pm0.0038$ on the attenuated-laser run, read in full for this study). It is tempting to read that one number as constraining both areas at once. It does not. The Sorkin parameter bounds one specific kind of departure, multi-path interference, and is an approximate measure of Born-rule violation rather than a general one, so it does not bound a mind biasing which outcome occurs: a bias that produced no extra interference would leave $\kappa$ untouched. What the two sections share is a suggestive overlap and not a joint limit. A joint falsifier would need an experiment that bounds outcome bias itself, and neither section cites one. Section 20 has the nearest thing, the experiments that asked random devices to lean, and they found no such bias.

### Predictions and falsifiers

- **[S]** Consciousness-caused collapse predicts that an interference pattern recorded by an apparatus but never looked at by anyone would differ from one looked at. All such tests so far find the standard predictions; most versions of the idea predict no difference at all, which makes them hard to falsify.
- **[S]** Collapse models with a $\Phi$-dependent rate predict extra noise in systems with high $\Phi$ and can in principle be bounded by the same experiments that bound other collapse models (section 1).
- **[E]** Wigner's-friend scenarios test whether "observed events" are absolute. Bong et al. (2020) showed that three assumptions (no superdeterminism, locality and absoluteness of observed events) jointly imply inequalities that quantum mechanics violates, and observed violations in a small photonic experiment.

### Evidence for

- **Textbook.** **[E]** The predictions all these views share with standard quantum mechanics are among the best tested in science, but that evidence does not favour any interpretation.
- **Replicated.** **[E]** The quantum Zeno effect is real and observed in trapped ions (Itano et al. 1990).
- **Peer-reviewed.** **[C]** Local-friendliness violations, which rule out combining absolute observed events with local agency, have now been shown with "friends" that are increasingly observer-like circuits on quantum computers: from a branch factor of 0 to 16 (Zeng, Labib & Russo 2025, arXiv:2409.15302), and with agents that store outcomes, act on them and bet on future results using the Born rule, on an IBM processor (Laux & Cavalcanti 2026, arXiv:2609.12527 [preprint]). These keep quantum mechanics intact; they push the question of what counts as an observer toward systems that could one day be tested.
- **Argument.** **[S]** Chalmers & McQueen (2021, arXiv:2105.02314) combine IIT with continuous spontaneous localisation; they accept that simple versions are falsified by the Zeno effect (toy 3.5) and argue more complex versions could be tested on quantum computers.

### Criticism

- Decoherence (section 8) explains why we never see macroscopic superpositions without invoking consciousness.
- If consciousness collapses wavefunctions, the theory has to say what counts as conscious, which brings back the problems of sections 2 and 7.
- QBism is internally consistent but changes the question: it says how agents should bet, not why there are agents.
- McQueen, Durham & Müller (2026, *Entropy* 28, 394; preprint arXiv:2309.13826, 2023) prove that a single Lindblad collapse operator cannot make collapse rates track the differences between conscious states; a two-node "Schrödinger's dyad" already needs 27 operators (99 for its quantum version), and the count explodes with size. This makes IIT-based collapse (toy 3.5's $\gamma=\lambda\Delta\Phi^2$ is the single-operator simplification) far harder to state and to separate from ordinary decoherence.
- Yu & Nikolić (2011, arXiv:1009.2404) argue that existing which-path experiments already show interference is lost when path information exists but is never consciously registered, so conscious registration is not needed for collapse.

### Further in

**What this section left out.** Two things. The first is that the idea *was* tested directly, by asking whether one person can tell that another has already looked.

- **Peer-reviewed.** **[C]** In 1977 a second observer guessed exactly at chance whether a first had seen each click of a radioactive source (Hall, Kim, McElroy & Shimony 1977, *Foundations of Physics*, not opened; described by Bierman).
- **Preprint.** **[C]** Bierman (2003, arXiv:physics/0312115 [preprint], read through a reading tool) said the delay had been too short. The new version used one second and recorded brain waves instead of guesses. In 30 people it gave a small early difference, about 1 in 50 by chance, with the most important control still to come. No independent repeat was found in this search.

The second is a consequence. Every idea here that lets noticing change the odds, however gently, is also a telephone faster than light. Take two linked particles far apart. If an outcome somebody will notice comes up a little more often than its odds, then choosing what to notice here shifts the counts there. No version escapes by being small: it only gets slower (toy 84.2).

**Newer results.** No new experiment of 2026 beyond those in this section was found.

**Strongest case.** Nobody has a settled account of what a measurement is, and tests with ever better stand-ins for an observer keep showing that "everyone's facts are simply facts" can't be held together with two other plain assumptions.

**Worst problem.** It must choose. If noticing changes the odds of an outcome, messages outrun light. If it only ends a superposition and leaves the odds alone, no message gets through and the idea can be tested, but then it must say what counts as noticing and why a watched brain doesn't freeze.

**One term further.** Toy 84.2 gives outcomes a pull toward being noticed and sizes the search. **[P]**

**Beside the author's picture.** It fits on two points and clashes on none. If consciousness is a small sliver of something vast, though, it is hard to see why the vast part should wait on the sliver to become definite. The two pictures pull against each other there.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for the interpretations (von Neumann's movable cut, QBism, relational views) | F5, only in consciousness-dependent collapse models (Chalmers & McQueen 2021): a collapse rate set by a measure of consciousness predicts departures from unitary evolution in brain-like systems. A version in which noticing shifts the odds also bends F1 and F2 (section 84, toy 84.2). | New dynamics that no experiment has seen; Wigner's-friend tests constrain the joint assumptions but have found no departure. |

### In light of the others

**What only this view says.** Consciousness takes part in measurement itself: on the von Neumann-Wigner reading it completes the collapse, and in the Chalmers-McQueen model the collapse rate is $\gamma=\lambda\Delta\Phi^2$. Of the theories in Part I it is the only one in which mind acts on physics rather than riding on it, and so the only one of them with a direct bench-top test of mind on matter.

**What it shares.** With section 1, that collapse is real and tied to mind (in the opposite direction). With section 2, $\Phi$ as the variable that decides. With section 12, QBism and relational quantum mechanics also put observers at the centre, without requiring that they be conscious. Adlam's relational version meets its own combination problem (section 7). The double-slit and random-generator studies of section 20 are this view's experiments.

**Where it conflicts.** Section 8: decoherence explains why outcomes look definite without any mind. Section 3's own Zeno problem and McQueen's 27-operator result make the strong form hard to state. Section 20: none of the direct tests has replicated. Section 21 needs the opposite reading, in which nothing collapses and every branch is received.

### Toys

<!-- TOYS 03 -->
