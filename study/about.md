## About this study

### What this study asks

What can established physics say about where consciousness comes from, and what can
it not say? Ninety-seven sections take one idea each, from Orch OR and integrated
information through the electromagnetic field theories and on to near-death reports,
telepathy, remote viewing, hauntings, black holes, trance, stars, death and a coin flip. Each gives its idea the strongest form it has, works out what
would have to be physically true for it to hold, and names the observation that would
prove it wrong.

It is written with AI assistance. It is a working draft, it is not peer reviewed, and
no human specialist has read it. It does not claim to have settled anything. What it
offers is narrower. Its numbers are meant to be traceable: each should cite a source, be
printed by a program you can run, or show its arithmetic in the text, and [Open
checks](../study/open-checks.md) lists the ones known to fall short. Every claim says how
well it is supported, and every figure the study has had to withdraw is still listed next
to what replaced it.

### How to use it

**Find an idea.** [Find your idea](../study/find-your-idea.md) maps plain questions,
such as whether the brain is a quantum computer or whether two minds could reach
each other, to the page that takes each one apart.

**Read one page.** Every section states the idea it is isolating, its core formula,
what would make it work, what stops it, the evidence either way with a grade on each
piece, and the measurement that would settle it, with the sample size that
measurement needs.

**Run a toy.** Each page has five programs, from a one-screen demonstration to a
small model. They need Python and the packages in `requirements.txt`.

```bash
pip install -r requirements.txt
python run_toys.py 1          # the five toys of section 1
python run_toys.py 1/03 -v    # one toy, with its output
```

**Try your own.** Every toy is a single file that prints numbers and draws one
figure. Copy the nearest one, change the physics, and watch what the numbers do.
[How this was built](../study/running.md) says how the pages are generated and what
each check enforces, so an addition can be held to the same standard.

### If you have seen something yourself

First-person reports count here. Somebody who notices carefully is often the first
to notice at all, and several of the claims in this study exist because people
reported something before anyone measured it. What a report cannot do by itself is
tell you which of several explanations is right, because memory rewrites itself
around what happened next and a near miss is easy to forget.

Four habits make an observation worth far more, and they cost almost nothing:

- **Write it down before you check.** A note made before the outcome is known is
  evidence. The same note made afterwards is a memory of a memory.
- **Date it, and say how sure you were.** "Fairly sure, Tuesday morning" can be
  weighed later. "I knew it" cannot.
- **Record the misses too.** A run of hits means nothing without the denominator.
  The misses are what turn a story into a measurement.
- **Say what else it could have been.** Naming the ordinary explanation yourself
  is what separates an observation from a conviction.

A report kept that way is graded **First-person report** where it appears, which
says plainly what it is: something a careful person saw, not yet a measurement.

### One argument, from the equation to the falsifier

The cemi field theory holds that the brain's electromagnetic field is where conscious
information lives. That requires the field to be strong enough to affect the firing of
the neurons producing it. This study puts that field at about 1 mV/mm.

A field acts on a neuron by moving the voltage across its membrane. How far has been
measured: 0.12 mV for each mV/mm in rat hippocampus (Bikson and colleagues 2004), and
about twice that in ferret cortex (Fröhlich and McCormick 2010). That has to compete with
the neuron's own noise. Heat is no obstacle, since the field clears thermal noise about
nine times over. The whole noise is larger: 0.19 to 0.54 mV, measured in cells of rat
cortex (Jacobson and colleagues 2005).

So in one cell at one moment the field is somewhere between 4.5 times under the noise and
3 times over it, depending on whose measurements are used. Networks do better than single
cells. Slices of ferret cortex began to respond at between 0.25 and 0.5 mV/mm, which is
less than the brain makes for itself. The physical step the theory needs is therefore
open. Its larger claim, that the field is where experience happens, gains nothing from
this, because any theory that cares about when neurons fire can use the same effect.

Until version 1.8.5 this page said the field was about forty times too weak. That rested
on a guess about how a cell collects a field, and the measurement has replaced it.

The falsifier is stated so it can fail. Record the field in a living, awake cortex, play
back an equal and opposite one, and leave the synapses alone. In slices, halving the
field that way made the phases of the rhythm vary 11 % more in length. If the same thing
in an awake cortex changes neither the timing of spikes nor the rhythm, in a sample large
enough to have seen that 11 %, the step fails ([section 4](../study/04-cemi-field.md)).

### What it has got wrong

The record holds 192 corrections so far. Each is listed with what it said, what it says
now, and whether the conclusion it was supporting survived, so a reader who quoted an
earlier version can find out. Three of them:

| Where | It said | It says now | Conclusion |
|---|---|---|---|
| 36, the dilution radius | Two hidden dimensions at 1 TeV need a radius of 2.41 mm | 0.48 mm. Section 23 defines the Planck mass as reduced and section 36 used the unreduced one, a factor of 5.01 | Survives, and strengthens |
| 4, the noise floor | The brain's own field is about forty times too weak to be felt over a neuron's own noise | Within a factor of a few of it. The old figure guessed how far a field moves a cell's voltage, and the measured value is twelve times larger | Does not survive |
| The frontier page, the xenon sizing | Six cells and roughly 120 animals | 1,110. The 120 was six cells at 20 an arm, written two sentences after calling 20 underpowered | Survives as an experiment, not as a costing |

Every gate in this repository passed every one of these. That is the useful fact about
them, and the [Limitations](../study/limitations.md) now say what it means: a gate holds a
number in the prose to the program that computes it, and cannot tell whether the physics
in the program is right.

### How it is held together

[Corrections](../study/running.md#corrections) is the full record. The rest of the
machinery is there to make the work checkable, not to make it true.

| Part | What it does |
|---|---|
| 97 sections, one idea each | each with status, core formula, predictions and falsifiers, evidence, criticism |
| 485 runnable programs | every chart is drawn by one of them, and most of the calculated numbers are printed by one |
| 2,749 labelled claims | Established, Contested, Speculative, or Proposed here |
| 27 automated checks | run on every push, with a rebuild that fails if a built page differs by more than its date and a computer's rounding |
| 192 published corrections | with the figure each one replaced |

None of that establishes that anything here is correct. It establishes that the figures
the checks can reach match the programs, that the pages match their sources, and that the record of what
changed is complete. Whether the physics is right is a separate question, and an open
one: no specialist has reviewed this.

### What the labels mean

Each claim and each toy carries one: **Established** for textbook physics,
**Contested** where specialists disagree, **Speculative** for an idea with no
evidence either way, and **Proposed here** for something worked out in this study
that nobody has tested. An idea labelled Speculative is not being advanced as true.
It is being taken seriously enough to find out what would make it false.

**Abstract.** This working study asks what established physics can and cannot say about where consciousness comes from. Part I holds twenty-seven sections: twelve on physical and physics-adjacent ideas about consciousness, six main contemporary theories that are not physical in the narrow sense, one collecting the physical quantities measured to track conscious states, one on older ideas of mind refined into something testable, one on where consciousness came from, one on what meditators perceive, one on trance, one on where a fundamental consciousness would enter a human life, two that take the main theories one term further and one that sets them all before the same mind. Part II tests twenty-five anomalous claims against physics, among them the full record of remote viewing, a version of it built to be tested, the evidence about death, accounts of hauntings and near-death experiences read by rules fixed first, a question sheet for asking new people, six more ways to make the tunnel, three of them out of noise, lives that might leak into one another, and the study's own central test run on a thousand surgeries. Part III builds forty-one constructions of its own. They ask what sort of thing consciousness could be, set people beside every kind of star, take black holes further, trace the universe backwards, add one new term to each of twelve known formulas and grow twenty new theories from crossing the old ones. One of them sets out the view of this study's author, one tests it, where it won none of its tests, and five ask what its fundamental thing would be like. Two more set out the choices it still has to make and the boldest versions that could lose, and one asks of every sign whether it came with consciousness or was made on the way. The last three rank 119 bold ideas by size and by how well they could lose, push the seven leaders until they give, and take the best of those to real eyes. Part IV is play. Every section is in one format: status, core formula, predictions and falsifiers, evidence, criticism and five runnable Python toys, 485 in all. Every claim in the properties, predictions and evidence lists is labelled by how well it is supported. Read against each other, the theories share one testable structure: nearly all need a threshold for consciousness, and they disagree on whether it is a fold with hysteresis or a continuous switch, which an anaesthesia dose ramp can decide. On current evidence, the anomalies examined here need no new physics.

It is a working draft toward a paper. Every claim in a section's properties, predictions and evidence lists carries one of four labels, and so do each section's status line and each toy. The plain summaries and the criticism lists report context and objections in prose and carry no tags. The labels matter more than the prose:

| Label | Meaning |
|---|---|
| **Established** | Accepted physics or neuroscience, backed by replicated data. |
| **Contested** | A serious scientific proposal with real evidence on both sides. |
| **Speculative** | Coherent and sometimes testable, but with little or no supporting data. |
| **Proposed here** | New in this study. Extrapolation or model-building, not a finding. |

In lists and tables the labels are shortened to tags at the start of a claim: **[E]** Established, **[C]** Contested, **[S]** Speculative, **[P]** Proposed here. Sections 11 and 13 keep their own status lines (Historical; Not supported by current evidence), which are not raised by any tag inside them. Many sections are "mixed" and marked line by line, and section 17 is "analysis of this study"; their claims carry the four labels.

### Scope and stance

Anomalous claims and speculative ideas are included as stress tests of physics, not as endorsements. Taking a claim seriously here means asking what physics would have to give up if it were true, and what data would show it. The constraints in the box below are treated as fixed throughout. A section that bends one says exactly which one, why, and what it costs, in its constraint ledger; a section that says nothing bends nothing.

### Physics held fixed

| Tag | Held fixed | What it means here |
|---|---|---|
| F1 | No-signalling | Measurements on one part of an entangled system cannot change the statistics seen at another part. Entanglement gives correlations, not messages. |
| F2 | Special-relativistic causality | No signal or influence travels faster than light, and causally connected events keep their order in every frame. |
| F3 | Energy conservation and the Landauer bound | No physical change happens without an energy budget; erasing one bit costs at least $k_BT\ln2$, about $3\times10^{-21}$ J at body temperature. |
| F4 | Measured decoherence timescales | Quantum superpositions in warm, wet tissue lose coherence on the timescales measured or estimated for them (section 8), unless a section shows a protection mechanism and how to test it. |
| F5 | Born-rule statistics | Quantum outcomes occur with the probabilities quantum mechanics gives; no mind biases them. |
| F6 | Field fall-off | Fields weaken with distance and can be shielded as their known laws say: a dipole field falls as $1/r^3$, radiated intensity and gravity as $1/r^2$. |

Every section has a **constraint ledger** against this box, just before its "In light of the others" subsection: which items it keeps, which it bends, and the cost of bending them. A constraint can appear in both columns, and in more than thirty sections it does: an idea can keep a constraint on one reading and bend it on another, so the ledger names the reading. Section 3 keeps F5 for the interpretations and bends it only for consciousness-dependent collapse; section 13 keeps F5 except in the non-equilibrium framework. Four ledgers do not use those three columns at all, because the question they answer is per constraint rather than per theory: sections 32 and 33 set each constraint against each reading of the claim, and sections 34 and 35 set each against what it rules out and what survives. A ledger that reads "none, provided" or "none, unless" is a conditional none, and its cost column says what the condition owes.

Sources are cited as (Author year) and listed in [Sources](sources.md#sources). An entry marked `*verify*` would be one cited from background knowledge and not re-read. This draft carries none, and the gate `python tools/check_verify.py --reconcile` fails while any remain and also checks the text and Sources against each other in both directions. Where a source still could not be read, its entry in Sources says so in plain words.
