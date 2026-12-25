# Physics and the origin of consciousness: a working study

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25642966.svg)](https://doi.org/10.5281/zenodo.25642966)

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

Sources are cited as (Author year) and listed in [Sources](#sources). Earlier drafts marked entries `*verify*` where a detail had been cited from background knowledge and not re-read; this draft carries none, and the gate `python tools/check_verify.py --reconcile` fails while any remain and also checks the text and Sources against each other in both directions. Where a source still could not be read, its entry in Sources says so in plain words.
