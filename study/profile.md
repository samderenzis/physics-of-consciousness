## The profile: what the clues would say about it, if they are clues at all

Sections 36, 38 and 39 each took one set of reports apart. This page does the thing
those sections cannot do separately: it lays the surviving traits side by side and
asks what sort of object would have all of them at once.

It is a description of behaviour and nothing else. Physics has done this before, and
it is a respectable move: a particle is specified by mass, charge and spin long
before anyone knows what it is made of, or whether "made of" is even the right
question. Electrical fluid and the luminiferous ether were both wrong pictures that
produced right measurements, and quantum mechanics has worked for a century with no
agreed picture at all. So nothing here is a candidate for what the thing is. The
filter, the slice, the hologram fragment and the rest are scaffolding, named so a
prediction can be hung on them and taken down again.

One warning belongs at the top rather than the bottom. A profile assembled from
reports of something that has never been measured is assembled, in part, from the
absence of measurements, and a picture built to explain why something has not been
seen will keep explaining that for as long as it is not seen. The section headed
*How much of this rests on things not seen* prices exactly how much of the profile
has that shape, and the last section lists what would count against the whole thing.

### What the outline says

Each trait is stated at the strength its clue supports, with the clue named. Where
the arithmetic of sections 36 to 39 contradicts a trait, the row says so rather than
softening it.

| Trait | The clue behind it | Where it stands |
|---|---|---|
| **It is faint** | Nothing in two centuries of instrumented physics has caught it | Holds, and it is the only trait every account agrees on |
| **It acts at tipping points** | Barely-closed torch contacts, recorder noise floors, neurons near threshold | Holds for engineered contacts; **fails for neurons**, see below |
| **It steers rather than pushes** | No extra force has been measured on anything, ever | Holds, and section 37 prices it at 8.56 µW for a whole brain |
| **It couples through charge** | Salt water, smoke and conductors are what the traditions use | Holds only as the *kind* of coupling; the screening arithmetic of section 38 kills the mechanism |
| **It needs order** | Reports cluster in quiet, still, uncluttered conditions | Holds as a report pattern; it is also what suggestion predicts |
| **It arrives in bursts** | Moments, not states: flickers, a few words, one sighting | Holds, and it has a measurable signature |
| **It carries meaning** | Speech on recorders, yes-or-no answers, messages in near-death reports | Holds as a report; section 39 prices the cheapest version at 61 bits |
| **It anchors to people and places** | Hauntings stay with a house or a person; remote viewing worked best with a person at the target | Holds, and it is the trait that most distinguishes it from a field |
| **It reaches a loosened receiver** | Experiences cluster at sleep onset and waking | Holds; sleep paralysis predicts the same clustering, so timing cannot separate them |
| **It can reach several at once** | Shared sightings | Weakest trait: cueing and memory conformity predict it too |
| **Its strength varies enormously** | Flickers at one end, thrown objects at the other | Holds, and it is the hardest thing on this page to make sense of |

### The trait that does not survive its own arithmetic

The outline's central claim is that this thing works where a system is balanced on a
knife edge, so that almost no energy decides the outcome. Brains are then the natural
receiver, because a neuron near threshold is the knife edge par excellence.

Priced out, that is wrong, and the reason is ordinary physics. A cortical neuron in a
living brain already sits in its own synaptic noise, a couple of millivolts wide, with
its mean a few millivolts below threshold, so it is crossing at random on about 2 % of
windows without anyone's help. That part of the picture is right. What it costs to
shift that rate is the problem. The membrane is a capacitor of about 100 picofarads,
and moving the potential at all means charging it:

| What is being done to one neuron | Energy | In units of kT at 300 K |
|---|---|---|
| Change how often it fires by 0.1 % | 3.4e-19 J | 81 |
| Change how often it fires by 1 % | 3.4e-18 J | 814 |
| Deliver one vesicle's worth of depolarisation, which moves firing by 24 % | 8.0e-17 J | 19,315 |
| Drive it from its mean all the way to threshold | 8.0e-16 J | 193,146 |

Two things in that table are sourced and one is not, and the difference matters. That
a membrane behaves as a capacitor in parallel with its conductances is Hodgkin and
Huxley's (1952), and it is as well established as anything in biology. The particular
numbers, 100 pF, 2 mV of noise and a 4 mV gap, are representative cortical values
rather than a measurement of any one cell. The conclusion does not depend on them: the
energy scales with the capacitance, so a cell twice as large or half as large moves
the figure by that same factor and no further, and nothing in the range of real cells
brings it near the thermal quantum.

So the gentlest useful nudge on a single neuron costs about 800 times the thermal
quantum. A neuron is not a thermal-limited detector and no arrangement of the cell
makes it one, because the capacitance is set by the membrane's area and thickness.

That has a constructive consequence, which is the most useful thing on this page. The
same relative nudge costs energy in proportion to capacitance, so the question "what
detector would you want" has a physical answer rather than a wish list: **pick the
smallest capacitance you can.** A capacitance of 0.12 pF would put that nudge at
exactly 1 kT. A 1 pF comparator input sits at 8.1 kT, and 0.1 pF at 0.81 kT. A
purpose-built threshold device is therefore 100 to 1,000 times closer to the thermal
floor than any neuron, which means that if this thing acts where the outline says it
acts, an instrument should see it *before* a person does. That is the opposite of
what the "instruments would not help" argument expects, and it is a prediction, not a
preference.

That prediction has in fact been tested at scale, and the result is the strongest thing standing against the outline. According to PubMed, Bösch, Steinkamp and Boller combined 380 studies of whether a random number generator's output correlates with human intention, and found "a significant but very small overall effect size" whose study effect sizes "were strongly and inversely related to sample size and were extremely heterogeneous", with a Monte Carlo simulation showing that this pattern "could in principle be a result of publication bias" ([DOI](https://doi.org/10.1037/0033-2909.132.4.497)). A random number generator is close to the instrument the paragraph above asks for: a threshold device, not a neuron, run in quantity.

Two things follow, and the second is the one that matters. First, the literature has already done the experiment the outline proposes, so the prediction is not waiting on anybody. Second, the effect in that literature gets smaller as the studies get larger, which is the opposite of how a real effect behaves. A real effect of fixed size produces a constant effect size with shrinking error bars as the sample grows; an artefact of selective publication produces exactly the observed pattern, because only small studies that happened to come out large get published. That is evidence about the literature rather than a direct measurement of the thing, and it is stated that way. But it is the relevant evidence, and it points against the outline's own prediction rather than for it.

The honest position is therefore narrower than the paragraph above. The capacitance argument still shows what detector to build and why it beats a neuron. What it can no longer claim is that nobody has looked: people have, in 380 studies, and the pattern in those studies is the pattern of publication bias. What would change that is a single large preregistered run on a purpose-built threshold device with its raw output logged and no whitening, which is what the detector section asks for and what the 380 studies were not.

One cross-check is worth recording. Steering every neuron in a brain this way at a
40 Hz rhythm takes 13.5 µW, which is 6.7e-5 % of the brain's 20 W. Section 37 reached
8.56 µW for the same 1 % steering by a completely different route, counting ion
channel currents rather than whole-cell capacitance. Two independent derivations
landing within a factor of 1.6 is the strongest internal consistency this study has.

### The one case where biology does reach the quantum limit

A fair objection to the arithmetic above is that biology demonstrably detects single quanta, so the knife-edge trait cannot be dismissed on energy grounds. The objection is worth taking seriously, because the case is real and recent. According to PubMed, Tinsley and colleagues reported that human subjects detect a single photon incident on the cornea at a rate above chance, with the averaged probability of a correct response at $0.516\pm0.010$ over 2,420 post-selected single-photon trials from about 30,000, and $0.60\pm0.03$ on the 242 trials the subjects rated as high confidence ([DOI](https://doi.org/10.1038/ncomms12172)). Earlier work had established that a rod cell responds to one photon; this is the claim that a person does.

Checked against the outline, it does not rescue the knife-edge trait. It explains why the trait is wrong.

The detection does not happen at a neuron balanced near threshold. It happens at the front of a dedicated amplifying cascade, where one absorbed photon triggers a chain whose gain is enormous, and the same paper reports the feature that settles the matter: the visual system's dynamic range spans about nine orders of magnitude and its sensitivity is set by a light-dependent modulation of the system's own gain. The authors also found that detection probability is raised by an earlier photon, a priming effect lasting seconds. A detector whose gain is tuned by its own recent history is the opposite of a balanced element that any tiny nudge tips over. Toy 4.3 prices the point that settles it: a 500 nm photon carries 92.8 times $kT$ at body temperature, so single-photon detection is not an example of pulling a signal out from under the thermal noise floor at all. The quantum sits two orders of magnitude above the noise, and the retina's problem is isolating one absorption in space and time rather than detecting a faint influence. A nudge at a neuron's threshold is the opposite case in the one respect that matters, because it is offered as sub-thermal, and amplification cannot rescue that: an amplifier multiplies its noise along with its signal. Biology reaches the quantum limit by amplification with adjustable gain, not by sitting on a knife edge, and the two strategies are not interchangeable: amplification requires a specialised structure built for one kind of input, which is exactly why the retina detects a photon and a cortical neuron does not detect anything comparable.

Two smaller points belong with the figures. The overall result sits at $P=0.0545$, which is not significant at the conventional level, and only the high-confidence subset reaches $P=0.0010$, so the finding rests on subjects knowing when they had seen something. And the priming effect is a warning for any protocol in this study: if detection probability at the sensory limit can be shifted for seconds by a previous stimulus, then trial order matters in any experiment run near a threshold, and few of the protocols reviewed here randomise it.

So the honest verdict is that the single-photon result strengthens the conclusion rather than weakening it. The outline wanted a receiver that needs no special structure, because a nudge at a tipping point would work anywhere. The one biological system that reaches the quantum limit does so with a great deal of special structure, and that is the thing the outline cannot borrow.

### The range problem, and build-and-release

Taking the reports as they stand, the same thing is said to do both of these:

| The act | What it costs |
|---|---|
| Shift one neuron's firing rate by 1 % | 3.4e-18 J |
| Close a barely-open torch contact | 2.5e-9 J |
| Throw a cup across a room | 1.031 J |

The span from the first to the last is 3.1e17. No single coupling strength does that.
Either these are different phenomena wearing one name, or the thing supplies direction
and borrows the energy, which is what build-and-release says: a faint steering slowly
loads a store, and the store's own energy does the work when it is tipped. Setting up
dominoes with tiny pushes, then flicking the first.

That is the only version of the outline that survives the range problem, and it is not
a free move. It predicts three things that nothing else on this page predicts:

- Quiet intervals between events, since a store takes time to load.
- Event size that grows with the time since the last event, if the store is a plain one.
- A heavy-tailed size distribution, many small events and rare large ones, if the store
  is critical rather than plain.

Section 38's toy separates those two: a plain store gives a correlation of +0.96
between waiting time and event size with a typical size, while a critical branching
store gives a heavy tail reaching more than 50,000 times its own median, with 38 % of
events stopping at the first step. The two look nothing alike. Any case file with
timestamps and rough sizes can be scored against them, and the famous poltergeist
cases were logged in exactly that form.

### How much of this rests on things not seen

Eleven traits. Sorting them by what the evidence for each actually is:

| Where the trait comes from | Traits | Which |
|---|---|---|
| A positive report, with an ordinary explanation also available | 6 | tipping points, meaning, anchoring, bursts, loosened receiver, several at once |
| The absence of a measurement | 3 | faint, steers rather than pushes, couples through charge |
| The reports pulling against each other | 2 | needs order, strength varies |

So three of the eleven traits are inferences from nothing having been found, and one
of them, *it steers rather than pushes*, is the trait that makes the whole picture
consistent with physics. That is the profile's weakest joint and it should be said
plainly: the thing is held to be undetectable by instruments mainly because
instruments have not detected it.

The honest response is not to drop the trait but to notice that it is now a
quantitative claim rather than an excuse. Section 37's figure says a steering
coupling at one per cent on every channel would show as 8.56 µW on a brain's 20 W, which is
116,822 times below the 1 W that a careful metabolic measurement hides. The 508 this page gave
until 25 December 2026 is the ratio for a different rung of the same ladder, the 1.97 mW of a
98 per cent shift on every channel, and pairing it with the microwatt figure understated the gap
by 230 times. Both are real bounds and real gaps, and together they name what a better
measurement would have to reach: a thousandfold improvement to touch even the louder rung.

### Why it would be hard to find, with the predictions that makes

Each of these follows from a trait above, and each one is a reason the search has come
up empty that is *also* a testable statement about where a search would succeed.

- It sits near a noise floor, so a single event cannot be told from noise, and only a
  population of events can carry it.
- It acts at tipping points, while instruments are built to be stable, so the standard
  apparatus is the wrong apparatus by design.
- It steers without supplying energy, so no energy anomaly appears anywhere.
- Laboratory conditions match the blockers: electrical noise, crowds, clutter, light.
- Laboratories remove the anchors, using strangers and arbitrary targets, which is
  exactly what the remote viewing record shows worked least well.
- It is bursty, so averaging dilutes it, and this one has a price: against a blind
  average over the whole recording, a window matched to the bursts is worth 3.2 blind
  ones at a tenth duty, 10 at a hundredth and 31.6 at a thousandth. The remedy costs
  nothing: log raw samples with timestamps and let the condition pick the window.
- Its best natural detector is a person in a loosened state, whose reports are the
  easiest of all evidence to doubt.

### What is wrong with the detectors that exist

Three kinds of instrument have been pointed at this, and each fails for a reason that
can be named rather than guessed at.

**Field meters.** The hand-held meters used in ghost hunting read ordinary fields at
ordinary scales and are set off by house wiring and phones. The scale is the point: a
meter that resolves to a microtesla sits at least 1e5 above the alpha rhythm's 1 to
2 pT, the strongest field a brain makes, and 1e7 above the thermal floor of body
tissue. Whatever such a meter responds to in a room, it is not of that order.

**Random event generators.** These are the closest thing to a purpose-built detector
that has been run at scale, in the PEAR programme and the Global Consciousness
Project, and the design has one feature that works directly against the signal it
looks for. Careful generators whiten their output, combining bits with exclusive-or to
remove the device's own drift. Against a *steady* nudge, which is what a constant bias
is, that step is close to fatal:

| What the raw bias would be | After one exclusive-or of two bits | Bits needed for z = 3, before and after |
|---|---|---|
| 1e-3 | 2e-6, cut by 500 times | 3.7e6, then 9.2e11, a factor of 2.5e5 |
| 1e-4 | 2e-8, cut by 5,000 times | 3.7e8, then 9.2e15, a factor of 2.5e7 |

And exclusive-or against a regular template, the other common scheme, cancels a steady
bias *exactly*, because it lands as plus the bias on half the samples and minus it on
the other half. Whitening is there to remove device drift. A steady nudge is
indistinguishable from device drift, so the same step removes it too, and no later
analysis can put it back. Whether each published experiment whitened, and how, is
recorded as open check 50, because the papers could not be read from here. The design
lesson holds either way: log the raw stream as well as the whitened one.

**Physics detectors.** Every instrument in a physics laboratory is built to reject
noise and to sit stably far from any threshold, which is the exact opposite of a knife
edge. That is not a flaw. It is why they measure well.

### The detector this outline asks for

Putting the capacitance result together with the burst result gives a design that
follows from the arithmetic rather than from taste.

- An array of threshold elements with the smallest practical capacitance, since the
  energy of the gentlest useful nudge falls with it: 1 pF puts it at 8.1 kT against a
  neuron's 814.
- Raw output logged, never whitened, with timestamps, because whitening removes a
  steady nudge and averaging removes a bursty one.
- Twin units, one shielded and one not, so the channel question of the interface table
  is answered by the same run that looks for the effect.
- Temperature, magnetometer, pickup coil and infrasound logged alongside, so that
  ordinary causes are caught rather than argued about afterwards.
- Conditions randomised and blind: anchor present or absent, person near or far,
  enhancers and blockers on or off.
- Questions with answers unknown to whoever asks them, drawn at random, scored by
  someone blind to the condition.
- A living arm, cultured neurons on a multi-electrode array held near criticality,
  because section 19's avalanche work says a critical population amplifies a single
  extra spike, which is the one way a brain could beat its own capacitance.

### What would make it more likely

The inverse of each blocker, which is also the recipe for a séance, and that is worth
stating rather than hiding: electrical quiet, threshold devices present, an anchor
tied to the place or person, a receiver in a loosened state, stillness and darkness,
and conditions that recur. The confound is total. Every one of those conditions also
raises suggestion and expectation, so no observation made under them means anything
unless the conditions are varied blind against a content check.

### What the outline would imply about the source

Each inference is conditional on the outline being right, and each comes with what
would overturn it.

- **It is ordered rather than noise**, since meaning crosses. Overturned by a careful
  showing that the apparent content is pareidolia, which blind unprimed transcription
  would establish.
- **Something there persists after a body ends**, since anchors attach to the dead.
  Overturned if anchors turn out to track the living occupants' expectations instead.
- **Its dynamics are not energy-driven as ours are**, since it selects outcomes without
  supplying energy. Overturned by any measured energy anomaly, which would make it an
  ordinary force.
- **Its contact with us runs through charge or through quantum outcomes**, since those
  are the only two channels in the interface table that fit. Overturned by an effect
  that survives full electromagnetic shielding and is also incompatible with the
  quantum-outcome row's capacity.
- **Nearness there is set by connection rather than distance**, since telepathy is
  claimed distance-independent while hauntings stay with particular places and people.
  Overturned by a clean distance dependence in either.
- **Its time is looser than ours**, since events cluster on anniversaries and
  precognition is claimed. Overturned by the precognition record failing at the
  pre-registered designs of section 20.
- **The coupling is weak**, or it would have been found long ago. This is the one
  inference that cannot be overturned by any null result, which is precisely why it
  needs the measured bound rather than the argument.

### The tension that has to break one way

The two bodies of report this profile is built from disagree on the one thing that is
easiest to test.

Telepathy is claimed to be distance-independent and, in the Soviet reports, unaffected
by Faraday screening and lead. Hauntings are said to be stopped by conductors in a
corner of a room. Both cannot be true of one coupling. Either there are two doorways,
a screenable electromagnetic one and an unscreenable quantum-outcome one, in which
case the two phenomena are not the same thing and the study should stop treating them
as one; or one of the two report sets is wrong about shielding.

[The interface page](interface.md#the-interface-where-anything-from-elsewhere-would-have-to-arrive) shows that the shielding record does not settle it: four of the five studies
bounded a band their shields were good at, leaving the low-frequency band open, and
the one study that closed it rests on two sessions. So the tension is not resolved by
anything published, and one shielded run on each phenomenon, at the open band, would
break it. That is the single most informative experiment this study can name.

### What would count against the whole picture

A model shaped partly by what has not been found owes a list of ways to lose. These are
the specific ones, all of them cheap:

- Enhancer conditions do not raise hit rates on a blind content check while blocker
  conditions lower them.
- A quiet, low-capacitance threshold detector does no better than a stable one in the
  same room.
- Logged case files show neither the quiet intervals nor the heavy tail that
  build-and-release requires.
- Apparitions turn up on cameras as often as in witnesses, which would make them light
  in the room and send the receiver route away.
- Foil works as well as salt water, which would confirm screening and so confirm that
  the thing couples electromagnetically and is therefore instrumentable; or foil does
  nothing at all, which takes the charge trait away.
- A shielded two-site telepathy run at the open band comes back null, which closes the
  one door the shielding record leaves ajar.

If the first two fail together, the profile is not a description of anything and should
be read as a careful account of how reports are generated. That would also be a result.
