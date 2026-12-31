## 20. Surprising results in psychology: what physics they would point to, and what they point to so far

**Status: mixed, and labelled line by line.** The statistics, the quantum-probability mathematics and the accumulator model are **Established**. The effect sizes and replication records are as published, and every figure in this section has now been checked against the original paper. What each anomaly would imply for physics if it held up is the analysis of this study. On current evidence none of these results requires new physics, and two of them (quantum cognition and the readiness potential) were never physics anomalies at all.

### Plain summary

Some results in psychology look as if they break the rules physics sets: people responding to pictures before the pictures are chosen, intention nudging a random number generator, the brain "deciding" before the person does, and human judgement following quantum rather than ordinary probability. Each deserves a fair look, because an effect that survived the strongest designs would be one of the most important findings in science.

The fair look has three parts for each result: how big the effect is and how sure we can be, how it fared when others repeated it, and what ordinary explanation would produce the same numbers. Only then is it worth asking what physics it would need.

The pattern across the record is consistent. Effects that would need new physics (anticipating random future events, intention biasing randomness) are small, shrink as designs tighten, and can be produced by known features of how studies are run and reported; the toys below generate each of them from data with no effect in it. The two results that hold up best, question-order effects that obey a quantum-probability law and the readiness potential, are real but need no new physics: one is the mathematics of questions that change what they ask about, and the other is what averaging noise to a threshold looks like. The most useful output is a set of designs that would settle the remaining cases, from live against precomputed random sources to a test in which someone acts against the forecast ([section 62](62-testing-instant-telepathy.md#62-testing-instant-telepathy-what-would-settle-it-and-what-each-test-costs)).

### The standard for an anomaly

An effect earns a physical explanation only if it:

1. **[E]** **Survives preregistration**: analysis, sample size and stopping rule fixed in advance.
2. **[E]** **Survives independent replication** at higher power, by labs that did not find it first.
3. **[E]** **Survives the design checks** specific to it (randomisation, blinding, the analysis traps of toys 20.2 and 20.4).
4. **[E]** **Does not shrink** as quality and sample size grow (the decline effect).

The replication crisis gives the base rate. When the Open Science Collaboration (2015) repeated 100 published psychology studies, 36 % gave a significant result again, and effect sizes were on average about half the original. An unexpected result in psychology starts with that prior.

### Core formulas

| Tool | Formula | Toy |
|---|---|---|
| Pooled effect and small-study test | $\hat d=\dfrac{\sum w_i d_i}{\sum w_i},\ w_i=se_i^{-2}$; Egger: regress $d_i/se_i$ on $1/se_i$ | 20.1 |
| Expectation model | pre-arousal $=b_0+\beta\cdot(\text{calm trials since the last arousing one})+\epsilon$ | 20.2 |
| Quantum question equality | $p(A_yB_n)+p(A_nB_y)=p(B_yA_n)+p(B_nA_y)$, with $p(A_yB_y)=\lVert P_BP_A\psi\rVert^2$ | 20.3 |
| Bits to detect a bias | $N\approx\Big(\dfrac{z_\alpha+z_\beta}{2\varepsilon}\Big)^2$ | 20.4 |
| Leaky stochastic accumulator | $dx=(I-kx)\ dt+c\ dW$, act when $x\ge\theta$ | 20.5 |

**The symbols, in plain words.** $d_i$ is one study's effect size and $se_i$ its standard error, with $w_i$ the weight it gets; $p(A_yB_n)$ is the chance of answering yes to one question and no to the other in that order; $\varepsilon$ is the bias being looked for and $z_\alpha$, $z_\beta$ the thresholds for the error rates chosen; $x$ is accumulated evidence, $I$ the drive, $k$ the leak, $c$ the noise and $\theta$ the threshold at which a decision is made.

### The studies, one by one

The verdict on each study is in the [summary](#summary) that follows; the evidence for each is here.

<details>
<summary>The studies, with effect sizes, replications and toy results (about 1,500 words)</summary>

**1. Feeling the future (Bem 2011).** Nine experiments with over 1,000 participants reversed standard effects in time: for example, recall seemed better for words that were practised **after** the test. The mean effect was about $d=0.22$, and eight of nine were significant. Three exact replications found nothing (Ritchie, Wiseman & French 2012), seven experiments ($N=3{,}289$) replicating Bem's Experiments 8 and 9 found no effect, and a meta-analysis of all replication attempts of those experiments gave $d=0.04$ (Galak et al. 2012), and a Bayesian reanalysis argued the original evidence was weak once flexible analysis was allowed for (Wagenmakers et al. 2011). A later meta-analysis of 90 experiments from 33 labs in 14 countries reported $g=0.09$ ($z=6.40$, $p=1.2\times10^{-10}$), and $g=0.06$ for independent replications alone (Bem, Tressoldi, Rabeyron & Duggan 2015). A PET meta-regression that corrects for publication bias reduces the pooled effect from $g=0.09$ to $g=0.01$ (95 % CI $-0.04$ to $0.05$), though three other corrections leave 0.05 to 0.08. **Ordinary explanation:** toy 20.1 builds literatures of 90 studies in which the true effect is exactly zero. With all studies published and analyses fixed, the pooled effect is $-0.001$. Publication bias alone gives 0.082 with $z=6.0$; flexible analysis alone (two outcome measures and an optional outlier rule) gives 0.109; all three practices together give 0.356 with $z=16.8$ and a strong small-study asymmetry (Egger intercept 3.3). Adding ten large preregistered replications to one of those biased literatures (pooled 0.338 before they are added) makes the pooled effect "decline" to 0.090, while the replications on their own give $-0.010$. A published 0.09 is well inside what a null literature produces.

**2. Presentiment (physiological anticipation).** Skin conductance, heart rate or brain activity seems to differ in the seconds before an arousing picture compared with a calm one, though the order is random. A meta-analysis of 26 reports from 1978 to 2010 found $ES=0.21$ (95 % CI 0.13 to 0.29, random effects, $z=5.3$), and estimated that 87 unpublished null reports would be needed to remove it (Mossbridge, Tressoldi & Utts 2012). The authors state that the effect held in studies that checked expectation bias. **Ordinary explanation:** toy 20.2 gives a simulated participant no foresight, only a "my turn must be coming" expectation that rises with each calm picture. Two routes then produce a clean pre-stimulus effect. If a session holds a fixed number of each kind of picture, a long calm run really does make an arousing picture more likely: with $\beta=0.3$ the toy finds $d=0.063$ with all trials pooled ($z=16$). And if the analysis averages within each short session first, the effect appears even when each picture is drawn independently ($d=0.183$), from the same finite-sequence bias found in "hot hand" data (Miller & Sanjurjo 2018). Independent draws analysed by pooling or modelling the expectation give zero. **Physics if it held:** information about a random future event reaching the present.

**3. The readiness potential (Libet et al. 1983; Soon et al. 2008).** A slow negative ramp in the EEG starts half a second or more before a self-paced movement, while people report the urge to move only about 200 ms before it. Brain-imaging patterns predicted a left or right choice seconds earlier at about 60 % accuracy. This is often read as consciousness lagging behind the brain, or as an anomaly for free will. **Ordinary explanation:** Schurger, Sitt & Dehaene (2012) showed that a leaky stochastic accumulator that triggers movement when noise carries it over a threshold produces the ramp, because trials are averaged backward from the crossing. Toy 20.5 reproduces it: the back-averaged trace reaches 10 % of its rise about 1.8 s before movement with no decision anywhere in the model, and a two-choice version predicts the choice from which accumulator is ahead at 57 % two seconds before and 60 % one second before, close to Soon et al.'s figure. **Physics if it held:** none was ever needed; this is about the timing of access (sections 5 and 10), not about physics.

**4. Quantum cognition: order effects and the conjunction fallacy.** In surveys, the answer to one question depends on which question came first. In a well-known Gallup example, polled on 6 and 7 September 1997, more people rated Clinton honest and trustworthy when he was asked about after Gore (57 %) than when he was asked about first (50 %) (Moore 2002). Wang and Busemeyer state both of those figures for Clinton in their own prose, and 68 % and 60 % for Gore in the two orders, so each man's rating moves towards the other's. Counting only the respondents who answered yes or no, 447 of 509 in the Clinton-first order and 432 of 494 in the Gore-first order, those become 53 % and 59 % (Wang & Busemeyer 2013, Table 1), which is the form most of the quantum-cognition literature quotes and the form Aerts & Sassoli de Bianchi (2017) use. Three independent secondary sources quote the first pair of percentages from Moore's paper. A fourth, a quantum-cognition preprint, prints a table that assigns the two second-position figures the other way round, 60 % to Clinton and 57 % to Gore (arXiv:1706.05080 [preprint], Table 1); its own text credits Moore, so this study follows the three that agree with each other and with Wang and Busemeyer's prose, and notes the fourth as a warning about tables copied between papers. The two readings of the same poll differ only in whether the undecided are removed, and the direction of the effect is the same in both. And people judge "Linda is a feminist bank teller" more likely than "Linda is a bank teller", which ordinary probability forbids. Quantum probability, where a question is a projector and asking it changes the state, fits both (Busemeyer & Bruza 2012; Pothos & Busemeyer 2013). It also makes a parameter-free prediction, the quantum question (QQ) equality, which held across 70 national representative surveys (651 to 3,006 participants each) and two laboratory experiments (Wang, Solloway, Shiffrin & Busemeyer 2014). Toy 20.3 confirms the equality holds to $10^{-15}$ for random quantum models in 2 to 5 dimensions while producing order effects of 0.06 to 0.14, and that a classical model with order effects (answering one question shifts the other's yes-rate, by different amounts) breaks it by 0.049 on average; a perfectly symmetric classical shift happens to obey it, so the test is strong but not absolute. In two dimensions the toy gives $P(\text{bank teller})=0.030$ but $P(\text{feminist, then bank teller})=0.164$: the fallacy. **Physics if it held:** none. The fit is real and the test is a genuine success, but the mathematics of non-commuting questions applies to any system where measuring changes what is measured. Its authors say explicitly that it does not imply a quantum brain.

**5. PEAR: intention and random number generators.** Over 12 years the Princeton Engineering Anomalies Research lab reported that operators' intentions shifted the output of random generators by about one part in $10^4$ per bit in the intended direction (Jahn et al. 1997). A three-lab consortium designed to replicate it (PEAR, Freiburg and Giessen) did not (Jahn et al. 2000). Read as a limit, its 750,000 trials of 200 bits each way leave room for a steady shift of at most 0.015 % of the odds (section 51). A meta-analysis of 380 such studies found a tiny pooled effect, strong heterogeneity, and the small-study pattern expected from publication bias (Bösch, Steinkamp & Boller 2006). **Ordinary explanation:** toy 20.4 shows the scale: detecting $\varepsilon=10^{-4}$ at $z=3$ with 80 % power needs about $3.7\times10^8$ bits, so tiny hardware biases matter. PEAR's interleaved "tri-polar" design (intend high, intend low, baseline) is a good defence: in the toy, a constant bias of $10^{-4}$ plus a slow drift of $10^{-3}$ gives $z=-0.58$ when conditions are interleaved, but $z=+4.14$ when they are run in blocks. **Physics if it held:** a change to the Born rule, outcome probabilities depending on an observer's intention, which would also allow faster-than-light signalling with entangled sources.

**6. The Global Consciousness Project.** A network of random generators around the world is tested for departures from randomness during major world events chosen in advance. The formal experiment ran for 17 years from 1998; over its 500 pre-registered events the cumulative result is $Z=7.31$ (Nelson 2024). Bancel's review of the same database describes it as nearly 500 events and seven standard deviations (Bancel 2017). The project's own long-time analyst concluded that the data **do not support** a global consciousness effect; the deviation appears only for officially designated events and analysis windows, which points to a goal-oriented effect tied to the people running the experiment (Bancel 2017). **Ordinary explanation:** toy 20.4 sums a Stouffer $z$ over 500 null events. With every event's window and statistic fixed in advance the mean result is $+0.07$; if in 30 % of events the best of four plausible analyses is used, it is $+4.20$. Small choices per event add up. **Physics if it held:** a field coupling collective attention to quantum randomness, with the same Born-rule problems as PEAR.

**7. The ganzfeld.** Covered in section 13: about 32 % hits against 25 % chance in two meta-analyses, none in a third, with disputes about which studies to include. A Bayesian reanalysis found the database favours an effect but argued the prior for psi should be low enough to outweigh it (Rouder, Morey & Province 2013: a Bayes factor of about 6 billion to 1 for the whole database, falling to at most about 330 when studies with manual randomisation are excluded).

**8. Attention and the double slit.** Radin and colleagues reported that when meditators directed attention toward a double-slit apparatus, the interference pattern's visibility changed slightly, combining to several standard deviations over six experiments (Radin et al. 2012: combined $z=-4.36$ over 250 sessions). An independent replication attempt found differences in its exploratory phase but non-significant results in its confirmatory phase (Guerrer 2017, OSF preprint); Radin and Delorme later reported variance differences in further data (2022). **Physics if it held:** attention acting as a which-path measurement, the clearest possible test of consciousness-caused collapse (section 3).

**9. The decline effect.** Many effects, inside and outside parapsychology, are largest when first reported and shrink with repetition (Schooler 2011). Toy 20.1 shows that this is exactly what happens when an effect is absent and early studies are small, flexible and selectively published: the decline is the literature correcting itself.

</details>

### Summary

| Study | Anomaly | Best estimate | Replication record | Leading ordinary explanation | Physics it would need | Status |
|---|---|---|---|---|---|---|
| Feeling the future | performance tracks later random events | $g=0.09$ (90 studies); $0.06$ independent | exact replications null; meta-analysis positive | selective reporting, flexible analysis (20.1) | retrocausal signalling | **[S]** |
| Presentiment | body anticipates random stimuli | $ES=0.21$ (0.13 to 0.29) | positive meta-analysis; design critiques | fixed counts, per-session averaging (20.2) | retrocausal signalling | **[S]** |
| Readiness potential | brain activity precedes the urge to act | ramp from 0.5 s or more; 60 % decoding | robust | back-averaged noise to a threshold (20.5) | none | **[E]** |
| Order effects, conjunction fallacy | judgement breaks classical probability | QQ equality holds over 70 surveys | robust | quantum probability as mathematics (20.3) | none | **[E]** |
| PEAR | intention biases random bits | about $10^{-4}$ per bit | consortium replication null | hardware drift with blocked designs, small-study bias (20.4) | Born-rule change | **[S]** |
| Global Consciousness Project | world events bias generators | $Z=7.31$ over 500 events | single project; its analyst rejects the global reading | analysis choices per event (20.4) | Born-rule change | **[S]** |
| Ganzfeld | information to a receiver | about 32 % vs 25 % | mixed (section 13) | database choices, priors | non-local signalling | **[S]** |
| Double slit | attention changes interference | several $\sigma$ claimed | independent attempt null | instrument and analysis effects | consciousness-caused collapse | **[S]** |

### Extrapolated properties: what physics it would point to, and how to test it

**Retrocausal signalling (studies 1 and 2).** Information about a random future choice changing a present response is a signal to the past. Physics allows correlations with the future only in post-selected subsets, never as a usable signal (section 18, mechanism M5, toy 18.5). A genuine signal to the past invites a paradox: act now to prevent the future event that was sensed. That suggests a test called **bilking**: let the choice of picture work against what was sensed.

The plain form of it can't work. Say the picture is forced to be calm whenever the response leans toward "arousing", and the reverse. The score is the response before arousing pictures less the response before calm ones. In this design the arousing trials are by construction the ones where the response leaned calm, so the score comes out about 1.6 standard deviations negative whatever the cause, no cause at all included (**Derived here**). Nothing can persist and nothing can vanish.

What can work is Protocol C of [section 62](62-testing-instant-telepathy.md#62-testing-instant-telepathy-what-would-settle-it-and-what-each-test-costs). The forecast is shown to a person who, on half the trials, is told to act against it, and what is counted is how often the forecast is right and how often acting against it succeeds. If forecasts were always right when nobody interferes, twenty trials would tell the two known rules for closed loops apart (toy 62.1). Presentiment's forecasts would be right about 54 times in 100 at the claimed size, so it would first have to be shown to exist, and no size has been worked out for so weak a forecast. A null in Protocol C also can't tell "no loop" from "a loop that cancels itself".

**Non-local signalling (study 7).** The ganzfeld claim is information passing between two people at a distance in the present, not from the future, so the physics it would need and the tests for it are in sections 13, 22 and 62.

**Born-rule change (studies 5, 6 and 8).** If intention shifts quantum outcome probabilities by $\varepsilon$, then $p=|\psi|^2+\varepsilon(\text{intention})$. Three designs test this: (a) run the same protocol with a quantum source and a precomputed pseudo-random sequence, since a physical effect on the source should vanish with the precomputed one (PEAR reported null mean shifts with deterministic pseudo-random sources, Jahn et al. 1997, which fits an effect on the physical source if the effect is real); (b) interleave conditions and preregister every analysis window; (c) combine with high-precision Born-rule tests (a three-slit Sorkin test already bounds three-path interference below about $10^{-2}$ of the two-path term, Sinha et al. 2010, though not at the $10^{-4}$ level).

**No new physics (studies 3 and 4).** Quantum cognition is the clearest case of a "quantum" result that is not physics: its success shows that judgement is contextual, and its predictions (the QQ equality) can be tested and have passed. One of its models may not be quantum even in the mathematics: Moreira and Wichert (2017) build a classical projection model beside the quantum one and report that it reaches the same results, because the quantum interference terms play no part in computing the probabilities. They read the rotation parameters both models share as incomplete knowledge of a person's state rather than as a similarity between questions, and conclude that for predicting order effects the classical model assumes less. That is a comparison of two models and not a test of the data, so it bears on what the formalism explains rather than on whether the effects are real. The readiness potential belongs to the timing of conscious access, the same question as GNW ignition at about 0.3 s in section 5.

### Predictions and falsifiers

- **[S]** **Retrocausal influence:** effect present in the standard design, unchanged by analysis choices. Falsified as physics if it disappears under independent draws and pooled analysis. **Sized here:** at the meta-analytic $ES=0.21$ and the study's usual one-sided $\alpha=0.005$ with 80 % power, the standard arm needs 265 sessions, and 692 at the bottom of the published interval, 0.13. A bilking arm can't be sized, because the plain form of it measures its own construction (see above). The follow-up is section 62's Protocol C (**Derived here**).
- **[S]** **Intention and randomness:** effect with a live quantum source, none with a precomputed sequence, independent of whether conditions are blocked. Falsified as physics if it appears equally with precomputed sequences or only with blocked designs. **Sized here:** at the reported one part in $10^{4}$ per bit, each arm needs $2.9\times10^{8}$ bits to detect the shift, and $3.7\times10^{8}$ to show its absence within that margin. That is what makes this design costly rather than difficult, and it is why the three-lab consortium's null is the result that counts (**Derived here**).
- **[S]** **Global consciousness:** effect present for events chosen by people unconnected with the project and analysed with windows fixed in advance. Bancel's analysis already points the other way. **Sized here:** $Z=7.31$ over 500 events is 0.327 standard deviations an event, so an independent replication needs 110 events to detect it and 557 to show it absent within half that size. 110 is the cheapest decisive test in this section, and nobody outside the project has run it (**Derived here**).
- **[C]** **Quantum cognition:** the QQ equality holds wherever order effects occur. A clear violation in a large survey would count against the quantum model (not against physics). **Sized here:** the equality predicts a difference of exactly zero, and it compares one share of answers between two groups, so its standard error is at most $1/\sqrt{2n}$ for $n$ respondents an order. A survey of 1,000 an order can only catch a deviation of 0.076 and one of 5,000 a deviation of 0.034. Catching 0.05 takes 2,336 an order. Establishing that the equality *holds* within a margin is the dearer direction, because both one-sided tests have to pass: 1,000 an order settles it only to 0.086, and a margin of 0.05 takes 2,976. Either figure is larger than most of the 70 surveys that confirmed it, so what any one of those surveys establishes is that the equality holds to about a tenth and not that it holds exactly (**Derived here**).
- **[C]** **Readiness potential:** in Schurger's random-interruption design, responses are faster when the accumulator happens to be near threshold. This was reported (Schurger et al. 2012) and supports the noise account.

### Physics the mechanism rests on **[E]**

- **[E]** None of the anomalies rests on a known physical mechanism; the table above lists the physics each would need. Quantum cognition uses quantum probability as mathematics, with no claim of quantum physics in the brain.

### Empirical support for the effect **[C/S]**

- **[S]** Meta-analyses of precognition (90 experiments) and presentiment (26 reports) report effects many standard errors from zero, with fail-safe numbers the authors argue are large.
- **[S]** Some presentiment studies ran expectation-bias checks and still found effects (Mossbridge et al. 2012).
- **[S]** PEAR's interleaved design defends against constant hardware bias, and the GCP preregisters events.
- **[E]** Quantum probability makes a parameter-free prediction that 70 surveys confirmed.
- **Peer-reviewed.** **[E]** The presentiment effect has been updated rather than withdrawn: 19 further studies from January 2008 to June 2018, giving 27 experiments and 36 effect sizes, raise the overall figure from the earlier 0.21 (0.13 to 0.29) to 0.28 (0.18 to 0.38) by both frequentist and Bayesian models, with peer-reviewed studies at 0.36 (0.26 to 0.47) above non-peer-reviewed at 0.22 (0.05 to 0.39), and a Copas selection model finding no publication-bias contamination (Duggan and Tressoldi 2018, abstract read through PubMed).

### Criticism

- **Peer-reviewed.** **[E]** The largest preregistered test of Bem's precognition experiment reports a null across 26,483 participants and 420,472 trials, a total that counts the Transparent Psi Project's own 37,836. Its own Table 1 gives Study 1 at 49.48 % plus or minus 0.26 in 37,836 trials, p = 0.979 on the preregistered one-sided test and p = 0.042 only on an exploratory two-sided one; Study 2 at 49.65 % plus or minus 0.14, p = 0.013 two-sided, in 127,000 trials; and Study 3 at 50.07 % plus or minus 0.11, p = 0.496, in 217,800 trials. The same table puts the Transparent Psi Project at 49.89 %, 99.75 % confidence interval 49.1 to 50.7, in 37,836 trials, and Bem's own 2011 result at 53.1 %, p = 0.01, in 1,560 trials. The authors call the set overall null results and read a method-derived anomaly as the more plausible account of Study 2, so the two below-chance studies are not a confirmed reversal (Walleczek et al. 2025, full text read through PubMed Central).

- Every effect that would need new physics is small, and the strongest preregistered tests are null (section 13: the Transparent Psi Project found 49.89 % against 50 % over 37,836 trials).
- Each of those effects can be produced from null data by documented practices (toys 20.1, 20.2, 20.4).
- The two robust results need no new physics (toys 20.3, 20.5).
- New physics would have costs elsewhere: a usable signal to the past or a Born-rule change would break the no-signalling theorem that underlies relativity's consistency with quantum mechanics.

### Constraint ledger

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for quantum cognition (quantum probability is mathematics, not quantum physics in the brain) and for the readiness potential | Presentiment and precognition would bend F2 (influence from a later event); intention biasing random generators would bend F5 (and F3, if it carried no energy budget). | On current evidence the effects need no new physics; section 62's Protocol C and live-versus-precomputed random sources decide. |

### In light of the others

**What only this view says.** The psychology results most often cited as signs of new physics, weighed against preregistration and replication: those that would need new physics (precognition, presentiment, intention acting on random generators) can all be produced from null data, and the two that hold up (quantum-probability order effects and the readiness potential) need none. It also shows why the obvious way to catch a signal from the future, working against it, measures nothing in its plain form.

**What it shares.** The three studies that looked for genes behind psychic ability are weighed in the [synthesis](synthesis.md#synthesis-where-the-theories-meet-where-they-clash-and-what-a-unified-account-must-explain), and toy 20.1 works out what the first of them could show. Section 3: the double-slit and random-generator studies are direct tests of consciousness-caused collapse; none has replicated. Sections 5 and 10: the readiness potential is a result about when content becomes accessible, not about physics, and its accumulator is a threshold model like those of sections 4, 5, 14 and 15. Section 9: idealism and interface views do not need these effects, and their absence does not refute them. Section 13: its statistics and the Transparent Psi Project; toy 20.1 extends its publication-bias toy to whole literatures. Section 18: post-selection (M5) allows a match with the future and never a usable signal. Section 62: its Protocol C is the working form of the bilking test.

**Where it conflicts.** Section 3 and section 13, on the evidence. Quantum cognition (study 4) shows that "quantum" in a result does not mean quantum physics in the brain, which undercuts one argument for sections 1 and 3.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_meta_analysis_bias.py`](../toys/20_psychology_anomalies/01_meta_analysis_bias.py) | how a literature with no true effect can show one, and then decline. |
| 2 | [`02_presentiment_expectation.py`](../toys/20_psychology_anomalies/02_presentiment_expectation.py) | anticipatory arousal without foresight: the expectation-bias check. |
| 3 | [`03_quantum_order_effects.py`](../toys/20_psychology_anomalies/03_quantum_order_effects.py) | question order and the conjunction fallacy in quantum probability. |
| 4 | [`04_rng_deviation_test.py`](../toys/20_psychology_anomalies/04_rng_deviation_test.py) | can intention bias a random number generator? Power, drift and flexibility. |
| 5 | [`05_readiness_potential_accumulator.py`](../toys/20_psychology_anomalies/05_readiness_potential_accumulator.py) | the readiness potential from noise: Libet's anomaly and Schurger's model. |

<details>
<summary><b>Level 1: <code>01_meta_analysis_bias.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - how a literature with no true effect can show one, and then decline.
Status: [Established] (labels as in the README's label table).

ESTABLISHED METASCIENCE (Simmons, Nelson & Simonsohn 2011, "false-positive
psychology"; Open Science Collaboration 2015; Schooler 2011 on the decline
effect). Each simulated study compares a group with chance (a one-sample
test of a standardised score, true effect d = 0). Three practices are
switched on one at a time:
  * flexible analysis: two outcome measures and an optional outlier rule,
    report whichever gives the smallest p;
  * optional stopping: test after every 10 participants, stop at p < 0.05;
  * publication bias: significant studies always published, others with
    probability 0.1.
The published studies are pooled (fixed-effect, inverse variance), with
Egger's regression test for small-study asymmetry. Then a run of large
preregistered replications is added: the pooled effect "declines" toward
zero, which is what a decline effect looks like when the effect was never
there. For scale: Bem (2011) reported d of about 0.22 over nine
experiments; the 2015 meta-analysis of 90 experiments gave g = 0.09.
"""
import os
import sys
from math import comb, erf, sqrt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402


# The same question asked of a single small study: the reported genetic marker for psychic
# ability (Wahbeh, Radin, Yount, Woodley of Menie, Sarraf & Karpuj 2021, Explore 18(3),
# 264-271). Thirteen cases, ten controls of whom nine passed quality control, whole-exome
# sequencing, and one intronic variant found in 7 of 9 controls and no case.
GENE_CASES = 13
GENE_CONTROLS = 9
GENE_CONTROLS_WITH = 7
EXOME_GENE_THRESHOLD = 0.05 / 20000.0   # the gene-level exome-wide convention
GENOME_VARIANT_THRESHOLD = 5e-8         # the usual genome-wide variant threshold


def fisher_one_sided(a, b, c, d):
    """One-sided Fisher exact p for the 2x2 table [[a, b], [c, d]], margins fixed."""
    n = a + b + c + d
    row1, col1 = a + b, a + c
    total = comb(n, col1)
    out = 0.0
    k = a
    while k <= min(row1, col1):
        out += comb(row1, k) * comb(n - row1, col1 - k) / total
        k += 1
    return out


def smallest_possible_p(cases=GENE_CASES, controls=GENE_CONTROLS):
    """The best p these group sizes allow: one of the two perfectly separated tables."""
    return 1.0 / comb(cases + controls, controls)


def participants_for(threshold):
    """Even participants needed before a perfect split could clear a threshold."""
    n = 4
    while 1.0 / comb(n, n // 2) >= threshold:
        n += 2
    return n


def gene_block():
    """What the reported psychic-ability marker can and cannot establish."""
    print("A single small study, asked the same question")
    print(f"  The design: {GENE_CASES} cases and {GENE_CONTROLS} analysed controls, whole-exome")
    print("  sequencing, two blind analyses. No protein-coding difference was found. One")
    print(f"  intronic variant appeared in {GENE_CONTROLS_WITH} of {GENE_CONTROLS} controls and in"
          f" no case, so the marker")
    print("  is the absence of something common, not the presence of something rare.")

    obs = fisher_one_sided(GENE_CONTROLS_WITH, GENE_CONTROLS - GENE_CONTROLS_WITH,
                           0, GENE_CASES)
    best = smallest_possible_p()
    print(f"\n  observed table, one-sided Fisher exact p        {obs:.3g}")
    print(f"  the most extreme table these sizes allow        {best:.3g}"
          f"  (1 in {comb(GENE_CASES + GENE_CONTROLS, GENE_CONTROLS):,d})")
    print(f"  gene-level exome-wide threshold                 {EXOME_GENE_THRESHOLD:.3g}")
    print(f"  genome-wide variant threshold                   {GENOME_VARIANT_THRESHOLD:.3g}")
    print(f"\n  The observed result is {obs / EXOME_GENE_THRESHOLD:.0f} times short of even the"
          f" looser threshold.")
    print(f"  A perfect split would clear that one, but miss the variant threshold by")
    print(f"  {best / GENOME_VARIANT_THRESHOLD:.0f} times. So at the level the finding was"
          f" actually made, a variant in")
    print("  one intron, this design could not have established it however the data fell.")
    assert obs > EXOME_GENE_THRESHOLD, "the observed table must miss the looser threshold"
    assert best > GENOME_VARIANT_THRESHOLD, "even perfect separation must miss the variant one"

    for name, thr in (("gene-level exome", EXOME_GENE_THRESHOLD),
                      ("genome-wide variant", GENOME_VARIANT_THRESHOLD)):
        print(f"  a perfect split first clears the {name:20s} threshold at"
              f" {participants_for(thr):3d} participants")
    print("  The authors' own most conservative reading is random population sampling, and")
    print("  the arithmetic agrees with them. The pooling below is the same lesson at scale.")
    return obs, best


def p_one_sided(z):
    return 0.5 * (1 - erf(z / sqrt(2)))


def one_study(g, n, flexible, stopping):
    """Returns (d, se, p) reported by one study under a null effect."""
    def test(x):
        d = x.mean() / x.std(ddof=1)
        se = 1 / np.sqrt(len(x))
        return d, se, p_one_sided(d / se)
    def best(x):
        opts = [test(x[:, 0])]
        if flexible:
            opts.append(test(x[:, 1]))
            opts.append(test((x[:, 0] + x[:, 1]) / np.sqrt(2)))
            for col in (0, 1):
                keep = np.abs(x[:, col] - x[:, col].mean()) < 2 * x[:, col].std()
                opts.append(test(x[keep, col]))
        return min(opts, key=lambda r: r[2])
    x = g.normal(size=(n, 2))
    if stopping:
        for k in range(10, n + 1, 10):
            r = best(x[:k])
            if r[2] < 0.05:
                return r
    return best(x)


def literature(g, k, flexible, stopping, pub_bias, n_range=(20, 100)):
    out = []
    while len(out) < k:
        n = int(g.integers(*n_range))
        d, se, p = one_study(g, n, flexible, stopping)
        if not pub_bias or p < 0.05 or g.random() < 0.1:
            out.append((d, se, p))
    return np.array(out)


def pool(studies):
    d, se = studies[:, 0], studies[:, 1]
    w = 1 / se ** 2
    est = np.sum(w * d) / w.sum()
    z = est * np.sqrt(w.sum())
    eg = np.polyfit(1 / se, d / se, 1)[1]                # Egger intercept
    return est, z, eg


def main(quick=False):
    gene_block()
    print()
    g = rng(2011)
    k = 40 if quick else 90
    cases = [("honest, all studies published", False, False, False),
             ("publication bias only", False, False, True),
             ("flexible analysis only", True, False, False),
             ("optional stopping only", False, True, False),
             ("all three together", True, True, True)]
    reps_n = 5 if quick else 20
    print(f"{k} published studies per literature, true effect d = 0; averages over {reps_n} literatures")
    print(f"{'practice':34s} {'pooled d':>9s} {'z':>6s} {'% sig':>6s} {'Egger':>6s} {'z > 3':>6s}")
    lits = {}
    for name, fl, st, pb in cases:
        res = []
        for r in range(reps_n):
            lit = literature(g, k, fl, st, pb)
            res.append(pool(lit) + (np.mean(lit[:, 2] < 0.05),))
        lits[name] = lit
        res = np.array(res)
        m = res.mean(0)
        print(f"{name:34s} {m[0]:9.3f} {m[1]:6.1f} {m[3]:6.0%} {m[2]:6.2f} {np.mean(res[:, 1] > 3):6.0%}")
    biased = lits["all three together"]
    reps = literature(g, 10, False, False, False, n_range=(400, 800))
    traj = [pool(np.vstack([biased, reps[:j]]))[0] for j in range(0, 11)]
    print("decline, for one of these literatures: pooled d as large preregistered replications (n 400 to 800) are added: " +
          ", ".join(f"{t:.3f}" for t in traj[::2]))
    print(f"the replications on their own: pooled d = {pool(reps)[0]:.3f}")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for name, lit in lits.items():
        ax[0].scatter(lit[:, 0], 1 / lit[:, 1], s=10, label=name)
    ax[0].axvline(0, color="k", lw=0.8)
    ax[0].set(xlabel="reported effect d", ylabel="precision 1/se", title="Funnel plots, true effect zero")
    ax[0].legend(fontsize=7)
    ax[1].plot(range(11), traj, "o-")
    ax[1].axhline(0, color="k", lw=0.8)
    ax[1].set(xlabel="large replications added", ylabel="pooled d", title="A decline effect from a null")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
```

Output of `python run_toys.py 20/01 -v`:

```text
A single small study, asked the same question
  The design: 13 cases and 9 analysed controls, whole-exome
  sequencing, two blind analyses. No protein-coding difference was found. One
  intronic variant appeared in 7 of 9 controls and in no case, so the marker
  is the absence of something common, not the presence of something rare.

  observed table, one-sided Fisher exact p        0.000211
  the most extreme table these sizes allow        2.01e-06  (1 in 497,420)
  gene-level exome-wide threshold                 2.5e-06
  genome-wide variant threshold                   5e-08

  The observed result is 84 times short of even the looser threshold.
  A perfect split would clear that one, but miss the variant threshold by
  40 times. So at the level the finding was actually made, a variant in
  one intron, this design could not have established it however the data fell.
  a perfect split first clears the gene-level exome     threshold at  22 participants
  a perfect split first clears the genome-wide variant  threshold at  28 participants
  The authors' own most conservative reading is random population sampling, and
  the arithmetic agrees with them. The pooling below is the same lesson at scale.

90 published studies per literature, true effect d = 0; averages over 20 literatures
practice                            pooled d      z  % sig  Egger  z > 3
honest, all studies published         -0.001   -0.1     6%   0.02     0%
publication bias only                  0.082    6.0    35%   0.59   100%
flexible analysis only                 0.109    7.9    19%   0.80   100%
optional stopping only                 0.003    0.2    15%   1.88     0%
all three together                     0.356   16.8    91%   3.29   100%
decline, for one of these literatures: pooled d as large preregistered replications (n 400 to 800) are added: 0.338, 0.223, 0.165, 0.125, 0.099, 0.090
the replications on their own: pooled d = -0.010
```

![how a literature with no true effect can show one, and then decline](../figures/20_psychology_anomalies/01_meta_analysis_bias.png)

*Limits:* Simulated literature with a true effect of zero; the bias rules are chosen. The gene block's Fisher exact figures are derived from the counts in the paper's own abstract, since the paper reports no test; its full text was not read, so a test it reports elsewhere would supersede them. The two thresholds are conventions, the gene-level one being 0.05 over about 20,000 genes and the variant one the usual genome-wide figure, and a study could argue for another. Treating the finding as one test understates the problem rather than overstating it, because an exome study examines many thousands of variants and this one ran two analyses.

</details>

<details>
<summary><b>Level 2: <code>02_presentiment_expectation.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - anticipatory arousal without foresight: the expectation-bias check.
Status: [Established] (labels as in the README's label table).

ESTABLISHED DESIGN ANALYSIS (Dalkvist, Westerlund & Bierman 2002; Wackermann
2002; Mossbridge, Tressoldi & Utts 2012 argue it explains at most a small
part of their meta-analytic effect). In presentiment studies a random
sequence of calm and arousing pictures is shown, and skin conductance or
heart rate is compared in the seconds BEFORE each picture. A higher
pre-stimulus response before arousing pictures looks like sensing the
future.
A person with no foresight but an ordinary "it must be my turn" expectation
grows more aroused the longer a run of calm pictures lasts:
    pre-arousal = b0 + beta * (calm pictures since the last arousing one) + noise.
Two routes turn that into an apparent effect with no foresight:
  * design: when a session holds a FIXED number of each kind (sampling
    without replacement), a long calm run really does make an arousing
    picture more likely next;
  * analysis: averaging within each short session first and then across
    people is biased even when pictures are drawn independently, the same
    finite-sequence selection bias found in "hot hand" data (Miller &
    Sanjurjo 2018).
The toy measures the standardised pre-stimulus difference d for both
designs and both analyses (per-person means, or all trials pooled).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402


def session(g, n_trials, n_arousing, fixed, beta):
    if fixed:
        seq = np.zeros(n_trials, int)
        seq[:n_arousing] = 1
        g.shuffle(seq)
    else:
        seq = (g.random(n_trials) < n_arousing / n_trials).astype(int)
    pre = np.empty(n_trials)
    run = 0
    for i, s in enumerate(seq):
        pre[i] = beta * run + g.normal()
        run = 0 if s else run + 1
    return seq, pre


def effect(g, people, fixed, beta, n_trials=30, n_arousing=10):
    ds, all_s, all_p = [], [], []
    for _ in range(people):
        seq, pre = session(g, n_trials, n_arousing, fixed, beta)
        all_s.append(seq)
        all_p.append(pre)
        if seq.sum() in (0, len(seq)):
            continue
        ds.append(pre[seq == 1].mean() - pre[seq == 0].mean())
    ds = np.array(ds)
    S, P = np.concatenate(all_s), np.concatenate(all_p)
    pooled = (P[S == 1].mean() - P[S == 0].mean()) / P.std()
    se = np.sqrt(1 / (S == 1).sum() + 1 / (S == 0).sum())
    return ds.mean() / ds.std(ddof=1), ds.mean() / (ds.std(ddof=1) / np.sqrt(len(ds))), pooled, pooled / se


def main(quick=False):
    g = rng(2012)
    people = 2000 if quick else 10000
    print(f"{people} simulated participants, 30 trials each, one third arousing; no foresight anywhere")
    print(f"{'design':36s} {'beta':>5s} {'per-person d':>13s} {'z':>6s} {'pooled d':>9s} {'z':>6s}")
    rows = []
    for fixed in (False, True):
        for beta in (0.0, 0.1, 0.3):
            d, z, dp, zp = effect(g, people, fixed, beta)
            name = "fixed 10 of 30, shuffled" if fixed else "each picture drawn independently"
            rows.append((name, beta, d, dp))
            print(f"{name:36s} {beta:5.1f} {d:13.3f} {z:6.1f} {dp:9.3f} {zp:6.1f}")
    print("independent draws + pooled analysis: no effect, as it should be. Fixed counts: an effect under")
    print("either analysis. Per-person averaging: an effect even with independent draws (finite-sequence")
    print("bias). Neither needs foresight; both are removed by independent draws and a pooled or modelled analysis.")
    fig, ax = plt.subplots(figsize=(6, 4))
    for fixed, mk in ((False, "o"), (True, "s")):
        sel = [r for r in rows if ("fixed" in r[0]) == fixed]
        ax.plot([r[1] for r in sel], [r[2] for r in sel], mk + "-", label=sel[0][0] + ", per-person")
        ax.plot([r[1] for r in sel], [r[3] for r in sel], mk + "--", label=sel[0][0] + ", pooled")
    ax.axhline(0, color="k", lw=0.8)
    ax.set(xlabel="strength of 'my turn' expectation (beta)", ylabel="pre-stimulus effect d",
           title="Apparent presentiment from expectation")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
```

Output of `python run_toys.py 20/02 -v`:

```text
10000 simulated participants, 30 trials each, one third arousing; no foresight anywhere
design                                beta  per-person d      z  pooled d      z
each picture drawn independently       0.0         0.016    1.6     0.005    1.2
each picture drawn independently       0.1         0.061    6.1    -0.003   -0.8
each picture drawn independently       0.3         0.183   18.3    -0.001   -0.2
fixed 10 of 30, shuffled               0.0         0.004    0.4     0.001    0.4
fixed 10 of 30, shuffled               0.1         0.068    6.8     0.026    6.7
fixed 10 of 30, shuffled               0.3         0.169   16.9     0.063   16.2
independent draws + pooled analysis: no effect, as it should be. Fixed counts: an effect under
either analysis. Per-person averaging: an effect even with independent draws (finite-sequence
bias). Neither needs foresight; both are removed by independent draws and a pooled or modelled analysis.
```

![anticipatory arousal without foresight: the expectation-bias check](../figures/20_psychology_anomalies/02_presentiment_expectation.png)

*Limits:* Simulated arousal with an expectation bias; no physiological data.

</details>

<details>
<summary><b>Level 3: <code>03_quantum_order_effects.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - question order and the conjunction fallacy in quantum probability.
Status: [Contested] (labels as in the README's label table).

ESTABLISHED MATHEMATICS, contested as psychology (Busemeyer & Bruza 2012;
Pothos & Busemeyer 2013; Wang, Solloway, Shiffrin & Busemeyer 2014, PNAS
111, 9431). A belief is a unit vector psi; a yes/no question is a
projector. Answering A then B has probability ||P_B P_A psi||^2, which
need not equal ||P_A P_B psi||^2 when the projectors do not commute: an
order effect. Any such model obeys the QUANTUM QUESTION (QQ) EQUALITY
    p(A yes, B no) + p(A no, B yes) = p(B yes, A no) + p(B no, A yes),
a parameter-free prediction. Wang et al. (2014) tested it on 70 national
surveys (651 to 3006 respondents each) and two lab experiments and
found it held.
The toy
  * checks the QQ equality for random states and projectors in 2 to 5
    dimensions (it always holds);
  * runs a classical model with an order effect (answering one question
    shifts the yes-rate of the other, by amounts that differ by question
    and by answer) and shows it breaks the equality, so QQ separates the
    two kinds of model (a perfectly symmetric shift happens to obey it);
  * reproduces the conjunction fallacy: judging "feminist, then bank
    teller" more likely than "bank teller" alone.
Nothing here needs a quantum brain: the same mathematics describes any
system where asking a question changes the state being asked about.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, savefig, rng  # noqa: E402


def projector(v):
    v = v / np.linalg.norm(v)
    return np.outer(v, v.conj())


def seq_prob(psi, P1, P2):
    return float(np.linalg.norm(P2 @ P1 @ psi) ** 2)


def qq_quantum(g, dim):
    psi = g.normal(size=dim) + 1j * g.normal(size=dim)
    psi /= np.linalg.norm(psi)
    # random rank-1 or rank-2 projectors
    def rproj():
        r = 1 if dim < 3 else int(g.integers(1, dim))
        M = np.linalg.qr(g.normal(size=(dim, dim)) + 1j * g.normal(size=(dim, dim)))[0][:, :r]
        return M @ M.conj().T
    A, B = rproj(), rproj()
    I = np.eye(dim)
    An, Bn = I - A, I - B
    lhs = seq_prob(psi, A, Bn) + seq_prob(psi, An, B)
    rhs = seq_prob(psi, B, An) + seq_prob(psi, Bn, A)
    order = seq_prob(psi, A, B) - seq_prob(psi, B, A)
    return lhs - rhs, order


def qq_classical(g):
    """Classical: base rates pa, pb; answering one question shifts the other's yes-rate,
    by +u after a yes and -v after a no, with shifts that differ by question (consistency pressure)."""
    pa, pb = g.uniform(0.2, 0.8, 2)
    uA, vA, uB, vB = g.uniform(0, 0.2, 4)          # shift applied to the OTHER question after A or B
    cl = lambda x: min(1.0, max(0.0, x))           # noqa: E731
    p_AyBn = pa * (1 - cl(pb + uA))
    p_AnBy = (1 - pa) * cl(pb - vA)
    p_ByAn = pb * (1 - cl(pa + uB))
    p_BnAy = (1 - pb) * cl(pa - vB)
    order = pa * cl(pb + uA) - pb * cl(pa + uB)
    return (p_AyBn + p_AnBy) - (p_ByAn + p_BnAy), order


def main(quick=False):
    g = rng(2014)
    n = 2000 if quick else 20000
    print("QQ equality, quantum models (random states and projectors):")
    for dim in (2, 3, 5):
        res = np.array([qq_quantum(g, dim) for _ in range(n // 4)])
        print(f"  dimension {dim}: max |QQ deviation| {left_over(np.abs(res[:, 0]).max())}; "
              f"mean |order effect| {np.abs(res[:, 1]).mean():.3f}")
    cl = np.array([qq_classical(g) for _ in range(n)])
    print(f"classical consistency-shift model: mean |QQ deviation| {np.abs(cl[:, 0]).mean():.3f}, "
          f"mean |order effect| {np.abs(cl[:, 1]).mean():.3f}")
    # conjunction fallacy in 2D
    th_bank, th_fem, th_psi = np.radians(0), np.radians(55), np.radians(90 + 10)
    e = lambda t: np.array([np.cos(t), np.sin(t)])   # noqa: E731
    psi = e(th_psi)
    Pb, Pf = projector(e(th_bank)), projector(e(th_fem))
    p_bank = seq_prob(psi, np.eye(2), Pb)
    p_fem = seq_prob(psi, np.eye(2), Pf)
    p_fem_then_bank = seq_prob(psi, Pf, Pb)
    print(f"conjunction fallacy: P(feminist) = {p_fem:.3f}, P(bank teller) = {p_bank:.3f}, "
          f"P(feminist, then bank teller) = {p_fem_then_bank:.3f}")
    print("the sequential judgement exceeds the single one, as people's answers do; classical")
    print("probability forbids it (P(A and B) <= P(B))")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    res = np.array([qq_quantum(g, 3) for _ in range(2000)])
    ax[0].scatter(res[:, 1], res[:, 0], s=4, label="quantum")
    ax[0].scatter(cl[:2000, 1], cl[:2000, 0], s=4, label="classical consistency shifts")
    ax[0].axhline(0, color="k", lw=0.8)
    ax[0].set(xlabel="order effect", ylabel="QQ deviation", title="Order effects with and without QQ")
    ax[0].legend()
    for t, lab in ((th_bank, "bank teller"), (th_fem, "feminist"), (th_psi, "belief about Linda")):
        ax[1].arrow(0, 0, np.cos(t), np.sin(t), head_width=0.04, length_includes_head=True)
        ax[1].text(1.05 * np.cos(t), 1.05 * np.sin(t), lab, fontsize=8)
    ax[1].set(xlim=(-1.3, 1.3), ylim=(-0.3, 1.3), aspect="equal", title="Linda in two dimensions")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
```

Output of `python run_toys.py 20/03 -v`:

```text
QQ equality, quantum models (random states and projectors):
  dimension 2: max |QQ deviation| rounding only; mean |order effect| 0.135
  dimension 3: max |QQ deviation| rounding only; mean |order effect| 0.090
  dimension 5: max |QQ deviation| rounding only; mean |order effect| 0.060
classical consistency-shift model: mean |QQ deviation| 0.049, mean |order effect| 0.039
conjunction fallacy: P(feminist) = 0.500, P(bank teller) = 0.030, P(feminist, then bank teller) = 0.164
the sequential judgement exceeds the single one, as people's answers do; classical
probability forbids it (P(A and B) <= P(B))
```

![question order and the conjunction fallacy in quantum probability](../figures/20_psychology_anomalies/03_quantum_order_effects.png)

*Limits:* Small vector-space model; shows the effects can arise, not that minds work this way.

</details>

<details>
<summary><b>Level 4: <code>04_rng_deviation_test.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - can intention bias a random number generator? Power, drift and flexibility.
Status: [Established] (labels as in the README's label table).

ESTABLISHED STATISTICS, applied to the Princeton Engineering Anomalies
Research (PEAR) programme and the Global Consciousness Project (GCP).
A random bit generator gives 1 with probability 1/2 + eps. Detecting eps
with one-sided z_a and power (1 - b) needs about
    N = ((z_a + z_b) / (2 eps))^2  bits.
PEAR reported shifts of the order of 1e-4 per bit (Jahn et al. 1997, JSE 11, 345), which needs
some 10^8 to 10^9 bits; a three-lab replication (Jahn et al. 2000) did
not reproduce it, and a meta-analysis of 380 RNG studies (Bosch,
Steinkamp & Boller 2006) found a tiny pooled effect with the small-study
pattern of publication bias.
The toy shows three things with no intention anywhere:
  (a) the bits needed for eps = 1e-3, 1e-4, 1e-5, and a direct detection of
      eps = 1e-3 in simulated data;
  (b) why PEAR's "tri-polar" design (intend high, intend low, baseline,
      interleaved) cancels a constant hardware bias, and why running the
      conditions in blocks lets a slow drift look like an effect;
  (c) GCP-style event analysis: a Stouffer z summed over many events stays
      near zero when every event's window and statistic are fixed in
      advance, and climbs when some events are analysed with the best of
      a few choices.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402

ZA, ZB = 3.0, 0.8416                                    # one-sided alpha ~0.00135, power 0.8


def bits_needed(eps):
    return ((ZA + ZB) / (2 * eps)) ** 2


def z_of(ones, n):
    return (ones - n / 2) / np.sqrt(n / 4)


def bias_after_xor(eps, n):
    """Bias left after combining n independent bits of bias eps with exclusive-or."""
    return 0.5 * (2.0 * eps) ** n


def whitening_block():
    """What a generator's own hygiene does to a steady nudge."""
    print("(d) whitening, which every careful generator does, against a steady nudge:")
    costs = {}
    for eps in (1e-3, 1e-4):
        left = bias_after_xor(eps, 2)
        raw, whitened = bits_needed(eps), bits_needed(left)
        costs[eps] = whitened / raw
        print(f"    a steady bias of {eps:.0e} becomes {left:.1e} after one exclusive-or"
              f" of two bits, cut by {eps / left:,.0f} times,")
        print(f"    so the bits needed for z = 3 go from {raw:.2e} to"
              f" {whitened:.2e}, a factor of {costs[eps]:.2e}")
    print("    and exclusive-or against a regular template cancels a steady bias exactly,")
    print("    because it lands as +eps on half the samples and -eps on the other half.")
    print("    Whitening removes device drift. A steady nudge looks exactly like device")
    print("    drift, so the same step removes that too, and the record cannot say which.")
    return costs[1e-3], costs[1e-4]


def burst_penalty(duty):
    """How much a window matched to the bursts beats a blind average over all of it."""
    return 1.0 / np.sqrt(duty)


def burst_block():
    """What it costs to average over bursts instead of catching them."""
    print("(e) if the effect arrives in bursts filling a fraction of the recording:")
    rows = []
    for duty in (0.1, 0.01, 1e-3):
        gain = burst_penalty(duty)
        rows.append((duty, gain))
        print(f"    a duty of {duty:<6g} the matched window beats the blind average"
              f" {gain:.1f} times over, so blind needs {1.0 / duty:,.0f} times the recording")
    print("    The remedy is free: log raw samples with timestamps and let the condition")
    print("    pick the window, rather than averaging the whole run into one number.")
    return rows


def main(quick=False):
    g = rng(1979)
    print("(a) bits needed for z = 3 at 80 % power:")
    for eps in (1e-3, 1e-4, 1e-5):
        print(f"    eps = {eps:.0e}: {bits_needed(eps):.2e} bits")
    n = int(bits_needed(1e-3))
    ones = g.binomial(n, 0.5 + 1e-3)
    print(f"    simulated {n:.2e} bits with eps = 1e-3: z = {z_of(ones, n):.2f}")
    # (b) tri-polar design vs blocked design with drift
    runs, per = (300, 100000) if quick else (1200, 100000)
    drift = 1e-3 * np.linspace(0, 1, runs)             # slow warm-up drift in hardware bias
    bias = 1e-4 + drift
    inter = g.permutation(np.repeat([0, 1, 2], runs // 3))
    block = np.repeat([0, 1, 2], runs // 3)            # all "baseline" first, then "low", then "high"
    out = {}
    for name, cond in (("interleaved", inter), ("blocked", block)):
        ones = g.binomial(per, 0.5 + bias[: len(cond)])
        hi = ones[cond == 2].sum() - ones[cond == 1].sum()
        nh = per * (cond == 2).sum()
        z = hi / np.sqrt(2 * nh / 4)
        out[name] = z
        print(f"(b) {name:11s} design, constant bias 1e-4 plus a drift of 1e-3, high minus low: z = {z:+.2f}")
    print("    interleaving cancels both; blocks turn the drift into an apparent effect of intention")
    # (c) GCP-style cumulative z
    events, reps = 500, (20 if quick else 100)
    finals = []
    for r in range(reps):
        zs = g.normal(size=(events, 4)) * 0.6 + g.normal(size=(events, 1)) * 0.8   # 4 correlated choices
        zs = zs / np.sqrt(0.6 ** 2 + 0.8 ** 2)
        fixed = zs[:, 0]
        flex = np.where(g.random(events) < 0.3, zs.max(1), zs[:, 0])
        cf = np.cumsum(fixed) / np.sqrt(np.arange(1, events + 1))
        cx = np.cumsum(flex) / np.sqrt(np.arange(1, events + 1))
        finals.append((cf[-1], cx[-1]))
    finals = np.array(finals)
    print(f"(c) {events} null events, Stouffer z (mean over {reps} runs): every analysis fixed in advance "
          f"{finals[:, 0].mean():+.2f}; best of 4 choices in 30 % of events {finals[:, 1].mean():+.2f}")
    fig, ax = plt.subplots(1, 3, figsize=(16, 4))
    e = np.logspace(-5, -3, 30)
    ax[0].loglog(e, bits_needed(e))
    ax[0].set(xlabel="bias per bit eps", ylabel="bits needed", title="How many bits a tiny bias needs")
    ax[1].plot(cf, label="analysis fixed in advance")
    ax[1].plot(cx, label="some events: best of 4")
    ax[1].axhline(0, color="k", lw=0.8)
    ax[1].set(xlabel="events", ylabel="cumulative Stouffer z", title="Null data, flexible event analysis")
    ax[1].legend()

    # drift: the same hardware warm-up, read two ways
    names = ["interleaved\n(conditions shuffled)", "blocked\n(one condition at a time)"]
    zs_drift = [out["interleaved"], out["blocked"]]
    ax[2].bar(names, zs_drift, color=["tab:green", "tab:red"], width=0.55)
    for x, z in enumerate(zs_drift):
        ax[2].text(x, z + (0.5 if z >= 0 else -0.9), f"z = {z:+.2f}", ha="center", fontsize=9)
    ax[2].axhline(0, color="k", lw=0.8)
    for lev in (1.96, -1.96):
        ax[2].axhline(lev, color="0.5", ls=":", lw=0.9)
    ax[2].text(-0.45, 2.1, "p = 0.05", fontsize=7, color="0.4", ha="left")
    ax[2].set(ylabel="high minus low, in sigma",
              title="The same drift, read two ways")
    ax[2].margins(y=0.22)
    ax[2].tick_params(axis="x", labelsize=8)
    savefig(fig, __file__)
    print()
    cost_mild, cost_fine = whitening_block()
    rows = burst_block()
    print()
    print(f"[figure] one exclusive-or raises the bits a 1e-3 nudge needs by"
          f" {cost_mild:.2e} times and a 1e-4 nudge by {cost_fine:.2e};")
    print(f"         and at a duty of {rows[-1][0]:g} a matched window is worth"
          f" {rows[-1][1]:.0f} blind ones")
    return cost_mild, cost_fine, rows


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
```

Output of `python run_toys.py 20/04 -v`:

```text
(a) bits needed for z = 3 at 80 % power:
    eps = 1e-03: 3.69e+06 bits
    eps = 1e-04: 3.69e+08 bits
    eps = 1e-05: 3.69e+10 bits
    simulated 3.69e+06 bits with eps = 1e-3: z = 5.48
(b) interleaved design, constant bias 1e-4 plus a drift of 1e-3, high minus low: z = -0.58
(b) blocked     design, constant bias 1e-4 plus a drift of 1e-3, high minus low: z = +4.14
    interleaving cancels both; blocks turn the drift into an apparent effect of intention
(c) 500 null events, Stouffer z (mean over 100 runs): every analysis fixed in advance +0.07; best of 4 choices in 30 % of events +4.20

(d) whitening, which every careful generator does, against a steady nudge:
    a steady bias of 1e-03 becomes 2.0e-06 after one exclusive-or of two bits, cut by 500 times,
    so the bits needed for z = 3 go from 3.69e+06 to 9.22e+11, a factor of 2.50e+05
    a steady bias of 1e-04 becomes 2.0e-08 after one exclusive-or of two bits, cut by 5,000 times,
    so the bits needed for z = 3 go from 3.69e+08 to 9.22e+15, a factor of 2.50e+07
    and exclusive-or against a regular template cancels a steady bias exactly,
    because it lands as +eps on half the samples and -eps on the other half.
    Whitening removes device drift. A steady nudge looks exactly like device
    drift, so the same step removes that too, and the record cannot say which.
(e) if the effect arrives in bursts filling a fraction of the recording:
    a duty of 0.1    the matched window beats the blind average 3.2 times over, so blind needs 10 times the recording
    a duty of 0.01   the matched window beats the blind average 10.0 times over, so blind needs 100 times the recording
    a duty of 0.001  the matched window beats the blind average 31.6 times over, so blind needs 1,000 times the recording
    The remedy is free: log raw samples with timestamps and let the condition
    pick the window, rather than averaging the whole run into one number.

[figure] one exclusive-or raises the bits a 1e-3 nudge needs by 2.50e+05 times and a 1e-4 nudge by 2.50e+07;
         and at a duty of 0.001 a matched window is worth 32 blind ones
```

![can intention bias a random number generator? Power, drift and flexibility](../figures/20_psychology_anomalies/04_rng_deviation_test.png)

*Limits:* Simulated generator with assumed bias; no PEAR or GCP raw data. The whitening block is arithmetic on a stated bias, not a reading of either programme: whether they applied an exclusive-or to the stream they analysed could not be checked from here, and open check 50 records that. The sizings in this section's falsifier list are power calculations on the published effect sizes, so they say what a design would need if those effect sizes are real, and nothing about whether they are.

</details>

<details>
<summary><b>Level 5: <code>05_readiness_potential_accumulator.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - the readiness potential from noise: Libet's anomaly and Schurger's model.
Status: [Contested] (labels as in the README's label table).

ESTABLISHED NEUROSCIENCE, reinterpreted. Libet et al. (1983) found that
the readiness potential (RP), a slow negative ramp in scalp EEG, starts
about half a second or more before a self-paced movement, while people
report the urge to move (W) only about 200 ms before it. Soon et al.
(2008) decoded a left/right choice from brain activity seconds earlier,
at about 60 % accuracy. This was read as the brain deciding before the
mind. Schurger, Sitt & Dehaene (2012, PNAS 109, E2904) proposed instead
that a leaky stochastic accumulator
    dx = (I - k x) dt + c dW,     movement when x first crosses theta,
produces the ramp only because trials are AVERAGED BACKWARD from the
crossing: the noise that happened to push x up is what the average shows.
The toy
  * simulates the accumulator (parameters illustrative, in the range
    Schurger used) and back-averages it from each crossing: a ramp appears
    with no decision before the crossing;
  * runs a two-choice version (two accumulators, first to cross wins) and
    measures how well the choice can be predicted from the accumulators'
    difference at each time before the movement.
No physics anomaly is involved. It matters here because the readiness
potential is often cited as consciousness lagging behind or being
outside physical causation, and it is not evidence of either.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, rng  # noqa: E402

DT, I, K, C, THETA = 0.001, 0.11, 0.5, 0.1, 0.235


def simulate(g, trials, tmax=30.0, n_acc=1):
    """Vectorised over trials; keeps a ring buffer of the last 3 s for each trial."""
    steps = int(tmax / DT)
    win = int(3.0 / DT)
    x = np.zeros((trials, n_acc))
    ring = np.zeros((win + 1, trials, n_acc))
    alive = np.ones(trials, bool)
    segs, choice, wait = [], [], []
    for s in range(steps):
        x[alive] += (I - K * x[alive]) * DT + C * np.sqrt(DT) * g.normal(size=(alive.sum(), n_acc))
        ring[s % (win + 1)] = x
        hit = alive & (x.max(1) >= THETA)
        if hit.any():
            for tr in np.nonzero(hit)[0]:
                if s >= win:
                    order = [(s - win + q) % (win + 1) for q in range(win + 1)]
                    segs.append(ring[order, tr, :])
                    choice.append(int(np.argmax(x[tr])))
                    wait.append(s * DT)
            alive &= ~hit
        if not alive.any():
            break
    return np.array(segs), np.array(choice), np.array(wait)


def main(quick=False):
    g = rng(1983)
    segs, _, wait = simulate(g, 150 if quick else 600)
    ramp = segs[:, :, 0].mean(0)
    t = np.arange(-len(ramp) + 1, 1) * DT
    base = ramp[: int(0.5 / DT)].mean()
    rel = (ramp - base) / (ramp[-1] - base)
    onset = t[np.argmax(rel > 0.1)]
    print(f"single accumulator: {len(segs)} movements, median wait {np.median(wait):.1f} s")
    print(f"back-averaged trace rises from baseline {base:.3f} to threshold {THETA}; "
          f"it reaches 10 % of the rise {-onset * 1000:.0f} ms before movement")
    print("the slow ramp is produced by back-averaging noise to a threshold; no earlier decision is in the model")
    segs2, ch, _ = simulate(g, 200 if quick else 800, n_acc=2)
    diff = segs2[:, :, 1] - segs2[:, :, 0]
    acc = []
    for lead in (2.0, 1.0, 0.5, 0.2, 0.05):
        i = len(t) - 1 - int(lead / DT)
        pred = (diff[:, i] > 0).astype(int)
        acc.append((lead, np.mean(pred == ch)))
    print("two-choice version, predicting the choice from which accumulator is ahead:")
    print("  " + ", ".join(f"{l:.2f} s before: {a:.0%}" for l, a in acc))
    print("prediction well above chance seconds ahead, from noise alone; Soon et al. reported about 60 %")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for s in segs[:15, :, 0]:
        ax[0].plot(t, s, lw=0.5, alpha=0.5)
    ax[0].plot(t, ramp, "k", lw=2, label="back-averaged ('readiness potential')")
    ax[0].axhline(THETA, color="r", ls=":", label="threshold")
    ax[0].set(xlabel="time before movement (s)", ylabel="accumulator x", title="A ramp from noise")
    ax[0].legend(fontsize=8)
    ax[1].plot([a[0] for a in acc], [a[1] for a in acc], "o-")
    ax[1].axhline(0.5, color="k", lw=0.8)
    ax[1].invert_xaxis()
    ax[1].set(xlabel="seconds before movement", ylabel="choice predicted correctly",
              title="Early 'decoding' without an early decision")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
```

Output of `python run_toys.py 20/05 -v`:

```text
single accumulator: 287 movements, median wait 4.6 s
back-averaged trace rises from baseline 0.062 to threshold 0.235; it reaches 10 % of the rise 1775 ms before movement
the slow ramp is produced by back-averaging noise to a threshold; no earlier decision is in the model
two-choice version, predicting the choice from which accumulator is ahead:
  2.00 s before: 57%, 1.00 s before: 60%, 0.50 s before: 69%, 0.20 s before: 87%, 0.05 s before: 99%
prediction well above chance seconds ahead, from noise alone; Soon et al. reported about 60 %
```

![the readiness potential from noise: Libet's anomaly and Schurger's model](../figures/20_psychology_anomalies/05_readiness_potential_accumulator.png)

*Limits:* Leaky accumulator with chosen parameters; reproduces the shape of the readiness potential, not its size.

</details>
