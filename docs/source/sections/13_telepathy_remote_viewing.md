## 13. Telepathy and remote viewing, treated as if true

**Status: Not supported by current evidence.** This section takes the hypothesis as stated and works out what it would require to hold, and then sets out the evidence record honestly. The two parts are kept separate.

### Plain summary

If this were true it would be a new physical channel with properties unlike any known interaction: its signal would not weaken with distance, would not need a transmitter to spend energy, and would act instantaneously. Each of those properties clashes with a specific, well-tested principle. That does not make the hypothesis impossible, but it says exactly where physics would have to change and what an experiment would see. The experimental record so far shows small effects in some meta-analyses that shrink or vanish under the strictest controls, which is the pattern expected from bias rather than from a real channel.

### The hypothesis as stated

A person (the receiver) gains information about another person's mental state, or about a distant place, **in real time**, **at any distance**, **without any action by the sender**, by "tuning in" to the right **frequency**. Remote viewing is the same with a place or object as the target.

### Core formula

Two formulas carry most of the analysis.

**Shannon–Hartley capacity** of any channel:

$$C=B\log_2\Big(1+\frac{S}{N}\Big)\quad\text{bits a second}$$

- $B$: bandwidth (Hz); $S$: received signal power; $N$: noise power in that band.

For a physical field from a localised source, $S$ falls with distance $r$, and $C$ collapses. How fast depends on the zone: a radiated field falls as $1/r$ in amplitude and so $1/r^2$ in power, which is the slowest any carrier manages, while a quasistatic dipole near its source falls as $1/r^3$ in amplitude and $1/r^6$ in power. The brain's field at these distances is the near-zone case. For the hypothesised channel, $S/N$ is the same at any $r$.

**Information per forced-choice trial** with hit rate $h$ among $k$ options:

$$I(h)=\log_2k+h\log_2h+(1-h)\log_2\frac{1-h}{k-1}\quad\text{bits}$$

For the ganzfeld figure of $h=0.32$ with $k=4$, $I=0.0178$ bits per trial: about one bit per 56 trials (toy 13.5).

**What that figure assumes.** The formula treats the errors as spread evenly over the three decoys, which a hit rate alone does not establish, and the assumption is not a small one: the same 32 % hit rate with every error landing on one particular decoy carries 1.10 bits a trial rather than 0.0178, sixty times more, because a systematic confusion is itself information. So 0.0178 is the information a *symmetric* channel at that hit rate carries, and it is a floor on what the published protocols could have been measuring rather than a measurement of the channel. Nothing in this study turns the other way on it: every argument that uses the figure uses it to show how little the published effect carries, and a floor is the conservative end for that purpose. What would settle it is the confusion matrix, which the published reports do not give.

### What the hypothesis violates, property by property

1. **[E]** **Entanglement cannot carry it.** The popular route, "minds are entangled", fails by a theorem: whatever Alice does to her half of an entangled pair, Bob's own outcomes have the same statistics (the no-signalling theorem). Toy 13.1 shows correlations that violate the CHSH bound ($S=2.83>2$) while Bob's outcomes stay at 50.05 % and 50.09 % whichever setting Alice picks, with mutual information about $10^{-7}$ bits. A telepathic channel built on entanglement would require quantum mechanics itself to be wrong. (Antony Valentini's "quantum non-equilibrium" is a real proposal in which Bohmian mechanics could signal, but only if the universe's particles were out of their usual statistical distribution, which no experiment has found; Valentini 1991.)
2. **[E]** **Relativity and causality.** "Real time at any distance" means faster than light. In special relativity, a signal that is instantaneous in one frame arrives before it was sent in another, which allows messages to one's own past (the "tachyonic antitelephone", Tolman 1917). Escaping this needs a preferred frame of reference, which no experiment has detected. If a 2026 no-go theorem, so far a single unreviewed preprint, holds, it makes the trade-off precise: any extension of relativity to faster-than-light frames must give up at least one of correlations between sender and receiver, frame-independent probabilities, free choice of inputs in every frame, or the ban on faster-than-light signalling (Sen, Salzger & Vilasini 2026, arXiv:2610.00494 [preprint]). The conclusion of this item does not depend on it: Tolman's argument alone already requires a preferred frame. A telepathy hypothesis that keeps real-time, distance-free transmission must say which one it gives up. Section 62 works this through at real distances: light takes 42 ms across the Earth and 8.3 minutes from the Sun, "now" for a distant target differs between ordinary observers by hours at Proxima Centauri, and remote viewing the Sun gives a timing test that separates "as it is now" from "as its light left".
3. **[E]** **Inverse-square fall-off and energy.** Every known field from a local source spreads out. Toy 13.2 takes the brain's real magnetic signal (a 10 nA·m current dipole) and a generous $1/r^2$ fall-off: against a quiet 1 pT/√Hz background, capacity drops below 1 bit/s beyond 3.5 cm; with a perfect shielded SQUID receiver at 1 fT/√Hz, beyond about 1.1 m. A channel at constant strength across any distance either draws on a new energy source or is not carried by a field in space at all.
4. **[E]** **Receiver-only means information without a transmitter.** In physics, information is physical: receiving it needs a physical change at the receiver caused by something that came from the source (Landauer's principle sets a minimum energy cost, $k_BT\ln2$ per erased bit). A receiver that "tunes in" without the sender emitting anything would be reading a record that exists independently of both, which is closer to a hidden shared structure than to a signal.
5. **[E]** **"Frequency".** In physics a frequency belongs to an oscillation of something. The brain's rhythms (about 1 to 100 Hz) are real, but at 10 Hz an electromagnetic wave has a wavelength of 30,000 km, so a head is a hopeless antenna; the fields stay in the near zone and fall as $1/r^3$ or faster. The Schumann resonances of the Earth–ionosphere cavity (about 7.8 Hz) overlap brain rhythms in frequency, which is sometimes cited as a carrier, but at the scalp the brain's own field is only 2 to 20 times weaker than the Schumann field, and falling as $1/r^3$ it is orders of magnitude too weak beyond a few centimetres to modulate them measurably (field strengths: neuromagnetic signals typically 50 to 500 fT, Hämäläinen et al. 1993; Schumann magnetic fields of order 1 pT, Price 2016). "Frequency" in the hypothesis therefore has to mean something new: a property of a mental state that two minds can match, which toy 13.5 models as a resonance curve $h(\Delta f)=0.25+0.75\ \eta\ e^{-\Delta f^2/2\sigma^2}$.

### Frameworks that could accommodate it

| Framework | How it would allow telepathy | Cost | Status |
|---|---|---|---|
| New long-range interaction | a fifth force coupled to neural states | must evade very tight fifth-force searches and still not fall off with distance | **[S]** |
| Preferred frame plus non-local dynamics (e.g. Bohmian with non-equilibrium) | genuine faster-than-light signals without paradoxes | needs a hidden preferred frame and non-equilibrium matter | **[S]** |
| Generalised ("weak") quantum theory (Atmanspacher, Römer & Walach 2002) | correlations between minds, like entanglement, without signals | predicts effects that **cannot** be used to send messages, so that attempts to use them as signals should make them fade (Lucadou, Römer & Walach 2007) | **[S]** |
| Consciousness-first (section 9) | minds are dissociated parts of one mind; telepathy is partial re-association | gives no quantitative rule; physics unchanged, so it must explain why the effect is rare and weak | **[S]** |
| Pauli–Jung synchronicity (section 11) | meaningful correlations without a causal link | like weak quantum theory, no usable signal | **[S]** |

The common thread is that the frameworks that stay consistent with relativity allow at most **correlation without communication**. That version predicts that effects should be strongest in loose exploratory studies and fade under tight, preregistered designs that try to use them as a channel.

### Extrapolated properties: implications if it were true

- **[P]** Physics would need a new interaction outside the Standard Model, or a preferred frame, or a revision of quantum mechanics' statistical structure.
- **[P]** Information theory sets a scale: at 0.0178 bits per trial, a one-byte message would take about 450 trials, so even a real effect would be a weak channel unless the hit rate rose sharply with tuning. Section 41 (idea 6) puts a number on that: if random pairs score 32 % because some of their alpha rhythms happen to match, matched pairs must reach 42.6 % and pairs 6 Hz apart fall to 25.8 %, which 212 sessions an arm would show (toy 41.4). In that version even a perfect match can't pass 62.5 %, because it averages over time an exchange that swings back and forth, so on average half of the pattern is at the other end.
- **[P]** Consciousness-first and panpsychist views (sections 7 and 9) would gain a strong argument; purely local brain theories (sections 4, 5 and 6) would need extension.
- **[P]** Privacy and security would be affected if a receiver could act without a sender's cooperation.

### What the published effect size demands of a receiver

Sections 4 and 22 price what a receiving neuron can detect. Run that
backwards against the effect the experiments actually report, and the
answer corrects how far one of this study's own arguments reaches.

- **Derived here.** **[E]** The published effect carries 0.0178 bits in a
  trial, from the 32 % hit rate of Bem & Honorton (1994), and the standard
  protocol runs one trial per half-hour session, so the channel runs at
  9.9e-06 bits a second: one bit every 28 hours (toy 13.2). That is
  arithmetic on a reported hit rate, not a claim about whether the hit rate
  is real. The session length is the protocol's nominal figure rather than a
  measured one, and nothing below turns on it: the table at the end of this
  subsection runs the same arithmetic at one trial per second, which is 1,800
  times faster, and the conclusion does not change.
- **Derived here.** **[E]** Shannon's low-signal limit makes the demand a
  power, not a ratio: $S = C N_0 \ln 2$, where $N_0$ is the noise in one
  hertz. Computed in bands of 1, 10, 100 and 1000 Hz the required power
  agrees to 3.4 parts per million, so no choice of bandwidth makes the
  demand easier or harder, and the 100 Hz figure below is not a free
  parameter (toy 13.2, after Shannon 1948).
- **Derived here.** **[C]** Against the detection floor of section 4, that
  rate needs a field at the neuron of 2.6e-04 mV/mm, which is **3,815 times
  below** the 1 mV/mm measured threshold for shifting spike timing
  (Vöröslakos et al. 2018), and about 1,000 times below the 0.25 mV/mm at
  which whole slices of cortex began to respond (section 4). Conditional
  because it inherits that section's model of what the receiver is.
- **Derived here.** **[C]** So the receiver bound does not touch the
  published effect. What section 22 rules out is a usable channel; a
  0.0178-bit nudge once every half hour is not one, and the detection floor
  was never what stood in its way. The study states this against the reach
  of its own earlier argument.
- **Derived here.** **[C]** The fall-off bound is unaffected. The field
  the effect demands is still 96.45 times **above** the 2.7e-06 mV/mm that the
  brain's whole 20 W can put on a head at the antipodes (section 22), so
  distance independence still fails at planetary range even at this tiny
  rate.
- **Derived here.** **[C]** The detection floor bites at a signal-to-noise
  ratio of 1, which in a 100 Hz band is 100 bits a second. The published
  protocol sits 1.0e+07 times under that, and would have to run 5,604
  trials per second to reach it. Across six protocols, from the published
  one up to 64 options at a 50 % hit rate one per second, which nobody
  claims, not one reaches the floor; the closest is still 8.4 times under
  (toy 13.2).
- **[P]** The reading that follows for experimenters: the reason the
  published effects survive every physical bound but one is that they carry
  almost no information. An experiment that raised the rate a million times, to the ten
  bits a second of a conversation, would come within four times of
  the detection floor, where it could be settled. At present
  the only bound that constrains the claim is the one on distance.

The two bounds therefore divide cleanly. Detection constrains the size of
a channel, and nothing the experiments have measured is large enough for it
to apply, though the next subsection shows that what people mean by the word
is. Distance constrains any carrier at all, and it applies at every size.
That is why section 22's ranking of the objections puts fall-off first, and
this calculation reaches the same ranking by a different route.

### Taking the claim as given: what it specifies, and what it rules out [S]

This study's author states the claim as realtime, distance-independent telepathy that is basically fully accurate, and answered the pricing below by saying that in the author's framework those properties are assumptions rather than findings, so a trade-off between them settles nothing. That is fair, and it points at the more useful exercise. Assume all three hold. The question is then not whether the channel is good enough, but what a channel with those properties has to be, and what having one would exclude. The exclusions are the output worth having, because each is a thing that cannot also be true.

**The channel the claim specifies.** Taking a thought's own conscious throughput as the floor, at the ten bits a second this section already cites, the channel must carry at least ten bits a second, with a per-symbol error below $1.647\times10^{-4}$ for a sentence-length message to arrive intact 99 times in 100, with no fall-off over distance, no response to shielding, and latency under the 42.5 ms light time across the Earth, since above that it is not instant in any frame.

**What that rules out, and why.** Each of these is excluded by the claim itself rather than by a measurement against it, which is what makes the list worth writing.

- **Any light-speed carrier, for the version where the message arrives before the thought has formed.** Nothing that leaves when the thought forms can arrive before it, at light speed or below. The order is not in doubt either: light covers 164,890 km in the 550 ms lead the record reports, 12.9 times the Earth's diameter, so for any two people on Earth every observer agrees that the receiving came first (section 62). Light speed is ruled out by the wording, not by an experiment. What it doesn't rule out is a signal that leaves earlier, with the brain activity that comes before the thought.
- **The brain's own electromagnetic field.** It meets the thermal noise floor at 0.74 m for the alpha rhythm, so distance independence excludes it outright: a field carrier that works at any distance is not this field.
- **A compact extra dimension used as a shortcut.** At the 30 µm bound the first travelling bulk mode sits at $1.590\times10^{12}$ Hz, which is $3.975\times10^{10}$ times a 40 Hz rhythm, so nothing a brain does can excite it.
- **Entanglement on its own.** The no-signalling theorem forbids a correlation from carrying a message, however perfect the correlation. This is the firmest exclusion on the list and it is a theorem rather than a bound.
- **Every theory that makes experience identical to local brain activity, as an account of shared experience.** That covers integrated information, global workspace, the electromagnetic field theory, free-energy accounts, and Orch OR. The distinction matters and the study keeps it: such a theory can host a channel that delivers content into a brain, which the brain then integrates, and it cannot host two people sharing one experience. So the claim's weaker reading is compatible with most of the field and its stronger reading with none of these five.

**What survives, and what each then owes.** A preferred frame survives, bounded below at $10^4 c$, and owes a sidereal signature whose hour the literature does not agree on. Non-equilibrium hidden variables survive, and owe brain matter sitting 0.14 to 9.3 per cent off quantum equilibrium, which the same elements would show in any laboratory. Retrocausal formulations survive, and owe nothing, which is also why they predict nothing new. That is the whole surviving list.

**The gap the assumption creates.** If the channel is perfect, then the 32 per cent hit rate on four choices that the positive reviews report is the thing needing an explanation, and there are four candidate accounts, each with its own signature. Rare openings: a channel open a tenth of the time costs 3.2 times the sensitivity, a hundredth 10.0, a thousandth 31.6, so matched windows should recover what blind recording loses. A scoring rule that discards content, which the pricing below quantifies. The receiver's state gating it, which the selection results support, since selected participants outperform unselected by about three times. And decoding failing late, which is what the analytical-overlay reports describe. These are not excuses; each predicts something the others do not, so one design separates them.

**What would rule the claim out.** One observation, and it is cheaper than anything the field runs: a properly blinded high-accuracy test on a target drawn from a large answer space, under conditions the claimant endorses in advance as favourable, failing repeatedly. Full accuracy is a strong claim and strong claims are cheap to refute, which is the one advantage this version has over the hedged versions in the literature.

### What "basically fully accurate" costs, and what the record can say about it [S]

Accuracy is a different kind of demand from speed or range. Speed is a statement about rate, range is a statement about fall-off, and accuracy is a statement about the per-symbol error rate, which is the quantity information theory is sharpest about. Toy 13.2 prices it, and the result cuts both ways.

Taken together with "realtime", the claim is far stronger than either half. At the measured 0.0178 bits a trial, the 61-bit sentence section 39 uses as its example takes 3,427 trials, which at one trial per half-hour session is 1,713 hours, or 71 days without a break, for one sentence. Delivering the same sentence within a second asks 61 bits a second, within ten seconds 6.10, within a minute 1.02. Accuracy is the harder half. For a 61-bit message to arrive intact 99 times in 100, the per-symbol error rate has to stay below $1.647\times10^{-4}$, which is one error in 6,070 symbols. That is an ordinary engineering requirement and a severe one: it is the kind of error rate a wired link meets with error correction and a noisy radio link does not meet at all.

Read as a binary channel, the measured rate is 0.89 per cent of a two-bit ceiling, which corresponds to a per-symbol error of 0.4445, or 2,698 times what the claim needs. That comparison is the one to distrust, and saying so is the point of this subsection.

**The protocol ceiling.** Nearly every protocol in the record scores by rank: the judge asks whether the right target beat the decoys, so a four-choice trial yields at most two bits however much the receiver said, and a five-target ranking at most 2.32. A receiver who described the target in forty bits of correct detail and a receiver who guessed luckily score identically, because the score is the rank and not the content. So the record caps at about two bits a trial by construction, and it cannot distinguish a two-bit channel from a 61-bit one, a span of 30.5. That is a point in the claim's favour against the usual dismissal, and it goes only so far. A receiver who was right about nearly everything would also rank the right target first nearly every time, and the positive reviews report 32 %. So the record does count against full accuracy on demand, in the people and conditions tested. What it leaves open is a channel that is accurate but rarely open, or detail that was given and then thrown away. Where features were scored from a fixed list instead, the effect shrank as the scoring got stricter (section 60).

**What would settle it.** Not more trials, but a larger answer space. Naming a 20-bit target once is one chance in 1,048,576, worth ten four-choice trials in a row; a 40-bit target is one chance in $1.1\times10^{12}$, worth twenty; the 61-bit sentence is one chance in $2.3\times10^{18}$, worth 30.5. So a single clean success on a 20-bit target is worth about 1,100 trials at the reported rate, a 61-bit one more than 3,400, and the protocol change costs nothing: score the content against a prearranged symbol set, with the target drawn at random from a space of stated size and the scoring fixed before the session. The record's own best protocols already collect free-response descriptions and then throw the content away at the scoring step.

This connects to the section's existing finding rather than replacing it. A fully accurate channel owes ten four-choice trials in a row and the record holds none, so what bears on the strong claim is the record and not the physics. The accuracy pricing says where in the record to look and why the looking has hardly been done: the quantity was discarded by the scoring rule in nearly every study for fifty years, Princeton's fixed lists being the exception.

### What rate would it need to be the thing people mean by it

The experiments measure a forced choice among four pictures. What people
describe when they describe telepathy is a shared thought, sentence or
image. Those are not the same claim, and human throughput for the second
one has been measured.

- **Peer-reviewed.** **[E]** Human behavioural throughput is about 10 bits
  per second, and across eleven tasks from memorising binary digits to
  recognising objects it runs from 4.9 to 50 bits a second, while the
  senses take in around $10^9$ bits a second (Zheng & Meister 2025, a
  *Neuron* review of roughly a century of measurements, according to
  PubMed). The individual figures are that review's, from primary studies
  this study has not read; open check 24 records that.
- **Derived here.** **[C]** At 10 bits a second the field a receiving
  neuron would need is 0.268 mV/mm, only **3.7 times under** the measured
  detection threshold. At the 39 bits a second of ordinary speech it is
  0.557 mV/mm, 1.8 times under. So the detection bound comes close to biting on the version
  of the claim people care about, and the published experiments sit a
  million times below it (toy 13.2).
- **Derived here.** **[C]** That is the sharpest thing this calculation
  says. The laboratory version is too small for physics to rule on, and the
  everyday version is right at the edge where it can. The two have been
  treated as the same claim by both sides of the argument for fifty years.
- **Derived here.** **[C]** Distance is unforgiving about the everyday
  version in a way it is not about the laboratory one. At 10 bits a second
  the required field is 98,600 times above the antipodal ceiling, against 96
  times for the published effect, because the ceiling does not move while the
  demand does (toy 13.2).
- **Derived here.** **[C]** Sharing experience as it feels, rather than its
  reportable content, fails for a different reason again. Through one
  neuron's 100 Hz band, $10^9$ bits a second would ask for a signal-to-noise
  ratio of $10^{3{,}010{,}300}$. Driving a neuron at 100 mV/mm, the scale of a
  magnetic stimulation pulse, buys only 1,329 bits a second, because
  capacity grows as the logarithm of power and only linearly with bandwidth.
  It would take about 750,000 neurons addressed independently (toy 13.2).
- **Derived here.** **[C]** A distant field cannot address them
  independently. At 40 Hz the wavelength is $7.5\times10^6$ m, so across
  a 0.2 m head the phase turns by $1.7\times10^{-7}$ radians and the field
  is uniform to one part in six million. Every neuron sees the same signal,
  so the whole head is one channel however much power arrives. Falsifier:
  show a carrier whose wavelength is short enough to vary across a head and
  that still reaches planetary range, which for a wave means a frequency
  above about 1 GHz and a tissue penetration depth of centimetres.
- **[P]** The three readings therefore fail in three different places: the
  laboratory effect is not constrained by detection at all, the everyday
  claim is ruled by distance and comes within four times of the detection floor, and the shared-
  experience claim is ruled out by the structure of a field rather than by
  its strength. An argument that treats them as one claim will be wrong
  about two of them.

### What a reader of minds could reach, and what nothing can

The claim people make is not only that a thought could be read. It is
that a thought could not be hidden, that a lie would be seen for one,
and that a person fooling themselves would not fool the reader. Those
are three different claims about three different things in the head, and
they come apart under the same arithmetic as the rate ladder above.

**Level 1, what the person believes.** This is the everyday claim
already priced: 0.268 mV/mm at ten bits a second. It catches a lie,
because a liar's belief and statement differ, and it misses a self-
deception entirely, because there the belief is what the person holds.

- **Peer-reviewed.** **[S]** **What the record says about selection.** The newest ganzfeld meta-analysis is a Stage 2 Registered Report covering studies from January 1974 to December 2020, and its overall effect size is about 0.08 (0.04 to 0.12) by both frequentist and Bayesian random-effects models, which is roughly half the 0.142 the 2010 analysis reported for 1997 to 2008. It passed four publication-bias tests, a cumulative meta-analysis and a meta-regression on year of publication found no decline, and two moderators bear directly on this study: selected participants gave almost three times the effect size of unselected ones, and tasks simulating telepathic communication gave twice the effect size of tasks asking participants to guess a target (Tressoldi and Storm 2024, read in full). The first moderator is the selection result section 32 reaches independently; the second is the person-against-place distinction that section's anchor subsection sets out.
- **Peer-reviewed.** **[E]** The nearest real instrument reads continuous
  language from functional MRI and recovers the meaning of perceived
  speech, imagined speech and silent video. It also fails in the way that
  matters here: the authors tested whether it needs the subject on side
  and found that cooperation is required both to train the decoder and to
  apply it (Tang et al. 2023, according to PubMed).
- **Peer-reviewed.** **[E]** The same holds for deception. Detection of
  concealed information from functional MRI was 100% accurate in single
  participants, and fell to 33% when those participants used covert
  countermeasures they had been trained in (Ganis et al. 2011, according
  to PubMed). A review of the field reports that at least three courts in the
  United States had been asked to accept such scans as evidence, and closes
  with advice on policy (Farah et al. 2014, abstract read).
- **Derived here.** **[C]** So the one working readout of thought is
  defeated by a person deciding not to help, which is the exact opposite
  of what the claim asserts. That is evidence about instruments and not
  about telepathy, but it is the only evidence of its kind there is, and
  it points the other way.

**Level 2, the processing underneath the belief.** This is where a self-
deception would show, and the striking thing is that the neuroscience
says there is something there to find.

- **Peer-reviewed.** **[E]** True and false recognition of the same shape
  differ in early visual cortex, and the authors state plainly that this
  sensory signature may not be accessible to conscious awareness
  (Slotnick & Schacter 2004, according to PubMed). The brain keeps more
  than one record, and the person reads only one of them.
- **Argument.** **[C]** The standard evolutionary account of
  self-deception says exactly that: it works by dissociation between
  conscious and unconscious memories, attitudes and processes (von Hippel
  & Trivers 2011, a target article, according to PubMed). On that account
  a self-deceived head holds both records at once, so a reader who could
  see both would see the split.
- **Peer-reviewed.** **[E]** Keeping something out of awareness is itself
  a process, and it leaves a trace: deliberately avoiding a memory makes
  it harder to recall later, and the effect grows with the number of times
  it is avoided (Anderson & Green 2001, according to PubMed).
- **Derived here.** **[C]** But level 2 asks the physics for something the
  rate calculation never asks for. The early and late visual areas are
  about 4 cm apart, so the reader has to tell two places in one head apart
  rather than merely hear the head. At antipodal range that separation
  subtends $3.15\times10^{-9}$ radians, and at the 40 Hz carrier the
  aperture needed to resolve it is $2.9\times10^{15}$ m: 19,400 times
  the Earth-Sun distance, about a third of a light year. An aperture the
  size of the Earth resolves 9,114 km at that range, 230 million times
  coarser than the separation it must resolve (toy 13.2).
- **Derived here.** **[C]** So the version of the claim that would see
  past a self-deception needs the one capability the shared-experience
  reading was already ruled out for, and for the same reason: a distant
  field is one channel across a head, not a map of it. Strength does not
  help, because resolution is set by wavelength and aperture.

**Level 3, whether the belief is true.** This one is not a hard problem
in physics. It is not a problem a reader of brains can have at all.

- **Derived here.** **[C]** Two brains in the same physical state, one in
  a world that makes the belief true and one in a world that makes it
  false, are the same brain. Truth is a relation between what is held and
  what is the case, and only one end of that relation is inside the head.
  No reading of tissue, at any resolution, by any mechanism, separates
  them.
- **Derived here.** **[C]** What a reader can find is disagreement between
  two records in the same head, which catches a lie and some self-
  deception and never catches an honest error. A person who is simply
  mistaken, with no second record to contradict the first, reads as
  truthful at every level, because in their head there is nothing wrong.
- **[P]** Therefore the claim that a telepath would know a thought to be
  true is not a claim about telepathy. It is the witnessing claim of
  section 32 in other words, because knowing the thought is true means
  reaching the thing the thought is about.

Falsifier for this subsection. Exhibit a measurement of the brain alone
that separates a true belief from a false one when the believer's
evidence, confidence and history are matched. A detector that tracks
internal consistency does not count, because that is level 2 and it is
agreed to exist.

### The author's own nearest experience, and what sits at its edge [S]

Asked what they have actually experienced, this study's author answered plainly, and the answer
is recorded here because a first-person report that cuts against the hypothesis counts as
evidence on the same terms as one that supports it. The author's words:

> In regards to telepathy, well, no, I've never read minds. The closest thing might be eye
> contact with a person and then kind of thinking you know what they think and maybe you both
> agree on something. Let's say you're outside a carnival and you see ice cream. You can look
> at each other and you might not even need to say anything and you both just look at each
> other and know you want ice cream. Or it might require a slight nod to the ice cream. But
> once that's done, you know what's going on.

> I'm suspiciously interested in how that can occur, and is there something maybe you're
> touching but not interacting with there, like at the very next edge of that.

**First-person report.** **[C]** The report itself is a report of no telepathy, from the
person whose hypothesis this section states, which is worth saying straight out. What it does
describe, two people agreeing without speaking, is well covered by joint attention and shared
context, so as evidence for a channel it is weak, and it is graded accordingly.

**What the example is good for.** It sharpens the bandwidth question better than any argument
in this section, because it shows where the feeling of a complete exchange comes from. Toy
13.2 prices it. Choosing among four things both people can see is two bits, exactly the size of
a four-choice laboratory trial, so shared context does not make the choice smaller. What it
does is supply the choice from the scene instead of from any channel: with the situation
fixing all but a twentieth of a four-way choice, what is left to carry is 0.100 bits, twenty
times less than the choice itself, which a nod covers with room to spare. A laboratory trial is
the opposite case, because its target is independent of everything the receiver can see, so the
whole two bits have to cross, and at the record's measured 0.0178 bits a trial that is 112
trials for one choice. The conclusion is uncomfortable for the hypothesis and follows from the
author's own example: an exchange can feel complete while almost nothing is transmitted,
precisely because almost nothing needed transmitting, and that is exactly the case in which
there is nothing for a channel to do. It also answers the "fully accurate" question of the
subsections above in a way that costs the claim little: a channel can be both narrow and feel
perfect wherever context carries the rest.

**The one channel between brains that has actually been built.** It is worth setting the claim beside it. According to PubMed, BrainNet joined three people at a time, two senders whose decisions were decoded from EEG and a receiver who could not see the screen and received those decisions as magnetic stimulation of the occipital cortex, with the signals sent over the Internet; five groups of three reached an average accuracy of 81.25 per cent on a binary choice, and receivers learned to trust the more reliable sender ([DOI](https://doi.org/10.1038/s41598-019-41895-7)). At that accuracy a decision carries 0.304 bits, computed in toy 13.2, so a four-way choice costs 6.6 decisions. That is what deliberate engineering achieves with electrodes on one head, a magnetic coil on another and a network between them: about a third of a bit at a time. It does not bound what an unknown channel could do, and it is the only measured rate between two brains that exists, which makes it the natural thing to compare any claim against.

**The edge the author asks about, which is measurable.** Something is touching there, and it has been
measured. According to PubMed, Hirsch and colleagues recorded both brains of a pair during live
eye-to-eye contact and found cross-brain coherence higher than during mutual gaze at a picture
of a face, in temporal and motor regions associated with language, and that coherence was
partner-specific: it disappeared when partners were randomly reassigned
([DOI](https://doi.org/10.1016/j.neuroimage.2017.06.018)). So two brains looking at each other
do couple, measurably, and the coupling is to that partner rather than to anyone.

**Which way the edge points.** Against a channel, as it happens. According to PubMed, a later
study mirrored each person's gaze onto the other's screen in separate places and still found
interbrain synchrony during a joint attention task, varying with whether the pair cooperated or
competed ([DOI](https://doi.org/10.1002/brb3.3181)). Taking the two together, the coupling
survives when the people are separated but their gaze cues are relayed, and the picture-face
condition shows it fails when a face is present but no partner is behind it. That is the
signature of coupling carried by the cues rather than by proximity or by anything beyond them.
The test the author's question deserves is to take the cues away one at a time, faces first,
then rooms, and measure how much synchrony survives each step, with the amount the remaining
cues predict computed in advance; coupling in excess of that prediction is the only result that
would bear on an extra channel, and no study in this record has reported one.

### The remote-viewing protocols written as physics, and the gaps they left [S]

This study's author asked for the programmes' own principles converted into physics, and for
the gaps they did not use that would enrich the data. The author also added a caution that shapes how
the conversion is done: the thing being studied may run on physics we do not have, with rules of
its own, so a translation into modern physics can mislead. The caution is taken literally below.
Every conclusion is tagged either as holding whatever the mechanism or as holding only if known
physics applies, and the unknown is carried as a placeholder rather than assumed to be one of
the candidates this study already holds.

**The channel described from outside, with no mechanism assumed.** Treated as a black box, the
protocols measure a transfer function: a target goes in, a description comes out, and what can
be read off is accuracy, timing, dependence on distance, dependence on shielding, dependence on
feedback and dependence on the viewer's state. That description commits to nothing about what
is inside, which is the point. An engineer can characterise a circuit without knowing it, and
everything in this subsection's first list is of that kind.

**The principles, each as a statement about information.** The signal line is a channel with a
rate. The stage structure is a cascade, where each stage's output is the next one's input, so
errors compound rather than cancel. Analytical overlay is a prior contaminating a likelihood:
the viewer's own model supplies content the channel did not, which is why it cannot be told from
signal by looking at the transcript. The target pool is an alphabet, and its size sets the most
information a ranked trial can carry. The judge is a decoder, and a decoder that only ranks
discards whatever the transcript says beyond the ranking. Feedback after the fact is the one
principle that is not an information statement at all, since on the programmes' own account it
is what the viewer was reaching for, which makes it a claim about time order rather than about a
channel.

**What those choices cost, priced.** Toy 13.5 puts numbers to the two that matter most. A pool
of four targets caps a ranked trial at two bits, and at the positive reviews' own hit rate the
trial yields 0.0178 bits, which is 0.89 per cent of what the pool allows. Scoring the transcript
blind on content features instead of ranking it lifts the ceiling to the number of features: ten
features is five times a four-choice rank, forty features is twenty times. Against a decisive
twenty bits of evidence on one question, that is 1,124 trials as the record scores them, 112 at
ten times the rate and 56 at twenty times. So the largest single gain available to this
literature is in the scoring rather than the sample size, and it is available now, since the
transcripts already exist.

**The gaps, and what each would add.** Six, each holding whatever the mechanism is. Rank scoring
throws away most of what was recorded, which the paragraph above prices. Trial order was not
controlled, so the priming effect that raises detection for seconds after a trial sits
uncontrolled in the record (section 14). Timing and physiology were seldom logged, so the claim
that the viewer's state matters cannot be checked against anything. Pool sizes stayed small,
capping the alphabet. Feedback was never varied systematically, so the principle the programmes
leaned on hardest is the one their data cannot address. And no instrument stood at the target
site, so the distance and shielding arms rest on reports of what was there rather than on
measurements of it.

**What survives an unknown physics.** Of the conclusions this study has reached about these
protocols, six are about the data and four about a carrier. The six hold whatever the mechanism:
pool size caps the bits, ranking discards the rest, a measured rate fixes the cost of an answer,
untracked order leaves a confound, unvaried feedback leaves a claim untested, and no instrument
at the target leaves two arms as reports. The four that assume known physics are the field's
0.74 m thermal limit, the 42.5 ms latency a light-speed carrier cannot meet, the extra
dimension's first mode and the Landauer cost of reading molecular state. So about 60 per cent of
what this study concludes here would stand if the mechanism turned out to be something nobody
has described, which is worth knowing before weighing the rest. Where a conclusion rests on the
carrier, this study now says so rather than leaving a reader to work it out.

**Physics X, as a placeholder.** If something unknown is involved, the data say what it would
have to do rather than what it is: carry information to a person without a measured energy
transfer, keep accuracy independent of distance and shielding, deliver content that survives
being written down, and act strongly enough to beat chance yet weakly enough to have escaped a
century of instruments. Those four requirements are a specification, not a theory, and the value
of writing them as a specification is that any candidate, known or not, can be held against it.

### What the noise-reduction model itself predicted, and got half of [C]

A detail of the 2010 meta-analysis bears on this section. The model the analysis set out to assess holds that reducing sensory noise raises the effect, so it predicts that ganzfeld, which does that deliberately, beats both other kinds of study. According to PubMed, it beat one and not the other: the 29 ganzfeld studies gave 0.142 against -0.029 for 14 standard free-response studies, a difference the authors call significant, but against 0.110 for 16 non-ganzfeld noise-reduction studies the ganzfeld mean was not significantly higher ([DOI](https://doi.org/10.1037/a0019457)). So the prediction holds against studies with no noise reduction at all and fails to separate ganzfeld from other ways of reducing noise.

Two readings, and the section should state both. The model survives in its general form, since noise reduction of any kind outperforms none. It fails in the specific form that makes ganzfeld the method of choice, which matters because almost every strong claim in this literature rests on ganzfeld studies in particular. The same paper reports that selected participants outperformed unselected ones only in the ganzfeld condition, which pulls the other way, so the honest summary is that the ganzfeld is where the selection effect lives without being where the noise-reduction effect is strongest.

**Added in version 1.17.0.** The review that followed, for 2009 to 2018, weakens the general form too. Half-blank senses gave 0.119, other ways of going quiet 0.045, and ordinary waking 0.050 (Storm & Tressoldi 2020). All quieted studies together lead by 0.019, and anything from -0.061 to 0.098 would fit ([section 94](#94-the-quiet-side), toy 94.5).

### The decisive experiment

A test that would convince both sides needs: preregistration of hypotheses and analysis; a sequential test fixed in advance (toy 13.5 uses Wald's SPRT between $h=0.25$ and $h=0.32$, with a median of about 300 trials, a 0.9 % false-accept rate and 99.2 % power); targets drawn by a hardware random-number generator once sender and receiver are apart, shown to the sender alone, and opened to anyone else only after the receiver's response is locked; sender in a Faraday cage at varied distances; independent blind judging; multiple labs including sceptics (adversarial collaboration); and open data. One requirement in that list is a timing requirement and is worth stating as a number, because the literature never does: that the target was drawn before the response and opened after it is an ordering between two sites, and establishing it needs a clock good to a fraction of a trial, not to a fraction of a sample. Any ordinary network clock clears that by about three thousand, so what a paper has to publish is the measured offset between its two sites rather than the clock's specification, since the network time protocol's own specification quotes an accuracy for a fast local network and none for the public Internet (section 62's Protocol A, toy 62.4). Each framework above predicts a different pattern: a field predicts fall-off with distance and shielding; non-local signalling predicts no fall-off; correlation-only models predict effects that vanish when the design forces a usable channel.

### Predictions and falsifiers

- **[S]** If real and field-like: effects fall with distance and with shielding. The shielding half has to name a band, because a copper screen takes 0.2 dB off a 10 Hz field and 65.7 dB off 1 MHz (toy 62.3), so a screened-room null tests radio and not the band a brain produces.
- **[S]** If real and non-local: effects independent of distance, shielding and possibly time order. Both halves of that were asserted in print in 1976, but on separations that were never varied inside one protocol (section 62).
- **[C]** If an artefact: effects shrink toward chance as preregistration, sample size and blinding improve. This is what the record shows so far.
- **[S]** **Falsifier for the full-accuracy claim, which the record addresses only in part.** For a 61-bit message to arrive intact 99 times in 100 the per-symbol error rate must stay below $1.647\times10^{-4}$, one error in 6,070 symbols. A 32 % hit rate already counts against full accuracy on demand. It says nothing about a channel that is rarely open, because rank scoring caps a four-choice trial at two bits however much the receiver said and measures no per-symbol error rate. The test is a target drawn from a space of stated size with the content scored against a prearranged symbol set, scoring fixed before the session: one clean success on a 20-bit target is worth ten four-choice trials in a row, and on the 61-bit sentence 30.5. A clean failure at high accuracy on a large space, repeated, finishes the strong claim; continued success at two bits a trial says nothing about it either way.

### Physics the mechanism rests on **[E]**

- **[E]** No physics supports a mechanism: this section's list of what the hypothesis violates shows that entanglement cannot carry a message (no-signalling), that known fields fall off with distance, and that a receiver needs a physical change caused by a source. The physics reviewed there is established; it is evidence about the constraints, not for the effect.

### Empirical support for the effect **[C/S]**

- **[S]** **Ganzfeld.** Bem & Honorton (1994) reported 32 % hits (106 of 329 sessions) against 25 % chance, and Storm, Tressoldi & Di Risio (2010) reported an effect size of 0.142 (Stouffer $Z=5.48$) over 29 ganzfeld studies from 1997 to 2008.
- **[S]** **Remote viewing.** Targ & Puthoff (1974) reported remote viewing at SRI. When the US government programme (later called Stargate) was reviewed in 1995, the statistician Jessica Utts concluded that "psychic functioning has been well established" (Utts 1995).
- **[S]** **Precognition.** Bem (2011) reported nine experiments with small positive effects.
- **[S]** **Presentiment.** A meta-analysis of physiological responses that seem to anticipate random stimuli reported a significant, homogeneous effect that was larger in higher-quality studies; its authors (including Utts) argue that expectation bias explains at most about 8 % of the studies they simulated (Mossbridge et al., defended in arXiv:1501.03179).

### Criticism

- **Ganzfeld.** Milton & Wiseman (1999) analysed 30 studies run after the 1994 report and found no significant effect: 1,198 trials, Stouffer $z=0.70$, $p=.24$ one-tailed, mean effect size 0.013. Disputes centre on which studies to include and on their quality. The newest and largest meta-analysis is positive overall and is also uneven: across its 113 results the average effect is 0.07 to 0.08 while the middle result is 0.017, so a minority of strong studies carries it (Tressoldi & Storm 2024).
- **What that null excludes, and what it cannot see.** The paper gives no confidence interval and no power calculation, so it states what was not found rather than what is ruled out. Both follow from its own figures. At 1,198 four-choice trials the standard error of the hit rate is 1.25 points, so $z=0.70$ puts the observed rate at 25.88 % and the one-sided 95 % upper bound at 27.93 %. Against the 32 % the positive meta-analyses report, that database carries 99.99 % power, so this null does refute the claimed effect rather than merely failing to find it. The smallest rate it could catch at 80 % power is 28.15 %, three points above chance, and 80 % power against 28 % needs 1,321 trials, 1.10 times this database (toy 13.3, **Derived here**).
- **The count tells a softer story than the score.** The same 1,198 trials held 327 hits, which is 27.30 % and just above chance (exact $p=.037$, one-tailed; the count is Jessica Utts's, reported in Tressoldi & Storm 2024). The two disagree because a Stouffer $z$ gives a small study the same weight as a large one. From the count the upper bound is 29.49 %. So the 32 % is out on either reading, a rate between chance and about 29 % is not, and calling this database a clean zero says more than it shows (toy 13.3, **Derived here**).
- **The paper reports two figures that do not quite agree.** Its Stouffer $z$ of 0.70 implies a hit rate of 25.88 %, while its mean effect size of 0.013 across the 30 studies implies $z=0.45$ and a rate of 25.56 %, 0.31 points apart. The gap is what one expects when studies of unequal size are combined two ways, by summing $z$ scores and by averaging per-study effect sizes, and it is small beside the difference the count makes; it is recorded because the two give different bounds, 27.93 % and 27.62 % (toy 13.3, **Derived here**).
- **Remote viewing.** Marks & Kammann (1978) found cues in the SRI transcripts that judges could use. In the 1995 review Ray Hyman concluded the effect had not been demonstrated and that its "usefulness for intelligence gathering is questionable" (Hyman 1995). The report itself concluded the programme had not produced useful intelligence, and it was closed (Mumford, Rose & Goslin 1995; see section 18).
- **Precognition.** Three exact replications of Bem's work by Ritchie, Wiseman & French (2012) found nothing. This case helped start psychology's replication reforms.
- **Transparent Psi Project.** Kekecs et al. (2023): 37,836 preregistered trials, hit rate 49.89 % against 50 % chance, 99.75 % confidence interval 49.1 to 50.7, verified against the follow-up project's own table; 2,115 people gave valid data to the main analysis; the authors conclude the data support the null. With a uniform prior on $[0.5,1]$ the toy gets a Bayes factor of about 218 for the null (toy 13.3).
- **The target pool.** Nearly every protocol here, this section's included, draws its target from a pool of four. That pool supplies almost all of the work of picking out one target from the world, so these results test a far smaller claim than the one usually made from them, and they cannot distinguish a channel of fixed capacity from a selection the size of the pool. [Section 32](#32-if-knowing-reached-past-events-and-the-distant-present-what-record-would-be-read) works that out, with what it would take to settle.

Toys 13.3 and 13.4 show why the record looks as it does. Detecting a true 32 % rate at one-sided $\alpha=0.005$ needs 465 trials for 80 % power by the usual normal approximation, 482 by exact counting (toy 41.5), and 724 for 95 %; many early studies had far fewer. And when the true rate is exactly 25 %, checking the p-value every 10 trials and stopping at the first $p<0.05$ raises the false-positive rate from 4.4 % to 18.5 %, and if only significant studies are published, the pooled published hit rate is about 39 %. Publishing all studies brings it back to 25 %.

Section 18 takes remote viewing of the past and the distant present further: why such viewing would feel like being there, six mechanisms that would make a view located and how each would show in the data, the psychic-detective and mediumship studies, how detail is scored, and a two-arm blind protocol that practitioners can run as collaborators. Section 20 reviews the wider psychology record (precognition, presentiment, intention and random generators, the Global Consciousness Project) with toys that reproduce each effect from null data, and says why the plain way to catch an influence from the future, working against it, measures nothing.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F5, except in the non-equilibrium framework | F5 if carried by Bohmian non-equilibrium (Valentini 1991); F1 if carried by entanglement; F2 for real-time contact at any distance; F6 for strength that does not fall with distance; F3 for a receiver that gains information with no transmitter (section 13, "What the hypothesis violates"). | If the effect were real, quantum mechanics (F1), relativity (F2) or field physics (F6) would need new physics; each version must say which it gives up. Current evidence requires none of them. |

### In light of the others

**What only this view says.** Treated as if true, telepathy is a channel between minds; this section states exactly what that would violate (no-signalling, relativity, the energy cost of information, field fall-off) and which frameworks could hold it only as correlation without communication (weak quantum theory, Lucadou). It sets out the first of the study's decisive multi-lab designs for information passing between people; section 62 carries the fuller one.

**What it shares.** Section 9 reads telepathy as re-association inside one mind. Section 18's mechanism M4 turns viewing the past into telepathy with a witness, and its protocol uses the same statistics. Section 20 extends the publication-bias toy to whole literatures. Pauli-Jung synchronicity (section 11) and ER=EPR (section 12) are correlations that send no message. Section 22 asks what physics would have to give up if the effect were instant at any distance, and section 62 designs the test that separates the candidate mechanisms.

**Where it conflicts.** Every physicalist section, because there is no channel; section 4 in particular, because fields fall off. Section 20's strongest preregistered test (Transparent Psi) is null. Sections 4 and 22 also supply this section's receiver arithmetic, and running it backwards against the reported effect size shows how far that argument reaches: it rules out a channel large enough to carry traffic, not an effect of the size the experiments describe.

**Added in version 1.10.0.** [Section 60](#60-remote-viewing-the-record-and-what-its-data-say-on-their-own) has the remote viewing programme in full. Princeton's effect fell from 0.75 to -0.01 as the scoring was tightened, and 18 million online tries came out at 20.1 % where luck gives 20 %. [Section 61](#61-sealed-viewing-a-version-built-to-be-tested) builds a version that can fail. Section 55 shows that a feeling of another mind moving the body can be made by suggestion alone, so the feeling is not evidence of another mind. Section 57 asks what a slow mind owes to being one, and section 59 takes the claims as this study's author sees them.

**Added in version 1.12.0.** Even a medium's true hit wouldn't say where it came from ([section 66](#66-is-there-such-a-thing-as-death)).

### Toys

<!-- TOYS 13 -->
