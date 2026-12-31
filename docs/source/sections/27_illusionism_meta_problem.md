## 27. Illusionism and the meta-problem

**Status: Contested** as philosophy, with testable parts. Illusionism is the main rival to taking the hard problem at face value: it says the problem is real as a fact about our judgements and empty as a fact about the world.

### Plain summary

Most theories in this study try to explain experience. Illusionism says the thing they try to explain, phenomenal consciousness in the strong sense of private, ineffable, intrinsic qualities, does not exist. What exists is a brain that represents its own states as having such qualities. Keith Frankish calls this the illusionist research programme (Frankish 2016); Daniel Dennett defended the view for decades (Dennett 1991). The illusion is not a mistake about something seen dimly; it is the content of an introspective model that is simplified for a purpose.

David Chalmers, who named the hard problem, gave the illusionist's question a neutral name: the **meta-problem** is why we judge that there is a hard problem, in his words "the problem of explaining why we think that there is a problem of consciousness", including why we say things like "it is hard to see how consciousness could be physical" (Chalmers 2018). That question is about behaviour and brain function, so it can be answered by ordinary science whatever one thinks of experience. Chalmers argues that any answer to the meta-problem will constrain answers to the hard problem; illusionists argue that once it is answered nothing is left over.

Michael Graziano's attention schema theory (AST), set out in section 10 (toy 10.2), is the most worked-out mechanism of this kind. The brain controls attention, a good controller needs a model of what it controls, and that model, a simplified sketch of "a subtle presence that grasps things", is what we report as awareness (Graziano 2013). Section 10 treats AST as a theory of awareness; this section treats it as an illusionist answer to the meta-problem, and its toys test the control claim and its consequences.

### Core formula

The toys model an attention schema as a Kalman filter over the controller's own attention $A_t$, read out late and noisily:

$$y_t=A_{t-1-\delta}+\varepsilon_t,\quad \varepsilon_t\sim N(0,R),\qquad \hat A_{t-1}=e_t+\sum_{k=t-1-\delta}^{t-2}u_k,\qquad u_{t-1}=G\ (T_{t-1}-\hat A_{t-1})$$

- $T_t$: the target; $u_t$: the attention command with gain $G=0.5$; $\delta$: read-out delay in steps; $R$: read-out noise; attention also drifts and is captured by sudden jumps.
- $e_t$: the schema's Kalman estimate of the delayed attention $A_{t-1-\delta}$, corrected by the read-out with gain $K=P/(P+R)$. The sum adds the commands issued since (an efference copy). Without a schema the controller steers by $y_t$ directly.
- After a sudden capture the schema's error falls by a factor $(1-K)$ per update, so a misreport of where one attends lasts a half-time of $\Delta t\ \ln2/(-\ln(1-K))$ (toy 27.4).

### Extrapolated properties

- **[C]** A model of one's own attention helps control when the read-out is late: in toy 27.1, with a delay of 2 steps the tracking error is 2.14 without a schema and 1.35 with one (read-out noise 0.5), 3.43 against 1.65 at noise 2; with a delay of 3 steps control without a schema is unstable, while with a schema the error is 1.48 and 1.76. With no delay the schema adds nothing (0.99 against 1.04).
- **[C]** Reports follow the model, not the attention: in toy 27.2, probes find the agent attending but reporting "not aware" on 14.9 % of probes and reporting "aware" while not attending on 9.2 %; reports match the true state on 75.9 %.
- **[S]** A compressed self-model reads as ineffable: in toy 27.3 the schema keeps 3 numbers of a 256-number attention state, rebuilds 51 % of its variance and carries about 26 bits against about 1821. A self-description generated from it says that something is there, where and how strongly, and nothing about what it is made of.

### Predictions and falsifiers

- **[P]** After a sudden capture of attention, people should misreport where they are attending for a short, calculable window: with drift 0.3 and read-out noise 2 (in the toy's units, an update every 10 ms) the half-time is 46 ms and 10 % error remains at 154 ms (toy 27.4). If reports of attention track its actual locus with no lag, the schema account is in trouble.
- **[C]** Disrupting the attention schema (by lesion or stimulation of the areas proposed to hold it) should impair control of attention and change reported awareness together; damage that removes reports of awareness while control of attention stays normal would count against AST.
- **[P]** If hard-problem intuitions come from a self-model every brain builds, they should appear in every culture and survive training; if they are learned, they should vary. Toy 27.5: with three cultures and two training levels, detecting a 10-point difference in endorsement needs 705 people per group (4230 in all) after correcting for 15 comparisons.

### Evidence for

- **Peer-reviewed.** **[C]** An artificial agent trained to control a spotlight of attention did so better when it was given an attention schema, and its performance fell when the schema was disabled (Wilterson & Graziano 2021, abstract read). This supports the control claim, not the claim about experience.
- **Replicated.** **[E]** People are poor at reporting the causes of their own behaviour and give confident reasons that do not match what moved them, which suggests introspective reports are generated rather than read off (Nisbett & Wilson 1977).
- **Peer-reviewed.** **[C]** Attention and reported awareness can be dissociated in the lab, as AST and higher-order theories predict (section 10; section 25's blindsight toys).

### Criticism

- The classic objection: an illusion is itself an experience, so illusionism presupposes what it denies. Illusionists answer that the "illusion" is a representation that misdescribes, and needs no phenomenal quality to exist; critics find this answer changes the subject.
- AST explains why we *say* we are aware; Graziano accepts that it does not explain experience in the strong sense and calls that the point (section 10). For anyone who takes experience as the one datum that cannot be doubted, this is giving up, not explaining.
- The control benefit is not specific to attention: any controller with delayed feedback benefits from a forward model (toy 27.1 shows this). AST needs evidence that the brain's model of attention is also the source of reports of awareness, which the control result does not give.

### Further in

**What this section left out.** That it can be made to give a number. If the mystery comes from reports that are poorer than the states they report, the size of the mystery is the size of the gap.

**Newer results.**
- **Peer-reviewed.** **[S]** Graziano (2026, *PNAS*, abstract read) widens the account from one inner sketch to five. A mind as it knows itself is a society of simplified models: of attention, of deciding, of emotion, of the body and of character. The paper adds that machines may already have some of these.
- **Preprint.** **[C]** Ji and colleagues (2023, arXiv:2302.06403 [preprint]) work out ineffability as information lost between a rich state and its report. They stop short of tying it to how puzzling the state seems. Toy 83.5 takes that step.

**Strongest case.** It is the only theory that explains, with nothing added, why *every* theory seems to leave something out.

**Worst problem.** The one everybody raises: seeming to feel pain is already feeling something. A second is less often raised. By its own measure the felt mystery of colour, pitch and pain should line up with how badly each is put into words, and nobody has checked.

**One term further.** Toy 83.5 sizes the puzzle and names the check. **[P]**

**Beside the author's picture.** The worst fit: five clashes. It denies the thing the author says is part of the fundamental. No re-reading helps.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Illusionism removes rather than adds: no new physics and no new property. |

### In light of the others

**What only this view says.** There is no hard problem in the world, only a hard-problem *judgement* produced by a simplified self-model. It is the only view in the study that treats the explanatory gap as data to be explained by neuroscience rather than as a gap in physics.

**What it shares.** With higher-order theories (section 25) it treats awareness as the brain's model of its own states; with predictive processing (section 6) it treats experience as the content of a model; with section 10 it shares AST and the access side of the distinction. Its treatment of reports fits the psychology of section 20.

**Where it conflicts.** Directly with panpsychism (section 7), consciousness-first views (section 9) and hidden properties (section 24), all of which take phenomenal consciousness as the one thing that cannot be an illusion and build on it. With IIT (section 2), whose axioms start from experience as self-evident. With recurrent processing theory (section 26), which needs unreportable phenomenal content to exist.

**Added in version 1.10.0.** A trance can take the driver and leave the viewpoint, and some meditators report the reverse, which is what a model of oneself with separate entries would show if it lost one at a time (section 55). Section 54 builds such a model into a star, where it is what makes the star act as if it knew itself.

### Toys

<!-- TOYS 27 -->
