## 25. Higher-order theories and perceptual reality monitoring

**Status: Contested,** and one of the main mainstream contenders. The measures it uses (signal detection, meta-d′) are **Established**; whether prefrontal cortex is needed for experience is the open dispute.

### Plain summary

Higher-order theories say a mental state is conscious when the mind represents itself as being in it. Seeing red without any inner "I am seeing red" would be processing in the dark, as in blindsight. David Rosenthal's version needs a thought about the state (Rosenthal 2005). Richard Brown, Hakwan Lau and Joseph LeDoux set out the neural versions and argue that the higher-order states sit mainly in prefrontal cortex (Brown, Lau & LeDoux 2019). Lau's perceptual reality monitoring (PRM) is the most testable form: sensory cortex is active both when we perceive and when we imagine, so a higher-order discriminator must tag each sensory signal as "real, present now" or not, and a signal is experienced as perception when it gets that tag.

The theory therefore predicts that experience and performance can come apart. An observer can discriminate well while its read-out of its own perception is poor (blindsight), and the same discrimination can feel seen or unseen depending on a higher-order criterion.

### Core formula

The tools are from signal detection theory. First-order sensitivity is $d'=z(H)-z(F)$, with hit rate $H$, false-alarm rate $F$ and $z$ the inverse normal. Second-order (metacognitive) sensitivity asks how well confidence separates correct from incorrect answers. Maniscalco and Lau (2012) express it in the same units: **meta-d′** is the $d'$ an ideal observer would need to produce the observed type-2 ROC curve. Metacognitive efficiency is

$$M=\frac{\text{meta-}d'}{d'}$$

- $M=1$: confidence uses all the evidence the decision used; $M<1$: information is lost between decision and confidence.
- The study's toys estimate meta-d′ by matching the type-2 area under the ROC curve, $\mathrm{AUC}_2(d)=\int$ over the ideal observer's confidence, to its observed value (toys/_sdt.py); this is a simpler estimator than Maniscalco and Lau's maximum-likelihood fit and agrees with it for an ideal observer.

PRM adds one more criterion: a signal with source feature $f$ is tagged "real" when $f>c$. Lowering $c$ turns imagery into reported perception.

### Extrapolated properties

- **[E]** An observer whose confidence reads the same evidence as its decision has $M\approx1$ at every difficulty: in toy 25.1, $M=1.04$, 1.00 and 0.99 at $d'=0.5$, 1.5 and 2.5.
- **[C]** Blindsight as a broken read-out: in toy 25.2, adding noise only to the confidence path leaves accuracy at 0.77 and $d'$ at 1.51 while meta-d′ falls from 1.46 to 0.00. The observer performs well and "sees" nothing (Persaud, McLeod & Cowey 2007 used wagering to show this in a patient).
- **[C]** Matched performance, different experience: in toy 25.3, a stricter "seen" criterion lowers reported visibility from 0.44 to 0.28 with $d'$ and meta-d′ unchanged; a noisier higher-order read-out leaves $d'$ at 1.49 but halves meta-d′ (1.43 to 0.64). These are two different higher-order stories, and only the second changes metacognition.
- **[C]** Hallucination as a lax reality criterion: in toy 25.4 (source features 1, 0 and −1 for external, imagined and empty, SD 0.8), moving the criterion from $c=0.5$ to $c=0$ raises imagery tagged as real from 0.27 to 0.50 while real stimuli tagged real rise from 0.73 to 0.89.

### What it shares with the first-person account, and what the pair predicts [S]

Section 10 records this study's author describing a component that knows you exist, always present and unvarying. Higher-order theories make exactly that knowing a separate representation of a first-order state, rather than something built into the state itself, and that is the whole dispute between them and the reflexive view. The two sections share the question and neither states the shared prediction: if the knowing is a separate representation, it should be disruptable on its own, leaving the content intact but unaccompanied, and if it is built in, nothing should be able to separate them. Toy 10.4 prices the measurement, since any measure of the self-present component has to agree between states within 0.85 of its own standard deviation, which costs 24 subjects an arm. So the higher-order claim has a test it does not currently cite, and the first-person account has a literature it does not currently answer to.

### Predictions and falsifiers

- **[C]** Disrupting prefrontal cortex should lower metacognitive efficiency or reported visibility while first-order performance stays matched. Lau and Passingham (2006) and Rounis et al. (2010) reported such effects.
- **[C]** If careful experiments find experience intact and metacognition intact after prefrontal lesions or stimulation, and no-report designs show no prefrontal involvement, the neural higher-order view loses its main support. This is the Boly versus Odegaard dispute below.
- **[P]** A preregistered prefrontal TMS study with an equivalence test: toy 25.5 shows that detecting a 0.2 drop in $M$ needs 43 participants at 200 trials each, but showing that any drop is smaller than 0.1 needs 231. A null result settles nothing below the equivalence sample size.

### Evidence for

- **Peer-reviewed.** **[E]** Metacognitive efficiency varies between people and tasks and can be measured with meta-d′ (Maniscalco & Lau 2012).
- **Peer-reviewed.** **[C]** Lau and Passingham (2006) found a masking condition with matched performance but different visibility, with the difference in mid-dorsolateral prefrontal cortex (area 46). Rounis et al. (2010) found that theta-burst TMS to dorsolateral prefrontal cortex lowered metacognitive efficiency with performance held steady.
- **Replicated.** **[C]** Blindsight patients can discriminate above chance, and one did so while wagering as if guessing (Persaud, McLeod & Cowey 2007, a single patient).

### Criticism

- A replication of the Rounis et al. TMS result failed in two experiments, and showed that the original analysis depended on excluding participants with unstable signal-detection estimates (Bor et al. 2017). Authors of the original study criticised that replication, and Bor et al. (2018) replied defending it; the exchange turns on how to exclude unstable signal-detection data, and it is unresolved.
- Boly et al. (2017) argue that the neural correlates of experience are mainly posterior and that prefrontal activity tracks report and task, not experience. Odegaard, Knight and Lau (2017), in the same issue, argue that prefrontal lesion and stimulation data do show effects on experience when the right measures are used. The two papers read the same literature in opposite ways.
- Higher-order theories face the "targetless" problem: if the higher-order state misrepresents a first-order state that does not exist, what is experienced? Rosenthal says the higher-order state alone fixes experience, which critics find hard to square with the theory's own motivation.
- As with global workspace theory (section 5), critics say the theory explains report and confidence rather than experience (section 10).

### Further in

**What this section left out.** Experiences that feel *realer* than real. The theory says a signal counts as real when it clears a bar. It says nothing about a signal that clears it by far too much, which people report after coming close to death. Eight such patients' memories were richer than their memories of real events (Thonnard et al. 2013, abstract read).

**Newer results.**
- **Peer-reviewed.** **[E]** The bar has been found. In 26 people, activity in one mid-level visual area added up what was seen and what was imagined, and when the sum was strong enough people took imagination for sight. A region at the front of the insula went with the decision (Dijkstra et al. 2025, abstract read).
- **Preprint.** **[C]** Rival camps ran four experiments together, thirty people in each. Unattended things looked stronger than people's performance on them warranted, and did so exactly when attention helped performance more than it helped visibility (Tian et al. 2025 [preprint], abstract read, later version through a reading tool). The authors say it constrains the theories and doesn't settle between them.

**Strongest case.** It is the only theory that explains why seeing, imagining, hallucinating and guessing right with no sense of seeing feel different when the same visual areas are at work.

**Worst problem.** Take the watcher away and it says there is nobody home. Infants, most animals and people absorbed in something all press on that.

**One term further.** Toy 83.3 lets the bar move. **[P]**

**Beside the author's picture.** It clashes on three points. One is the point the author holds most firmly: this theory builds consciousness out of a kind of self-awareness. Read as a theory of awareness, the clashes go, and it becomes a good account of the part the author says *varies*.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Higher-order representation is ordinary neural computation. |

### In light of the others

**What only this view says.** A state is experienced only when the system represents itself as being in it, so experience can come apart from performance in a measurable way: same $d'$, different meta-d′ or visibility. PRM adds that experience as perception is a verdict of a reality monitor, which gives a single account of perception, imagery and hallucination.

**What it shares.** With global workspace theory (section 5) it places important machinery in prefrontal cortex and treats report seriously. With the attention schema and illusionism (section 27) it treats awareness as a model the brain builds of its own states. With predictive processing (section 6) PRM shares the idea of precision on a sensory signal; a reality tag is close to a precision estimate.

**Where it conflicts.** Recurrent processing theory (section 26) says local recurrence in sensory cortex is enough and prefrontal cortex is needed only for report: this is the sharpest disagreement in the field. IIT (section 2) places experience in a posterior hot zone and denies that a higher-order representation is needed. Block's overflow (section 10) says experience can outrun any higher-order access.

**Added in version 1.10.0.** One theory of hypnosis says that it is an intention one is not aware of having, and easily hypnotised people do place the moment of deciding later (section 55). Section 56 extends knowing that one knows into a ladder that loses a share at each rung, section 58 follows it, and section 54 has a model with a picture of itself and no claim to feeling.

### Toys

<!-- TOYS 25 -->
