## 26. Recurrent processing theory

**Status: Contested.** The two-stage picture of visual processing (a fast feedforward sweep, then recurrent feedback) is **Established**; the claim that local recurrence in sensory cortex is enough for experience is the contested part.

### Plain summary

Victor Lamme's recurrent processing theory (RPT) starts from how vision unfolds in time. A new image triggers a feedforward sweep that climbs the visual hierarchy in about 100 ms and extracts features and categories without any experience. Then higher areas feed back to lower ones and lower areas re-excite higher ones. This recurrent processing binds features, separates figure from ground and, Lamme argues, is what makes a content experienced (Lamme & Roelfsema 2000; Lamme 2006). Recurrence that stays local, inside visual cortex, gives phenomenal experience. Recurrence that spreads to frontal and parietal areas adds access, report and memory, the stage global workspace theory (section 5) describes.

So RPT draws the line where section 10 draws it: experience without access is possible, and it is local recurrence that cannot (yet) be reported.

### Core formula

The toys use rate models with conduction delays. In toy 26.2 a V1 target channel $r$, a mask channel $m$ and a higher area $h$ obey

$$\tau\,\dot r=-r+\tanh\!\big[\max\big(0,\;s(t)+g\,h(t-d)-k_{\rm m}\,m(t)\big)\big],\qquad \tau_h\,\dot h=-h+r(t-d)$$

- $s(t)$: the 20 ms target; $m$ follows the mask input with time constant $\tau$; $\tau=10$ ms, $\tau_h=30$ ms, delay $d=10$ ms each way, feedback gain $g=1.6$, mask inhibition $k_{\rm m}=4$ (chosen, not fitted).
- With $g=0$ the model is feedforward only. With $g>0$ the late part of the response is sustained by the loop through $h$; visibility is read from the loop's peak through a sigmoid.
- A local loop of strength $w_\ell<1$ amplifies its input by $1/(1-w_\ell)$. RPT's verdict "experienced" is a threshold on that local amplification; GNW's is ignition of a separate global node (toy 26.4).

### Extrapolated properties

- **[E]** Figure-ground modulation in V1 starts after the first response: in toy 26.1 the response begins at 42.5 ms and the modulation at 78.0 ms, 35.5 ms later, close to the 30 to 40 ms Lamme (1995) recorded in monkey V1.
- **[C]** Backward masking cuts the recurrent loop, not the feedforward sweep: in toy 26.2 the feedforward peak is 0.659 at every mask delay while visibility rises from 0.03 at 20 ms to 0.83 at 140 ms, crossing 50 % at 115 ms.
- **[E]** Filling-in runs from the boundary inward: in toy 26.3 the centre of a figure lags its edge by 5.5, 18.0, 30.0 and 41.5 ms for widths 10, 20, 30 and 40 units, a linear spread.
- **[C]** RPT and GNW disagree only in a band: in toy 26.4 (local gain 2.5) RPT calls a stimulus experienced from strength 0.205, GNW only from 0.300, so the two verdicts differ for 8 % of the stimulus range shown. All the tests that can separate the theories live in that band.

### What it shares with the criticality work, and what the pair predicts [S]

Recurrent processing says that feedback sweeps, not feedforward ones, are what make a representation conscious. Section 19 measures a different thing entirely, the statistics of avalanches in cortical activity (Beggs & Plenz 2003), and the two share a quantity neither names: how much of the network dynamics the feedback pathways carry. If recurrence is what matters, then blocking feedback should move the avalanche exponents, because the feedback is a large part of what puts the network near its critical point. If criticality is incidental to consciousness, blocking feedback should abolish report while leaving the exponents where they were. That is a clean separation and nobody has run it: the published work either measures exponents without disrupting feedback or disrupts feedback without measuring exponents. The joint test is stimulation targeted at feedback pathways with avalanche statistics recorded throughout, and section 19 already prices the sample size such a measurement needs.

### Predictions and falsifiers

- **[C]** Conditions that leave the feedforward sweep intact but abolish recurrence (masking, anaesthesia, inattention) should remove experience; conditions that leave recurrence intact without frontal involvement should leave experience in place. **Sized here:** this section's own no-report design gives the number, and the falsifier had not cited it. For a per-trial effect of 0.1 standard deviations, 200 trials each from 14 participants give 80 % power, and between-person variation sets a floor of 8 participants however many trials each gives, so the design is cheap in people and expensive in trials (**Derived here**, toy 26.5).
- **[C]** If no-report experiments find that local recurrence in visual cortex occurs on trials participants later deny seeing, and nothing else distinguishes those trials, RPT's sufficiency claim fails. If every marker of experience tracks frontal access, it also fails.
- **[P]** The design to run is a no-report masking study with a recurrence marker (late V1 modulation) as the dependent measure, at the size given in the first line above: 14 participants with 200 trials each (toy 26.5).

### Evidence for

- **Replicated.** **[E]** In monkey V1, responses to texture figures are enhanced 30 to 40 ms after response onset, a modulation that depends on feedback (Lamme 1995).
- **Peer-reviewed.** **[C]** In human EEG, a backward mask left the early feedforward signals of a figure intact but removed the later recurrent signals, and only the recurrent signals tracked whether the figure was seen (Fahrenfort, Scholte & Lamme 2007, abstract read).
- **Peer-reviewed.** **[E]** Magnetic stimulation over human motion area MT+/V5 and then over V1 shows that the backward projection from V5 to V1 acts early and is critical for awareness of visual motion (Pascual-Leone & Walsh 2001, abstract read). A second study found that awareness of activity in V5 depends on how much activity there is in V1, so the back-projection changes what V1 holds while V1 decides whether it reaches awareness (Silvanto et al. 2005, abstract read). Both are causal rather than correlational, which is why this section leans on them. Falsifier: awareness of motion surviving the same V1 interruption at the same delay.
- **Peer-reviewed.** **[C]** No-report paradigms (Tsuchiya et al. 2015) find many correlates of experience in posterior cortex without frontal activity, which RPT reads as support.

### Criticism

- The main objection is that RPT's "phenomenal but unreported" experience cannot be checked: if the participant says they saw nothing, on what grounds is local recurrence called experience? Cohen and Dennett (2011) press this against overflow in general (section 10).
- Recurrence is everywhere in the brain, including in unconscious processing; the theory needs a measure of *how much* or *what kind* of recurrence suffices, and none is agreed.
- The unfolding argument (Doerig et al. 2019; section 30) applies here as it does to IIT: any recurrent network can be replaced by a feedforward one with the same behaviour for a fixed time, so no behavioural test can decide whether recurrence as such matters.

### Further in

**What this section left out.** What a loop is good for. An unrolled copy gives the same answers, so the loop's advantage isn't in the answers. It is that the same cells get used again.

**Newer results.**
- **Peer-reviewed.** **[C]** The unfolding argument has a gap. If connections change quickly while a network runs, no fixed one-way copy can stand in for it (O'Reilly-Shah, Selvitella & Schurger 2026, abstract read). Loops that *learn as they go* are out of the argument's reach. The authors stress that this shows the question can be tested, not that loops matter.
- **Peer-reviewed.** **[C]** Tones that people hallucinated showed the early marker of awareness and not the late one (Filimonov et al. 2025, abstract read). With He et al. 2026 (section 5) that is two results in this theory's favour.
- **Preprint.** **[C]** One against: the re-analysis in section 5 found that feedback *within* the back of the brain did not last as long as the picture did (Bandara, Rowe & Garrido 2026 [preprint]).

**Strongest case.** It explains why there can be more in experience than anyone can report, and the early marker keeps turning up where the late one doesn't.

**Worst problem.** It can't say how much looping is enough. Counting how often cells are used again doesn't help: a laptop chip beats a brain thirty million times over (toy 83.4).

**One term further.** Toy 83.4 tries that measure and sinks it. **[P]**

**Beside the author's picture.** It clashes on two points as a theory of consciousness and on none as a theory of awareness. It agrees with the author that being conscious needs no self looking on.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Recurrence is ordinary neural dynamics. |

### In light of the others

**What only this view says.** Experience is local recurrence in sensory cortex, after the first 100 ms, and needs neither frontal cortex nor report. It is the only view that puts the line between unconscious and conscious inside visual cortex.

**What it shares.** With IIT (section 2) it shares the posterior location and the emphasis on feedback; recurrence is what gives a system nonzero $\Phi$. With Block's overflow (section 10) it shares experience without access. With global workspace theory (section 5) it shares a two-stage picture, and differs only on which stage is experience. The masking threshold it explains is one more onset in "Recurring unexplained structure".

**Where it conflicts.** Higher-order theories (section 25) say prefrontal representation is needed and local recurrence is unconscious processing; this is the field's sharpest prefrontal-versus-sensory dispute. GNW (section 5) calls local recurrence "preconscious". Illusionism (section 27) denies there is unreportable phenomenal content to explain.

**Added in version 1.10.0.** Section 56 lets a signal come back turned as well as louder, so that only what returns unchanged stays. Section 57 tested whether news going round marks waking in mice, and it did not.

### Toys

<!-- TOYS 26 -->
