## 29. Altered states: psychedelics, meditation, sleep and dreams

**Status: Established phenomena, Contested accounts.** The changes in brain signals under psychedelics, sleep and anaesthesia are well replicated; what they show about consciousness is argued over.

### Plain summary

Altered states are the closest thing consciousness science has to an experiment on its own subject: they change experience reliably, on demand, in people who can report. Four bodies of work matter here.

**Psychedelics.** Psilocybin, LSD and DMT make brain signals less predictable. Robin Carhart-Harris's "entropic brain" hypothesis links the richness of experience to the entropy of brain activity (Carhart-Harris et al. 2014). Michael Schartner and colleagues found that the Lempel–Ziv complexity of MEG signals rose under psilocybin, ketamine and LSD, above normal waking (Schartner et al. 2017). In the REBUS model ("relaxed beliefs under psychedelics"), the drugs lower the precision of high-level priors so that bottom-up evidence can revise them (Carhart-Harris & Friston 2019). Selen Atasoy's group described brain activity as a mix of "connectome harmonics", the standing-wave patterns of the brain's wiring, and found that LSD shifts energy toward finer patterns and widens the repertoire (Atasoy, Donnelly & Pearson 2016; Atasoy et al. 2017).

**Sleep and dreams.** In NREM sleep people sometimes report dreams and sometimes nothing. Francesca Siclari and colleagues found that dreaming, in both NREM and REM sleep, went with less low-frequency activity in a posterior "hot zone" (Siclari et al. 2017). Anaesthesia lowers the complexity of the brain's response to a magnetic pulse; ketamine, after which people often report dreams, keeps it high (Casali et al. 2013).

**Meditation.** Experienced meditators report states of "pure awareness" with little or no content, which Thomas Metzinger has surveyed as minimal phenomenal experience (Metzinger 2020; section 10).

**Geometric hallucinations.** Drugs and flickering light produce tunnels, spirals and lattices (the "form constants"), which have a mathematical explanation: patterns that form in visual cortex when its excitability crosses a threshold, seen through the log-polar map from cortex to visual field (Ermentrout & Cowan 1979; Bressloff et al. 2001; section 14).

### Core formula

**Lempel–Ziv complexity.** Binarise a signal's amplitude envelope at its median and count the distinct phrases $c(n)$ found by the LZ76 parser (Lempel & Ziv 1976); normalise by the value for a random string, $C=c(n)\ \log_2 n/n$.

**REBUS.** A Gaussian belief update weights prior and evidence by their precisions,

$$\mu_{\rm post}=\frac{\pi_{\rm prior}\ \mu_{\rm prior}+\pi_{\rm data}\ x}{\pi_{\rm prior}+\pi_{\rm data}}$$

and REBUS says psychedelics lower $\pi_{\rm prior}$ at the top of the hierarchy.

**Connectome harmonics.** The graph Laplacian $L=D-A$ of the connectome ($A$ the adjacency matrix, $D$ the degrees) has eigenvectors $\psi_k$ with eigenvalues $\lambda_k$; activity is written $x=\sum_k a_k\psi_k$, and the share of power at large $\lambda_k$ measures how fine-grained it is.

**Form constants.** Near threshold the RMS amplitude of a cortical stripe pattern grows as $A=\sqrt{2\mu/3}$ with reduced gain $\mu=(g-g_c)/g_c$ (in the Swift–Hohenberg normalisation a stripe $a\cos kx$ has peak amplitude $a=\sqrt{4\mu/3}$, whose RMS is $A$). Stripes $\cos(k_x\ln r)$ on cortex, with $r$ now the radius in the visual field, become rings whose successive radii have the fixed ratio $e^{2\pi/k_x}$, so the rings are evenly spaced in $\ln r$.

### Extrapolated properties

- **[E]** Lempel–Ziv complexity reads back an ordering of states: in toy 29.1 it is 0.079 for the anaesthesia generator, 0.164 for NREM, 0.548 for waking and 0.857 for the psychedelic generator. The ordering is built into the generators; the toy shows the size of the gaps the measure gives.
- **[C]** Lower prior precision lets evidence revise a stuck belief, and the change outlasts the session: in toy 29.2, with prior precision 0.5 the belief revises halfway in 22 trials (more than 80 at precision 8) and stays revised after precision is restored (2.46 against 1.10 after 40 more trials).
- **[C]** A flatter harmonic spectrum: in toy 29.3, on a 100-node small-world graph, raising the spectral width moves the energy above the median eigenvalue from 3.2 % to 24.7 % and the entropy of mode power from 4.77 to 6.29 bits (of 6.64 possible).
- **[E]** Tunnels from stripes: in toy 29.4 the pattern appears above threshold with amplitude 0.183 at 1.05 times threshold and 0.447 at 1.3, and the rings have a radius ratio of 1.691 ± 0.012 against the predicted 1.688.

### Predictions and falsifiers

- **[C]** Complexity should track the presence of experience across states, not wakefulness or behaviour: high in dreaming sleep and ketamine anaesthesia, low in dreamless sleep and propofol. In toy 29.5 (invented values matched only in direction) one complexity threshold sorts 88.2 % of trials by whether experience is reported.
- **[C]** Psychedelic complexity rises above waking (toy 29.5: above the waking mean on 99 % of trials). A threshold rule calls that "more conscious", which is the contested reading; a finding that complexity rises without any change in reported experience would undercut it.
- **[P]** **Tunnels from psychedelics or flicker, with no threat of death, are section 15's test T2.** The cortical model (section 14) predicts the same tunnels as in near-death reports; the throat framework predicts they are rare without loss of the coupling $\kappa$. Ring spacing in such reports is test T4: the cortical model predicts rings evenly spaced in $\ln r$, as in toy 29.4, while the throat gives one or two thin rings at the edge of the window (section 15). Lab tunnels can be produced with consent and described at once, so T2 is the cheapest of the tunnel-framework tests to run. With section 15's placeholder rates it needs about 9 well-documented reports, or 275 if the two models are only a quarter as far apart (toy 15.5).

### Evidence for

- **Replicated.** **[E]** Lempel–Ziv signal diversity rose under psilocybin, ketamine and LSD compared with placebo (Schartner et al. 2017).
- **Replicated.** **[E]** The perturbational complexity index separates conscious from unconscious conditions in sleep, anaesthesia and brain injury (Casali et al. 2013).
- **Peer-reviewed.** **[C]** Dreaming in NREM and REM sleep was associated with lower low-frequency power in a posterior hot zone (Siclari et al. 2017, abstract read).
- **Peer-reviewed.** **[C]** LSD increased the energy of high-frequency connectome harmonics and widened their repertoire (Atasoy et al. 2017, abstract read).
- **Peer-reviewed.** **[C]** In 13 volunteers, DMT produced experiences that scored as near-death experiences on a standard scale (Timmermann et al. 2018), which bears directly on test T2.
- **Peer-reviewed.** **[E]** Losing consciousness and regaining it are not mirror images, and the asymmetry has a number. In 48 mice the halothane EC50 for induction, taken as loss of the righting reflex, was 0.77 % atm (95 % CI 0.76 to 0.77) against 0.27 % atm (0.25 to 0.28) for emergence, a ratio of 2.85, and for isoflurane 0.90 against 0.83. Brain concentrations at the induction EC50 were always significantly higher than at emergence, so the gap is not the anaesthetic lagging behind the tissue, and a single potassium-channel mutation in flies collapsed the loop without touching uptake or metabolism. The Hill slopes differ too, 30.9 for induction against 3.7 for emergence in mice, which the authors read as it being harder to reconstitute a conscious state than to disrupt one (Friedman et al. 2010, full text read).

### Criticism

- "More complex" is not "more conscious": complexity can rise with noise, and psychedelic states may be different rather than richer. The measures also depend on preprocessing choices.
- REBUS is a reading of the data through the free-energy framework; the precision of a "high-level prior" has not been measured directly.
- Connectome-harmonic results depend on the chosen connectome and on how activity is projected onto it.
- The slowing exponent this section contributes to the synthesis is not a measurement. The amplitude equation $\dot A = rA - \tfrac32 A^3$ has a closed-form time to reach 90 % of its steady value, $t=(1/2r)\ln[(2r/3a_0^2-1)/(1/0.81-1)]$, so the time scales as $1/r$ times a logarithm of wherever the amplitude started. Fitting a power law to it returns $z=1-1/(\ln r+C)$, which is 0.914 from $a_0=10^{-3}$, 0.855 from $10^{-2}$ and 0.938 from $10^{-4}$, so the 0.91 in the synthesis records a starting amplitude nobody measured and the exponent itself is 1 (`tools/recurring_structure.py`, **Derived here**).
- Meditation reports come from trained, motivated practitioners. Minimal phenomenal experience is still defined by report, though a brain signal has now been shown to go with one part of it, the loss of a viewpoint (Trautwein et al. 2024).
- **[C]** Signal variety is not a simple reading of how rich experience is. It rose as content fell in one practitioner of deep absorption (Chowdhury et al. 2025) and in monks (Pascarella et al. 2025), against what this section expects of emptier states (section 43).

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Pharmacology, sleep and neural pattern formation are ordinary neuroscience. |

### In light of the others

**What only this view says.** Experience can be changed on purpose and the changes measured: complexity, precision and harmonic spread move together with reports. It is the study's main source of within-person, repeatable tests.

- **Derived here.** **[D]** The same asymmetry in humans, measured on 600 surgical recordings, is 2.53 ug/mL of propofol, and it goes when the dose is read 75 s earlier going in and later coming out, which is inside the averaging window of the monitor that marks the crossing ([section 97](#97-the-switch-tested-on-a-thousand-surgeries)). It is not a second piece of support for neural inertia, and the mouse result, which was corrected for brain concentration, still is.

**What it shares.** REBUS is the free-energy principle (section 6) with one parameter changed. The form constants are section 14's cortical model of near-death tunnels, and lab tunnels are section 15's tests T2 and T4. Complexity measures are cousins of IIT's $\Phi$ (section 2) and of PCI. Ketamine and dreams are cases of experience without behaviour, which section 10 needs. The onset of form constants at a gain threshold is one more onset in "Recurring unexplained structure".

**Where it conflicts.** REBUS and FEP use the same mathematics for different targets: FEP says brains minimise prediction error, REBUS says psychedelics let it run high on purpose. Complexity-based readings conflict with global workspace theory (section 5), which ties consciousness to a stable broadcast rather than to diversity. The throat framework (section 15) is in direct conflict wherever lab tunnels match near-death tunnels.

**Added in version 1.10.0.** Section 55 has a case that counts against variety as a gauge of richness: reports of trance ran nearly three times as long as reports of rest while the variety of the signal fell.

### Toys

<!-- TOYS 29 -->
