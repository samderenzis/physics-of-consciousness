## 28. Affect, the brainstem and the body

**Status: Contested.** That arousal depends on the upper brainstem is **Established** clinical neurology; that feeling, and with it consciousness, starts there and in the body's regulation is the contested claim.

### Plain summary

Most theories in this study start from vision and the cortex. A second tradition starts from feeling. Jaak Panksepp traced basic emotional systems (seeking, fear, rage, care, play and others) to subcortical circuits shared by all mammals (Panksepp 1998). Antonio Damasio argued that the self begins as a map of the body's state, built in the brainstem and insula (Damasio 1999; Parvizi & Damasio 2001). Bjorn Merker pointed out that children born without most of the cortex (hydranencephaly) still show emotion, orient to events and prefer some things to others, and argued that the upper brainstem is enough for a basic form of consciousness (Merker 2007).

Mark Solms and Karl Friston joined this to the free-energy principle (section 6). An organism must keep a few variables (blood sugar, temperature, oxygen) inside narrow bounds. Feelings are how the brainstem registers whether it is succeeding: things feel good when prediction errors about these needs are falling and bad when they are rising (Solms & Friston 2018; Solms 2021). On this view consciousness is first of all affect, and the cortex adds detailed content to a subject that already feels. Anil Seth's version puts the weight on interoception, the brain's predictions of signals from the heart, gut and lungs (Seth 2013; Seth 2021).

### Core formula

Free energy is approximated by the precision-weighted error on homeostatic variables $v_i$ with set points $\mu_i$ and precisions $\pi_i$:

$$F=\tfrac12\sum_i \pi_i\ (v_i-\mu_i)^2,\qquad V=-\frac{dF}{dt}$$

- $V$ is valence: positive when $F$ is falling, negative when it is rising (Joffily & Coricelli 2013 define emotional valence as the rate of change of free energy).
- Feeling as precision-weighted interoceptive error: in a predictive coder each channel's weight is its Kalman gain $K=P/(P+R)$, with steady-state prior variance $P=\big(Q+\sqrt{Q^2+4QR}\big)/2$ for a channel with drift variance $Q$ and sensory noise $R$. When the body becomes less predictable ($Q$ rises), more of the updating goes to body signals.

### Extrapolated properties

- **[C]** Relief is felt on the way back, not on arrival: in toy 28.1 valence is negative before the peak of a need and positive in the 28 steps after it, while 10 steps after the peak free energy is still 0.88 of a peak of 1.19 for hunger and 0.16 of a peak of 0.31 for heat, so relief starts when the need is only about a quarter and about half of the way back.
- **[C]** Attention moves to the body when the body is unpredictable: in toy 28.2 the share of updating on body signals rises from 21 % to 67 % as interoceptive volatility rises from 0.01 to 2, with the outside scene unchanged.
- **[C]** Under the brainstem-first wiring, removing cortex leaves arousal (0.81 against 0.86 intact) and orienting (0.28 against 0.26), while removing the upper brainstem silences an intact cortex (mean activity 0.02) (toy 28.3). These numbers restate the wiring assumed; they are not a test.

### What it shares with the cardiac-arrest work, and what the pair predicts [S]

This section holds that affect and the brainstem carry the core of experience and that cortex elaborates it. Section 14 reports the one natural experiment that puts cortex under severe stress while the brainstem is relatively spared, cardiac arrest, where normal delta, theta and alpha activity appeared as long as 35 to 60 minutes into resuscitation with mean brain oxygenation at 43 per cent (Parnia et al. 2023). The two sections share what neither states: a prediction about the content of whatever is experienced there. If the brainstem and affect carry the core, experience during arrest should be affect-laden and body-centred, with visual and narrative detail thinner than in ordinary memory. If cortex carries it, the reports should be visually rich or absent, not affectively rich and visually thin. The reports already collected can be scored for that split without any new recording, which makes this the cheapest joint test in the study, and the scoring has to be blind to the hypothesis because the categories are easy to read into a transcript.

### Predictions and falsifiers

- **[C]** Damage to the upper brainstem (reticular formation, periaqueductal grey) should abolish consciousness even with cortex intact, and large cortical loss should leave affect and orienting. Parvizi and Damasio (2001) review coma-causing brainstem lesions consistent with the first half.
- **[C]** If people or animals with little or no cortex show no signs of affect or preference under careful testing, the brainstem view fails; if a cortex-sparing brainstem lesion leaves full consciousness, it also fails.
- **[P]** Neural responses to one's own heartbeat should predict perception and feeling. Toy 28.4 shows why this is tested across groups: a heartbeat-evoked response 50 % larger on detected trials needs about 2,741 trials in one person for 80 % power. Toy 28.5: linking heartbeat-tracking accuracy to emotional intensity at a true correlation of 0.3 needs 119 participants with a reliable measure and 216 with a reliability of 0.5.

### Evidence for

- **Peer-reviewed.** **[E]** Small lesions of the upper brainstem tegmentum cause coma, while large cortical lesions often do not (Parvizi & Damasio 2001).
- **Peer-reviewed.** **[C]** Children with hydranencephaly, with little cortex, show emotional responses, orienting and preferences (Merker 2007, with commentary disputing what this shows).
- **Peer-reviewed.** **[C]** The neural response to heartbeats just before a faint visual grating predicted whether it was detected (Park et al. 2014, abstract read).
- **Peer-reviewed.** **[C]** Heartbeat-tracking accuracy, confidence in it and how well the two agree are separable traits (Garfinkel et al. 2015, N = 80), so "interoceptive ability" is not one thing.

### Criticism

- Behaviour without cortex may be reflexive; Merker's critics argue that preference and orienting do not show experience, any more than a thermostat's regulation shows feeling.
- The valence formula fits after the fact: almost any change can be described as falling or rising free energy, and the theory has to say in advance which variables and precisions count (the same worry as for section 6).
- Heartbeat-detection tasks are confounded by prior beliefs about heart rate and by the counting method, so evidence linking interoception to feeling is less firm than often claimed.
- Brainstem views explain arousal and basic affect better than detailed content; they need the cortical theories for the rest.

### Further in

**What this section left out.** The edge. The formula measures how far each need is from its set point. It treats a step toward comfort in the middle of the range much like a step back from death.

**Newer results.**
- **Peer-reviewed.** **[C]** Devor and Baron (2026, abstract read) argue from pain that experience is made in the brainstem, with the cortex adding detail.
- **Peer-reviewed.** **[C]** The thalamus result in section 5 fits this theory better than it fits the workspace.
- **Peer-reviewed.** **[E]** A review finds the good-or-bad side of experience almost absent from tests of theories: in at most 4 of 30 publications (Svet & Perera Molligoda Arachchige 2026, abstract read).
- **Preprint.** **[S]** Two close relatives of the new term here are already in print. One ties feeling to the logarithm of how much an agent's options grow or shrink (Balduzzi 2026, arXiv:2610.26350 [preprint], abstract read). The other ties it to distance from the edge of survival, without the logarithm.

**Strongest case.** It says what experience is *for*, and it starts where life does. In the odds toy it comes out on top most often, 24 % of the time, but half of that rests on a split-brain result now in dispute. Without it the figure is 10 %.

**Worst problem.** Its best evidence, children and animals without a cortex who act as if they feel, can't be checked by asking them.

**One term further.** Toy 85.1 measures feeling by distance from the edge. **[P]**

**Beside the author's picture.** It clashes on two points as a theory of consciousness and on none as a theory of awareness. It agrees that consciousness is older than the self and comes in levels.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Homeostasis and interoception are ordinary physiology. |

### In light of the others

**What only this view says.** Consciousness starts with feeling, not seeing, and its root is in the upper brainstem's regulation of the body. Valence has a formula: the rate at which homeostatic error is falling.

**What it shares.** It is the free-energy principle (section 6) applied to the body's own variables. G-LOC (sections 16 and 17) is a case in point: when blood leaves the brain under high g, experience changes in a fixed order, a direct effect of body physiology on consciousness. The hypoxic cortical model of near-death tunnels (section 14) makes the same link between bodily state and experience in a dying brain.

**Where it conflicts.** With every cortical theory, global workspace (section 5), higher-order (section 25) and recurrent processing (section 26), on where consciousness begins. With illusionism (section 27), for which feelings are representations of bodily states with no extra felt quality. With machine-consciousness claims (section 30): if consciousness needs a body with something at stake, a system without homeostatic needs lacks its root.

**Added in version 1.10.0.** On $V=-dF/dt$ any stretch of time that ends where it began adds up to exactly nothing, whatever happened in it. That is a fact about the formula and has not been stated here before. Section 56 adds the smallest term that would let order count, and section 58 follows what it would mean for a day.

### Toys

<!-- TOYS 28 -->
