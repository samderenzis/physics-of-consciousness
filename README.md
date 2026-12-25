# Physics and the origin of consciousness: a working study

**Working draft v1.4.3, built 2026-12-25.** Not peer reviewed; see [How to cite this working draft](study/running.md#how-to-cite-this-working-draft).

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25642966.svg)](https://doi.org/10.5281/zenodo.25642966)

## What this is

An exploratory repository, written with AI, examining the possible origins and
properties of consciousness, and what it would ultimately mean.

It is a workbench, one idea to a page. Nothing here is taken too seriously and nothing
is dismissed out of hand. Each page picks up a single claim, gives it its strongest
version, works out what would have to be true for it to hold, then says what stands
against it and why, and carries five small Python programs that show both sides.

Some of the ideas are textbook physics. Some have no evidence either way. A few were
worked out here and nobody has tested them. Every claim says which it is, because
that is what makes the rest worth reading.

One thing to keep in mind before you start: all of this is judged by the physics we
have now, and some of it may need physics nobody has developed yet. Where a conclusion
rests on a particular carrier, the study says so. [Keep in mind](study/keep-in-mind.md)
explains how to read those tags in a few lines, and [When physics had to catch
up](study/when-physics-had-to-catch-up.md) tells ten stories from the history of
physics, half of which turned out to be real and half of which dissolved, and leaves
the comparison to you.

## Where to start

Pick the line that sounds like what you came for.

| If you want to | Go to |
| --- | --- |
| Look up an idea you have been wondering about | [Find your idea](study/find-your-idea.md), 240 plain questions mapped to the page that takes each apart |
| See the whole picture at a glance | [Synthesis](study/synthesis.md), which marks every pair of sections as sharing, clashing or untouched |
| Check what the study is actually claiming | [The claims this study rests on](study/claims.md), every figure with its source, label and grade |
| Try some exploratory maths | [Sampler equations](study/samplers.md), five written here, each with a limit check and a number |
| See what two areas predict together | [New concepts from cross-links](study/cross-links.md), five pairs and what each pair predicts alone |
| Read about consciousness itself | Part I below, from Orch OR and IIT through to where consciousness came from |
| Read about telepathy, near-death reports or hauntings | Part II below, each one treated as if true and then tested |
| Read the speculative constructions | Part III below, including whether it only looks faint from in here |
| Run something | `python run_toys.py 1`, or any section number |
| Know what is still wrong with it | [Open checks](study/open-checks.md) and [Limitations](study/limitations.md) |
| Add to it, as a person or as an AI | [AGENTS.md](AGENTS.md), which says where everything lives and what the checks enforce |

## How to use it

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

## If you have seen something yourself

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

## What the labels mean

Each claim and each toy carries one: **Established** for textbook physics,
**Contested** where specialists disagree, **Speculative** for an idea with no
evidence either way, and **Proposed here** for something worked out in this study
that nobody has tested. An idea labelled Speculative is not being advanced as true.
It is being taken seriously enough to find out what would make it false.

**Abstract.** This working study asks what established physics can and cannot say about where consciousness comes from. Part I holds twenty-one sections: twelve on physical and physics-adjacent ideas about consciousness, six main contemporary theories that are not physical in the narrow sense, one collecting the physical quantities measured to track conscious states, one on older ideas of mind refined into something testable, and one on where consciousness came from. Part II tests nine anomalous claims against physics, and Part III builds nine constructions of its own: the eighth asks whether consciousness is faint here or strong where it resides, and the ninth asks why anyone should take it as fundamental at all and what kind of thing it would be. Every section is in one format: status, core formula, predictions and falsifiers, evidence, criticism and five runnable Python toys, 195 in all. Every claim in the properties, predictions and evidence lists is labelled by how well it is supported. Read against each other, the theories share one testable structure: nearly all need a threshold for consciousness, and they disagree on whether it is a fold with hysteresis or a continuous switch, which an anaesthesia dose ramp can decide. On current evidence, the anomalies examined here need no new physics.

It is a working draft toward a paper. Every claim in a section's properties, predictions and evidence lists carries one of four labels, and so do each section's status line and each toy. The plain summaries and the criticism lists report context and objections in prose and carry no tags. The labels matter more than the prose:

| Label | Meaning |
|---|---|
| **Established** | Accepted physics or neuroscience, backed by replicated data. |
| **Contested** | A serious scientific proposal with real evidence on both sides. |
| **Speculative** | Coherent and sometimes testable, but with little or no supporting data. |
| **Proposed here** | New in this study. Extrapolation or model-building, not a finding. |

In lists and tables the labels are shortened to tags at the start of a claim: **[E]** Established, **[C]** Contested, **[S]** Speculative, **[P]** Proposed here. Sections 11 and 13 keep their own status lines (Historical; Not supported by current evidence), which are not raised by any tag inside them. Sections 16, 18, 19 and 20 are "mixed, labelled line by line", section 12 is "mixed" and section 17 is "analysis of this study"; their claims carry the four labels.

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

Every section has a **constraint ledger** against this box, just before its "In light of the others" subsection: which items it keeps, which it bends, and the cost of bending them. A constraint can appear in both columns, and in eleven sections it does: an idea can keep a constraint on one reading and bend it on another, so the ledger names the reading. Section 3 keeps F5 for the interpretations and bends it only for consciousness-dependent collapse; section 13 keeps F5 except in the non-equilibrium framework. Four ledgers do not use those three columns at all, because the question they answer is per constraint rather than per theory: sections 32 and 33 set each constraint against each reading of the claim, and sections 34 and 35 set each against what it rules out and what survives. A ledger that reads "none, provided" or "none, unless" is a conditional none, and its cost column says what the condition owes.

Sources are cited as (Author year) and listed in [Sources](study/sources.md#sources). Earlier drafts marked entries `*verify*` where a detail had been cited from background knowledge and not re-read; this draft carries none, and the gate `python tools/check_verify.py --reconcile` fails while any remain and also checks the text and Sources against each other in both directions. Where a source still could not be read, its entry in Sources says so in plain words.

## Contents

- [Start here](study/start-here.md)
- [Shared notation and glossary](study/notation.md)
- [Find your idea](study/find-your-idea.md)
- [Reading paths](study/reading-paths.md)
- [Three levels: eight concepts to start from](study/three-levels.md)
- [Keep in mind](study/keep-in-mind.md)
- [When physics had to catch up](study/when-physics-had-to-catch-up.md)
- [How this study was put together](study/methods.md)
- [Part I: Theories of consciousness](study/part-i.md)
  - [1. Orchestrated objective reduction (Orch OR)](study/01-orch-or.md)
  - [2. Integrated information theory (IIT)](study/02-iit.md)
  - [3. Observer-based quantum mechanics](study/03-observer-quantum.md)
  - [4. Electromagnetic field theories (CEMI)](study/04-cemi-field.md)
  - [5. Global neuronal workspace (GNW)](study/05-global-workspace.md)
  - [6. The free-energy principle and predictive processing](study/06-free-energy.md)
  - [7. Panpsychism and the combination problem](study/07-panpsychism.md)
  - [8. Tegmark: decoherence numbers and consciousness as a state of matter](study/08-tegmark-decoherence.md)
  - [9. Consciousness-first theories](study/09-consciousness-first.md)
  - [10. Awareness versus consciousness](study/10-awareness-vs-consciousness.md)
  - [11. Abandoned and fringe physics that touched on mind](study/11-abandoned-physics.md)
  - [12. Speculative frontiers: information, geometry and quantum biology](study/12-speculative-frontiers.md)
  - [25. Higher-order theories and perceptual reality monitoring](study/25-higher-order.md)
  - [26. Recurrent processing theory](study/26-recurrent-processing.md)
  - [27. Illusionism and the meta-problem](study/27-illusionism-meta-problem.md)
  - [28. Affect, the brainstem and the body](study/28-affect-brainstem-body.md)
  - [29. Altered states: psychedelics, meditation, sleep and dreams](study/29-altered-states.md)
  - [30. Who is conscious: animals and machines](study/30-animals-and-machines.md)
  - [31. Measured correlations: which physical quantities track conscious states](study/31-measured-correlations.md)
  - [34. Older ideas of mind, refined into something testable](study/34-older-ideas-refined.md)
  - [35. Where consciousness came from: three clocks, two shapes, and what would settle it](study/35-where-consciousness-came-from.md)
- [Part II: Anomalous claims tested against physics](study/part-ii.md)
  - [13. Telepathy and remote viewing, treated as if true](study/13-telepathy-remote-viewing.md)
  - [14. The near-death tunnel](study/14-nde-tunnel.md)
  - [17. The NDE tunnel against known physics: a trait-by-structure comparison](study/17-tunnel-physics-comparison.md)
  - [20. Surprising results in psychology: what physics they would point to, and what they point to so far](study/20-psychology-anomalies.md)
  - [22. If telepathy worked instantly at any distance: what physics would need](study/22-instant-telepathy-physics.md)
  - [32. If knowing reached past events and the distant present: what record would be read](study/32-witnessing-past-and-present.md)
  - [33. If the whole package were true, which universe would it have to be](study/33-which-universe.md)
  - [38. Hauntings, taken apart](study/38-hauntings.md)
  - [39. What people were told](study/39-what-they-were-told.md)
- [Part III: Constructions proposed in this study](study/part-iii.md)
  - [15. A proposed base mathematics for the tunnel](study/15-tunnel-framework.md)
  - [16. Consciousness and the black hole: what happens to a mind that falls in](study/16-black-hole.md)
  - [18. Spacetime and consciousness: why a view from outside time would still look like being there](study/18-spacetime-and-located-views.md)
  - [19. Biology meets cosmology: the same thing in different physics, or only a likeness?](study/19-biology-meets-cosmology.md)
  - [21. One fundamental consciousness, many universes: a hypothesis examined](study/21-one-mind-many-universes.md)
  - [23. Consciousness and higher dimensions: down from a higher space, or up from a lower one](study/23-higher-dimensions.md)
  - [24. Properties of consciousness we can only partly observe](study/24-hidden-properties.md)
  - [36. Subtle here, or strong where it resides](study/36-subtle-or-sampled.md)
  - [37. Why fundamental at all, and what it would be](study/37-why-fundamental.md)
- [New concepts from cross-links](study/cross-links.md)
- [Synthesis: where the theories meet, where they clash, and what a unified account must explain](study/synthesis.md)
- [The claims this study rests on](study/claims.md)
- [The interface: where anything from elsewhere would have to arrive](study/interface.md)
- [The profile: what the clues would say about it, if they are clues at all](study/profile.md)
- [Frontier watch: recent work, and where it could lead](study/frontier.md)
- [Open checks before publishing](study/open-checks.md)
- [Limitations](study/limitations.md)
- [Sampler equations](study/samplers.md)
- [Running the toys, repository layout and citation](study/running.md)
- [Sources](study/sources.md)
