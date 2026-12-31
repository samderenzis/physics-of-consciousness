## 4. Electromagnetic field theories (CEMI)

**Status: Contested.** Ephaptic coupling (neurons influencing each other through the brain's own electric field) is **Established**. The claim that this field is consciousness is **Contested** at best.

### Plain summary

Every firing neuron moves charge, and the brain as a whole produces an electromagnetic field that EEG and MEG record. Johnjoe McFadden's conscious electromagnetic information (CEMI) field theory (2002, 2020) proposes that consciousness is the information in this field: neurons that fire in synchrony add their fields coherently, and that integrated field both is the experience and feeds back on neurons. Susan Pockett proposed a related identity theory, that consciousness is identical with certain spatiotemporal patterns of the brain's electromagnetic field (Pockett 2000). The appeal is that a field is naturally unified, so the binding problem gets a physical answer.

### Core formula

The field of a current dipole $\mathbf p$ at distance $r$ in direction $\hat{\mathbf u}$, in a medium of conductivity $\sigma$, summed over neurons:

$$\mathbf E(\mathbf r)=\frac{1}{4\pi\sigma}\sum_k\frac{3(\mathbf p_k\cdot\hat{\mathbf u}_k)\hat{\mathbf u}_k-\mathbf p_k}{r_k^3}$$

and the amplitude of $N$ oscillating sources with phases $\phi_k$,

$$A_N=\Big|\sum_{k=1}^{N}e^{i\phi_k}\Big|\ \approx\ \begin{cases}N & \text{synchronous}\\ \sqrt N & \text{random phases}\end{cases}$$

- $\sigma$: tissue conductivity, 0.3 S/m for grey matter; $\mathbf p_k$: current dipole moment of neuron $k$, in A m; $r_k$: distance. A neural source is a current dipole and not a charge dipole, and putting A m into the $1/4\pi\varepsilon_0$ form does not even give V/m, which is the error this page carried until v1.3.0.
- $A_N$: summed field amplitude; for $N=10^6$ synchrony gives a thousandfold stronger field (toy 4.1 shows the same $N$ against $\sqrt N$ scaling up to $N\approx3\times10^4$).

Synchrony itself can arise through the field. Toy 4.4 uses the Kuramoto model, in which oscillators with spread of natural frequencies $\sigma$ (Gaussian) lock above a coupling $K_c=2\sigma\sqrt{2\pi}/\pi$; with $\sigma=1$ the toy finds the order parameter rising from 0.05 below $K_c=1.596$ to 0.98 at strong coupling.

### Extrapolated properties

- **[C]** Conscious content would be carried by synchronous, field-generating activity; asynchronous firing, however intense, would be unconscious.
- **[C]** Two neural coalitions would compete through their fields, and a weak external field tuned to the right frequency and phase could tip the competition (toy 4.5 flips the winner only for an in-phase pulse at the resonant 46 Hz; an anti-phase pulse or one at 38 Hz does nothing).
- **[C]** Machines with the same computation but no integrated field would not be conscious.

### Predictions and falsifiers

- **[C]** Conscious perception should correlate with long-range synchrony more than with firing rate (McFadden 2020).
- **[C]** Weak, phase-matched external fields should alter perception or decisions; the field needed should match the brain's endogenous field strength (about 1 mV/mm, and 2 to 4 mV/mm at the peaks of the slow oscillation in anaesthetised ferret cortex, Fröhlich & McCormick 2010).
- **[C]** Disrupting field coupling without disrupting synapses should disrupt consciousness. Toy 4.3 prices it from both edges. A field above 1 mV/mm is such an intervention, and reaching it in a human brain needs 4 to 6 mA at the scalp, while conventional tACS and tDCS use 1 to 2 mA, so the usual dose falls short by a factor of 2 to 6 and a null below 4 mA tests the protocol rather than the theory. A second intracranial measurement puts the requirement lower: in ten epilepsy patients, 2 mA produced cortical fields reaching 0.8 V/m, which the authors call the lower limit of effectiveness in animal studies, so 1 mV/mm would take 2.5 mA, 1.6 to 2.4 times less than the first figure (Huang et al. 2017, abstract read). The likely reason is peak against target, since a peak somewhere in cortex is easier to reach than a stated field at a chosen place. Both readings are given because the conclusion survives either: a conventional 2 mA protocol falls short on both. The other edge cuts this theory: at a dose that does arrive, the field is changing spike timing directly, which every theory that cares about spiking also predicts, so a positive result is ambiguous as well. What separates them is the shape of the dose response, with the spiking change held fixed while the field's geometry is varied, and awareness expected to follow the geometry. That experiment has not been run, and this falsifier as it was written does not ask for it.
- **[C]** The brain's own field should act on its own neurons at its own strength, which is the step everything else here needs. The test is to take the field away and leave the synapses alone: record from cortex, play back an equal and opposite field, and watch the rhythm. In ferret slices, feedback of that kind cut the field's peak from 0.95 to 0.46 mV/mm and made the lengths of the rhythm's active and silent phases vary 11 % more (Fröhlich & McCormick 2010, 8 slices). **Refuted** if the same halving in an intact, awake cortex leaves spike timing and the rhythm's regularity unchanged in a sample that would have shown that 11 % at 80 % power. This tests whether the field matters at all, and scalp stimulation does not test it.

### Evidence for

- **Replicated.** **[E]** Ephaptic coupling is real: weak extracellular fields of the size the brain produces can entrain spike timing in cortical slices, most strongly below about 8 Hz (Anastassiou et al. 2011), and slow periodic activity in a mouse hippocampal slice crossed a complete cut at unchanged speed, failing only when the gap was widened to about 400 µm (Chiang et al. 2019). Modelling of auditory brainstem neurons finds field coupling "small but not negligible": millivolt-scale extracellular potentials shift spike thresholds and timing (Goldwyn & Rinzel 2016, arXiv:1508.01741). Toy 4.3 shows the mechanism: two leaky integrate-and-fire neurons whose spike-time offset falls from 13.6 ms to 0.8 ms as field coupling rises.
- **Peer-reviewed.** **[E]** In ferret neocortical slices, weak sinusoidal and naturalistic fields within the range of in vivo field strengths enhanced and entrained the slow oscillation, and a field fed back from the network's own activity changed that activity, direct evidence of a loop between neurons and their own field (Fröhlich & McCormick 2010). The full text gives the sizes: a field recorded in a living brain and played to the slices worked from 0.5 mV/mm and not at 0.25, against a natural peak of 2 to 4 mV/mm in the living animal.
- **Replicated.** **[E]** Conscious perception does correlate with long-range gamma synchrony in many studies, though this is also what GNW predicts (section 5).

### What the decisive test actually requires

Prediction 2 is the one that could settle this section, and it has a price in milliamps.
Vöröslakos et al. (2018) measured both halves of it in the same study, according to PubMed
([DOI](https://doi.org/10.1038/s41467-018-02928-3)).

- **Peer-reviewed.** **[E]** At least 1 mV/mm is needed to change neuronal spiking and
  subthreshold currents, measured with intracellular and extracellular recordings in rats.
- **Peer-reviewed.** **[E]** Applying current to the shaved scalp instead of under it lost
  80 $\pm$ 5 % of it, and the loss did not depend on the intensity: 2.14 mV/mm per mA
  transcutaneously against 17.01 mV/mm per mA subcutaneously, in 20 preparations each.
- **Peer-reviewed.** **[E]** In human cadavers the same comparison put the requirement at 4 to
  6 mA applied at the scalp to reach 1 mV/mm in brain tissue, and in living volunteers more
  than 4.5 mA was needed before occipital alpha amplitude moved reliably.
- **Derived here.** **[E]** Taking the loss as intensity independent, as the measurement found
  it, a conventional 1 mA protocol delivers 0.17 to 0.25 mV/mm and a 2 mA protocol 0.33 to
  0.50 mV/mm: between a sixth and a half of the threshold, a shortfall of 2 to 6 times (toy
  4.3). Falsifier: an intracerebral measurement in a living human showing a conventional
  protocol reaching 1 mV/mm after all. This one is about the dose, and says nothing about
  whether the brain's own field is strong enough.

What this settles. The mixed record of weak transcranial stimulation is what this arithmetic
predicts, so it is not evidence either way: a null result below about 4 mA tests the protocol
and not the theory, where the measure is single-cell spiking. For a network rhythm the margin is
thinner. Ferret slices began to respond between 0.25 and 0.5 mV/mm, and a 2 mA protocol delivers
0.33 to 0.50, so a well-powered null on a rhythm at 2 mA would count for more than one on spiking. It also tells anyone who wants to run the test what to build, which is the
intersectional short pulse method the same paper describes, or any other way of putting 4 to
6 mA into the cortex without burning the scalp. Until something does, prediction 2 stands
untested rather than failed, and this section's status stays where it is.

### Why the threshold sits where it does

The 1 mV/mm figure reads as a quirk of one experiment until you ask what sets it. A neuron is
a measuring instrument, and no instrument resolves a signal below its own noise in a single
look. Comparing the two needs a conversion: how far a field of 1 mV/mm moves the voltage across
a neuron's membrane. This page guessed that until 26 December 2026, by taking the drop across a
10 µm cell body, which is 0.01 mV. It has been measured, and the answer is about twelve times
larger, because a neuron is not a ball: its dendrites run for hundreds of micrometres and the
whole cell collects the field along them.

- **Peer-reviewed.** **[E]** A steady field of 1 mV/mm along the cell moves the soma of a rat
  CA1 pyramidal neuron by 0.12 $\pm$ 0.05 mV (Bikson et al. 2004), according to PubMed
  ([DOI](https://doi.org/10.1113/jphysiol.2003.055772)), and of a CA3 one by 0.18 mV (Deans,
  Powell & Jefferys 2007, [DOI](https://doi.org/10.1113/jphysiol.2007.137711)). In deep-layer
  ferret neocortex 2 mV/mm moved it 0.49 $\pm$ 0.12 mV, which is 0.245 mV for each mV/mm
  (Fröhlich & McCormick 2010, [DOI](https://doi.org/10.1016/j.neuron.2010.06.005)), and the most
  sensitive layer 5 cell in rat motor cortex reached 0.49 (Radman et al. 2009,
  [DOI](https://doi.org/10.1016/j.brs.2009.03.007)). All of these are slices and steady fields.
  At 50 to 60 Hz the coupling falls to about 0.4 of its steady value (Deans et al. 2007).
- **Derived here.** **[E]** The lowest floor there is comes from Johnson-Nyquist noise across the
  membrane's resistance, $V_{\mathrm{rms}}=\sqrt{4k_BTRB}$. Across 100 M$\Omega$ in a 100 Hz band
  at 310 K that is 13.1 $\mu$V, which at the CA1 coupling is a field of 0.11 mV/mm (toy 4.3). Over
  the textbook spread of input resistance (50 to 300 M$\Omega$) and membrane bandwidth (30 to
  300 Hz), and the $\pm$0.05 on the coupling, it runs 0.03 to 0.56 mV/mm. So a field of 1 mV/mm
  is about nine times above the thermal floor, not at it.
- **Peer-reviewed.** **[E]** Thermal noise is the floor only in principle. Channel noise, from
  the random gating of ion channels, is the dominant electrical noise in CNS neurons, and
  Johnson and shot noise are reported three orders of magnitude below it by Faisal, Selen &
  Wolpert (2008), according to PubMed ([DOI](https://doi.org/10.1038/nrn2258)), summarising the channel-noise review it points to
  ([DOI](https://doi.org/10.1016/S0166-2236(99)01521-0)). The review does not say
  whether the three orders compare variances or amplitudes.
- **Peer-reviewed.** **[E]** The noise itself has been measured. At the soma of layer 4 to 5
  pyramidal cells in slices of rat neocortex the membrane voltage wanders with a standard
  deviation of 0.19 mV at -75 mV and 0.54 mV at -55 mV, from every source together (Jacobson et
  al. 2005), according to PubMed ([DOI](https://doi.org/10.1113/jphysiol.2004.080903)). In waking
  mice the wobble falls from 1.86 to 0.21 mV when the local network is silenced, in five cells
  (Fernandez, Rahsepar & White 2018), so the quiet floor is close to the slice figure and most of
  a waking cell's wobble is ordinary input.
- **Derived here.** **[C]** That measurement settles which reading of the three orders these cells
  allow. Read as amplitudes, channel noise alone would be 13.1 mV, 24 to 69 times everything
  measured. Read as variances it is 0.41 mV, inside the measured range (toy 4.3).
- **Derived here.** **[C]** The brain's own field is then close to one cell's noise, and which side
  it falls on depends on whose measurements are used. At the 1 mV/mm this page uses and the CA1
  coupling it moves the soma 0.12 mV, which is 3.4 times below the channel-noise figure (2.4 to
  5.9 over the $\pm$0.05) and 1.6 to 4.5 times below the measured noise. But the field has been
  measured in the visual cortex of anaesthetised ferrets, at an average peak of 2.29 mV/mm
  (Fröhlich & McCormick 2010), and at the ferret coupling that moves the soma 0.56 mV, which is
  1.0 to 3.0 times the measured noise (toy 4.3). That is the slow oscillation, the largest rhythm
  cortex makes; at 50 to 60 Hz the weaker coupling would widen the 3.4 to 8.6.
- **Peer-reviewed.** **[E]** Networks respond to fields that one cell cannot resolve. Played a
  field recorded from a living brain, the ferret slices began to respond between 0.25 and 0.5
  mV/mm (Fröhlich & McCormick 2010, read in full), although a constant field of 0.5 or 1 mV/mm did
  nothing in the same slices. In rat hippocampus a 50 Hz field of 1 V/m peak to peak shifted
  spike timing in 71 % of slices and 0.5 V/m in 20 %, a shift of about 70 $\mu$V at the soma that
  its authors describe as below the noise of a single neuron (Deans et al. 2007).
- **Argument.** **[E]** One cell's noise is therefore a limit on one look and not a wall. The
  data-processing inequality says no later stage extracts more information than its input
  carries; it does not say that a signal smaller than the noise carries none. Averaging recovers
  it, and a shortfall of 3.4 takes 12 independent looks, spread over time or over cells
  (toy 4.3). Noise shared between neighbours raises that number.

What this settles. The measured threshold for spiking, 1 mV/mm, does sit where a neuron's own
noise is: the measured noise is 1.6 to 4.5 mV/mm at the CA1 coupling and 0.8 to 2.2 at the ferret
one. What sets it is ion channels and synapses, not $k_BT$. This page used to say that the threshold
fell in the middle of the thermal range, an agreement between two routes that share no
assumptions, and that agreement was made by the 10 µm guess and is withdrawn. The threshold is
still a property of tissue and not of the stimulator, so better electrodes will not lower it.

It also changes this section's own position, in the theory's favour. Until 26 December 2026 this
page said the brain's own field was below the real floor by about forty times on the kinder
reading, and that any version of the theory needing the field to carry much influence was asking
for something the arithmetic did not allow. Both statements are withdrawn. The field is
within a factor of a few of one cell's noise, on one side or the other, and networks have been
seen to respond at two to four times less than the 1 mV/mm used here. So the physical step the
theory needs, that the field can act back on the neurons making it, is open and has slice evidence
behind it. What the theory adds, that the field is where experience happens, gains nothing from
this: any theory that cares about spike timing can use the same coupling.

### What a dedicated organ buys, and what cortex lacks

Biology does better than 1 mV/mm, which looks at first like a refutation of the floor. It is
not: it shows what beating the floor costs.

- **Peer-reviewed.** **[E]** Dogfish and blue sharks made feeding responses to dipole fields at
  sea, and stingrays oriented to uniform fields in training experiments, at voltage gradients
  of 5 nV/cm, as Kalmijn (1982) reports, according to PubMed
  ([DOI](https://doi.org/10.1126/science.7134985)). That is
  $5\times10^{-7}$ mV/mm, two million times below the gradient cortex needs.
- **Derived here.** **[C]** The organ's geometry does most of the work. A 10 cm ampullary canal
  turns 5 nV/cm into 50 nV, which is still 262 times under one cell's 13.1 $\mu$V of thermal
  noise, so about 68,500 independent samples are needed. A 100 Hz band over a one-second
  response supplies 100 of them in time, leaving about 700 receptor cells to average over,
  which an ampulla has (toy 4.3).
- **[C]** So a field detector needs two things: a long conductive antenna with a direction, and
  noise that averages independently. Cortex has little of either. A cell collects a field over
  about 0.12 mm, 833 times less than the canal (toy 4.3), and its noise is correlated between
  neighbours through shared extracellular space and recurrent connections, so pooling stops
  helping long before it would for independent cells. Slice networks do beat the single cell, by a
  factor of 2 to 4 and not by a million. Falsifier: an anatomical structure in the human head with an
  ampulla's geometry, which human anatomy is mapped well enough to have found.

This is why biology built a separate organ instead of listening with the brain, and it is the
arithmetic any field-based proposal has to answer, including the one in section 22. It also
says what to do with the single-photon case. Retinal rods do respond to one quantum, with a
quantal event of about 1 pA and a quantum efficiency near 0.5, according to PubMed (Baylor, Lamb
& Yau 1979). So biology does reach a physical limit, but only in a dedicated organ with an
amplification cascade and a large metabolic bill, not as a side effect of tissue that is doing
something else.

### Criticism

- Correlation with synchrony does not show that the field, rather than the synchronised neurons, carries the experience.
- Transcranial magnetic stimulation imposes far stronger fields than the brain's own, yet produces experiences only by making neurons fire, not by directly altering the "field of consciousness".
- The decisive human test (prediction 2) is hard to run: in rats and human cadavers about 75 % of scalp-applied current was lost in soft tissue and skull, and at least 1 mV/mm was needed to affect neuronal spiking (Vöröslakos et al. 2018). Conventional transcranial stimulation falls short of the field the test needs by a factor of 2 to 6, worked out in [what the decisive test actually requires](#what-the-decisive-test-actually-requires), so a null result with it would not count against CEMI.
- Many artificial devices create structured electromagnetic fields; the theory needs a principled reason why theirs are not conscious.
- A 2025 review notes that CEMI still lacks a mathematical model of its own and proposes information-theoretic tests of whether the brain's field carries classical or quantum correlations between distant neurons (Gassab et al., arXiv:2501.03241).
- The field explains binding only if one already accepts that an integrated physical field is an integrated experience, which is the hard problem restated.

### Constraint ledger

Against the [physics held fixed](../README.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6. The field is the brain's own; it is local and falls off as known (F6), and its feedback on neurons is ordinary ephaptic coupling. | none | None in physics. The identity of the field with experience is a philosophical claim, tested through field-perturbation experiments. |

### In light of the others

**What only this view says.** The unity of experience is the physical unity of the brain's electromagnetic field. It is the only view that locates experience in a field rather than in neurons or abstract causal structure, and so the only one predicting that external fields of the right shape could change experience directly, and that a digital computer without such a field is not conscious whatever it computes.

**What it shares.** The measured 1 mV/mm threshold and the noise behind it are shared with section 22, which uses it on an arriving signal rather than an endogenous one, so the two sections conflict on what a field can do at a distance while resting on the same arithmetic. Synchrony is predicted by both CEMI and GNW (section 5), and the Kuramoto locking of toy 4.4 is the same onset law as section 14's stripes and section 15's throat (see "Recurring unexplained structure"). It gives physically what IIT's $\Phi$ gives abstractly (section 2).

**Where it conflicts.** Section 2: for IIT the field is one more causal substrate, and what counts is $\Phi$, not field strength. Section 5: for GNW synchrony is a sign of broadcast, not the seat of experience. Section 13: dipole fields fall off as $1/r^3$, which rules out field telepathy. [Section 22](22-instant-telepathy-physics.md#22-if-telepathy-worked-instantly-at-any-distance-what-physics-would-need) prices every carrier known to physics, this field among them, and the fall-off is what costs this one its reach: the same field that could bind a brain cannot reach the next room.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_synchrony_amplitude.py`](../toys/04_cemi_field/01_synchrony_amplitude.py) | why synchrony matters for a field theory: N versus sqrt(N). |
| 2 | [`02_dipole_field_map.py`](../toys/04_cemi_field/02_dipole_field_map.py) | the field of a neural assembly: superposed dipoles, aligned versus disordered. |
| 3 | [`03_ephaptic_pair.py`](../toys/04_cemi_field/03_ephaptic_pair.py) | ephaptic coupling: two neurons synchronised only through a shared field. |
| 4 | [`04_kuramoto_field.py`](../toys/04_cemi_field/04_kuramoto_field.py) | a population locked by its own mean field: the Kuramoto transition. |
| 5 | [`05_field_competition.py`](../toys/04_cemi_field/05_field_competition.py) | two percepts compete for one field; a tuned external pulse flips the winner. |

<details>
<summary><b>Level 1: <code>01_synchrony_amplitude.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - why synchrony matters for a field theory: N versus sqrt(N).
Status: [Established] (labels as in the README's label table).

Adds the oscillating fields of N neurons. With random phases the summed
amplitude grows like sqrt(N); with aligned phases it grows like N. For
N = 1e6 that is a thousandfold difference, which is why CEMI ties conscious
content to synchronous firing rather than to firing rate.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(9)
    ns = np.unique(np.logspace(0, 4 if quick else 5, 20).astype(int))
    trials = 10 if quick else 30
    rand_amp = [np.sqrt(np.mean([abs(np.exp(1j * gen.uniform(0, 2 * np.pi, n)).sum())**2
                                 for _ in range(trials)])) for n in ns]   # RMS over trials
    sync_amp = ns.astype(float)
    for n, r in list(zip(ns, rand_amp))[::4]:
        print(f"N = {n:7d}: synchronous {n:9.0f}   random phases {r:9.1f}   sqrt(N) = {np.sqrt(n):8.1f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.loglog(ns, sync_amp, "o-", label="synchronous: ~N")
    ax.loglog(ns, rand_amp, "s", label="random phase: ~sqrt(N)")
    ax.loglog(ns, np.sqrt(ns), "k:", label="sqrt(N)")
    ax.set(xlabel="neurons N", ylabel="summed field amplitude", title="Synchrony and field strength")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 04/01 -v`:

```text
N =       1: synchronous         1   random phases       1.0   sqrt(N) =      1.0
N =      20: synchronous        20   random phases       4.7   sqrt(N) =      4.5
N =     233: synchronous       233   random phases      18.2   sqrt(N) =     15.3
N =    2636: synchronous      2636   random phases      48.5   sqrt(N) =     51.3
N =   29763: synchronous     29763   random phases     181.8   sqrt(N) =    172.5
```

![why synchrony matters for a field theory: N versus sqrt(N)](../figures/04_cemi_field/01_synchrony_amplitude.png)

*Limits:* Idealised in-phase or random-phase sources; no head or tissue conductivity.

</details>

<details>
<summary><b>Level 2: <code>02_dipole_field_map.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - the field of a neural assembly: superposed dipoles, aligned versus disordered.
Status: [Established] (labels as in the README's label table).

Each active patch of cortex is modelled as a current dipole p_i, in A m. A
current dipole in a conducting medium is not an electric dipole in vacuum: the
field is E(r) = sum_i [3 (p_i . u) u - p_i] / (4 pi sigma |r - r_i|^3), with
sigma the tissue conductivity and u the unit vector from the dipole to r.
Putting a current dipole into the 1 / 4 pi eps0 form does not even give V/m,
which is the error this toy carried until v1.3.0. The toy maps |E| in a plane for an aligned
assembly and a disordered one and plots the 1/r^3 fall-off far away: aligned
dipoles reach much further, disordered ones cancel.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

SIGMA = 0.3              # S/m, grey-matter conductivity at low frequency


def field(points, pos, mom):
    E = np.zeros_like(points)
    for r0, p in zip(pos, mom):
        d = points - r0
        dist = np.linalg.norm(d, axis=-1, keepdims=True)
        u = d / dist
        E += (3 * (u @ p)[..., None] * u - p) / dist**3
    return E / (4 * np.pi * SIGMA)


def main(quick=False):
    gen = rng(10)
    n = 40
    pos = np.c_[gen.normal(0, 2e-3, n), gen.normal(0, 2e-3, n), np.zeros(n)]
    aligned = np.tile([0, 1e-12, 0], (n, 1))     # A m, one pyramidal neuron's order
    ang = gen.uniform(0, 2 * np.pi, n)
    disordered = 1e-12 * np.c_[np.cos(ang), np.sin(ang), np.zeros(n)]
    g = 80 if quick else 160
    xs = np.linspace(-0.02, 0.02, g)
    X, Y = np.meshgrid(xs, xs)
    pts = np.stack([X, Y, np.full_like(X, 1e-3)], axis=-1)
    fig, ax = plt.subplots(1, 3, figsize=(14, 4))
    for k, (label, mom) in enumerate([("aligned", aligned), ("disordered", disordered)]):
        mag = np.linalg.norm(field(pts, pos, mom), axis=-1)
        im = ax[k].imshow(np.log10(mag), extent=[-20, 20, -20, 20], origin="lower", cmap="magma")
        ax[k].set(title=f"log10 |E|, {label} assembly", xlabel="x (mm)", ylabel="y (mm)")
        fig.colorbar(im, ax=ax[k])
    rs = np.logspace(-2, 0, 40)
    far_by = {}
    for label, mom in [("aligned", aligned), ("disordered", disordered)]:
        far = [np.linalg.norm(field(np.array([[r, 0.0, 0.0]]), pos, mom)) for r in rs]
        far_by[label] = far
        ax[2].loglog(rs, far, label=label)
        print(f"{label:10s}: |E| at 1 cm = {far[0]:.3e}, at 1 m = {far[-1]:.3e} (ratio {far[0]/far[-1]:.1e})")
    ref = far_by["aligned"]                                   # anchor the guide line to the aligned case
    ax[2].loglog(rs, ref[0] * (rs / rs[0])**-3, "k:", label="1/r^3 (through aligned)")
    ax[2].set(xlabel="distance (m)", ylabel="|E| (V/m, arbitrary scale)", title="Far field")
    ax[2].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 04/02 -v`:

```text
aligned   : |E| at 1 cm = 9.680e-06, at 1 m = 1.060e-11 (ratio 9.1e+05)
disordered: |E| at 1 cm = 9.277e-07, at 1 m = 1.604e-12 (ratio 5.8e+05)
```

![the field of a neural assembly: superposed dipoles, aligned versus disordered](../figures/04_cemi_field/02_dipole_field_map.png)

*Limits:* Point dipoles in free space; no skull, tissue anisotropy or real geometry.

</details>

<details>
<summary><b>Level 3: <code>03_ephaptic_pair.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - ephaptic coupling: two neurons synchronised only through a shared field.
Status: [Established] (labels as in the README's label table).

Two leaky integrate-and-fire neurons with slightly different drives have no
synapse between them. Each spike adds a decaying pulse to a common
extracellular field F, and F feeds back onto both membranes with gain kappa:
    tau dV_i/dt = -(V_i - V_rest) + R I_i + kappa F,     dF/dt = -F / tau_F + sum spikes
As kappa rises the spike trains lock together. (Much stronger feedback
makes the pair excite each other into runaway firing; the sweep stops before that.) This is the physical channel
CEMI relies on: a field that is not just a by-product but acts back on neurons.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, KB, H, C  # noqa: E402


def run(kappa, t_max=2.0, dt=1e-4):
    tau, v_rest, v_th, v_reset, tau_f = 0.02, -70e-3, -54e-3, -70e-3, 0.005
    drive = np.array([17.0e-3, 17.4e-3])
    v = np.array([-70e-3, -62e-3])
    f = 0.0
    spikes = [[], []]
    for k in range(int(t_max / dt)):
        v += dt / tau * (-(v - v_rest) + drive + kappa * f)
        f += -dt * f / tau_f
        fired = v >= v_th
        for i in np.where(fired)[0]:
            spikes[i].append(k * dt)
            f += 1.0
        v[fired] = v_reset
    return [np.array(s) for s in spikes]


def sync_index(s1, s2):
    """Mean distance from each spike of neuron 1 to the nearest spike of neuron 2 (ms)."""
    if len(s1) == 0 or len(s2) == 0:
        return np.nan
    return 1e3 * np.mean([np.min(abs(s2 - t)) for t in s1[len(s1) // 2:]])


# what a human applied-field test has to deliver, from Voroslakos et al. 2018
E_NEEDED = 1.0            # mV/mm, least gradient that changed spiking in rat cortex
MA_NEEDED = (4.0, 6.0)    # mA at the scalp to reach it in a human brain
MA_CONVENTIONAL = (1.0, 2.0)   # mA used in conventional tACS and tDCS
MA_ALPHA_BIAS = 4.5       # mA above which occipital alpha amplitude was reliably biased
# A second, independent intracranial measurement, checked at source: Huang et al. 2017
# recorded potentials in ten epilepsy patients and report that at 2 mA cortical fields
# "reach 0.8 V/m, the lower limit of effectiveness in animal studies". That is a peak
# over cortex rather than a field at a chosen target, so it gives a lower requirement
# than Voroslakos' figure, and the two are compared below rather than averaged.
HUANG_FIELD_AT_2MA = 0.8   # V/m, peak cortical field at 2 mA (Huang et al. 2017)
HUANG_CURRENT = 2.0        # mA
LOSS_SCALP = 0.80         # fraction of scalp-applied current lost in soft tissue and skull


def field_per_mA(ma_for_unit_field):
    """Gradient delivered per milliamp, if the loss is intensity independent."""
    return E_NEEDED / ma_for_unit_field


# the noise a neuron has to beat, and what biology's best detectors reach
T_BODY = 310.0             # K, body temperature
R_INPUT = 1.0e8            # ohm, input resistance of a cortical pyramidal neuron
BAND = 100.0               # Hz, bandwidth the membrane passes
R_RANGE = (5.0e7, 3.0e8)   # ohm, the textbook spread of cortical input resistance
BAND_RANGE = (30.0, 300.0)  # Hz
CHANNEL_OVER_JOHNSON = 1.0e3    # Faisal et al. 2008 put channel noise this far above Johnson
# How far a uniform field moves the soma's membrane voltage, in mV per mV/mm. The unit
# is a length in mm, because the whole cell collects the field along its dendrites and
# not only across its cell body. Measured, in slices, with steady fields.
COUPLING = 0.12            # rat hippocampus CA1 (Bikson et al. 2004)
COUPLING_SPREAD = 0.05     # the +- the same paper gives
COUPLING_CA3 = 0.18        # rat hippocampus CA3 (Deans et al. 2007)
COUPLING_BEST = 0.49       # the most sensitive layer 5 cell of rat motor cortex (Radman 2009)
FERRET_SHIFT, FERRET_FIELD = 0.49, 2.0   # mV of shift at mV/mm, deep-layer ferret neocortex
AC_FACTOR = 0.4            # coupling at 50 to 60 Hz over the steady value (Deans et al. 2007)
# Everything that moves a resting cell's voltage, measured at the soma of layer 4 to 5
# pyramidal cells in rat neocortex: standard deviation at -75 mV and at -55 mV
MEMBRANE_NOISE = (0.19e-3, 0.54e-3)      # V (Jacobson et al. 2005)
FIELD_USED = 1.0           # mV/mm, the figure this study uses for the brain's own field
FIELD_FERRET = 2.29        # mV/mm, average peak in anaesthetised ferret V1 (Frohlich 2010)
NETWORK_BAND = (0.25, 0.5)  # mV/mm, between which a ferret slice network began to respond
SHARK_FIELD = 5.0e-7       # V/m, gradient that elicited a feeding response (Kalmijn 1982)
AMPULLA_LENGTH = 0.10      # m, canal length of an ampulla in a large shark
SHARK_RESPONSE_TIME = 1.0  # s, the scale of the behavioural response


def johnson_volts(r=R_INPUT, b=BAND, temp=T_BODY):
    """Johnson-Nyquist noise voltage across a resistance: the lowest floor there is."""
    return np.sqrt(4.0 * KB * temp * r * b)


def volts_to_field(v, coupling=COUPLING):
    """The field in mV/mm that moves the soma's membrane by `v` volts.

    `coupling` is the measured shift, in mV per mV/mm. Read mV/mm and V/m as the same
    number, since both are 1e-3 V over 1e-3 m.
    """
    return v * 1e3 / coupling


def samples_to_resolve(signal, noise):
    """Independent samples needed for a signal to clear a noise floor."""
    return (noise / signal) ** 2


def noise_floor_block():
    """Put the brain's own field and a neuron's own noise in the same units."""
    print()
    print("a neuron's own noise, in the units of a field")
    weak, strong = COUPLING - COUPLING_SPREAD, COUPLING + COUPLING_SPREAD
    ferret = FERRET_SHIFT / FERRET_FIELD
    print("  what 1 mV/mm along the cell does to the soma, as measured:")
    print("    rat CA1 %.2f +- %.2f mV, rat CA3 %.2f mV, ferret neocortex %.3f mV,"
          % (COUPLING, COUPLING_SPREAD, COUPLING_CA3, ferret))
    print("    best layer 5 cell in rat motor cortex %.2f mV" % COUPLING_BEST)
    vj = johnson_volts()
    thermal = volts_to_field(vj)
    print("  thermal: Johnson noise across %.0f Mohm in %.0f Hz at %.0f K is %.1f uV,"
          % (R_INPUT / 1e6, BAND, T_BODY, vj * 1e6))
    print("    which is a field of %.2f mV/mm (%.2f to %.2f over the +-)"
          % (thermal, volts_to_field(vj, strong), volts_to_field(vj, weak)))
    lo = volts_to_field(johnson_volts(R_RANGE[0], BAND_RANGE[0]), strong)
    hi = volts_to_field(johnson_volts(R_RANGE[1], BAND_RANGE[1]), weak)
    print("    over the textbook spread of resistance and bandwidth as well: %.2f to %.2f mV/mm"
          % (lo, hi))
    print("    so a field of %.0f mV/mm is %.1f times above the thermal floor"
          % (FIELD_USED, FIELD_USED / thermal))
    assert hi < E_NEEDED, "the thermal range must sit below the measured threshold"
    # The review gives channel noise as three orders above thermal without saying of what.
    as_variance = vj * np.sqrt(CHANNEL_OVER_JOHNSON)
    as_amplitude = vj * CHANNEL_OVER_JOHNSON
    quiet, busy = MEMBRANE_NOISE
    print("  channel noise, reported %.0e above thermal: %.2f mV read as a ratio of variances,"
          % (CHANNEL_OVER_JOHNSON, as_variance * 1e3))
    print("    %.1f mV read as a ratio of amplitudes" % (as_amplitude * 1e3))
    print("  measured membrane noise from every source: %.2f mV at -75 mV, %.2f mV at -55 mV"
          % (quiet * 1e3, busy * 1e3))
    print("    so the amplitude reading is %.0f to %.0f times too large to be true of these"
          % (as_amplitude / busy, as_amplitude / quiet))
    print("    cells, and the variance reading falls inside what was measured")
    assert quiet < as_variance < busy < as_amplitude, \
        "the measurement must pick out the variance reading for the claim to hold"
    print("  the brain's own field against that noise, in one cell and one look:")
    used = FIELD_USED * COUPLING * 1e-3
    print("    %.0f mV/mm at the CA1 coupling moves the soma %.2f mV, which is %.1f times below"
          % (FIELD_USED, used * 1e3, as_variance / used))
    print("    the channel-noise figure (%.1f to %.1f over the +-) and %.1f to %.1f times below"
          % (as_variance / (FIELD_USED * strong * 1e-3),
             as_variance / (FIELD_USED * weak * 1e-3), quiet / used, busy / used))
    print("    the measured noise")
    seen = FIELD_FERRET * ferret * 1e-3
    print("    %.2f mV/mm, the peak measured in ferret cortex, at the ferret coupling moves it"
          % FIELD_FERRET)
    print("    %.2f mV, which is %.1f to %.1f times the measured noise"
          % (seen * 1e3, seen / busy, seen / quiet))
    print("    at 50 to 60 Hz the coupling falls to %.1f of its steady value, so against the"
          % AC_FACTOR)
    print("    same noise the first shortfall is %.1f times there and not %.1f"
          % (as_variance / (used * AC_FACTOR), as_variance / used))
    print("  as a field, the measured noise is %.1f to %.1f mV/mm at the CA1 coupling and"
          % (volts_to_field(quiet), volts_to_field(busy)))
    print("    %.1f to %.1f at the ferret one, and the measured threshold for spiking is %.0f"
          % (volts_to_field(quiet, ferret), volts_to_field(busy, ferret), E_NEEDED))
    print("  one cell's noise is not a wall: averaging recovers a signal under it, and a")
    print("    shortfall of %.1f takes %.0f independent looks, over time or over cells"
          % (as_variance / used, np.ceil(samples_to_resolve(used, as_variance))))
    print("  and networks do go lower: a ferret slice began to respond between %.2f and %.2f"
          % NETWORK_BAND)
    print("    mV/mm, which is %.0f to %.0f times below the %.0f mV/mm used here for the brain's"
          % (FIELD_USED / NETWORK_BAND[1], FIELD_USED / NETWORK_BAND[0], FIELD_USED))
    print("    own field")


def detector_block():
    print()
    print("what a dedicated organ buys, and what cortex lacks")
    vj = johnson_volts()
    ratio = E_NEEDED / SHARK_FIELD   # 1 mV/mm and 1 V/m are the same number
    print("  cortex responds at %.2f mV/mm; a shark responds at %.1e mV/mm"
          % (E_NEEDED, SHARK_FIELD))
    print("  the shark's organ is %.1e times more sensitive to a gradient" % ratio)
    v_canal = SHARK_FIELD * AMPULLA_LENGTH
    print("  how: a %.0f cm canal turns that gradient into %.0f nV"
          % (AMPULLA_LENGTH * 100, v_canal * 1e9))
    print("  which is still %.0f times under one cell's %.1f uV of thermal noise"
          % (vj / v_canal, vj * 1e6))
    n = samples_to_resolve(v_canal, vj)
    print("  so it needs %.2e independent samples; at %.0f Hz for %.0f s that is %.0e"
          % (n, BAND, SHARK_RESPONSE_TIME, BAND * SHARK_RESPONSE_TIME))
    print("  leaving about %.0e receptor cells to average over, which an ampulla has"
          % (n / (BAND * SHARK_RESPONSE_TIME)))
    assert ratio > 1e5, "the shark's organ must be orders more sensitive than cortex"
    assert n / (BAND * SHARK_RESPONSE_TIME) < 1e4, \
        "the cell count the arithmetic demands must be one an ampulla could have"
    print("  a detector needs a long conductive antenna and independent averaging")
    reach = COUPLING * 1e-3     # m, since mV per mV/mm is a length in mm
    print("  a cortical cell collects a field over about %.2f mm, %.0f times shorter than the"
          % (reach * 1e3, AMPULLA_LENGTH / reach))
    print("  canal, and its noise is correlated with its neighbours', not independent")
    print("  which is why biology built a separate organ rather than using the brain")


def applied_field_block():
    print()
    print("what the applied-field test of a field theory has to deliver")
    print("  %.0f %% of scalp current is lost before the cortex (80 +- 5 %% measured)"
          % (LOSS_SCALP * 100))
    lo, hi = MA_NEEDED
    print("  so 1 mV/mm in a human brain needs %.0f to %.0f mA at the scalp"
          % (lo, hi))
    for ma in MA_CONVENTIONAL:
        reach_hi = ma * field_per_mA(lo)
        reach_lo = ma * field_per_mA(hi)
        print("  a conventional %.0f mA protocol reaches %.2f to %.2f mV/mm, "
              "that is %.0f to %.0f %% of the threshold"
              % (ma, reach_lo, reach_hi, reach_lo * 100, reach_hi * 100))
    shortfall_lo = lo / MA_CONVENTIONAL[1]
    shortfall_hi = hi / MA_CONVENTIONAL[0]
    print("  the shortfall is a factor of %.0f to %.0f" % (shortfall_lo, shortfall_hi))
    print("  and the one human reading that did move needed above %.1f mA" % MA_ALPHA_BIAS)
    assert 2.0 * field_per_mA(hi) < E_NEEDED, \
        "a conventional protocol must fall short of the measured threshold"
    assert MA_ALPHA_BIAS >= MA_NEEDED[0], \
        "the measured alpha effect must sit inside the estimated requirement"
    print("  so a null result below %.0f mA tests the protocol, not the theory, if single-cell"
          % MA_NEEDED[0])
    print("  spiking is what has to move")
    top = MA_CONVENTIONAL[1]
    print("  a %.0f mA protocol does reach %.2f to %.2f mV/mm, which overlaps the %.2f to %.2f"
          % (top, top * field_per_mA(hi), top * field_per_mA(lo), *NETWORK_BAND))
    print("  at which a slice network began to respond, so a null on a rhythm says more")
    # Two measurements, and they do not agree, which is worth printing rather than hiding.
    huang_need = HUANG_CURRENT * E_NEEDED / HUANG_FIELD_AT_2MA
    print("  A second intracranial measurement puts it lower: %.1f V/m at %.0f mA peak over"
          % (HUANG_FIELD_AT_2MA, HUANG_CURRENT))
    print("  cortex, so %.2f mV/mm would need %.1f mA, which is %.1f to %.1f times less than"
          % (E_NEEDED, huang_need, MA_NEEDED[0] / huang_need, MA_NEEDED[1] / huang_need))
    print("  the figure above. The likely reason is peak against target: a peak somewhere in")
    print("  cortex is easier to reach than a given field at a chosen place. Both are")
    print("  reported, because the conclusion survives either: a conventional %.0f mA"
          % MA_CONVENTIONAL[1])
    print("  protocol still falls short of %.2f mV/mm on both readings." % E_NEEDED)
    assert huang_need > MA_CONVENTIONAL[1], \
        "even the lower estimate must exceed a conventional protocol"
    # The other edge of the same argument, which this section's falsifier does not face.
    print("  The same numbers cut the other way. At a dose that does arrive, the field")
    print("  is changing spike timing directly, and every theory that cares about")
    print("  spiking predicts that too, so one intervention cannot tell them apart.")
    print("  The falsifier asks for field coupling to be disrupted without disrupting")
    print("  synapses, and a field above %.2f mV/mm does exactly that, but it also does"
          % E_NEEDED)
    print("  the thing the rival theories need, so a positive result is ambiguous.")
    print("  What separates them is the shape of the dose response: this theory says")
    print("  awareness tracks the field's own coupling, so holding the spiking change")
    print("  fixed while varying the field's geometry should still move awareness.")
    print("  That experiment has not been run, and the falsifier does not ask for it.")
    return MA_NEEDED[0] / MA_CONVENTIONAL[1], MA_NEEDED[1] / MA_CONVENTIONAL[0]


# Does biology's one quantum-limited detector show that a faint nudge can be detected?
# The single-photon result is the strongest case anyone can point to, so it is worth
# pricing against the thing it is offered to support.
PHOTON_NM = 500.0               # a green photon, near the rods' peak sensitivity
T_BODY_K = 310.0


def photon_energy(nm=PHOTON_NM):
    """Energy of one photon of the given wavelength."""
    return H * C / (nm * 1e-9)


def quantum_limit_block():
    """Compare the single photon with the thermal energy it is said to hide under."""
    quantum = photon_energy()
    thermal = KB * T_BODY_K
    print("\nthe single-photon case, priced against thermal energy")
    print(f"    one {PHOTON_NM:.0f} nm photon carries           {quantum:.3e} J")
    print(f"    kT at body temperature is          {thermal:.3e} J")
    print(f"    so the photon carries              {quantum / thermal:.1f} times kT")
    print("    That settles what the single-photon result does and does not show. It is")
    print("    not an example of detecting something below the thermal noise floor: the")
    print("    quantum sits about two orders of magnitude above kT, so the difficulty is")
    print("    isolating one absorption in space and time, not pulling a signal out from")
    print("    under the noise. The retina solves an isolation problem with a dedicated")
    print("    amplifying cascade whose gain is tuned by recent light, across about nine")
    print("    orders of dynamic range.")
    print("    A nudge at a neuron's threshold is the opposite case in the one respect")
    print("    that matters. It is offered as a sub-thermal influence, far below kT, and")
    print("    no amount of amplification helps there, because an amplifier multiplies")
    print("    its noise along with its signal. So the single-photon result cannot be")
    print("    borrowed as evidence that faint influences are detectable in tissue. It")
    print("    shows the reverse: biology reaches its limit exactly where the quantum is")
    print("    already well above thermal energy, and it needs purpose-built structure")
    print("    even there.")
    return quantum, thermal, quantum / thermal


def main(quick=False):
    kappas = np.linspace(0, 0.016, 5 if quick else 9)
    vals = []
    for kp in kappas:
        s1, s2 = run(kp, t_max=1.0 if quick else 2.0)
        vals.append(sync_index(s1, s2))
        print(f"kappa = {kp*1e3:5.1f} mV: spikes {len(s1):3d}/{len(s2):3d}, mean spike offset {vals[-1]:6.2f} ms")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(kappas * 1e3, vals, "o-")
    ax.set(xlabel="field feedback kappa (mV per unit field)", ylabel="mean spike offset (ms)",
           title="Synchrony through the field alone")
    _short_lo, _short_hi = applied_field_block()
    noise_floor_block()
    detector_block()
    quantum, thermal, ratio = quantum_limit_block()
    print()
    print(f"[figure] one 500 nm photon carries {ratio:.1f} times kT at body temperature, so biology's one quantum-limited detector")
    print("         works above the noise floor rather than below it, and still needs a dedicated amplifying cascade")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 04/03 -v`:

```text
kappa =   0.0 mV: spikes  35/ 40, mean spike offset  13.62 ms
kappa =   2.0 mV: spikes  38/ 42, mean spike offset   9.03 ms
kappa =   4.0 mV: spikes  42/ 43, mean spike offset   3.40 ms
kappa =   6.0 mV: spikes  44/ 44, mean spike offset   1.90 ms
kappa =   8.0 mV: spikes  46/ 46, mean spike offset   1.40 ms
kappa =  10.0 mV: spikes  49/ 49, mean spike offset   1.10 ms
kappa =  12.0 mV: spikes  53/ 53, mean spike offset   0.90 ms
kappa =  14.0 mV: spikes  57/ 57, mean spike offset   0.80 ms
kappa =  16.0 mV: spikes  64/ 64, mean spike offset   0.80 ms

what the applied-field test of a field theory has to deliver
  80 % of scalp current is lost before the cortex (80 +- 5 % measured)
  so 1 mV/mm in a human brain needs 4 to 6 mA at the scalp
  a conventional 1 mA protocol reaches 0.17 to 0.25 mV/mm, that is 17 to 25 % of the threshold
  a conventional 2 mA protocol reaches 0.33 to 0.50 mV/mm, that is 33 to 50 % of the threshold
  the shortfall is a factor of 2 to 6
  and the one human reading that did move needed above 4.5 mA
  so a null result below 4 mA tests the protocol, not the theory, if single-cell
  spiking is what has to move
  a 2 mA protocol does reach 0.33 to 0.50 mV/mm, which overlaps the 0.25 to 0.50
  at which a slice network began to respond, so a null on a rhythm says more
  A second intracranial measurement puts it lower: 0.8 V/m at 2 mA peak over
  cortex, so 1.00 mV/mm would need 2.5 mA, which is 1.6 to 2.4 times less than
  the figure above. The likely reason is peak against target: a peak somewhere in
  cortex is easier to reach than a given field at a chosen place. Both are
  reported, because the conclusion survives either: a conventional 2 mA
  protocol still falls short of 1.00 mV/mm on both readings.
  The same numbers cut the other way. At a dose that does arrive, the field
  is changing spike timing directly, and every theory that cares about
  spiking predicts that too, so one intervention cannot tell them apart.
  The falsifier asks for field coupling to be disrupted without disrupting
  synapses, and a field above 1.00 mV/mm does exactly that, but it also does
  the thing the rival theories need, so a positive result is ambiguous.
  What separates them is the shape of the dose response: this theory says
  awareness tracks the field's own coupling, so holding the spiking change
  fixed while varying the field's geometry should still move awareness.
  That experiment has not been run, and the falsifier does not ask for it.

a neuron's own noise, in the units of a field
  what 1 mV/mm along the cell does to the soma, as measured:
    rat CA1 0.12 +- 0.05 mV, rat CA3 0.18 mV, ferret neocortex 0.245 mV,
    best layer 5 cell in rat motor cortex 0.49 mV
  thermal: Johnson noise across 100 Mohm in 100 Hz at 310 K is 13.1 uV,
    which is a field of 0.11 mV/mm (0.08 to 0.19 over the +-)
    over the textbook spread of resistance and bandwidth as well: 0.03 to 0.56 mV/mm
    so a field of 1 mV/mm is 9.2 times above the thermal floor
  channel noise, reported 1e+03 above thermal: 0.41 mV read as a ratio of variances,
    13.1 mV read as a ratio of amplitudes
  measured membrane noise from every source: 0.19 mV at -75 mV, 0.54 mV at -55 mV
    so the amplitude reading is 24 to 69 times too large to be true of these
    cells, and the variance reading falls inside what was measured
  the brain's own field against that noise, in one cell and one look:
    1 mV/mm at the CA1 coupling moves the soma 0.12 mV, which is 3.4 times below
    the channel-noise figure (2.4 to 5.9 over the +-) and 1.6 to 4.5 times below
    the measured noise
    2.29 mV/mm, the peak measured in ferret cortex, at the ferret coupling moves it
    0.56 mV, which is 1.0 to 3.0 times the measured noise
    at 50 to 60 Hz the coupling falls to 0.4 of its steady value, so against the
    same noise the first shortfall is 8.6 times there and not 3.4
  as a field, the measured noise is 1.6 to 4.5 mV/mm at the CA1 coupling and
    0.8 to 2.2 at the ferret one, and the measured threshold for spiking is 1
  one cell's noise is not a wall: averaging recovers a signal under it, and a
    shortfall of 3.4 takes 12 independent looks, over time or over cells
  and networks do go lower: a ferret slice began to respond between 0.25 and 0.50
    mV/mm, which is 2 to 4 times below the 1 mV/mm used here for the brain's
    own field

what a dedicated organ buys, and what cortex lacks
  cortex responds at 1.00 mV/mm; a shark responds at 5.0e-07 mV/mm
  the shark's organ is 2.0e+06 times more sensitive to a gradient
  how: a 10 cm canal turns that gradient into 50 nV
  which is still 262 times under one cell's 13.1 uV of thermal noise
  so it needs 6.85e+04 independent samples; at 100 Hz for 1 s that is 1e+02
  leaving about 7e+02 receptor cells to average over, which an ampulla has
  a detector needs a long conductive antenna and independent averaging
  a cortical cell collects a field over about 0.12 mm, 833 times shorter than the
  canal, and its noise is correlated with its neighbours', not independent
  which is why biology built a separate organ rather than using the brain

the single-photon case, priced against thermal energy
    one 500 nm photon carries           3.973e-19 J
    kT at body temperature is          4.280e-21 J
    so the photon carries              92.8 times kT
    That settles what the single-photon result does and does not show. It is
    not an example of detecting something below the thermal noise floor: the
    quantum sits about two orders of magnitude above kT, so the difficulty is
    isolating one absorption in space and time, not pulling a signal out from
    under the noise. The retina solves an isolation problem with a dedicated
    amplifying cascade whose gain is tuned by recent light, across about nine
    orders of dynamic range.
    A nudge at a neuron's threshold is the opposite case in the one respect
    that matters. It is offered as a sub-thermal influence, far below kT, and
    no amount of amplification helps there, because an amplifier multiplies
    its noise along with its signal. So the single-photon result cannot be
    borrowed as evidence that faint influences are detectable in tissue. It
    shows the reverse: biology reaches its limit exactly where the quantum is
    already well above thermal energy, and it needs purpose-built structure
    even there.

[figure] one 500 nm photon carries 92.8 times kT at body temperature, so biology's one quantum-limited detector
         works above the noise floor rather than below it, and still needs a dedicated amplifying cascade
```

![ephaptic coupling: two neurons synchronised only through a shared field](../figures/04_cemi_field/03_ephaptic_pair.png)

*Limits:* Two integrate-and-fire neurons with one field gain; real ephaptic fields are weak in most tissue. The milliamp arithmetic assumes the measured current loss stays proportional at every intensity, which is what that study found but only over the range it tested, and it carries the cadaver estimate across to living tissue, which the authors say has no direct in vivo comparison. Electrode size and placement change the delivered gradient and are not modelled, and 1 mV/mm is a threshold for changing spiking, not for changing what someone reports.

</details>

<details>
<summary><b>Level 4: <code>04_kuramoto_field.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - a population locked by its own mean field: the Kuramoto transition.
Status: [Established] (labels as in the README's label table).

N oscillators with natural frequencies omega_i ~ Normal(0, sigma) feel only
the population's mean field r e^{i psi} (a stand-in for the summed EM field):
    d theta_i / dt = omega_i + K r sin(psi - theta_i)
Above a critical coupling K_c = 2 / (pi g(0)) = 2 sigma sqrt(2 pi) / pi the
field self-organises and r rises continuously from zero (r ~ sqrt(K - K_c)).
In CEMI terms, a coherent field (and so conscious content) grows once field
coupling crosses a threshold: a continuous switch, not a jump.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def order_param(K, omega, gen, steps=3000, dt=0.02):
    theta = gen.uniform(0, 2 * np.pi, omega.size)
    rs = []
    for k in range(steps):
        z = np.exp(1j * theta).mean()
        theta += dt * (omega + K * abs(z) * np.sin(np.angle(z) - theta))
        if k > steps // 2:
            rs.append(abs(z))
    return float(np.mean(rs))


def main(quick=False):
    gen = rng(11)
    sigma = 1.0
    omega = gen.normal(0, sigma, 400 if quick else 2000)
    kc = 2 * sigma * np.sqrt(2 * np.pi) / np.pi
    Ks = np.linspace(0, 3 * kc, 12 if quick else 25)
    rs = [order_param(K, omega, gen, steps=1500 if quick else 3000) for K in Ks]
    print(f"theory K_c = {kc:.3f}")
    for K, r in list(zip(Ks, rs))[::3]:
        print(f"K = {K:5.2f}: coherence r = {r:.3f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(Ks, rs, "o-")
    ax.axvline(kc, ls="--", color="gray", label="K_c")
    ax.set(xlabel="field coupling K", ylabel="field coherence r", title="Mean-field synchrony transition")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 04/04 -v`:

```text
theory K_c = 1.596
K =  0.00: coherence r = 0.023
K =  0.60: coherence r = 0.032
K =  1.20: coherence r = 0.054
K =  1.80: coherence r = 0.549
K =  2.39: coherence r = 0.850
K =  2.99: coherence r = 0.923
K =  3.59: coherence r = 0.953
K =  4.19: coherence r = 0.968
K =  4.79: coherence r = 0.976
```

![a population locked by its own mean field: the Kuramoto transition](../figures/04_cemi_field/04_kuramoto_field.png)

*Limits:* Kuramoto phase oscillators; no spiking, delays or anatomy.

</details>

<details>
<summary><b>Level 5: <code>05_field_competition.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - two percepts compete for one field; a tuned external pulse flips the winner.
Status: [Contested] (labels as in the README's label table).

Two assemblies (40 Hz and 46 Hz) each hold a coherence level a_i in [0, 1].
Because there is one brain field, each assembly's coherence is supported by
itself and suppressed by the other's share of the field (winner-take-all):
    tau da_i/dt = -a_i + S( I_i + w a_i - v a_j + u_i(t) ),   S = logistic
An external field pulse acts on assembly B only to the extent that it is
resonant with B's frequency and in phase with B's oscillation:
    u_B = P exp(-(f_p - f_B)^2 / 2 s^2) cos(phase)
The heat map shows which percept holds the field after a pulse, across pulse
frequency and phase. CEMI predicts this frequency- and phase-selectivity;
a purely synaptic account predicts no dependence on the field's phase.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def logistic(x):
    return 1 / (1 + np.exp(-x))


def run(f_p, phase, P=15.0, t_max=1.0, dt=1e-3, tau=0.02, w=6.0, v=8.0, s=2.0, fB=46.0):
    """Vectorised over arrays f_p, phase (same shape). Returns trace (steps, ..., 2)."""
    f_p, phase = np.broadcast_arrays(np.asarray(f_p, float), np.asarray(phase, float))
    a = np.zeros(f_p.shape + (2,))
    a[..., 0], a[..., 1] = 0.9, 0.1           # A (40 Hz) starts dominant
    gain = P * np.exp(-(f_p - fB)**2 / (2 * s**2)) * np.cos(phase)
    trace = []
    for k in range(int(t_max / dt)):
        t = k * dt
        u = np.zeros_like(a)
        if 0.3 <= t < 0.4:
            u[..., 1] = gain
        inp = -2.0 + w * a - v * a[..., ::-1] + u
        a = a + dt / tau * (-a + logistic(inp))
        trace.append(a.copy())
    return np.array(trace)


def main(quick=False):
    n = 25 if quick else 50
    freqs = np.linspace(36, 56, n)
    phases = np.linspace(-np.pi, np.pi, n)
    F, PH = np.meshgrid(freqs, phases)
    final = run(F, PH)[-1]
    winner = final[..., 1] - final[..., 0]
    tr0 = run(46.0, np.pi)                   # anti-phase pulse: no flip
    tr1 = run(46.0, 0.0)                     # in-phase, resonant pulse: flip
    print(f"resonant in-phase pulse : final coherence A = {tr1[-1,0]:.2f}, B = {tr1[-1,1]:.2f}")
    print(f"resonant anti-phase     : final coherence A = {tr0[-1,0]:.2f}, B = {tr0[-1,1]:.2f}")
    print(f"off-resonant (38 Hz)    : final B = {run(38.0, 0.0)[-1,1]:.2f}")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    t = np.arange(len(tr1)) * 1e-3
    ax[0].plot(t, tr1[:, 0], label="A (40 Hz), in-phase pulse")
    ax[0].plot(t, tr1[:, 1], label="B (46 Hz), in-phase pulse")
    ax[0].plot(t, tr0[:, 1], "--", label="B, anti-phase pulse")
    ax[0].axvspan(0.3, 0.4, color="gray", alpha=0.2)
    ax[0].set(xlabel="time (s)", ylabel="assembly coherence", title="Which percept holds the field")
    ax[0].legend(fontsize=8)
    im = ax[1].imshow(winner, origin="lower", aspect="auto", cmap="coolwarm",
                      extent=[freqs[0], freqs[-1], -180, 180])
    ax[1].set(xlabel="pulse frequency (Hz)", ylabel="pulse phase (deg)", title="Final winner (red = B)")
    fig.colorbar(im, ax=ax[1], label="B - A coherence")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 04/05 -v`:

```text
resonant in-phase pulse : final coherence A = 0.00, B = 0.98
resonant anti-phase     : final coherence A = 0.98, B = 0.00
off-resonant (38 Hz)    : final B = 0.00
```

![two percepts compete for one field; a tuned external pulse flips the winner](../figures/04_cemi_field/05_field_competition.png)

*Limits:* Two-mode rate model; pulse strength and timing are tuned, not measured.

</details>
