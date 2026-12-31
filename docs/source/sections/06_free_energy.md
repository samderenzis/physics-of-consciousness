## 6. The free-energy principle and predictive processing

**Status: Established** as a mathematical framework for inference and learning; **Contested** as a theory of consciousness, which it does not claim to be on its own.

### Plain summary

Karl Friston's free-energy principle says that any system that keeps itself in a limited set of states (a living thing) must, in effect, minimise surprise about its sensory input. Since surprise cannot be computed directly, the system minimises an upper bound on it, the variational free energy, by improving its internal model (perception) and by changing the world to match its predictions (action) (Friston 2010). Predictive processing is the neural version: the brain is a hierarchy that predicts its inputs and passes up only the errors, weighted by their reliability ("precision"). Accounts of consciousness built on this (for example Clark 2013; Hohwy 2013; Seth 2021) say that what we experience is the brain's best prediction, especially predictions about the body.

### Core formula

$$F(q)=\sum_s q(s)\big[\ln q(s)-\ln p(o,s)\big]=\underbrace{-\ln p(o)}_{\text{surprise}}+D_{\mathrm{KL}}\big(q(s)\ \Vert\ p(s\mid o)\big)\ \ge -\ln p(o)$$

- $o$: observations; $s$: hidden states of the world; $q(s)$: the system's belief.
- $p(o,s)$: generative model; $p(s\mid o)$: exact posterior.

Because the KL term is never negative, $F$ is an upper bound on surprise and reaches it exactly when $q$ is the posterior (toy 6.1 checks this numerically: minimum $F=1.2208$ nats, equal to the surprise). For Gaussian beliefs, gradient descent on $F$ gives neural update rules driven by precision-weighted prediction errors (Bogacz 2017):

$$\dot\varphi=\frac{v_p-\varphi}{\Sigma_p}+\frac{u-g(\varphi)}{\Sigma_u}\ g'(\varphi)$$

- $\varphi$: current estimate; $v_p$, $\Sigma_p$: prior mean and variance; $u$: sensory sample; $\Sigma_u$: sensory variance; $g$: how hidden causes generate input.

With Bogacz's numbers ($v_p=3$, $\Sigma_p=1$, $u=2$, $\Sigma_u=1$, $g(v)=v^2$) both this rule and a network of explicit error units converge to the exact posterior mode 1.567 (toy 6.2).

### Extrapolated properties

- **[C]** Perception is controlled guessing: the percept is the prior and the senses combined in proportion to their precisions (toy 6.3; with sensory precision ten times the prior's, 91 % of the weight is on the senses).
- **[C]** Attention is the setting of precision; hallucination-like states arise when priors are too precise relative to the senses.
- **[C]** Action and perception are the same process (toy 6.4: an agent that acts keeps its body at 36.5 °C in a cold spell; one that only perceives ends at 30 °C believing it is 31.4 °C).
- **[C]** Hierarchies learn how volatile the world is, so surprise at a change point raises the learning rate (toy 6.5).

### Predictions and falsifiers

- **[C]** Neural responses should scale with precision-weighted prediction error (for example, mismatch responses that grow with surprise and shrink with expectation).
- **[C]** Disrupting precision (pharmacologically or in disorders such as psychosis) should change perception in the direction the model predicts.
- **[E]** As a principle it is not falsifiable on its own (Friston says so); specific process models built on it are.

### Evidence for

- **Replicated.** **[E]** Mismatch negativity and repetition suppression behave in ways that hierarchical predictive models capture; predictive coding has been proposed as the framework that unifies the adaptation and model-adjustment accounts of the mismatch negativity (Garrido et al. 2009).
- **Peer-reviewed.** **[E]** The hierarchical Gaussian filter gives a framework for learning under volatility driven by precision-weighted prediction errors (Mathys et al. 2011).

### Measured correlations

The principle's own quantities, prediction error and precision, are not measured directly. What
is measured is the mismatch negativity, the extra scalp response to a sound that breaks a
pattern, read here as a precision-weighted prediction error. The three results below are the
ones with numbers attached.

- **Peer-reviewed.** **[E]** Ketamine, which blocks the NMDA receptor, cut the mismatch
  negativity in 20 healthy volunteers: peak amplitude to a pitch change fell 27 % and to a
  duration change 21 %, against placebo in a single-blind crossover (Umbricht et al. 2000,
  according to PubMed). Falsifier: a drug that lowers the mismatch negativity without changing
  how much weight the senses get in a fitted perceptual model.
- **Peer-reviewed.** **[E]** The mismatch negativity is not usually affected by where attention is
  directed, which is why it is read as an automatic comparison rather than a report (Tiitinen
  et al. 1994, abstract read). Falsifier: a design in which the response tracks attention as
  closely as it tracks surprise.
- **Peer-reviewed.** **[E]** Two kinds of violation come apart. A local violation, one odd tone
  in a five-tone group, gives an early response in auditory cortex whether or not the listener
  attends. A global violation, an odd group in a sequence of groups, gives a late distributed
  response only when the listener attends and is aware of the pattern; among eight
  non-communicating patients only those judged conscious showed it (Bekinschtein et al. 2009,
  abstract read). Falsifier: a reliable global-violation response in a patient with no other
  sign of awareness.
- **Derived here.** **[C]** Mapping the drug effect onto the model's own parameter: in Bogacz's
  network the sensory error unit settles at 0.4570 with his numbers, and reproducing the 27 %
  drop needs the sensory variance $\Sigma_u$ multiplied by 3.71, the 21 % drop by 2.87 (toy
  6.2). That is a sensory precision 73 % below baseline, and it drags the estimate from 1.567
  to 1.799, toward the prior. Falsifier: a measured perceptual shift under ketamine in the
  opposite direction, away from the prior.

What this does and does not settle. The first two results are about a mechanism, not about
consciousness: an anaesthetised brain and an inattentive brain both produce a mismatch
negativity. Only the third touches awareness, and it does so by showing that the late,
distributed response needs it. That is the signature
[global workspace theory](#5-global-neuronal-workspace-gnw) predicts as well, from ignition
rather than from precision, so the local-global result supports section 5 at least as strongly
as it supports this section. Nothing here separates the two, and the study does not claim it
does.

### Criticism

- Aguilera, Millidge, Tschantz & Buckley (2022, arXiv:2105.11203) worked through the principle's assumptions for simple linear stochastic systems and found that a Markov blanket, the boundary that lets internal states be read as inferring external ones, exists only in a narrow range of parameters, and that a key step equating average dynamics with the dynamics of the average fails in general. In a reply, Heins & Da Costa (2022, arXiv:2205.10190) accepted that blankets are not guaranteed by sparse coupling alone and derived exact conditions under which sparse coupling does or does not give a blanket, for Gaussian steady states of linear and non-linear systems; whether realistic models meet those conditions is left open (abstract read). The disagreement is about how general the principle is, not about its use as a modelling tool.
- The principle is so general that almost any adaptive behaviour can be described in its terms; critics say this makes it a modelling language rather than a theory.
- It explains what the brain computes but not why that computation is experienced; for consciousness it must be combined with a further claim (for example, that experience is the content of the top-level model of the self).

### Further in

**What this section left out.** That a principle for all living things needs an extra claim before it speaks of consciousness, and that such a claim now exists in testable form.

**Newer results.**
- **Peer-reviewed.** **[C]** Whyte and colleagues (2026, *Physics of Life Reviews* 56, 4; preprint arXiv:2410.06633, read through a reading tool) set out a minimal theory. A content is conscious when the brain's best guess about it is precise enough, slow enough and settled enough to steer what the creature does next. It lists what would refute it: experience of something the brain's guess never settled on, or a settled, steering guess with no experience. Two groups of commentators object, among other things, that it explains reach and not feel.
- **Peer-reviewed.** **[E]** This theory and integrated information can't be one theory. Networks can be built that predict their next step identically, and so have the same expected free energy, while some are integrated and others score zero (Tanabe 2026, abstract read).
- In the made-up mind of section 85 this theory gives the same verdict as the workspace in all twelve states. That may be the toy's crudeness. It may also be that the two are one theory in two vocabularies, and nobody has named the experiment that separates them. **[P]**

**Strongest case.** It joins perceiving, acting, learning and staying alive in one line of mathematics.

**Worst problem.** A line that fits everything alive picks out nothing as conscious. Everything specific comes from the added claim.

**One term further.** Toy 83.2 asks which surprise can never be predicted away. **[P]**

**Beside the author's picture.** It clashes on two points as a theory of consciousness and on none as a theory of awareness. Its nested levels fit the author's thought that the fundamental may have levels of its own.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6. Free-energy minimisation runs on a real thermodynamic budget, consistent with F3. | none | None. The mathematics is established; its claim to explain consciousness is the contested part. |

### In light of the others

**What only this view says.** Anything with a Markov blanket behaves as if it minimised free energy, so the line between self and world is a statistical boundary. It is the only view that treats perception, action and attention as one process, and the only one that applies the same bound to a boundary at any scale.

**What it shares.** With section 5, attention as selection (here, precision). With section 18, priors and precision drive mechanism M6 (rendering on the receiver's side). With section 16 and section 19 (parallel 5), the blanket meets the horizon and the holographic screen. With section 20, expectation (a prior) is the ordinary explanation of presentiment. With section 9, perception is a model and not a copy.

**Where it conflicts.** Section 5: no threshold. Section 2: function is not enough for IIT. Section 9: Hoffman says fitness beats truth, while free energy rewards models that track hidden causes. Section 19: the cosmic horizon lets nothing in, so it has no sensory states and is not a blanket in this sense.

**Added in version 1.10.0.** Section 56 puts a price on felt time, which gives a moment a best length. Section 55 has trances in which the guess "I am doing this" fails and awareness stays. Section 59 disagrees at the root if this is a theory of consciousness. Read as a theory of awareness alone, the two can stand together.

### Toys

<!-- TOYS 06 -->
