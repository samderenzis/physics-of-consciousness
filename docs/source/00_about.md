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
checks](study/open-checks.md) lists the ones known to fall short. Every claim says how
well it is supported, and every figure the study has had to withdraw is still listed next
to what replaced it.

### How to use it

**Find an idea.** [Find your idea](study/find-your-idea.md) maps plain questions,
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
[How this was built](study/running.md) says how the pages are generated and what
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
enough to have seen that 11 %, the step fails ([section 4](study/04-cemi-field.md)).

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
them, and the [Limitations](study/limitations.md) now say what it means: a gate holds a
number in the prose to the program that computes it, and cannot tell whether the physics
in the program is right.

### How it is held together

[Corrections](study/running.md#corrections) is the full record. The rest of the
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
