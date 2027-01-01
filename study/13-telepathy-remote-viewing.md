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

**Added in version 1.17.0.** The review that followed, for 2009 to 2018, weakens the general form too. Half-blank senses gave 0.119, other ways of going quiet 0.045, and ordinary waking 0.050 (Storm & Tressoldi 2020). All quieted studies together lead by 0.019, and anything from -0.061 to 0.098 would fit ([section 94](94-the-quiet-side.md#94-the-quiet-side), toy 94.5).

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
- **The target pool.** Nearly every protocol here, this section's included, draws its target from a pool of four. That pool supplies almost all of the work of picking out one target from the world, so these results test a far smaller claim than the one usually made from them, and they cannot distinguish a channel of fixed capacity from a selection the size of the pool. [Section 32](32-witnessing-past-and-present.md#32-if-knowing-reached-past-events-and-the-distant-present-what-record-would-be-read) works that out, with what it would take to settle.

Toys 13.3 and 13.4 show why the record looks as it does. Detecting a true 32 % rate at one-sided $\alpha=0.005$ needs 465 trials for 80 % power by the usual normal approximation, 482 by exact counting (toy 41.5), and 724 for 95 %; many early studies had far fewer. And when the true rate is exactly 25 %, checking the p-value every 10 trials and stopping at the first $p<0.05$ raises the false-positive rate from 4.4 % to 18.5 %, and if only significant studies are published, the pooled published hit rate is about 39 %. Publishing all studies brings it back to 25 %.

Section 18 takes remote viewing of the past and the distant present further: why such viewing would feel like being there, six mechanisms that would make a view located and how each would show in the data, the psychic-detective and mediumship studies, how detail is scored, and a two-arm blind protocol that practitioners can run as collaborators. Section 20 reviews the wider psychology record (precognition, presentiment, intention and random generators, the Global Consciousness Project) with toys that reproduce each effect from null data, and says why the plain way to catch an influence from the future, working against it, measures nothing.

### Constraint ledger

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F5, except in the non-equilibrium framework | F5 if carried by Bohmian non-equilibrium (Valentini 1991); F1 if carried by entanglement; F2 for real-time contact at any distance; F6 for strength that does not fall with distance; F3 for a receiver that gains information with no transmitter (section 13, "What the hypothesis violates"). | If the effect were real, quantum mechanics (F1), relativity (F2) or field physics (F6) would need new physics; each version must say which it gives up. Current evidence requires none of them. |

### In light of the others

**What only this view says.** Treated as if true, telepathy is a channel between minds; this section states exactly what that would violate (no-signalling, relativity, the energy cost of information, field fall-off) and which frameworks could hold it only as correlation without communication (weak quantum theory, Lucadou). It sets out the first of the study's decisive multi-lab designs for information passing between people; section 62 carries the fuller one.

**What it shares.** Section 9 reads telepathy as re-association inside one mind. Section 18's mechanism M4 turns viewing the past into telepathy with a witness, and its protocol uses the same statistics. Section 20 extends the publication-bias toy to whole literatures. Pauli-Jung synchronicity (section 11) and ER=EPR (section 12) are correlations that send no message. Section 22 asks what physics would have to give up if the effect were instant at any distance, and section 62 designs the test that separates the candidate mechanisms.

**Where it conflicts.** Every physicalist section, because there is no channel; section 4 in particular, because fields fall off. Section 20's strongest preregistered test (Transparent Psi) is null. Sections 4 and 22 also supply this section's receiver arithmetic, and running it backwards against the reported effect size shows how far that argument reaches: it rules out a channel large enough to carry traffic, not an effect of the size the experiments describe.

**Added in version 1.10.0.** [Section 60](60-remote-viewing-record.md#60-remote-viewing-the-record-and-what-its-data-say-on-their-own) has the remote viewing programme in full. Princeton's effect fell from 0.75 to -0.01 as the scoring was tightened, and 18 million online tries came out at 20.1 % where luck gives 20 %. [Section 61](61-sealed-viewing.md#61-sealed-viewing-a-version-built-to-be-tested) builds a version that can fail. Section 55 shows that a feeling of another mind moving the body can be made by suggestion alone, so the feeling is not evidence of another mind. Section 57 asks what a slow mind owes to being one, and section 59 takes the claims as this study's author sees them.

**Added in version 1.12.0.** Even a medium's true hit wouldn't say where it came from ([section 66](66-is-there-such-a-thing-as-death.md#66-is-there-such-a-thing-as-death)).

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_no_signalling.py`](../toys/13_telepathy_remote_viewing/01_no_signalling.py) | entanglement cannot carry a message (the no-signalling theorem). |
| 2 | [`02_capacity_vs_distance.py`](../toys/13_telepathy_remote_viewing/02_capacity_vs_distance.py) | what a "brain frequency" channel could carry, and how far. |
| 3 | [`03_power_and_bayes.py`](../toys/13_telepathy_remote_viewing/03_power_and_bayes.py) | how much data a 32 % versus 25 % effect needs, and what the data say. |
| 4 | [`04_optional_stopping_file_drawer.py`](../toys/13_telepathy_remote_viewing/04_optional_stopping_file_drawer.py) | how a true null can look like an effect: optional stopping and the file drawer. |
| 5 | [`05_tuning_and_decisive_test.py`](../toys/13_telepathy_remote_viewing/05_tuning_and_decisive_test.py) | taking "tuning into a frequency" literally, and designing the decisive test. |

<details>
<summary><b>Level 1: <code>01_no_signalling.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - entanglement cannot carry a message (the no-signalling theorem).
Status: [Established] (labels as in the README's label table).

Alice and Bob share polarisation-entangled photon pairs (singlet state). Alice secretly chooses a measurement
angle (0 or 45 degrees) to "send" a bit. Bob always measures at 22.5 deg.
The toy samples outcomes from quantum mechanics and shows:
  * the joint correlations violate the CHSH bound (S = 2 sqrt 2 > 2), so
    the link is genuinely non-classical;
  * Bob's own outcomes are 50/50 whatever Alice chose: the mutual
    information between Alice's choice and Bob's results is ~0.
Any telepathy that "rides on" entanglement would have to break this theorem,
i.e. quantum mechanics itself.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def sample(a, b, n, gen):
    """Outcomes (+1/-1) for polariser angles a, b (radians): P(same) = sin^2(a - b)."""
    A = gen.choice([-1, 1], size=n)
    p_same = np.sin(a - b)**2
    same = gen.random(n) < p_same
    B = np.where(same, A, -A)
    return A, B


def main(quick=False):
    gen = rng(91)
    n = 20000 if quick else 200000
    deg = np.pi / 180
    def E(a, b):
        A, B = sample(a * deg, b * deg, n, gen)
        return np.mean(A * B)
    a, a2, b, b2 = 0, 45, 22.5, 67.5
    S = abs(E(a, b) - E(a, b2) + E(a2, b) + E(a2, b2))
    print(f"CHSH S = {S:.3f} (classical limit 2, quantum 2.828)")
    bob = {}
    for choice in [0, 45]:
        _, B = sample(choice * deg, 22.5 * deg, n, gen)
        bob[choice] = np.mean(B == 1)
        print(f"Alice uses {choice:2d} deg: Bob sees +1 on {bob[choice]*100:.2f}% of trials")
    p = 0.5 * (bob[0] + bob[45])
    def h(x):
        return -x * np.log2(x) - (1 - x) * np.log2(1 - x)
    mi = h(p) - 0.5 * (h(bob[0]) + h(bob[45]))
    print(f"information Bob gets about Alice's choice: {mi:.2e} bits per pair")
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.bar(["Alice 0 deg", "Alice 45 deg"], [bob[0], bob[45]])
    ax.axhline(0.5, color="k", ls=":")
    ax.set(ylim=(0, 1), ylabel="Bob's P(+1)", title="No signalling through entanglement")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 13/01 -v`:

```text
CHSH S = 2.829 (classical limit 2, quantum 2.828)
Alice uses  0 deg: Bob sees +1 on 50.05% of trials
Alice uses 45 deg: Bob sees +1 on 50.09% of trials
information Bob gets about Alice's choice: 1.18e-07 bits per pair
```

![entanglement cannot carry a message (the no-signalling theorem)](../figures/13_telepathy_remote_viewing/01_no_signalling.png)

*Limits:* Ideal two-qubit states; shows the theorem, not a brain.

</details>

<details>
<summary><b>Level 2: <code>02_capacity_vs_distance.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - what a "brain frequency" channel could carry, and how far.
Status: [Established] (labels as in the README's label table).

Shannon-Hartley: C = B log2(1 + S/N) bits per second. The toy compares
three senders at 10 Hz bandwidth:
  * the brain's real magnetic field: a 10 nA m current dipole gives
    B(r) ~ mu0 Q / (4 pi r^2), against a quiet-environment noise floor of
    about 1 pT/sqrt(Hz) (urban noise is far higher);
  * the same with a perfect, shielded SQUID receiver (~1 fT/sqrt(Hz));
  * the hypothesised psi channel: constant signal-to-noise at any distance.
Physical fields fall with distance; capacity collapses beyond centimetres
to metres. A distance-independent channel is not a weak version of any
known field; it would be a new kind of interaction.

The second half runs the argument backwards. Instead of asking what a
field could carry, it asks what the published effect size demands: the
ganzfeld rate of 0.0178 bits per trial, one trial per half hour, turned
into a received signal power through Shannon's low-signal limit, and
then into a field at the receiving neuron. The answer is far under the
detection threshold of section 4, so the receiver bound of section 22
does not touch the published effect, while the fall-off bound still
does. Stated plainly because it corrects the reach of an argument this
study makes elsewhere.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, KB, C  # noqa: E402

MU0 = 4e-7 * np.pi

T_BODY = 310.0            # K, body temperature
R_INPUT = 1.0e8           # ohm, input resistance of a cortical pyramidal neuron
BAND_CORTEX = 100.0       # Hz, the band the 1 mV/mm threshold is quoted in
FLOOR_FIELD = 1.0         # mV/mm, measured threshold for shifting spike timing
ETA0 = 376.730313412      # ohm, the impedance of free space
P_BRAIN = 20.0            # W, the whole brain's power budget
L_EARTH = 1.2742e7        # m, the antipodal baseline
# The antipodal ceiling field, derived rather than copied, so that this toy and
# toy 22.4 read one number: the whole 20 W radiated into 4 pi r squared.
CEILING_FIELD = np.sqrt(2.0 * ETA0 * P_BRAIN / (4.0 * np.pi * L_EARTH ** 2))
GANZFELD_K = 4            # options per trial in the standard protocol
GANZFELD_H = 0.32         # hit rate reported by the meta-analyses
SESSION_S = 1800.0        # s, one trial per half-hour session

# Measured rates of human behavioural throughput, from Table 1 of Zheng &
# Meister (2025), a Neuron review of about a century of measurements. The
# individual figures are theirs, taken from the primary studies they review.
HUMAN_RATES = (
    ("binary digit memorisation", 4.9),
    ("choice reaction", 5.0),
    ("typing, English", 10.0),
    ("StarCraft, e-athlete", 10.0),
    ("blindfolded speedcubing", 11.8),
    ("listening comprehension", 13.0),
    ("speed card", 17.7),
    ("reading, English, low", 28.0),
    ("speech across 17 languages", 39.0),
    ("reading, English, high", 45.0),
    ("object recognition, high", 50.0),
)
SENSORY_RATE = 1.0e9      # bits/s, what the senses take in (same review)
TMS_FIELD = 100.0         # mV/mm, the scale of a transcranial magnetic pulse
HEAD_M = 0.2              # m, across a head
F_GAMMA_HZ = 40.0         # Hz, the carrier frequency used in section 22
C_LIGHT = 2.99792458e8    # m/s
R_ANTIPODAL = 1.27e7      # m, the antipodal range used in section 22
SEP_VISUAL = 0.04         # m, between early (BA17/18) and late (BA19/37) visual cortex
EARTH_D = 1.2742e7        # m, the Earth's diameter, as the largest aperture there is


def capacity(snr, B=10.0):
    return B * np.log2(1 + snr)


def noise_density(r=R_INPUT, temp=T_BODY):
    """Johnson-Nyquist noise in volts per root hertz across a resistance."""
    return np.sqrt(4.0 * KB * temp * r)


def bits_per_trial(k, h):
    """Information in one forced choice of k options at hit rate h."""
    return np.log2(k) + h * np.log2(h) + (1.0 - h) * np.log2((1.0 - h) / (k - 1))


def snr_for_rate(rate, band):
    """The signal-to-noise power ratio Shannon requires to carry rate in band."""
    return 2.0 ** (rate / band) - 1.0


def required_field(rate, band=BAND_CORTEX, floor=FLOOR_FIELD):
    """Field at the receiver that carries rate, as a multiple of the floor.

    Power goes as the square of the field, so the field ratio is the square
    root of the power ratio.
    """
    return floor * np.sqrt(snr_for_rate(rate, band))


def band_independence():
    """Print the absolute power the rate needs, computed in four bands.

    Shannon's low-signal limit is S = C N0 ln2, with N0 the noise power in
    one hertz. The power therefore depends on the bit rate alone, so no
    choice of bandwidth makes the bound easier or harder. Worth showing
    rather than asserting, because the 100 Hz figure below looks arbitrary
    until you see that it is not.
    """
    rate = bits_per_trial(GANZFELD_K, GANZFELD_H) / SESSION_S
    print("  required signal power, measured against the noise in one hertz:")
    vals = []
    for band in (1.0, 10.0, 100.0, 1000.0):
        p = snr_for_rate(rate, band) * band
        vals.append(p)
        print(f"    in a {band:6.0f} Hz band: {p:.4e}")
    spread = max(vals) / min(vals)
    assert spread < 1.00001, spread
    print(f"    the four agree to {(spread - 1.0) * 1e6:.1f} parts per million, as they must")


def published_effect_block():
    """What the published effect size demands of a receiver."""
    i_trial = bits_per_trial(GANZFELD_K, GANZFELD_H)
    rate = i_trial / SESSION_S
    e_n = noise_density()
    print("\nRunning it backwards: what does the published effect actually demand?")
    print(f"  one neuron's thermal noise: {e_n * 1e6:.3f} uV per root Hz, "
          f"{e_n * np.sqrt(BAND_CORTEX) * 1e6:.1f} uV in {BAND_CORTEX:.0f} Hz")
    print(f"  ganzfeld: {i_trial:.4f} bits per trial, one trial per {SESSION_S / 60:.0f} min")
    print(f"  that is {rate:.3e} bits per second, or one bit every {1.0 / rate / 3600:.1f} hours")
    band_independence()
    need = required_field(rate)
    print(f"  so the field at the neuron need only be {need:.3e} mV/mm,")
    print(f"  which is {FLOOR_FIELD / need:.0f} times BELOW the measured {FLOOR_FIELD:.0f} mV/mm threshold")
    print("  the detection bound therefore does not touch the published effect")
    print(f"  but it is still {need / CEILING_FIELD:.2f} times ABOVE the antipodal ceiling "
          f"of {CEILING_FIELD:.3e} mV/mm,")
    print("  so the fall-off bound bites even at this rate")
    assert need < FLOOR_FIELD
    assert need > CEILING_FIELD
    return rate


def threshold_rate_block(rate):
    """The rate at which the detection floor starts to bite, and who reaches it."""
    print("\nWhat rate would the detection floor actually bite at?")
    print("  the floor is reached at a signal-to-noise ratio of 1, which by Shannon")
    print(f"  means {BAND_CORTEX:.0f} bits per second in a {BAND_CORTEX:.0f} Hz band")
    print(f"  the ganzfeld sits {BAND_CORTEX / rate:.2e} times under that")
    trials = BAND_CORTEX / bits_per_trial(GANZFELD_K, GANZFELD_H)
    print(f"  the same protocol would have to run {trials:.0f} trials per second to reach it")
    print("\n  protocols, from the published one to ones nobody claims:")
    print(f"  {'options':>8} {'hit rate':>9} {'per trial':>10} {'bits/s':>11} {'field needed':>13} {'under floor':>12}")
    worst = 0.0
    for k, h, per, note in ((4, 0.32, 1800.0, "published ganzfeld"),
                            (4, 0.32, 1.0, "same hit rate, one per second"),
                            (64, 0.10, 60.0, "big pool, modest hit rate"),
                            (4, 0.50, 1.0, "half right, one per second"),
                            (2, 0.90, 1.0, "near-perfect binary"),
                            (64, 0.50, 1.0, "nobody has claimed this")):
        r = bits_per_trial(k, h) / per
        f = required_field(r)
        worst = max(worst, f)
        print(f"  {k:>8d} {h:>9.2f} {per:>9.0f}s {r:>11.3e} {f:>13.3e} {FLOOR_FIELD / f:>11.1f}x  {note}")
    assert worst < FLOOR_FIELD, worst
    print("  not one of them reaches the floor, so no detection bound has ever")
    print("  been the thing standing in the way of a claimed effect")


def neuron_capacity(field, band=BAND_CORTEX, floor=FLOOR_FIELD):
    """Bits per second a field of this strength can carry through one band."""
    return band * np.log2(1.0 + (field / floor) ** 2)


def experience_rate_block():
    """What rate telepathy would need to be the thing people mean by it.

    The experiments measure a forced choice. What people describe is a shared
    thought, sentence or image. Human throughput for those is measured, and
    the two differ by about a factor of a million, which decides whether the
    detection bound applies.
    """
    print("\nWhat would it take to share a thought rather than a forced choice?")
    lo = min(r for _, r in HUMAN_RATES)
    hi = max(r for _, r in HUMAN_RATES)
    print(f"  measured human throughput runs {lo:.1f} to {hi:.0f} bits per second across "
          f"{len(HUMAN_RATES)} tasks")
    print(f"  {'task':30} {'bits/s':>8} {'field needed':>13} {'under floor':>12} {'over ceiling':>13}")
    for name, rate in HUMAN_RATES:
        f = required_field(rate)
        print(f"  {name:30} {rate:8.1f} {f:13.4f} {FLOOR_FIELD / f:11.1f}x {f / CEILING_FIELD:12.2e}x")
    mid = required_field(10.0)
    print("  so at the typing and StarCraft rate of 10 bits per second the field is")
    print(f"  {mid:.3f} mV/mm, only {FLOOR_FIELD / mid:.1f} times under the detection threshold")
    print("  the detection bound therefore comes close to biting on what people mean by")
    print("  telepathy, and nowhere near what the experiments measure, a million times slower")
    assert required_field(hi) < FLOOR_FIELD
    assert FLOOR_FIELD / mid < 10.0
    return mid


def parallel_channel_block():
    """Why sharing raw experience fails on structure rather than on power."""
    print("\nAnd to share experience as it feels, rather than its reportable content?")
    log10_snr = (SENSORY_RATE / BAND_CORTEX) * np.log10(2.0)
    print(f"  the senses take in about {SENSORY_RATE:.0e} bits per second")
    print(f"  through one {BAND_CORTEX:.0f} Hz band that asks for a signal-to-noise ratio of")
    print(f"  10^{log10_snr:,.0f}, which is not a number anything physical has")
    cap = neuron_capacity(TMS_FIELD)
    print(f"  driving a neuron at {TMS_FIELD:.0f} mV/mm, the scale of a magnetic stimulation")
    print(f"  pulse, buys only {cap:.0f} bits per second, because capacity grows as the")
    print("  logarithm of power and only linearly with bandwidth")
    print(f"  so it would take {SENSORY_RATE / cap:.2e} neurons addressed independently")
    wavelength = C_LIGHT / F_GAMMA_HZ
    turn = 2.0 * np.pi * HEAD_M / wavelength
    print(f"  but at {F_GAMMA_HZ:.0f} Hz the wavelength is {wavelength:.2e} m, so across a "
          f"{HEAD_M:.1f} m head")
    print(f"  the phase turns by {turn:.2e} radians: the field is uniform to one part in "
          f"{1.0 / turn:.1e}")
    print("  a distant field is one channel, not a million, however much power it carries,")
    print("  so this reading fails on structure and not on strength")
    assert turn < 1e-5
    assert SENSORY_RATE / cap > 1e5


def reading_levels_block(rate_field):
    """What each of the three levels of reading a mind would demand of the physics.

    Level 1 is reading what the person believes, which is the everyday claim
    already priced above.  Level 2 is reading the processing underneath the
    belief, which is where a self-deception would show, and it needs something
    the rate calculation never asks for: telling two places inside the sender's
    head apart.  Level 3 is knowing whether the belief is true, which is not a
    demand on a reader of brains at all.
    """
    print("\nThree levels of reading a mind, and what each asks of the physics")
    print(f"  level 1, what the person believes: {rate_field:.3f} mV/mm at 10 bits a second,")
    print("          which is the everyday claim priced above; it catches a lie, because")
    print("          a liar's belief and statement differ, and misses a self-deception,")
    print("          because there the belief is what the person holds")
    wavelength = C_LIGHT / F_GAMMA_HZ
    theta = SEP_VISUAL / R_ANTIPODAL
    aperture = 1.22 * wavelength / theta
    earth_theta = 1.22 * wavelength / EARTH_D
    earth_spot = earth_theta * R_ANTIPODAL
    print("  level 2, the processing under the belief: a true and a false memory differ")
    print(f"          in early visual cortex, about {SEP_VISUAL * 100:.0f} cm from the late areas, so a")
    print("          reader has to tell two places in one head apart, not just hear it")
    print(f"          at {R_ANTIPODAL:.2e} m that separation subtends {theta:.2e} rad, and at "
          f"{F_GAMMA_HZ:.0f} Hz")
    print(f"          the wavelength is {wavelength:.2e} m, so the aperture needed is "
          f"{aperture:.2e} m")
    print(f"          = {aperture / 1.496e11:,.0f} times the Earth-Sun distance, "
          f"{aperture / 9.4607e15:.2f} light years")
    print(f"          an aperture the size of the Earth resolves {earth_spot / 1e3:,.0f} km there,")
    print(f"          {earth_spot / SEP_VISUAL:.2e} times coarser than the separation it must resolve")
    print("  level 3, whether the belief is true: two brains in the same state, one in a")
    print("          world that makes the belief true and one in a world that makes it")
    print("          false, are the same brain, so no reading of tissue at any resolution")
    print("          separates them. What a reader can find is disagreement between two")
    print("          records in the same head, which is not the same as falsity")
    assert aperture > 1e15
    assert earth_spot / SEP_VISUAL > 1e8
    return aperture


# "Basically fully accurate" is a stronger claim than a high hit rate, and nothing in this
# study had priced it. Accuracy is a statement about the per-symbol error rate, speed is a
# statement about the rate, and the two together fix what the channel has to be.
SENTENCE_BITS = 61.0            # "It is not your time", section 39's figure
RANK_CHOICES = 4                # what the record's protocols actually score


def error_for_intact(bits=SENTENCE_BITS, intact=0.99):
    """The per-bit error rate a message of this length can tolerate."""
    return 1.0 - intact ** (1.0 / bits)


def binary_entropy(p):
    """Shannon entropy of a biased bit."""
    if p <= 0.0 or p >= 1.0:
        return 0.0
    return -p * np.log2(p) - (1.0 - p) * np.log2(1.0 - p)


def error_for_capacity(per_bit_capacity):
    """The per-bit error of a binary symmetric channel with this capacity."""
    lo, hi = 0.0, 0.5
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if 1.0 - binary_entropy(mid) > per_bit_capacity:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def accuracy_and_speed_block(rate=0.0178):
    """What accuracy and speed together demand, and what the record can measure."""
    print("\nwhat 'basically fully accurate' and 'realtime' demand together")
    trials = SENTENCE_BITS / rate
    print(f"    At the measured {rate} bits a trial, a {SENTENCE_BITS:.0f}-bit sentence takes"
          f" {trials:,.0f} trials,")
    hours = trials * 0.5
    print(f"    which at one trial per half-hour session is {hours:,.0f} hours, or"
          f" {hours / 24:.0f} days, for one sentence.")
    for latency, label in ((1.0, "one second"), (10.0, "ten seconds"), (60.0, "one minute")):
        print(f"    Delivering it within {label:12s} asks"
              f" {SENTENCE_BITS / latency:7.2f} bits a second.")
    want = error_for_intact()
    print(f"    Accuracy is a separate demand, and a harder one. For that sentence to arrive")
    print(f"    intact 99 times in 100, the per-symbol error rate has to stay below"
          f" {want:.3e},")
    print(f"    which is one error in {1.0 / want:,.0f} symbols.")
    ceiling = np.log2(RANK_CHOICES)
    implied = error_for_capacity(rate / ceiling)
    print(f"    Read as a binary channel, the measured rate is {rate / ceiling * 100:.2f} per"
          f" cent of a {ceiling:.0f}-bit ceiling,")
    print(f"    an error rate of {implied:.4f}, which is {implied / want:,.0f} times what the"
          f" claim needs.")
    print("    But that last comparison is the one to distrust, and saying so is the point of")
    print("    this block. A protocol that ranks targets reports whether the right one won,")
    print(f"    never how many symbols were right, so it caps at {ceiling:.0f} bits a trial"
          f" however much")
    print("    the receiver said and measures no per-symbol error rate at all. The record")
    print(f"    therefore cannot tell a {ceiling:.0f}-bit channel from a"
          f" {SENTENCE_BITS:.0f}-bit one, a span of"
          f" {SENTENCE_BITS / ceiling:.1f},")
    print("    a hit rate of 100 per cent is what full accuracy would score, and 32 is what is")
    print("    reported, so the record counts against accuracy on demand and leaves open only")
    print("    a channel that is rarely open or detail the scoring threw away.")
    print("    What would settle it is a large answer space rather than more trials. Naming")
    for bits in (20.0, 40.0, SENTENCE_BITS):
        print(f"      a {bits:4.0f}-bit target once is one chance in {2.0 ** bits:,.0f},"
              f" worth {bits / ceiling:4.1f} four-choice trials in a row")
    return trials, want, implied, implied / want


# Taking the strong claim as given rather than questioning it: if the channel is fully
# accurate, real-time and distance independent, what does it have to be, and what does that
# exclude? This is the author's own framing, and the exclusions are the useful output.
THOUGHT_RATE = 10.0             # bits a second, the conscious throughput figure section 13 cites
EARTH_DIAMETER = 12.742e6       # m
CLAIMED_LEAD = 0.550            # s, the pre-formation lead the record reports


def reach_for_lead(lead=CLAIMED_LEAD):
    """How far a light-speed carrier reaches in the claimed pre-formation lead."""
    return lead * C


def what_it_rules_out_block():
    """Take the strong claim as true and list what it excludes, with the figure for each."""
    light_ms = EARTH_DIAMETER / C * 1e3
    reach = reach_for_lead()
    print("\ntaking the claim as given: the channel it specifies")
    print(f"    rate            at least {THOUGHT_RATE:.0f} bits a second, to keep pace with a"
          f" thought")
    print(f"    accuracy        per-symbol error below {error_for_intact():.3e}")
    print(f"    distance        no fall-off, no effect of shielding")
    print(f"    latency         under {light_ms:.1f} ms across the Earth, the light time, or it"
          f" is not instant")
    print("\n  what that rules out, and why")
    print(f"    Any light-speed carrier, for the pre-formation version. A {CLAIMED_LEAD * 1e3:.0f}"
          f" ms lead")
    print(f"    corresponds to {reach / 1e3:,.0f} km of reach, {reach / EARTH_DIAMETER:.1f} times"
          f" the Earth's diameter,")
    print("    so every observer agrees that the receiving came first, and nothing sent when")
    print("    the thought forms can do that at light speed. Light speed is excluded by the")
    print("    claim's own wording, not by any measurement.")
    print(f"    The brain's own electromagnetic field, which meets the thermal noise floor at")
    print(f"    0.74 m for the alpha rhythm, so distance independence excludes it outright.")
    print(f"    A compact extra dimension as a shortcut, whose first travelling mode at the")
    print(f"    30 um bound is {1.590e12 / 40.0:.3e} times a 40 Hz rhythm.")
    print("    Entanglement by itself, which the no-signalling theorem forbids from carrying")
    print("    a message, whatever the correlation.")
    print("    And every theory that makes experience identical to local brain activity, as")
    print("    an account of shared experience rather than of an input: such a theory can")
    print("    host a channel delivering content to a brain, and cannot host two people")
    print("    sharing one experience, which is a distinction worth keeping separate.")
    print("\n  what survives, and what each then owes")
    print("    A preferred frame, bounded below at 1e4 c, owing a sidereal signature whose")
    print("    hour the literature does not agree on.")
    print("    Non-equilibrium hidden variables, owing 0.14 to 9.3 per cent off equilibrium in")
    print("    brain matter, which the same elements would show in any laboratory.")
    print("    Retrocausal formulations, which owe nothing and predict nothing new.")
    print("\n  the gap the assumption creates, which is now the main thing to explain")
    print("    A perfect channel against a 32 per cent hit rate on four choices is a factor")
    print("    the claim has to account for, and there are four accounts, each testable:")
    for duty, label in ((0.1, "a tenth"), (0.01, "a hundredth"), (0.001, "a thousandth")):
        print(f"      openings {label:14s} of the time cost {1.0 / np.sqrt(duty):4.1f} times the"
              f" sensitivity")
    print("    the scoring rule discards content, which the block above prices;")
    print("    the receiver's state gates it, which selection results support;")
    print("    and decoding fails late, which the analytical-overlay reports describe.")
    return light_ms, reach, reach / EARTH_DIAMETER



# The author's own nearest experience: two people at a carnival who look at
# each other and both know they want ice cream, sometimes with a slight nod.
# What a channel has to carry there is not the size of the choice but the
# part of it the shared scene does not already fix.
CARNIVAL = (
    (2, "ice cream or not"),
    (4, "one of four stalls in view"),
    (8, "one of eight things to do here"),
    (30, "anything at a carnival"),
)
BRAINNET_ACCURACY = 0.8125  # 13 of 16, the measured brain-to-brain link


def bits_per_decision(accuracy):
    """Information a binary decision carries at this accuracy."""
    p = accuracy
    return 1.0 - (-p * np.log2(p) - (1 - p) * np.log2(1 - p))


def shared_context_block(rate=0.0178, sentence_bits=61.0):
    """How much of a shared exchange a channel never has to carry."""
    print()
    print("what shared context carries, from the author's nearest experience")
    print(f"    a short sentence costs {sentence_bits:.0f} bits to send cold")
    for n, what in CARNIVAL:
        size = np.log2(n)
        print(f"    choosing among {n:>3} candidates both can see ({what}): {size:.2f} bits")
    print("    the choice is the same size whether context is shared or not, so context does")
    print("    not shrink it: what it does is supply it from the scene instead of the channel")
    residual = 0.05
    for n, _ in CARNIVAL[:3]:
        size = np.log2(n)
        print(f"        with the scene fixing all but {residual:.0%} of a {n}-way choice, a "
              f"channel carries {size * residual:.3f} bits, {1 / residual:.0f} times less")
    link = bits_per_decision(BRAINNET_ACCURACY)
    print(f"    a measured brain-to-brain link carries {link:.3f} bits a decision, so it covers")
    print(f"        a 4-way choice in {np.log2(4) / link:.1f} decisions and a residual nudge in one")
    flat = np.log2(4)
    print("    a laboratory trial is the opposite case: its target is independent of everything")
    print(f"        the receiver can see, so the whole {flat:.2f} bits must cross, which at the")
    print(f"        record's measured {rate:.4f} bits a trial is {flat / rate:,.0f} trials per choice")
    print("    so an exchange can feel complete while carrying almost nothing, and exactly where")
    print("    that happens there is nothing for a channel to do")
    return link


def main(quick=False):
    r = np.logspace(-2, 7, 300)                     # 1 cm to 10,000 km
    Q = 10e-9                                       # A m, typical evoked current dipole
    Bfield = MU0 * Q / (4 * np.pi * r**2)
    bw = 10.0
    cases = {
        "brain field, quiet room (1 pT/rtHz)": 1e-12,
        "brain field, shielded SQUID (1 fT/rtHz)": 1e-15,
    }
    fig, ax = plt.subplots(figsize=(7, 4))
    for name, nd in cases.items():
        snr = (Bfield / (nd * np.sqrt(bw)))**2
        C = capacity(snr, bw)
        r_1bit = r[np.argmax(C < 1.0)]
        print(f"{name}: C at 5 cm = {capacity((MU0*Q/(4*np.pi*0.05**2)/(nd*np.sqrt(bw)))**2, bw):.2f} bit/s; "
              f"falls below 1 bit/s beyond {r_1bit*100:.1f} cm")
        ax.loglog(r, np.maximum(C, 1e-12), label=name)
    psi = capacity(np.full_like(r, 0.05), bw)
    print(f"hypothetical distance-independent channel with SNR 0.05: {psi[0]:.2f} bit/s at every distance")
    ax.loglog(r, psi, "k--", label="hypothesised psi channel")
    ax.set(xlabel="distance (m)", ylabel="capacity (bit/s)", ylim=(1e-8, 1e3), title="Channel capacity versus distance")
    ax.legend(fontsize=7)
    rate = published_effect_block()
    threshold_rate_block(rate)
    experience_rate_block()
    parallel_channel_block()
    reading_levels_block(required_field(10.0))
    trials, want, implied, factor = accuracy_and_speed_block()
    light_ms, reach, spans = what_it_rules_out_block()
    link = shared_context_block()
    print()
    print(f"[figure] a 61-bit sentence takes {trials:,.0f} trials at the measured 0.0178 bits a trial, and arriving")
    print(f"         intact 99 times in 100 needs a per-symbol error below {want:.3e}, which a rank-scored protocol cannot measure")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 13/02 -v`:

```text
brain field, quiet room (1 pT/rtHz): C at 5 cm = 0.23 bit/s; falls below 1 bit/s beyond 3.5 cm
brain field, shielded SQUID (1 fT/rtHz): C at 5 cm = 139.66 bit/s; falls below 1 bit/s beyond 111.4 cm
hypothetical distance-independent channel with SNR 0.05: 0.70 bit/s at every distance

Running it backwards: what does the published effect actually demand?
  one neuron's thermal noise: 1.308 uV per root Hz, 13.1 uV in 100 Hz
  ganzfeld: 0.0178 bits per trial, one trial per 30 min
  that is 9.913e-06 bits per second, or one bit every 28.0 hours
  required signal power, measured against the noise in one hertz:
    in a      1 Hz band: 6.8714e-06
    in a     10 Hz band: 6.8714e-06
    in a    100 Hz band: 6.8714e-06
    in a   1000 Hz band: 6.8714e-06
    the four agree to 3.4 parts per million, as they must
  so the field at the neuron need only be 2.621e-04 mV/mm,
  which is 3815 times BELOW the measured 1 mV/mm threshold
  the detection bound therefore does not touch the published effect
  but it is still 96.45 times ABOVE the antipodal ceiling of 2.718e-06 mV/mm,
  so the fall-off bound bites even at this rate

What rate would the detection floor actually bite at?
  the floor is reached at a signal-to-noise ratio of 1, which by Shannon
  means 100 bits per second in a 100 Hz band
  the ganzfeld sits 1.01e+07 times under that
  the same protocol would have to run 5604 trials per second to reach it

  protocols, from the published one to ones nobody claims:
   options  hit rate  per trial      bits/s  field needed  under floor
         4      0.32      1800s   9.913e-06     2.621e-04      3814.8x  published ganzfeld
         4      0.32         1s   1.784e-02     1.112e-02        89.9x  same hit rate, one per second
        64      0.10        60s   2.524e-03     4.183e-03       239.1x  big pool, modest hit rate
         4      0.50         1s   2.075e-01     3.794e-02        26.4x  half right, one per second
         2      0.90         1s   5.310e-01     6.072e-02        16.5x  near-perfect binary
        64      0.50         1s   2.011e+00     1.185e-01         8.4x  nobody has claimed this
  not one of them reaches the floor, so no detection bound has ever
  been the thing standing in the way of a claimed effect

What would it take to share a thought rather than a forced choice?
  measured human throughput runs 4.9 to 50 bits per second across 11 tasks
  task                             bits/s  field needed  under floor  over ceiling
  binary digit memorisation           4.9        0.1859         5.4x     6.84e+04x
  choice reaction                     5.0        0.1878         5.3x     6.91e+04x
  typing, English                    10.0        0.2679         3.7x     9.86e+04x
  StarCraft, e-athlete               10.0        0.2679         3.7x     9.86e+04x
  blindfolded speedcubing            11.8        0.2919         3.4x     1.07e+05x
  listening comprehension            13.0        0.3071         3.3x     1.13e+05x
  speed card                         17.7        0.3613         2.8x     1.33e+05x
  reading, English, low              28.0        0.4628         2.2x     1.70e+05x
  speech across 17 languages         39.0        0.5571         1.8x     2.05e+05x
  reading, English, high             45.0        0.6050         1.7x     2.23e+05x
  object recognition, high           50.0        0.6436         1.6x     2.37e+05x
  so at the typing and StarCraft rate of 10 bits per second the field is
  0.268 mV/mm, only 3.7 times under the detection threshold
  the detection bound therefore comes close to biting on what people mean by
  telepathy, and nowhere near what the experiments measure, a million times slower

And to share experience as it feels, rather than its reportable content?
  the senses take in about 1e+09 bits per second
  through one 100 Hz band that asks for a signal-to-noise ratio of
  10^3,010,300, which is not a number anything physical has
  driving a neuron at 100 mV/mm, the scale of a magnetic stimulation
  pulse, buys only 1329 bits per second, because capacity grows as the
  logarithm of power and only linearly with bandwidth
  so it would take 7.53e+05 neurons addressed independently
  but at 40 Hz the wavelength is 7.49e+06 m, so across a 0.2 m head
  the phase turns by 1.68e-07 radians: the field is uniform to one part in 6.0e+06
  a distant field is one channel, not a million, however much power it carries,
  so this reading fails on structure and not on strength

Three levels of reading a mind, and what each asks of the physics
  level 1, what the person believes: 0.268 mV/mm at 10 bits a second,
          which is the everyday claim priced above; it catches a lie, because
          a liar's belief and statement differ, and misses a self-deception,
          because there the belief is what the person holds
  level 2, the processing under the belief: a true and a false memory differ
          in early visual cortex, about 4 cm from the late areas, so a
          reader has to tell two places in one head apart, not just hear it
          at 1.27e+07 m that separation subtends 3.15e-09 rad, and at 40 Hz
          the wavelength is 7.49e+06 m, so the aperture needed is 2.90e+15 m
          = 19,406 times the Earth-Sun distance, 0.31 light years
          an aperture the size of the Earth resolves 9,114 km there,
          2.28e+08 times coarser than the separation it must resolve
  level 3, whether the belief is true: two brains in the same state, one in a
          world that makes the belief true and one in a world that makes it
          false, are the same brain, so no reading of tissue at any resolution
          separates them. What a reader can find is disagreement between two
          records in the same head, which is not the same as falsity

what 'basically fully accurate' and 'realtime' demand together
    At the measured 0.0178 bits a trial, a 61-bit sentence takes 3,427 trials,
    which at one trial per half-hour session is 1,713 hours, or 71 days, for one sentence.
    Delivering it within one second   asks   61.00 bits a second.
    Delivering it within ten seconds  asks    6.10 bits a second.
    Delivering it within one minute   asks    1.02 bits a second.
    Accuracy is a separate demand, and a harder one. For that sentence to arrive
    intact 99 times in 100, the per-symbol error rate has to stay below 1.647e-04,
    which is one error in 6,070 symbols.
    Read as a binary channel, the measured rate is 0.89 per cent of a 2-bit ceiling,
    an error rate of 0.4445, which is 2,698 times what the claim needs.
    But that last comparison is the one to distrust, and saying so is the point of
    this block. A protocol that ranks targets reports whether the right one won,
    never how many symbols were right, so it caps at 2 bits a trial however much
    the receiver said and measures no per-symbol error rate at all. The record
    therefore cannot tell a 2-bit channel from a 61-bit one, a span of 30.5,
    a hit rate of 100 per cent is what full accuracy would score, and 32 is what is
    reported, so the record counts against accuracy on demand and leaves open only
    a channel that is rarely open or detail the scoring threw away.
    What would settle it is a large answer space rather than more trials. Naming
      a   20-bit target once is one chance in 1,048,576, worth 10.0 four-choice trials in a row
      a   40-bit target once is one chance in 1,099,511,627,776, worth 20.0 four-choice trials in a row
      a   61-bit target once is one chance in 2,305,843,009,213,693,952, worth 30.5 four-choice trials in a row

taking the claim as given: the channel it specifies
    rate            at least 10 bits a second, to keep pace with a thought
    accuracy        per-symbol error below 1.647e-04
    distance        no fall-off, no effect of shielding
    latency         under 42.5 ms across the Earth, the light time, or it is not instant

  what that rules out, and why
    Any light-speed carrier, for the pre-formation version. A 550 ms lead
    corresponds to 164,886 km of reach, 12.9 times the Earth's diameter,
    so every observer agrees that the receiving came first, and nothing sent when
    the thought forms can do that at light speed. Light speed is excluded by the
    claim's own wording, not by any measurement.
    The brain's own electromagnetic field, which meets the thermal noise floor at
    0.74 m for the alpha rhythm, so distance independence excludes it outright.
    A compact extra dimension as a shortcut, whose first travelling mode at the
    30 um bound is 3.975e+10 times a 40 Hz rhythm.
    Entanglement by itself, which the no-signalling theorem forbids from carrying
    a message, whatever the correlation.
    And every theory that makes experience identical to local brain activity, as
    an account of shared experience rather than of an input: such a theory can
    host a channel delivering content to a brain, and cannot host two people
    sharing one experience, which is a distinction worth keeping separate.

  what survives, and what each then owes
    A preferred frame, bounded below at 1e4 c, owing a sidereal signature whose
    hour the literature does not agree on.
    Non-equilibrium hidden variables, owing 0.14 to 9.3 per cent off equilibrium in
    brain matter, which the same elements would show in any laboratory.
    Retrocausal formulations, which owe nothing and predict nothing new.

  the gap the assumption creates, which is now the main thing to explain
    A perfect channel against a 32 per cent hit rate on four choices is a factor
    the claim has to account for, and there are four accounts, each testable:
      openings a tenth        of the time cost  3.2 times the sensitivity
      openings a hundredth    of the time cost 10.0 times the sensitivity
      openings a thousandth   of the time cost 31.6 times the sensitivity
    the scoring rule discards content, which the block above prices;
    the receiver's state gates it, which selection results support;
    and decoding fails late, which the analytical-overlay reports describe.

what shared context carries, from the author's nearest experience
    a short sentence costs 61 bits to send cold
    choosing among   2 candidates both can see (ice cream or not): 1.00 bits
    choosing among   4 candidates both can see (one of four stalls in view): 2.00 bits
    choosing among   8 candidates both can see (one of eight things to do here): 3.00 bits
    choosing among  30 candidates both can see (anything at a carnival): 4.91 bits
    the choice is the same size whether context is shared or not, so context does
    not shrink it: what it does is supply it from the scene instead of the channel
        with the scene fixing all but 5% of a 2-way choice, a channel carries 0.050 bits, 20 times less
        with the scene fixing all but 5% of a 4-way choice, a channel carries 0.100 bits, 20 times less
        with the scene fixing all but 5% of a 8-way choice, a channel carries 0.150 bits, 20 times less
    a measured brain-to-brain link carries 0.304 bits a decision, so it covers
        a 4-way choice in 6.6 decisions and a residual nudge in one
    a laboratory trial is the opposite case: its target is independent of everything
        the receiver can see, so the whole 2.00 bits must cross, which at the
        record's measured 0.0178 bits a trial is 112 trials per choice
    so an exchange can feel complete while carrying almost nothing, and exactly where
    that happens there is nothing for a channel to do

[figure] a 61-bit sentence takes 3,427 trials at the measured 0.0178 bits a trial, and arriving
         intact 99 times in 100 needs a per-symbol error below 1.647e-04, which a rank-scored protocol cannot measure
```

![what a "brain frequency" channel could carry, and how far](../figures/13_telepathy_remote_viewing/02_capacity_vs_distance.png)

*Limits:* Shannon capacity with assumed signal and noise levels; no real brain emission data. The required-field half inherits section 4's receiver model, a single input resistance and band, and treats one ganzfeld trial per half-hour session as the published protocol's rate. The human throughput rates are quoted from one review's table, not from the primary studies, and the uniformity argument assumes a propagating wave at 40 Hz rather than a near-field or non-electromagnetic carrier. The three-level block treats the early-to-late visual separation as 4 cm and applies Rayleigh's criterion to a single receiving aperture, which is the most favourable case for the reader; the true-versus-false signature it rests on is a group difference in a shape task, not a single-trial truth meter.

</details>

<details>
<summary><b>Level 3: <code>03_power_and_bayes.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - how much data a 32 % versus 25 % effect needs, and what the data say.
Status: [Established] (labels as in the README's label table).

Four-choice ganzfeld trials have a 25 % chance hit rate. Meta-analyses
report about 32 % (e.g. Storm, Tressoldi & Di Risio 2010). The toy computes:
  * trials needed for 80 % and 95 % power at one-sided alpha = 0.005;
  * the Bayes factor BF10 for k hits in n trials with a uniform prior on
    the hit rate over [0.25, 1] (H1) versus exactly 0.25 (H0);
  * BF01 for the Transparent Psi Project's 37,836 two-choice trials at
    49.89 % (Kekecs et al. 2023), using a uniform prior on [0.5, 1].
Large real datasets settle questions that small ones cannot.

DERIVED HERE (what the best-known ganzfeld null excludes):
  Milton & Wiseman (1999) analysed 30 studies, 1,198 trials, and reported
  Stouffer z = 0.70 (p = .24, one-tailed) with a mean effect size of 0.013.
  They gave no confidence interval and no power calculation, so the paper
  says what was not found and not what is ruled out. Both are computable:
  * the two figures imply slightly different hit rates, 25.88 % from the
    Stouffer z and 25.56 % from the mean effect size, 0.31 points apart;
  * the one-sided 95 % upper bound on the true rate is 27.93 %, so any
    rate above about 28 % is excluded;
  * against the 32 % the positive meta-analyses report, 1,198 trials carry
    99.99 % power, so this null does refute the claimed effect;
  * but the smallest rate it could catch with 80 % power is 28.15 %, three
    points above chance, and reaching 80 % power against 28 % needs 1,321
    trials. A real effect of three points or less would have been missed;
  * the hits themselves, 327 of the 1,198 (Utts, reported in Tressoldi & Storm
    2024), give 27.30 % and not 25.88 %, because a Stouffer z counts a small
    study as heavily as a large one. Counted that way the result is just above
    chance (exact p = 0.037) and the upper bound rises to 29.49 %. The 32 % is
    refuted on either reading; a rate between 25 and 29 % is not.
"""
import os
import sys
from math import lgamma

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def log_binom_pmf(k, n, p):
    return lgamma(n + 1) - lgamma(k + 1) - lgamma(n - k + 1) + k * np.log(p) + (n - k) * np.log(1 - p)


def bf10(k, n, p0, grid=4000):
    ps = np.linspace(p0, 1 - 1e-9, grid)[1:]
    logl = np.array([log_binom_pmf(k, n, p) for p in ps])
    m = logl.max()
    marg = m + np.log(np.mean(np.exp(logl - m)))
    return np.exp(marg - log_binom_pmf(k, n, p0))


def z_for_alpha(alpha):
    """One-sided normal critical value, by bisection on erf so no scipy is needed."""
    from math import erf

    lo, hi = 0.0, 10.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if 0.5 * (1 - erf(mid / np.sqrt(2))) > alpha:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def power(n, p1, p0=0.25, alpha=0.005):
    """Power of a one-sided test of p0 against a true rate p1, normal approximation.

    Before this round alpha was accepted and ignored: the critical value was
    fixed at 2.5758, the value for alpha = 0.005, so every call reported the
    power of a 0.005 test whatever alpha said. It now follows alpha, and the
    default reproduces the earlier numbers exactly.
    """
    z_a = z_for_alpha(alpha)
    se0 = np.sqrt(p0 * (1 - p0) / n)
    crit = p0 + z_a * se0
    se1 = np.sqrt(p1 * (1 - p1) / n)
    from math import erf
    return 0.5 * (1 - erf((crit - p1) / (se1 * np.sqrt(2))))


Z_POWER = {0.8: 0.841621, 0.95: 1.644854}

# Milton & Wiseman (1999), as published.
MW_STUDIES = 30
MW_TRIALS = 1198
MW_STOUFFER_Z = 0.70
MW_HITS = 327            # the count behind the paper, given by Tressoldi & Storm (2024)
MW_MEAN_ES = 0.013
CHANCE_4 = 0.25
CLAIMED_RATE = 0.32


def closed_form(p1, p0, z_a, z_b):
    """The one-sample proportion formula, as the standard texts write it.

    Section 32's toy 5 uses this same form, so the two sections must agree.
    """
    num = z_a * np.sqrt(p0 * (1 - p0)) + z_b * np.sqrt(p1 * (1 - p1))
    return num ** 2 / (p1 - p0) ** 2


def rate_bound(z_obs, n, p0=CHANCE_4, z_crit=Z_POWER[0.95]):
    """Observed rate and a one-sided upper bound on the true rate, from a z score."""
    se0 = np.sqrt(p0 * (1 - p0) / n)
    return p0 + z_obs * se0, p0 + (z_obs + z_crit) * se0


def binom_cdf(k, n, p):
    """P(X <= k) for a binomial count."""
    return float(sum(np.exp(log_binom_pmf(i, n, p)) for i in range(k + 1)))


def count_bound(hits=None, n=None, p0=CHANCE_4):
    """Hit rate, exact one-tailed p against chance and exact 95 % upper bound, from the count."""
    hits = MW_HITS if hits is None else hits
    n = MW_TRIALS if n is None else n
    lo, hi = hits / n, 0.6
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if binom_cdf(hits, n, mid) > 0.05:
            lo = mid
        else:
            hi = mid
    return hits / n, 1.0 - binom_cdf(hits - 1, n, p0), 0.5 * (lo + hi)


def smallest_detectable(n, p0=CHANCE_4, alpha=0.05, target=0.8):
    """The smallest true rate this many trials would catch with the given power."""
    lo, hi = p0, 0.5
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if power(n, mid, p0=p0, alpha=alpha) < target:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def trials_for(p1, p0=CHANCE_4, alpha=0.05, target=0.8):
    """Trials needed to reach the given power against a true rate p1."""
    n = 1
    while power(n, p1, p0=p0, alpha=alpha) < target:
        n += 1
    return n


def ganzfeld_null_block():
    """Price the Milton & Wiseman null: what it excludes, and what it cannot see."""
    print()
    print(f"The 1999 ganzfeld null priced ({MW_STUDIES} studies, {MW_TRIALS:,} trials, "
          f"chance {CHANCE_4 * 100:.0f} %)")
    z_from_es = MW_MEAN_ES * np.sqrt(MW_TRIALS)
    for z, lab in ((MW_STOUFFER_Z, f"Stouffer z = {MW_STOUFFER_Z}"),
                   (z_from_es, f"mean ES {MW_MEAN_ES} x sqrt(N) = {z_from_es:.3f}")):
        obs, up = rate_bound(z, MW_TRIALS)
        print(f"  {lab:34s} -> observed {obs * 100:.2f} %, upper bound {up * 100:.2f} %")
    obs_z, up_z = rate_bound(MW_STOUFFER_Z, MW_TRIALS)
    obs_e, _ = rate_bound(z_from_es, MW_TRIALS)
    print(f"  the paper's two figures disagree by {abs(obs_z - obs_e) * 100:.2f} points")
    pw = power(MW_TRIALS, CLAIMED_RATE, alpha=0.05)
    print(f"  power against the claimed {CLAIMED_RATE * 100:.0f} %: {pw * 100:.3f} %, "
          f"so the null does refute it")
    sd = smallest_detectable(MW_TRIALS)
    print(f"  smallest rate it could catch at 80 % power: {sd * 100:.2f} %, "
          f"{(sd - CHANCE_4) * 100:.2f} points above chance")
    need = trials_for(0.28)
    print(f"  trials for 80 % power against 28 %: {need:,}, "
          f"{need / MW_TRIALS:.2f} times this database")
    # The section states the gap between those two rates and subtracted them in the
    # prose, which put the one figure the sentence turns on outside any toy.
    band = sd - up_z
    print(f"  so between what it excludes ({up_z * 100:.2f} %) and what it could")
    print(f"  reliably have seen ({sd * 100:.2f} %) lies a band of {band * 100:.2f}"
          f" points,")
    print("  and any true rate inside that band is one this database can neither rule")
    print("  out nor be trusted to have found: the null is silent exactly there.")
    assert 0.0 < band < 0.01, "the band must be a fraction of a point wide"
    rate, tail, up_n = count_bound()
    print(f"  but the count itself, {MW_HITS} hits, is {rate * 100:.2f} %, with an exact p of"
          f" {tail:.3f} against chance")
    print(f"  and an exact 95 % upper bound of {up_n * 100:.2f} %. The z of {MW_STOUFFER_Z} gives every study")
    print("  the same weight whatever its size. The 32 % is out on either reading, and a rate")
    print("  between 25 and 29 % is not.")
    return up_z, sd, need, band


def main(quick=False):
    ns = np.arange(50, 3000, 1)
    pw = np.array([power(n, 0.32) for n in ns])
    for target in (0.8, 0.95):
        n_found = ns[np.argmax(pw >= target)]
        n_closed = closed_form(0.32, 0.25, 2.5758, Z_POWER[target])
        print(f"trials for {int(target*100)}% power (32% vs 25%, alpha 0.005): {n_found}"
              f" (closed form {n_closed:.0f})")
        assert abs(n_found - n_closed) <= 1.0, "the search and the closed form must agree"
    for n in [100, 500, 2000]:
        k = int(round(0.32 * n))
        print(f"{k}/{n} hits (32%): BF10 = {bf10(k, n, 0.25):.3g}")
    n_tp, k_tp = 37836, int(round(0.4989 * 37836))
    print(f"Transparent Psi: {k_tp}/{n_tp} = 49.89%: BF01 = {1 / bf10(k_tp, n_tp, 0.5):.3g} in favour of chance")
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11.6, 4))
    ax.plot(ns, pw)
    ax.axhline(0.8, color="k", ls=":")
    ax.axvline(MW_TRIALS, color="tab:red", ls="--", lw=0.9,
               label=f"the 1999 null: {MW_TRIALS:,} trials")
    ax.set(xlabel="number of trials", ylabel="power", title="How much data it needs")
    ax.legend(fontsize=8)

    # what the data say: evidence accumulating if the 32 % rate were real
    bf_ns = np.unique(np.logspace(np.log10(50), np.log10(3000),
                                  12 if quick else 30).astype(int))
    bfs = [bf10(int(round(0.32 * n)), int(n), 0.25) for n in bf_ns]
    bx.loglog(bf_ns, bfs, "o-", color="tab:blue", ms=4, label="a sustained 32 % rate")
    bx.axhline(1, color="0.5", ls=":", lw=0.9)
    bx.text(bf_ns[-1], 1.6, "no evidence either way", fontsize=7, color="0.4", ha="right")
    bf01_tp = 1 / bf10(k_tp, n_tp, 0.5)
    bx.axhline(1 / bf01_tp, color="tab:red", ls="--", lw=1.1,
               label=f"Transparent Psi, {n_tp:,} trials:\nBF01 = {bf01_tp:.3g} for chance")
    bx.set(xlabel="number of trials", ylabel="Bayes factor BF10 (for an effect)",
           title="What the data say")
    bx.legend(fontsize=7, loc="upper left")
    savefig(fig, __file__)
    _bound, _smallest, _need, band = ganzfeld_null_block()
    print(f"[figure] the null is silent across a band of {band * 100:.2f} points")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 13/03 -v`:

```text
trials for 80% power (32% vs 25%, alpha 0.005): 465 (closed form 464)
trials for 95% power (32% vs 25%, alpha 0.005): 724 (closed form 723)
32/100 hits (32%): BF10 = 0.506
160/500 hits (32%): BF10 = 33.8
640/2000 hits (32%): BF10 = 1.93e+09
Transparent Psi: 18876/37836 = 49.89%: BF01 = 218 in favour of chance

The 1999 ganzfeld null priced (30 studies, 1,198 trials, chance 25 %)
  Stouffer z = 0.7                   -> observed 25.88 %, upper bound 27.93 %
  mean ES 0.013 x sqrt(N) = 0.450    -> observed 25.56 %, upper bound 27.62 %
  the paper's two figures disagree by 0.31 points
  power against the claimed 32 %: 99.988 %, so the null does refute it
  smallest rate it could catch at 80 % power: 28.15 %, 3.15 points above chance
  trials for 80 % power against 28 %: 1,321, 1.10 times this database
  so between what it excludes (27.93 %) and what it could
  reliably have seen (28.15 %) lies a band of 0.22 points,
  and any true rate inside that band is one this database can neither rule
  out nor be trusted to have found: the null is silent exactly there.
  but the count itself, 327 hits, is 27.30 %, with an exact p of 0.037 against chance
  and an exact 95 % upper bound of 29.49 %. The z of 0.7 gives every study
  the same weight whatever its size. The 32 % is out on either reading, and a rate
  between 25 and 29 % is not.
[figure] the null is silent across a band of 0.22 points
```

![how much data a 32 % versus 25 % effect needs, and what the data say](../figures/13_telepathy_remote_viewing/03_power_and_bayes.png)

*Limits:* Binomial power analysis with assumed hit rates. The bounds added here read the published Stouffer z and mean effect size as if they described one pooled binomial sample, which 30 studies of unequal size are not, so they are approximations; the paper gives no per-study trial counts in the copy read, so a properly weighted bound cannot be computed from it.

</details>

<details>
<summary><b>Level 4: <code>04_optional_stopping_file_drawer.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - how a true null can look like an effect: optional stopping and the file drawer.
Status: [Established] (labels as in the README's label table).

Simulate many labs running four-choice studies where the true hit rate is
exactly 25 %. Each lab checks its p-value every 10 trials and stops as soon
as p < 0.05 or at 100 trials (optional stopping). Only significant studies
are published (file drawer); a fraction q of non-significant ones also get
out. The toy reports the real false-positive rate per study and the pooled
hit rate a meta-analyst would see in the published record. This is why
preregistration (Transparent Psi; registered reports) matters.
"""
import os
import sys
from math import erf

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def p_one_sided(k, n, p0=0.25):
    z = (k - n * p0) / np.sqrt(n * p0 * (1 - p0))
    return 0.5 * (1 - erf(z / np.sqrt(2)))


def lab(gen, peek=True, nmax=100):
    hits = gen.random(nmax) < 0.25
    checkpoints = range(10, nmax + 1, 10) if peek else [nmax]
    for n in checkpoints:
        k = hits[:n].sum()
        if p_one_sided(k, n) < 0.05:
            return k, n, True
    return hits.sum(), nmax, False


def main(quick=False):
    gen = rng(94)
    labs = 2000 if quick else 20000
    for peek in (False, True):
        res = [lab(gen, peek) for _ in range(labs)]
        sig = np.array([r[2] for r in res])
        print(f"{'optional stopping' if peek else 'fixed n = 100':18s}: false-positive rate {sig.mean()*100:.1f}% (nominal 5%)")
    qs = [0.0, 0.1, 0.3, 1.0]
    pooled = []
    for q in qs:
        pub = [r for r in res if r[2] or gen.random() < q]
        k = sum(r[0] for r in pub)
        n = sum(r[1] for r in pub)
        pooled.append(k / n)
        print(f"publish {q*100:3.0f}% of null results: {len(pub):5d} studies published, pooled hit rate {k/n*100:.1f}%")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(np.array(qs) * 100, np.array(pooled) * 100, "o-")
    ax.axhline(25, color="k", ls=":", label="true rate")
    ax.set(xlabel="% of non-significant studies published", ylabel="pooled hit rate (%)",
           title="Publication bias inflates a null")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 13/04 -v`:

```text
fixed n = 100     : false-positive rate 4.4% (nominal 5%)
optional stopping : false-positive rate 18.5% (nominal 5%)
publish   0% of null results:  3705 studies published, pooled hit rate 38.9%
publish  10% of null results:  5374 studies published, pooled hit rate 30.2%
publish  30% of null results:  8636 studies published, pooled hit rate 26.9%
publish 100% of null results: 20000 studies published, pooled hit rate 25.0%
```

![how a true null can look like an effect: optional stopping and the file drawer](../figures/13_telepathy_remote_viewing/04_optional_stopping_file_drawer.png)

*Limits:* Simulated null experiments; the selection rules are chosen to show the bias.

</details>

<details>
<summary><b>Level 5: <code>05_tuning_and_decisive_test.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - taking "tuning into a frequency" literally, and designing the decisive test.
Status: [Speculative] (labels as in the README's label table).

Hypothesis (as framed for this study): a receiver can pick up a sender's mental
state, in real time and at any distance, by tuning to its "frequency".
Model the receiver as a tuned detector with resonance width sigma: the hit
rate on a four-choice task is
    h(df) = 0.25 + 0.75 * eta * exp(-df^2 / (2 sigma^2)),
with df the mismatch between sender and receiver frequency and eta the
coupling efficiency. The toy computes the information per trial,
    I = log2 4 + h log2 h + (1 - h) log2((1 - h) / 3) bits,
as a function of tuning, then designs a sequential probability ratio test
(Wald SPRT) between h = 0.25 and h = 0.32 with 1 % error rates, and
simulates the number of trials it needs under each hypothesis. A
preregistered SPRT with distance and timing manipulated (sender shielded
in a Faraday cage, receiver far away, target drawn by a quantum random number
once the two are apart and opened after the answer is locked) is the experiment
that would settle the claim.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def info(h):
    h = np.clip(h, 1e-12, 1 - 1e-12)
    return 2 + h * np.log2(h) + (1 - h) * np.log2((1 - h) / 3)


def sprt(h_true, gen, h0=0.25, h1=0.32, a=0.01, b=0.01, nmax=20000):
    upper, lower = np.log((1 - b) / a), np.log(b / (1 - a))
    llr, n = 0.0, 0
    win, lose = np.log(h1 / h0), np.log((1 - h1) / (1 - h0))
    while lower < llr < upper and n < nmax:
        llr += win if gen.random() < h_true else lose
        n += 1
    return n, llr >= upper



# The remote-viewing programmes' own protocol choices, written as what each
# one does to the data, and what it costs. Pool size sets the alphabet; rank
# scoring throws away everything the transcript says beyond which target it
# best matches.
POOLS = (2, 4, 6, 10, 20)
FEATURE_SETS = (10, 20, 40)
MEASURED_RATE = 0.0178     # bits a trial at the positive reviews' 32 per cent
EVIDENCE_WANTED = 20.0     # bits, a decisive amount for one question


def protocol_gaps_block():
    """What the protocols cap the data at, and what closing each gap buys."""
    print()
    print("the protocols' own choices, priced as what they cap the data at")
    for k in POOLS:
        print(f"    a pool of {k:>2} targets caps a ranked trial at {np.log2(k):.2f} bits")
    print(f"    at the positive reviews' rate the four-choice pool yields "
          f"{MEASURED_RATE:.4f} bits a trial, which is "
          f"{MEASURED_RATE / np.log2(4) * 100:.2f} per cent of what the pool allows")
    print("    scoring the transcript instead of ranking it lifts the ceiling:")
    for feats in FEATURE_SETS:
        print(f"        {feats} content features scored blind: up to {feats} bits a trial, "
              f"{feats / np.log2(4):.0f} times a four-choice rank")
    print(f"    to accumulate {EVIDENCE_WANTED:.0f} bits of evidence on one question:")
    for mult in (1, 10, 20):
        rate = MEASURED_RATE * mult
        label = "as measured" if mult == 1 else f"{mult} times that"
        print(f"        at {rate:.4f} bits a trial ({label}): "
              f"{EVIDENCE_WANTED / rate:,.0f} trials")
    print("    so the largest single gain available is in the scoring, not the sample size")
    return MEASURED_RATE / np.log2(4)


# Which conclusions survive if the thing being studied runs on physics we do
# not have. A conclusion that only counts rates, timings and conditions holds
# whatever the mechanism; one that prices a carrier assumes known physics.
WHATEVER_THE_MECHANISM = (
    "the pool size caps the bits a ranked trial can carry",
    "rank scoring discards what the transcript says beyond the ranking",
    "a measured rate fixes how many trials an answer costs",
    "an untracked trial order leaves a priming confound in the record",
    "an unvaried feedback schedule leaves the feedback claim untested",
    "no instrument at the target site leaves the distance and shielding arms as reports",
)
ONLY_IF_KNOWN_PHYSICS = (
    "a field falling as one over distance cubed reaches the thermal floor at 0.74 m",
    "a light-speed carrier cannot meet a 42.5 ms latency across the Earth",
    "an extra dimension under 30 micrometres puts its first mode far above any brain rhythm",
    "the Landauer cost of reading molecular state prices a matter-moving coupling",
)


def mechanism_independence_block():
    """Separate what holds whatever the mechanism from what assumes known physics."""
    print()
    print("which conclusions survive an unknown physics, as the author asked")
    print(f"    holding whatever the mechanism ({len(WHATEVER_THE_MECHANISM)}):")
    for line in WHATEVER_THE_MECHANISM:
        print(f"        {line}")
    print(f"    holding only if known physics applies ({len(ONLY_IF_KNOWN_PHYSICS)}):")
    for line in ONLY_IF_KNOWN_PHYSICS:
        print(f"        {line}")
    share = len(WHATEVER_THE_MECHANISM) / (
        len(WHATEVER_THE_MECHANISM) + len(ONLY_IF_KNOWN_PHYSICS))
    print(f"    so {share:.0%} of these conclusions are about the data rather than the carrier,")
    print("    and those are the ones an unknown physics cannot touch")
    return share


def main(quick=False):
    gen = rng(95)
    df = np.linspace(-3, 3, 121)
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for eta in [0.1, 0.3, 1.0]:
        h = 0.25 + 0.75 * eta * np.exp(-df**2 / 2)
        ax[0].plot(df, info(h), label=f"eta = {eta}")
        print(f"eta = {eta}: perfect tuning hit rate {h[60]:.2f}, information {info(h[60]):.3f} bits/trial")
    ax[0].set(xlabel="frequency mismatch (units of sigma)", ylabel="bits per trial", title="Tuned-receiver model")
    ax[0].legend()
    print(f"meta-analytic 32% corresponds to {info(0.32):.4f} bits per trial")
    reps = 200 if quick else 2000
    for h_true in [0.25, 0.32]:
        runs = [sprt(h_true, gen) for _ in range(reps)]
        n = np.array([r[0] for r in runs])
        acc = np.mean([r[1] for r in runs])
        print(f"SPRT with true h = {h_true}: median {np.median(n):.0f} trials (95th pct {np.percentile(n, 95):.0f}), "
              f"accepts 'psi' {acc*100:.1f}% of the time")
        ax[1].hist(n, bins=40, alpha=0.6, label=f"true h = {h_true}")
    ax[1].set(xlabel="trials to a decision", title="Sequential test, 1% error rates")
    ax[1].legend()
    protocol_gaps_block()
    share = mechanism_independence_block()
    print(f"    so {share:.0%} of them stand whatever the mechanism turns out to be")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 13/05 -v`:

```text
eta = 0.1: perfect tuning hit rate 0.33, information 0.020 bits/trial
eta = 0.3: perfect tuning hit rate 0.47, information 0.170 bits/trial
eta = 1.0: perfect tuning hit rate 1.00, information 2.000 bits/trial
meta-analytic 32% corresponds to 0.0178 bits per trial
SPRT with true h = 0.25: median 322 trials (95th pct 829), accepts 'psi' 0.9% of the time
SPRT with true h = 0.32: median 298 trials (95th pct 827), accepts 'psi' 99.2% of the time

the protocols' own choices, priced as what they cap the data at
    a pool of  2 targets caps a ranked trial at 1.00 bits
    a pool of  4 targets caps a ranked trial at 2.00 bits
    a pool of  6 targets caps a ranked trial at 2.58 bits
    a pool of 10 targets caps a ranked trial at 3.32 bits
    a pool of 20 targets caps a ranked trial at 4.32 bits
    at the positive reviews' rate the four-choice pool yields 0.0178 bits a trial, which is 0.89 per cent of what the pool allows
    scoring the transcript instead of ranking it lifts the ceiling:
        10 content features scored blind: up to 10 bits a trial, 5 times a four-choice rank
        20 content features scored blind: up to 20 bits a trial, 10 times a four-choice rank
        40 content features scored blind: up to 40 bits a trial, 20 times a four-choice rank
    to accumulate 20 bits of evidence on one question:
        at 0.0178 bits a trial (as measured): 1,124 trials
        at 0.1780 bits a trial (10 times that): 112 trials
        at 0.3560 bits a trial (20 times that): 56 trials
    so the largest single gain available is in the scoring, not the sample size

which conclusions survive an unknown physics, as the author asked
    holding whatever the mechanism (6):
        the pool size caps the bits a ranked trial can carry
        rank scoring discards what the transcript says beyond the ranking
        a measured rate fixes how many trials an answer costs
        an untracked trial order leaves a priming confound in the record
        an unvaried feedback schedule leaves the feedback claim untested
        no instrument at the target site leaves the distance and shielding arms as reports
    holding only if known physics applies (4):
        a field falling as one over distance cubed reaches the thermal floor at 0.74 m
        a light-speed carrier cannot meet a 42.5 ms latency across the Earth
        an extra dimension under 30 micrometres puts its first mode far above any brain rhythm
        the Landauer cost of reading molecular state prices a matter-moving coupling
    so 60% of these conclusions are about the data rather than the carrier,
    and those are the ones an unknown physics cannot touch
    so 60% of them stand whatever the mechanism turns out to be
```

![taking "tuning into a frequency" literally, and designing the decisive test](../figures/13_telepathy_remote_viewing/05_tuning_and_decisive_test.png)

*Limits:* Literal resonance model with assumed width and efficiency; the decisive test is a design, not a result. The information per trial assumes errors spread evenly over the decoys, so it is a floor: the same hit rate with the errors concentrated on one decoy carries sixty times more.

</details>
