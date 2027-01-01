## 5. Global neuronal workspace (GNW)

**Status: Contested,** though it is the most widely used neuroscientific framework for conscious access. It is a theory of access (section 10), and it is physics-adjacent only in its use of nonlinear dynamics.

### Plain summary

Bernard Baars proposed that the mind is a theatre: many specialised processes work unconsciously, and consciousness is a stage whose contents are broadcast to all of them. Stanislas Dehaene and Jean-Pierre Changeux turned this into a neural theory: long-range neurons in prefrontal and parietal cortex form a global workspace. A stimulus becomes conscious when its representation "ignites" this network into a sudden, self-sustaining, brain-wide state that makes it available for report, memory and reasoning (Dehaene & Changeux 2011).

### Core formula

The essential ingredient is a population with strong recurrent excitation, which makes it bistable:

$$\tau\frac{dx}{dt}=-x+S\big(w\ x+I(t)-\theta\big),\qquad S(z)=\frac{1}{1+e^{-z/T}}$$

- $x$: workspace activity (0 to 1); $\tau$: time constant (20 ms in the toys).
- $w$: recurrent weight; $I(t)$: bottom-up input from a stimulus; $\theta$: threshold; $T$: softness of the sigmoid.

With $w=1$, $\theta=0.5$, $T=0.08$ the system has two stable states for inputs between $-0.225$ and $+0.225$, the fold points where $x(1-x)=T/w$ (toy 5.1). Ramping the input up and back down at toy 5.2's finite speed, it ignites at $I=+0.247$ and switches off only at $I=-0.247$: hysteresis, widened by the slowing down near each fold (toy 5.2; see "Recurring unexplained structure"). A measured human hysteresis is worth less than it looks: [section 97](97-the-switch-in-surgery.md#97-the-switch-tested-on-a-thousand-surgeries) finds 2.53 ug/mL in 96 % of 600 patients under anaesthesia, and all of it fits inside the delay with which the index that marks the crossing is read.

**Where the 20 ms comes from.** That time constant is a parameter, not a measurement, so toy 5.2 also asks what cortical anatomy gives. One recurrent loop costs two conduction times plus a synapse at each end, $t_{\text{loop}}=2L/v+2d_{\text{syn}}$. With the axonal conduction velocities measured in awake cortex by Swadlow (1990), 1.31, 2.15, 2.53 and 12.92 m/s for four classes of efferent neuron, with cortical path lengths from a 2 cm local hop to a 15 cm interhemispheric route, and with $d_{\text{syn}}=1$ ms, seven of the sixteen pairs fall between 15 and 50 ms. Tens of milliseconds is therefore not a special number: it is the ordinary consequence of axon diameters and cortical distances, and a theory that arrives at 25 ms has matched the wiring rather than predicted anything (**Recomputed here**). The arithmetic does rule one route out. Between the hemispheres at callosal velocity a loop costs 142 ms, seven times the constant used here, which agrees with the reading Ringo et al. (1994) take from fibre diameters, that the average myelinated fibre between the human temporal lobes carries a one-way delay of over 25 ms, and with their argument that time-critical work therefore stays inside one hemisphere. At these loop times the 300 ms ignition below is 6 to 17 loops.

**What actually sets the 300 ms.** The loop count is not what fixes the latency, and toy 5.1 shows why. Above the upper fold the low state is gone, but the flow still has to squeeze through the bottleneck the vanished pair of fixed points left behind, so the time to reach $x=0.5$ is the exact quadrature $t=\tau\int dx\ /\ [-x+S(wx+I-\theta)]$ and it diverges as the drive falls back toward the fold. Near a fold the velocity through the bottleneck is quadratic in the distance from it, so the passage time must grow as $(I-I_c)^{-1/2}$; swept over three decades the toy fits $-0.516$ across its four closest points, against the $-1/2$ the limit requires (**Derived here**). Inverting the same quadrature turns a measured access latency into a distance from threshold: with $\tau=20$ ms, igniting in 100 ms needs the drive 13.7 % above the fold, in 300 ms 2.7 %, and in 500 ms 1.1 %. The consequence is uncomfortable for the theory rather than helpful. The whole 100 to 500 ms range of reported access latencies is a band only twelve times wide and under 14 % of the threshold itself, so a workspace that produces the textbook 300 ms is a workspace whose drive is tuned to within about a fortieth of its own threshold, and nothing in GNW says what holds it there. It also puts two of this section's mechanisms in conflict: if the loop count sets the latency, slowing conduction stretches it in proportion, while if the bottleneck sets it, the latency depends on $\tau$ and on the distance from threshold and barely on conduction at all. The falsifier below is a test of which.

**What an experiment would actually measure.** Not $-1/2$. Across the window that human latencies cover, 100 to 500 ms, the fitted exponent is $-0.634$, because that window sits too far above the fold for the asymptotic law to hold (**Derived here**). Recovering even that number needs the threshold pinned: known to 0.1 % of itself the fit reads $-0.65$ to $-0.61$, known to 1 % it reads anywhere from $-0.82$ to $-0.33$, and known to 3 % it spans $-1.13$ to $-0.43$. This is the same lesson as the avalanche exponents in section 19 and the Kuramoto onset in "Recurring unexplained structure": a critical exponent fitted outside its asymptotic range, or against a mis-set threshold, is a property of the measurement before it is a property of the brain. The empirical form is old and well attested. Piéron's law, that simple reaction time falls as a power of stimulus intensity, dates from 1914, and Pins and Bonnet (1996) report that the same power law with similar exponents holds for choice reaction time as well, independently of task complexity (only the PubMed record and abstract were read, so no exponent value is quoted here). A fold-crossing workspace predicts that form. What it does not yet predict is any particular exponent, because the exponent that a fit returns depends on the window and on the threshold, and the usual practice of fitting against intensity rather than intensity above threshold guarantees a biased answer.

### Extrapolated properties

- **[C]** Conscious access is all-or-none: near threshold the same stimulus is either fully seen or not seen, with little in between. In toy 5.3 the visibility curve goes from 10 % to 90 % over 25 ms of target duration, against 57 ms for a linear detector given the same input. **That comparison is worthless on its own, and the toy says so.** The linear detector's width has a closed form, $2z_{0.9}\ \sigma\ \tau/(1-c)$, which matches the sweep to 4 % and is proportional to its readout noise, so a noise of 0.068 in place of 0.15 makes it exactly as steep as the workspace and anything smaller makes it steeper. Sweeping the bistable unit's own noise over a 3.3-fold range moves its width in proportion too, to within 7 % (**Derived here**). A psychometric slope therefore compares two chosen noise levels and is not evidence for either mechanism. What does separate them is where single trials end up: matched to the same 25 ms width, 0.00 % of 4000 workspace trials finish at intermediate activity against 99.4 % of linear-detector trials. The all-or-none claim stands, but it rests on the continuous-rating studies below and not on the steepness of any curve.
- **[C]** Only one content can occupy the workspace at a time. A second target arriving while the first holds the workspace is missed: the attentional blink (toy 5.4, where report of the second target recovers from 0.40 to 1.00 as the lag grows past the median 330 ms episode). **The toy explains none of that shape, and says so.** The inhibition needed to hold the second target below its own fold is $I_2-I_c=0.35-0.225=0.125$, and the toy uses 0.6, nearly five times it, so the trough sits at 0.43 to 0.46 for every inhibition from 0.1 to 0.6 and the architecture's one parameter does nothing. From a 400 ms lag on the recovery limb matches the cumulative distribution of the release time to within 0.07, which is to say it is the assumption read back out, and the floor is set by the dynamical noise alone, moving from 0.22 to 0.45 as that noise goes from 0.05 to 0.30 (**Derived here**). Two chosen parameters fix the two features of the curve.
- **[C]** Ignition should occur both when content enters the workspace (stimulus onset) and when it changes (stimulus offset).

### Predictions and falsifiers

- **[C]** A late (about 300 ms), nonlinear, fronto-parietal "ignition" should separate seen from unseen trials.
- **[C]** **Access latency should scale with conduction delay.** If ignition takes a fixed number of recurrent loops, then slowing conduction should stretch the latency by the same factor: in demyelinating disease, where conduction velocity is measurably reduced, and under cooling, which lengthens conduction time, access latency should rise in proportion while the loop count stays put (toy 5.2). Falsified if latency is unchanged where conduction is measurably slower.
- **[C]** **The access latency should follow the distance from threshold, not the loop count.** Measured against drive above the detection threshold rather than against raw intensity, and with the threshold pinned to about 0.1 %, latency should fall as a power of that distance, near $-0.63$ over the 100 to 500 ms window and approaching $-1/2$ only much closer to threshold (toy 5.1). Falsified if latency is flat in that distance, or if the fitted exponent stays near $-0.63$ when the measurement window is moved much closer to threshold, where the fold requires it to shallow out toward $-1/2$.
- **[C]** **The blink's recovery limb should be the distribution of the first target's own processing time.** Serial access says the second target is reported once the workspace is free, so the rising limb is the cumulative distribution of however long the first target holds it, and that distribution is separately measurable as the first target's reaction times in the same subjects. Falsified if the two distributions differ in shape where both are measured, which no part of this study has checked (toy 5.4).
- **[C]** The prefrontal cortex should carry the conscious content, including all its features. **Sized here:** the test of 2025 found some features of the content there and not others, and the next line gives the numbers for how large a null has to be before it counts (**Derived here**, toy 5.5).
- **[C]** **A brain-level reading of ignition needs patients, not electrodes.** If ignition is a property of a brain, the number that matters is how many brains showed none, and 31 bound the share only at 9.21 %. Ruling out one brain in 100 needs 299 patients with no offset ignition in any of them, which is nearly ten times the iEEG sample of this test and more than its 237 participants across all three methods. Read site by site instead, the existing 655 already bound the share at one in 219, so the two readings are not two strengths of the same test but two different tests, and only one of them has been run (toy 5.5).
- **[C]** In the Cogitate test, GNW predicted ignition at stimulus offset in prefrontal cortex (toy 5.5).
- **[C]** Visibility near threshold should be bimodal: on a continuous rating scale, intermediate ratings should be rare, and late activity should jump rather than grow in proportion to visibility. A graded distribution at threshold with late activity scaling smoothly would count against ignition. The test is sharpest in the masking band where recurrent processing and the workspace give different verdicts (section 26, toy 26.4), and it is the access side of recurring structure 1.

### Evidence for

- **Replicated.** **[E]** Masking, attentional blink and inattentional blindness all show the nonlinear access pattern GNW predicts, with late, widespread activity on seen trials (Dehaene & Changeux 2011, review).
- **Peer-reviewed.** **[C]** In the attentional blink, people given a continuous visibility scale used it in an all-or-none way: blinked targets were either reported as well as targets outside the blink or not detected at all (Sergent & Dehaene 2004).
- **Peer-reviewed.** **[C]** With the target-mask interval varied in small steps, early occipito-temporal responses (before about 250 ms) reflected subliminal processing, while a late (after about 270 ms), widely distributed fronto-parieto-temporal activation followed the same nonlinear curve as reports (Del Cul, Baillet & Dehaene 2007).
- **Peer-reviewed.** **[C]** In Cogitate, the category of the stimulus could be decoded from prefrontal cortex, consistent with broadcast of content (Cogitate Consortium 2025).
- **Peer-reviewed.** **[C]** In 43 patients and 4445 intracranial sites, Noy et al. (2015) found the delayed (about 300 ms) fronto-parietal response only for events linked to an overt motor response, not for conscious perception as such, while a faster global spread of low-magnitude, poorly content-selective activity reached fronto-parietal sites at about 200 ms. They read this as support for local rather than global models (only the PubMed record and abstract were read). It bears directly on the 300 ms ignition claimed above, and on the broadcast reading of it.
- **Preprint.** **[C]** A model of activity spreading on a 998-region human connectome treats conscious access as self-sustained percolation at a critical threshold. Near that threshold, mutual information between regions, complexity and an approximate $\Phi$ all peak, the precuneus and angular gyri emerge as hubs, a second stimulus spreads only after a delay (like masking) and only one of two competing stimuli wins (like binocular rivalry) (Tagliazucchi 2017, arXiv:1709.00050). This is a bridge between GNW's ignition and IIT's integration, and it places the hubs in posterior cortex, which fits Cogitate better than a purely prefrontal workspace.

### Criticism

- **The model's hysteresis loop is symmetric and the measured one is not.** Toy 5.2 ignites and extinguishes at equal and opposite inputs, because a symmetric nonlinearity cannot do otherwise. The measurement is lopsided: in mice the halothane EC50 for induction is 2.85 times the EC50 for emergence, and the Hill slope is 30.9 going in against 3.7 coming out, a factor of 8.4, with brain concentrations confirming it is not the drug lagging behind the tissue (Friedman et al. 2010, full text read; section 29). An ignition account predicts that a loop exists, which is a real success, and says nothing about why going out is sharp and coming back is gradual. **[C]** The authors' own reading, that reconstituting a conscious state is harder than disrupting one, is the part a symmetric switch has no term for.
- Cogitate found no offset ignition in any of 655 prefrontal electrodes, against GNW's preregistered prediction, and prefrontal cortex did not carry stimulus identity or orientation, only category (Cogitate Consortium 2025). The orientation null is the firmer half of that: $\mathrm{BF}_{01}$ ran from 5.11 to 8.65 for orientation, and identity was absent in every prefrontal region at every time window tested.
- **What the offset null excludes, and what it does not.** Zero hits in 655 electrodes bounds the share of igniting sites at 0.456 % one-sided at 95 % (Clopper-Pearson), which is one site in 219, or at most two of the 655, and the paper adds $\mathrm{BF}_{01}>3$ at every prefrontal electrode. Two things loosen it. The paper's own exploratory pass found one electrode with the predicted onset-and-offset pattern, in the inferior frontal sulcus at 0.15 s after each edge; at one hit in 655 the bound is 0.722 %, looser by 1.58. More importantly, GNW predicts ignition of a brain, not of a site, and the 655 electrodes came from 31 patients, so on the patient as the unit zero hits bound the share at 9.21 %, one brain in 10.9, which is 20.2 times looser. The data cannot settle which unit is right: the theory has to say whether a brain that ignites anywhere counts, and GNW as stated says it does. Quoting 655 therefore overstates the result by a factor of 20 unless the theory is read site by site (toy 5.5, **Derived here**).
- Critics argue that much of the "ignition" may reflect the act of reporting rather than experience itself; no-report paradigms are designed to separate the two (Tsuchiya et al. 2015, a review proposing them).
- In binocular rivalry without report, measured through eye movements and pupil size, differential frontal activity disappeared while occipital and parietal activity remained (Frässle et al. 2014). Frontal involvement may therefore belong to report and introspection. The theory's authors now describe ignition as recurrent amplification that makes a representation globally available, which they distinguish from report itself (Mashour et al. 2020, review); a no-report version of the bimodality test above would separate the two readings.
- **The arm that produced the strongest null was the one with no held-out set.** The MEG and fMRI arms of the 2025 test were split into an optimisation third and a replication two-thirds, and the analysis pipelines were fixed on the first before being applied to the second (MEG $n=65$, fMRI $n=73$). The paper states that this procedure was not used for the iEEG data, because of the serendipitous nature of the recording and electrode placement. The 655-electrode offset null is an iEEG result, so it is the headline finding that was not protected that way, and no power analysis or sample-size justification is given anywhere in the paper (Cogitate Consortium 2025).
- As a theory of access it says nothing about why accessed information is experienced (section 10).

### Further in

**What this section left out.** What becomes of a flash that fails to ignite. In this section it is gone. In the laboratory failed flashes add up: a hidden letter named 11.9 % of the time after one showing was named 43.1 % after five and 48.9 % after ten (Pang & Elntib 2021, full text read).

**Newer results.**
- **Preprint.** **[C]** A second look at the public recordings finds the signal at the *end* of a picture that the main test missed. Feedback from the front of the brain was needed 300 to 500 ms after a picture came on and from 400 ms after it went off, in about 100 people and in both halves of the data (Bandara, Rowe & Garrido 2026 [preprint], read through a reading tool).
- **Peer-reviewed.** **[C]** Another re-analysis, with 246 measures of connection, finds ignition whether or not the picture mattered to the task, and calls its support for the theory tentative (Bryant & Whyte 2026, abstract read).
- **Peer-reviewed.** **[C]** Against that, a study with magnetic recording found the front of the brain involved only when people had to report (He et al. 2026, abstract read).
- **Peer-reviewed.** **[C]** In five patients with electrodes deep in the brain, parts of the thalamus went with awareness earlier and more strongly than the front of the brain did (Fang et al. 2025, read in a news release). The fire may be lit from below.

**Strongest case.** No other theory explains so many ordinary failures of seeing with one mechanism: masking, the blink, and not noticing what is in plain view.

**Worst problem.** Its two best-known signatures come and go with the analysis and with whether anyone has to answer. What may be ignition of *awareness* may be ignition of *telling*.

**One term further.** Toy 83.1 adds the sparks that failed. **[P]**

**Beside the author's picture.** As a theory of consciousness it clashes on three points. Read as a theory of awareness only, which the author keeps apart, every clash goes. It would then say how the flame rises, and leave open what burns.

### Constraint ledger

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Ignition is ordinary neural dynamics. |

### In light of the others

**What only this view says.** A content becomes conscious when it ignites: a non-linear, all-or-none, self-sustained broadcast from prefrontal and parietal hubs about 0.3 s after the stimulus. It is the only view with a sharp switch for access and a direct account of report.

**What it shares.** Section 6 recasts selection as precision weighting; section 4 shares the synchrony. In section 10's terms GNW is a theory of access (awareness). Its access time sets section 16's "last 0.3 s", and the readiness potential of section 20 is a result about the same timing. The percolation model links ignition to an approximate $\Phi$ (section 2).

**Where it conflicts.** Section 2 on posterior against prefrontal cortex, and the two theories did not lose equally there: the offset null carries $\mathrm{BF}_{01}>3$ at every one of 655 electrodes, while section 2's synchrony null bottoms out at 1.15, which leaves that null at 53.5 % from even odds (toy 5.5). Section 6: free energy has no threshold. Section 10: Block's overflow says experience outruns access. Section 9 treats access as a late, brain-level step. Within the threshold models of this study, GNW is the only discontinuous one: it switches with hysteresis, while sections 4, 14, 15 and 29 switch continuously (section 7's subject count jumps, by its exclusion rule) (toy in "Recurring unexplained structure").

**Added in version 1.10.0.** Section 56 adds the time an answer takes to come back, so that a flash too short to meet its own echo is not seen. Section 57 asks a workspace to explain why people think at about ten bits a second, and answers 3 to 19 by how the wiring map is treated. Section 59 is the opposite view, in which the brain does not make consciousness; what it does to awareness is left open there.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_bistable_unit.py`](../toys/05_global_workspace/01_bistable_unit.py) | the core of "ignition": one self-exciting population with two stable states. |
| 2 | [`02_ignition_hysteresis.py`](../toys/05_global_workspace/02_ignition_hysteresis.py) | ignition and hysteresis, and whether the loop is long enough to carry them. |
| 3 | [`03_masking_threshold.py`](../toys/05_global_workspace/03_masking_threshold.py) | visibility under masking: a sharp threshold in "seen" reports. |
| 4 | [`04_attentional_blink.py`](../toys/05_global_workspace/04_attentional_blink.py) | the attentional blink from a workspace that holds one thing at a time. |
| 5 | [`05_cogitate_predictions.py`](../toys/05_global_workspace/05_cogitate_predictions.py) | the two theories' preregistered predictions in the 2025 adversarial test. |

<details>
<summary><b>Level 1: <code>01_bistable_unit.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - the core of "ignition": one self-exciting population with two stable states.
Status: [Contested] (labels as in the README's label table).

Fixed points of x = S(w x + I - theta), S(z) = 1 / (1 + exp(-z / T)), are
found for a range of input I. With strong recurrent weight w there is a band
of I where a low (unconscious) and a high (ignited) state coexist. GNW
attributes the all-or-none character of conscious access to this bistability.

A second block derives how long ignition takes. Above the fold the low state
is gone, but the flow still has to squeeze through the bottleneck the vanished
pair left behind, so the time to reach x = 0.5 diverges as the drive
approaches the fold from above. The passage time is computed by quadrature,
tau * integral dx / (-x + S(w x + I - theta)), which is exact for the
noiseless unit, and the fitted exponent is compared with the -1/2 that a fold
(saddle-node) must give. Inverting it turns a measured access latency into a
statement about how far above its own threshold the drive sits.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

T_GAIN = 0.08          # sigmoid temperature (dimensionless)
W_REC = 1.0            # recurrent weight (dimensionless)
THETA = 0.5            # threshold of the unit (dimensionless)
TAU = 0.020            # membrane-and-synapse time constant, s (as in toys 5.2 to 5.5)
X_IGNITED = 0.5        # activity counted as ignited (dimensionless)

_trapz = getattr(np, "trapezoid", None) or np.trapz


def S(z, T=T_GAIN):
    return 1 / (1 + np.exp(-z / T))


def fixed_points(I, w=W_REC, theta=THETA):
    xs = np.linspace(0, 1, 20001)
    g = S(w * xs + I - theta) - xs
    idx = np.where(np.sign(g[:-1]) != np.sign(g[1:]))[0]
    return np.unique(np.round(xs[idx], 3))


def fold_input(w=W_REC, theta=THETA, T=T_GAIN, upper=False):
    """Closed form for the input at which a stable and an unstable branch merge.

    At a fold the curve x = S(w x + I - theta) is tangent to the diagonal, so
    w S'(z) = 1. With S' = S (1 - S) / T that is S (1 - S) = T / w, a quadratic
    whose two roots are the lower and upper tangency. Needs 4 T < w: below that
    the gain is too low for the unit to be bistable at any input.
    """
    disc = 1.0 - 4.0 * T / w
    if disc <= 0:
        return None
    s = (1.0 + np.sqrt(disc)) / 2.0 if upper else (1.0 - np.sqrt(disc)) / 2.0
    z = T * np.log(s / (1.0 - s))
    return z - w * s + theta      # x at the fold equals s


def passage_time(I, x0=0.0, x1=X_IGNITED, n=200001, tau=TAU):
    """Time for the noiseless unit to run from x0 to x1 under constant drive I.

    dx/dt = (-x + S(w x + I - theta)) / tau is separable, so the time is the
    integral of dx over the velocity. Returns nan if the flow stalls on the way,
    which is what happens below the fold: the low fixed point is still there.
    """
    xs = np.linspace(x0, x1, n)
    v = (-xs + S(W_REC * xs + I - THETA)) / tau
    if np.min(v) <= 0:
        return np.nan
    return float(_trapz(1.0 / v, xs))


def drive_for_latency(target_s, i_c, lo=1e-6, hi=1.0, rounds=40, n=40001):
    """How far above the fold the drive must sit to ignite in target_s seconds."""
    for _ in range(rounds):
        mid = np.sqrt(lo * hi)
        if passage_time(i_c + mid, n=n) > target_s:
            lo = mid
        else:
            hi = mid
    return float(np.sqrt(lo * hi))


def latency_block(quick=False):
    i_c = fold_input()
    i_c_up = fold_input(upper=True)
    print(f"Fold at I = {i_c:+.6f} (closed form), its partner at I = {i_c_up:+.6f}; "
          f"activity there x = {(1.0 - np.sqrt(1.0 - 4.0 * T_GAIN / W_REC)) / 2.0:.4f}")
    assert abs(i_c + i_c_up) < 1e-12, "the two folds of this symmetric unit must be +-I_c"
    assert abs(max(fixed_points(i_c - 0.01)) - max(fixed_points(i_c + 0.01))) < 0.01
    assert len(fixed_points(i_c - 0.02)) == 3 and len(fixed_points(i_c + 0.02)) == 1, \
        "three fixed points below the fold, one above"
    assert np.isnan(passage_time(i_c - 0.02)), "below the fold the flow must stall"

    eps = 10.0 ** np.linspace(-4, -1, 7 if quick else 13)
    lat = np.array([passage_time(e + i_c, n=40001 if quick else 200001) for e in eps])
    for e, t in zip(eps, lat):
        print(f"  drive {100 * e / i_c:7.3f} % above the fold: ignites in {1e3 * t:8.1f} ms")
    k = 4 if not quick else 3
    near = np.polyfit(np.log(eps[:k]), np.log(lat[:k]), 1)[0]
    whole = np.polyfit(np.log(eps), np.log(lat), 1)[0]
    print(f"Fitted exponent: {near:+.3f} over the closest {k} points, {whole:+.3f} over all "
          f"{len(eps)} (three decades). A fold must give -1/2 in the limit.")
    assert abs(near + 0.5) < 0.03, "close to the fold the exponent must be -1/2"
    assert whole < near, "fitting over a wide range reads steeper than the true law"

    print("Reading a measured access latency back as a distance from threshold:")
    for ms in (100, 200, 300, 500):
        e = drive_for_latency(ms / 1000.0, i_c)
        print(f"  {ms:3d} ms of ignition needs the drive {100 * e / i_c:5.2f} % above the fold")
    wide = drive_for_latency(0.100, i_c) / drive_for_latency(0.500, i_c)
    print(f"The whole 100 to 500 ms range of reported access latencies fits in a band "
          f"{wide:.0f} times wide in distance from threshold, and under "
          f"{100 * drive_for_latency(0.100, i_c) / i_c:.0f} % of the threshold itself.")

    # What an experiment in the human range would actually fit, and how well it
    # has to know the threshold to fit it. The asymptotic -1/2 is not reachable:
    # latencies of 100 to 500 ms sit too far above the fold for the limit to hold.
    win_ms = (500, 400, 300, 200, 150, 100)
    win = np.array([drive_for_latency(ms / 1000.0, i_c) for ms in win_ms])
    win_lat = np.array([passage_time(e + i_c) for e in win])
    win_exp = np.polyfit(np.log(win), np.log(win_lat), 1)[0]
    print(f"Across that window the fitted exponent is {win_exp:+.3f}, not -1/2: an experiment "
          f"covering 100 to 500 ms should expect about {win_exp:+.2f}.")
    assert -0.70 < win_exp < -0.55, "the measurable window must read steeper than the limit"
    print("How precisely the threshold has to be known to recover that:")
    for rel in (0.001, 0.01, 0.03):
        got = []
        for s in (-1, 1):
            shifted = win - s * rel * i_c
            keep = shifted > 0
            got.append(np.polyfit(np.log(shifted[keep]), np.log(win_lat[keep]), 1)[0]
                       if keep.sum() >= 3 else np.nan)
        print(f"  threshold off by {100 * rel:4.1f} %: exponent reads {got[0]:+.2f} to {got[1]:+.2f}")
    assert np.isfinite(win_exp)
    return i_c, eps, lat


def main(quick=False):
    Is = np.linspace(-0.5, 0.5, 201)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4))
    for I in Is:
        fps = fixed_points(I)
        ax.plot([I] * len(fps), fps, "k.", ms=2)
    for I in [-0.3, -0.1, 0.0, 0.1, 0.3]:
        print(f"I = {I:+.1f}: fixed points at x = " + ", ".join(f"{x:.3f}" for x in fixed_points(I)))
    i_c, eps, lat = latency_block(quick=quick)
    for s in (-1, 1):
        ax.axvline(s * i_c, color="C3", lw=1, ls=":")
    ax.set(xlabel="input I", ylabel="activity x at fixed points",
           title="Bistability (middle branch unstable)")

    bx.loglog(eps, 1e3 * lat, "o-", label="passage time to x = 0.5")
    ref = 1e3 * lat[0] * (eps / eps[0]) ** -0.5
    bx.loglog(eps, ref, "--", color="C3", label="slope -1/2 (fold)")
    bx.axhline(300, color="C7", lw=1, ls=":")
    bx.set(xlabel="drive above the fold, I - I_c", ylabel="time to ignite (ms)",
           title="Critical slowing at the fold (dotted line: 300 ms)")
    bx.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 05/01 -v`:

```text
I = -0.3: fixed points at x = 0.000
I = -0.1: fixed points at x = 0.001, 0.649, 0.993
I = +0.0: fixed points at x = 0.002, 0.500, 0.998
I = +0.1: fixed points at x = 0.007, 0.351, 0.999
I = +0.3: fixed points at x = 1.000
Fold at I = +0.224936 (closed form), its partner at I = -0.224936; activity there x = 0.0877
  drive   0.044 % above the fold: ignites in   2713.8 ms
  drive   0.079 % above the fold: ignites in   2021.4 ms
  drive   0.141 % above the fold: ignites in   1502.1 ms
  drive   0.250 % above the fold: ignites in   1112.5 ms
  drive   0.445 % above the fold: ignites in    820.2 ms
  drive   0.791 % above the fold: ignites in    600.8 ms
  drive   1.406 % above the fold: ignites in    436.0 ms
  drive   2.500 % above the fold: ignites in    312.3 ms
  drive   4.446 % above the fold: ignites in    219.4 ms
  drive   7.906 % above the fold: ignites in    149.8 ms
  drive  14.059 % above the fold: ignites in     98.1 ms
  drive  25.000 % above the fold: ignites in     60.8 ms
  drive  44.457 % above the fold: ignites in     35.5 ms
Fitted exponent: -0.516 over the closest 4 points, -0.609 over all 13 (three decades). A fold must give -1/2 in the limit.
Reading a measured access latency back as a distance from threshold:
  100 ms of ignition needs the drive 13.72 % above the fold
  200 ms of ignition needs the drive  5.13 % above the fold
  300 ms of ignition needs the drive  2.67 % above the fold
  500 ms of ignition needs the drive  1.10 % above the fold
The whole 100 to 500 ms range of reported access latencies fits in a band 12 times wide in distance from threshold, and under 14 % of the threshold itself.
Across that window the fitted exponent is -0.634, not -1/2: an experiment covering 100 to 500 ms should expect about -0.63.
How precisely the threshold has to be known to recover that:
  threshold off by  0.1 %: exponent reads -0.65 to -0.61
  threshold off by  1.0 %: exponent reads -0.82 to -0.33
  threshold off by  3.0 %: exponent reads -1.13 to -0.43
```

![the core of "ignition": one self-exciting population with two stable states](../figures/05_global_workspace/01_bistable_unit.png)

*Limits:* One rate unit with sigmoid gain; parameters chosen to show bistability. The latency block is exact for the noiseless unit and no more: real ignition is noisy, and noise lets a trial cross early or stall, which widens the latency distribution and would shift any fitted exponent again. The drive is held constant, where a real stimulus ramps. The time constant tau = 20 ms is the same chosen parameter as in toy 5.2, so every latency in milliseconds scales with it directly, and only the exponents and the percentage distances from threshold are independent of it. The distance from threshold is in the model's own input units, which no experiment measures directly.

</details>

<details>
<summary><b>Level 2: <code>02_ignition_hysteresis.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - ignition and hysteresis, and whether the loop is long enough to carry them.
Status: [Contested] (labels as in the README's label table).

Integrates tau dx/dt = -x + S(w x + I(t) - theta) while the input ramps up and
then back down. Activity jumps up abruptly at one input level and falls at a
lower one. GNW predicts this non-linear, history-dependent "ignition" in
fronto-parietal recordings when a stimulus crosses into awareness.

RECOMPUTED HERE (second block). The time constant tau = 20 ms above is a
chosen parameter, and so is the roughly 300 ms that GNW puts on ignition.
The second block asks whether anatomy gives those numbers. One recurrent
loop costs two conduction times plus two synaptic delays:
    t_loop = 2 L / v + 2 d_syn
Measured axonal conduction velocities in awake cortex (Swadlow 1990, four
classes of efferent neuron in rabbit S-1) are 1.31, 2.15, 2.53 and
12.92 m/s. Cortical path lengths run from a 2 cm local hop to a 15 cm
interhemispheric route. The toy prints t_loop for each pair and how many
loops fit in 300 ms. Seven of the sixteen pairs land between 15 and
50 ms, so tens of milliseconds is not a special number: it is what most
combinations of a measured velocity and a cortical path length give. A
theory that arrives at 25 ms has therefore matched the brain's wiring
rather than predicted anything, which is the deflationary reading the
synthesis takes. The one combination the arithmetic does rule out is the
interhemispheric route at the slow measured velocities, which costs
142 ms a loop, seven times the tau used above.
Ringo et al. (1994) make the same point from fibre diameters: the
average myelinated fibre between the human temporal lobes carries a
one-way delay of over 25 ms, which is why they argue time-critical work
stays inside one hemisphere.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def S(z, T=0.08):
    return 1 / (1 + np.exp(-z / T))


V_MEASURED = {                 # m/s, Swadlow 1990, awake rabbit S-1
    "ipsilateral cortico-cortical": 1.31,
    "callosal": 2.15,
    "layer-6 corticofugal": 2.53,
    "layer-5 corticofugal": 12.92,
}
PATHS = {"local hop": 0.02, "within a lobe": 0.05,
         "across a hemisphere": 0.10, "between hemispheres": 0.15}
D_SYN = 1.0e-3                 # s per synapse, assumed; textbook range 0.5 to 2 ms
IGNITION = 0.300               # s, GNW's ignition latency (section 5)
TAU_USED = 0.020               # s, the time constant used in the block above


def loop_time(length_m, v_m_s, d_syn=D_SYN):
    """Round trip over one path plus a synapse at each end."""
    return 2.0 * length_m / v_m_s + 2.0 * d_syn


def anatomy_block():
    print()
    print("what anatomy gives for one recurrent loop (RECOMPUTED HERE):")
    head = f"{'axon class':30s}" + "".join(f"{k:>22s}" for k in PATHS)
    print(head)
    hits = []
    for name, v in V_MEASURED.items():
        row = f"{name:30s}"
        for pname, L in PATHS.items():
            tl = loop_time(L, v)
            row += f"{tl * 1e3:12.1f} ms{IGNITION / tl:7.1f}x"
            if 0.015 <= tl <= 0.050:
                hits.append((name, pname, tl, IGNITION / tl))
        print(row)
    print("each cell: loop time, then how many loops fit in GNW's 300 ms ignition")
    print(f"the block above used tau = {TAU_USED * 1e3:.0f} ms; "
          f"{len(hits)} of {len(V_MEASURED) * len(PATHS)} pairs land in 15 to 50 ms:")
    for name, pname, tl, k in hits:
        print(f"  {name}, {pname}: {tl * 1e3:.1f} ms, {k:.1f} loops in 300 ms")
    far = loop_time(PATHS["between hemispheres"], V_MEASURED["callosal"])
    print(f"the interhemispheric route costs {far * 1e3:.0f} ms a loop, "
          f"{far / TAU_USED:.1f} times the tau used above, so it cannot be the loop that ignites")
    assert abs(loop_time(0.02, 2.0) - (0.02 + 0.002)) < 1e-12
    return hits


def main(quick=False):
    dt, tau = 1e-3, 0.02
    n = 2000 if quick else 6000
    I = np.r_[np.linspace(-0.4, 0.4, n), np.linspace(0.4, -0.4, n)]
    x, xs = 0.0, []
    for i in I:
        x += dt / tau * (-x + S(x + i - 0.5))
        xs.append(x)
    xs = np.array(xs)
    up = I[:n][np.argmax(xs[:n] > 0.5)]
    down = I[n:][np.argmax(xs[n:] < 0.5)]
    print(f"ignites at I = {up:+.3f} on the way up, extinguishes at I = {down:+.3f} on the way down")
    anatomy_block()
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    ax[0].plot(I[:n], xs[:n], label="input rising")
    ax[0].plot(I[n:], xs[n:], label="input falling")
    ax[0].set(xlabel="input I", ylabel="workspace activity x", title="Ignition with hysteresis")
    ax[0].legend()
    lengths = np.linspace(0.01, 0.16, 120)
    for name, v in V_MEASURED.items():
        ax[1].plot(lengths * 100, loop_time(lengths, v) * 1e3, label=f"{name} ({v} m/s)")
    ax[1].axhspan(15, 50, color="0.85", zorder=0)
    ax[1].axhline(TAU_USED * 1e3, color="k", ls=":", lw=1)
    ax[1].annotate("tau used above, 20 ms", (1.5, 22), fontsize=7)
    ax[1].set(xlabel="path length (cm)", ylabel="loop time (ms)", yscale="log",
              title="One recurrent loop from measured\nconduction velocities")
    ax[1].legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 05/02 -v`:

```text
ignites at I = +0.247 on the way up, extinguishes at I = -0.247 on the way down

what anatomy gives for one recurrent loop (RECOMPUTED HERE):
axon class                                 local hop         within a lobe   across a hemisphere   between hemispheres
ipsilateral cortico-cortical          32.5 ms    9.2x        78.3 ms    3.8x       154.7 ms    1.9x       231.0 ms    1.3x
callosal                              20.6 ms   14.6x        48.5 ms    6.2x        95.0 ms    3.2x       141.5 ms    2.1x
layer-6 corticofugal                  17.8 ms   16.8x        41.5 ms    7.2x        81.1 ms    3.7x       120.6 ms    2.5x
layer-5 corticofugal                   5.1 ms   58.9x         9.7 ms   30.8x        17.5 ms   17.2x        25.2 ms   11.9x
each cell: loop time, then how many loops fit in GNW's 300 ms ignition
the block above used tau = 20 ms; 7 of 16 pairs land in 15 to 50 ms:
  ipsilateral cortico-cortical, local hop: 32.5 ms, 9.2 loops in 300 ms
  callosal, local hop: 20.6 ms, 14.6 loops in 300 ms
  callosal, within a lobe: 48.5 ms, 6.2 loops in 300 ms
  layer-6 corticofugal, local hop: 17.8 ms, 16.8 loops in 300 ms
  layer-6 corticofugal, within a lobe: 41.5 ms, 7.2 loops in 300 ms
  layer-5 corticofugal, across a hemisphere: 17.5 ms, 17.2 loops in 300 ms
  layer-5 corticofugal, between hemispheres: 25.2 ms, 11.9 loops in 300 ms
the interhemispheric route costs 142 ms a loop, 7.1 times the tau used above, so it cannot be the loop that ignites
```

![ignition and hysteresis, and whether the loop is long enough to carry them](../figures/05_global_workspace/02_ignition_hysteresis.png)

*Limits:* Single-population rate model; no thalamus or long-range anatomy. The loop-time block is arithmetic on measured velocities, not a simulation: the four velocities are from rabbit somatosensory cortex and are applied to human path lengths, the 1 ms synaptic delay is assumed (textbook range 0.5 to 2 ms), the path lengths are round numbers rather than tractography, and a real loop may cross more than two synapses, which would lengthen every cell in the table.

</details>

<details>
<summary><b>Level 3: <code>03_masking_threshold.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - visibility under masking: a sharp threshold in "seen" reports.
Status: [Contested] (labels as in the README's label table).

A target drives the workspace (input I = 0.3) for d ms, then a mask replaces
it (I = 0). Noise is added to the dynamics. Because the unit is bistable, a
trial is "seen" if activity has crossed into the self-sustaining ignited
state before the mask arrives (x > 0.5 at 500 ms). For comparison, a linear
leaky detector with Gaussian readout noise sees the same input. The workspace
gives a steeper psychometric curve (narrow 10-90 % range), which is what GNW
reads in masking studies as the all-or-none signature.

Three later blocks test whether that reading holds, and it does not. The
linear detector's 10-90 width has a closed form proportional to its readout
noise, so it can be made as steep as wanted; a noise sweep shows the bistable
width is proportional to its own dynamical noise in the same way. Steepness
therefore compares two chosen noise levels and nothing else. What does
separate the two mechanisms is the trial-by-trial distribution: matched to the
same psychometric width, the workspace puts no trials at intermediate activity
and the linear detector puts nearly all of them there.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def S(z, T=0.08):
    return 1 / (1 + np.exp(-z / T))


Z90 = 1.2815515655446004      # the standard normal's 90th percentile


def final_activity(dur_ms, n, gen, dt=1e-3, tau=0.02, sig=0.25):
    """Activity of n noisy trials 500 ms after target onset."""
    x = np.zeros(n)
    for k in range(500):
        I = 0.3 if k < dur_ms else 0.0
        x += dt / tau * (-x + S(x + I - 0.5)) + sig * np.sqrt(dt) * gen.normal(size=n)
    return x


def p_seen_gnw(dur_ms, n, gen, dt=1e-3, tau=0.02, sig=0.25):
    return (final_activity(dur_ms, n, gen, dt=dt, tau=tau, sig=sig) > 0.5).mean()


def linear_width(noise, tau_ms=100.0, crit=0.3):
    """Closed form for the linear detector's 10-90 width in target duration.

    Its internal variable is y(d) = 1 - exp(-d/tau) read against a criterion
    with Gaussian noise, so the 10-90 range spans 2 Z90 noise in y. Converting
    to duration at the criterion, where dy/dd = (1 - crit)/tau, gives the width
    below. It is proportional to the readout noise, so the slope of the
    psychometric curve carries no information the noise does not already fix.
    """
    return 2.0 * Z90 * noise * tau_ms / (1.0 - crit)


def noise_for_width(target_ms, tau_ms=100.0, crit=0.3):
    """The readout noise that makes the linear detector exactly this steep."""
    return target_ms * (1.0 - crit) / (2.0 * Z90 * tau_ms)


def p_seen_linear(dur_ms, tau_ms=100.0, crit=0.3, noise=0.15):
    y = 1 - np.exp(-dur_ms / tau_ms)               # leaky integrator of the target
    z = (y - crit) / noise
    return 0.5 * (1 + np.tanh(z * 0.7978845608 * (1 + 0.044715 * z * z)))   # Gaussian CDF approx


def width(durs, p):
    lo = np.interp(0.1, p, durs)
    hi = np.interp(0.9, p, durs)
    return hi - lo


def main(quick=False):
    gen = rng(13)
    n = 300 if quick else 1500
    durs = np.arange(10, 130, 10 if quick else 5)
    p_g = np.array([p_seen_gnw(d, n, gen) for d in durs])
    p_l = np.array([p_seen_linear(d) for d in durs])
    for d, a, b in zip(durs, p_g, p_l):
        print(f"target {d:3d} ms: P(seen) workspace = {a:.2f}   linear detector = {b:.2f}")
    print(f"10-90 % range: workspace {width(durs, np.maximum.accumulate(p_g)):.0f} ms, "
          f"linear {width(durs, p_l):.0f} ms")
    w_gnw = width(durs, np.maximum.accumulate(p_g))

    # 1. Is the linear detector's steepness a fact about it, or a chosen number?
    print(f"Linear detector: closed-form 10-90 width {linear_width(0.15):.1f} ms at a readout noise "
          f"of 0.15, against {width(durs, p_l):.0f} ms measured here.")
    assert abs(linear_width(0.15) - width(durs, p_l)) < 4.0, "the closed form must match the sweep"
    matched = noise_for_width(w_gnw)
    print(f"A readout noise of {matched:.3f} instead would make it exactly as steep as the workspace "
          f"({w_gnw:.0f} ms), and anything smaller would make it steeper. The width is proportional to "
          f"the noise, so this comparison was never a test.")
    assert abs(linear_width(matched) - w_gnw) < 1e-9

    # 2. The bistable width scales with its own noise in the same way.
    sigs = (0.15, 0.25, 0.35) if quick else (0.15, 0.20, 0.25, 0.35, 0.50)
    wide = np.arange(5, 200, 10 if quick else 5)
    ws = []
    for s in sigs:
        g2 = rng(13)
        ps = np.array([p_seen_gnw(d, n, g2, sig=s) for d in wide])
        ws.append(width(wide, np.maximum.accumulate(ps)))
        print(f"  workspace at dynamical noise {s:.2f}: 10-90 width {ws[-1]:5.1f} ms "
              f"({ws[-1] / s:5.1f} ms per unit noise)")
    ratio = np.array(ws) / np.array(sigs)
    print(f"Width per unit noise varies by {100 * (ratio.max() / ratio.min() - 1):.0f} % across a "
          f"{sigs[-1] / sigs[0]:.1f}-fold range of noise, so both mechanisms have a width set by their "
          f"own noise and neither slope is a signature of anything.")
    assert ratio.max() / ratio.min() < 1.25, "the bistable width is near-proportional to its noise"

    # 3. What does separate them: where single trials end up, at matched width.
    g3 = rng(7)
    d50 = float(np.interp(0.5, np.maximum.accumulate(p_g), durs))
    xs_gnw = final_activity(round(d50), n if quick else 4000, g3)
    y = 1 - np.exp(-d50 / 100.0)
    xs_lin = np.clip(y + matched * rng(8).normal(size=n if quick else 4000), 0, 1)
    mid_g = float(np.mean(np.abs(xs_gnw - 0.5) < 0.3))
    mid_l = float(np.mean(np.abs(xs_lin - 0.5) < 0.3))
    print(f"At the {d50:.0f} ms half-way point, with both matched to a {w_gnw:.0f} ms width: "
          f"{100 * mid_g:.2f} % of workspace trials end at intermediate activity (0.2 to 0.8) "
          f"against {100 * mid_l:.2f} % of linear-detector trials.")
    assert mid_g < 0.02 < mid_l, "the trial distribution, not the slope, is the discriminator"
    print("So a continuous visibility rating separates these mechanisms and a psychometric slope "
          "does not, which is what the all-or-none rating studies in this section actually test.")

    fig, (ax, bx, cx) = plt.subplots(1, 3, figsize=(15, 4))
    ax.plot(durs, p_g, "o-", label="workspace ignition (bistable)")
    ax.plot(durs, p_l, "s--", label="linear detector")
    ax.set(xlabel="target duration before mask (ms)", ylabel="P(reported seen)", title="Masking psychometric curve")
    ax.legend()
    bx.plot(sigs, ws, "o-", label="workspace (measured)")
    bx.plot(sigs, [linear_width(s) for s in sigs], "s--", label="linear (closed form)")
    bx.set(xlabel="that mechanism's own noise", ylabel="10-90 width (ms)",
           title="Both widths are proportional to noise")
    bx.legend()
    bins = np.linspace(0, 1, 26)
    cx.hist(xs_gnw, bins=bins, alpha=0.6, label="workspace")
    cx.hist(xs_lin, bins=bins, alpha=0.6, label="linear, matched width")
    cx.axvspan(0.2, 0.8, color="C7", alpha=0.15)
    cx.set(xlabel="reported visibility at the half-way point", ylabel="trials",
           title="Where single trials end up (shaded: intermediate)")
    cx.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 05/03 -v`:

```text
target  10 ms: P(seen) workspace = 0.00   linear detector = 0.09
target  15 ms: P(seen) workspace = 0.00   linear detector = 0.14
target  20 ms: P(seen) workspace = 0.00   linear detector = 0.21
target  25 ms: P(seen) workspace = 0.00   linear detector = 0.30
target  30 ms: P(seen) workspace = 0.00   linear detector = 0.39
target  35 ms: P(seen) workspace = 0.05   linear detector = 0.49
target  40 ms: P(seen) workspace = 0.19   linear detector = 0.58
target  45 ms: P(seen) workspace = 0.42   linear detector = 0.66
target  50 ms: P(seen) workspace = 0.62   linear detector = 0.73
target  55 ms: P(seen) workspace = 0.79   linear detector = 0.79
target  60 ms: P(seen) workspace = 0.88   linear detector = 0.84
target  65 ms: P(seen) workspace = 0.93   linear detector = 0.88
target  70 ms: P(seen) workspace = 0.96   linear detector = 0.91
target  75 ms: P(seen) workspace = 0.99   linear detector = 0.94
target  80 ms: P(seen) workspace = 0.99   linear detector = 0.95
target  85 ms: P(seen) workspace = 0.99   linear detector = 0.97
target  90 ms: P(seen) workspace = 1.00   linear detector = 0.97
target  95 ms: P(seen) workspace = 1.00   linear detector = 0.98
target 100 ms: P(seen) workspace = 1.00   linear detector = 0.99
target 105 ms: P(seen) workspace = 1.00   linear detector = 0.99
target 110 ms: P(seen) workspace = 1.00   linear detector = 0.99
target 115 ms: P(seen) workspace = 1.00   linear detector = 0.99
target 120 ms: P(seen) workspace = 1.00   linear detector = 1.00
target 125 ms: P(seen) workspace = 1.00   linear detector = 1.00
10-90 % range: workspace 25 ms, linear 57 ms
Linear detector: closed-form 10-90 width 54.9 ms at a readout noise of 0.15, against 57 ms measured here.
A readout noise of 0.068 instead would make it exactly as steep as the workspace (25 ms), and anything smaller would make it steeper. The width is proportional to the noise, so this comparison was never a test.
  workspace at dynamical noise 0.15: 10-90 width  15.3 ms (101.8 ms per unit noise)
  workspace at dynamical noise 0.20: 10-90 width  20.7 ms (103.4 ms per unit noise)
  workspace at dynamical noise 0.25: 10-90 width  25.7 ms (102.6 ms per unit noise)
  workspace at dynamical noise 0.35: 10-90 width  33.7 ms ( 96.2 ms per unit noise)
  workspace at dynamical noise 0.50: 10-90 width  48.2 ms ( 96.4 ms per unit noise)
Width per unit noise varies by 7 % across a 3.3-fold range of noise, so both mechanisms have a width set by their own noise and neither slope is a signature of anything.
At the 47 ms half-way point, with both matched to a 25 ms width: 0.00 % of workspace trials end at intermediate activity (0.2 to 0.8) against 99.42 % of linear-detector trials.
So a continuous visibility rating separates these mechanisms and a psychometric slope does not, which is what the all-or-none rating studies in this section actually test.
```

![visibility under masking: a sharp threshold in "seen" reports](../figures/05_global_workspace/03_masking_threshold.png)

*Limits:* Bistable unit with noise, compared with a linear detector; not fitted to any masking dataset. The widths are in target-duration milliseconds under this toy's own input of 0.3 and time constant of 20 ms, so only their ratios and their scaling with noise carry over. The middle-band comparison treats the linear detector's internal variable as the visibility a participant would report on a 0 to 1 scale: a linear mechanism whose readout saturated, or whose scale a participant used only at its ends, would look bimodal too, so that comparison tests the mechanism plus the readout and not the mechanism alone. Both noises are free parameters here, which is the point the block makes, so no noise value in it should be read as a measurement.

</details>

<details>
<summary><b>Level 4: <code>04_attentional_blink.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - the attentional blink from a workspace that holds one thing at a time.
Status: [Contested] (labels as in the README's label table).

Two coalitions compete for the workspace through mutual inhibition. T1
ignites coalition 1, which holds the workspace until T1 has been processed
(a variable episode, median about 330 ms), then releases it. T2 (50 ms, then masked)
can only ignite coalition 2 if the workspace is free when it arrives, so T2
is missed at short lags and seen again at long lags. The rising curve is the
attentional blink, which GNW explains by serial access to a single
workspace. (Real data also show "lag-1 sparing"; this minimal toy omits it.)

A second block asks what in this model actually produces the curve, and the
answer is: not the architecture. The inhibition needed to keep T2 below its
own fold has a closed form, and the value used here is nearly five times it,
so mutual inhibition is saturated and its strength changes nothing. The
recovery limb turns out to be the cumulative distribution of the release time
that was put in by hand, and the floor is set by the noise. Two free
parameters fix the two features of the curve, which means the toy displays
its own assumptions rather than explaining the blink. That is worth stating
plainly, and it points at the test the story actually needs.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def S(z, T=0.08):
    return 1 / (1 + np.exp(-z / T))


def p_t2_seen(lag_ms, gen, n, dt=1e-3, tau=0.02, sig=0.2, inhib=0.6):
    x = np.zeros((n, 2))
    release = 100 + gen.gamma(6.0, 60.0, size=n)      # when T1's episode ends (ms)
    for k in range(1600):
        I1 = np.where(100 <= k < 150, 0.3, 0.0) + np.where((k >= release) & (k < release + 50), -0.6, 0.0)
        I2 = 0.35 if 100 + lag_ms <= k < 150 + lag_ms else 0.0
        z1 = x[:, 0] - inhib * x[:, 1] + I1 - 0.5
        z2 = x[:, 1] - inhib * x[:, 0] + I2 - 0.5
        x[:, 0] += dt / tau * (-x[:, 0] + S(z1))
        x[:, 1] += dt / tau * (-x[:, 1] + S(z2))
        x += sig * np.sqrt(dt) * gen.normal(size=(n, 2))
    return (x[:, 1] > 0.5).mean(), np.median(release) - 100


I_FOLD = 0.22493624185709687      # upper fold of the same unit, closed form in toy 5.1
I_T2 = 0.35                       # drive T2 gets in this toy
RELEASE_SHAPE, RELEASE_SCALE = 6.0, 60.0


def critical_inhibition(i_t2=I_T2, x1=1.0):
    """Inhibition at which T2's effective drive falls to its own fold.

    T2 sees i_t2 - inhib * x1, and it can only ignite while that stays above
    the fold, so the architecture stops mattering above i_t2 - I_FOLD.
    """
    return (i_t2 - I_FOLD) / x1


def mechanism_block(lags, ps, n, quick=False):
    i_crit = critical_inhibition()
    print(f"T2's drive is {I_T2}; the fold is {I_FOLD:.5f}, so inhibition above "
          f"{i_crit:.4f} already keeps an ignited T1 from letting T2 through. "
          f"This toy uses 0.6, which is {0.6 / i_crit:.1f} times that.")
    for inhib in ((0.05, 0.15, 0.60) if quick else (0.05, 0.10, 0.125, 0.20, 0.60)):
        p, _ = p_t2_seen(200, rng(14), n, inhib=inhib)
        print(f"  inhibition {inhib:.3f}: P(T2 seen) at a 200 ms lag = {p:.2f}")

    # Is the recovery limb anything but the release time read back out?
    rel = 100 + rng(99).gamma(RELEASE_SHAPE, RELEASE_SCALE, size=40000 if quick else 200000)
    late = [(lag, p, float(np.mean(rel < 100 + lag))) for lag, p in zip(lags, ps) if lag >= 400]
    gap = max(abs(p - c) for _, p, c in late)
    print(f"From a 400 ms lag on, P(T2 seen) matches P(release < 100 + lag) to within {gap:.2f}: "
          f"the recovery limb is the release-time distribution this toy was given, not a result.")
    assert gap < 0.12, "the recovery limb should track the release distribution"

    for sig in ((0.05, 0.20) if quick else (0.05, 0.10, 0.20, 0.30)):
        p, _ = p_t2_seen(175, rng(14), n, sig=sig)
        print(f"  dynamical noise {sig:.2f}: blink floor at a 175 ms lag = {p:.2f}")
    print("So the floor is set by the noise and the recovery by the release time, both chosen, and "
          "the inhibition that is supposed to do the explaining is saturated. The serial-workspace "
          "claim is testable all the same, and this is the test it needs: the recovery limb should "
          "be the distribution of T1's own processing time, measurable as T1's reaction times in the "
          "same subjects.")
    return i_crit


def main(quick=False):
    gen = rng(14)
    n = 200 if quick else 800
    lags = np.arange(100, 1001, 150 if quick else 75)
    ps = []
    for lag in lags:
        p, med = p_t2_seen(lag, gen, n)
        ps.append(p)
        print(f"lag {lag:4d} ms: P(T2 seen) = {p:.2f}")
    print(f"median T1 episode = {med:.0f} ms; the blink recovers around that lag, which is "
          f"circular: that lag was put in as a parameter.")
    mechanism_block(lags, ps, n, quick=quick)
    rel = 100 + rng(99).gamma(RELEASE_SHAPE, RELEASE_SCALE, size=200000)
    fig, (ax, bx) = plt.subplots(1, 2, figsize=(11, 4))
    ax.plot(lags, ps, "o-")
    ax.set(xlabel="T1-T2 lag (ms)", ylabel="P(T2 seen)", ylim=(0, 1.05), title="Attentional blink")
    bx.plot(lags, ps, "o-", label="P(T2 seen)")
    bx.plot(lags, [np.mean(rel < 100 + l) for l in lags], "--", label="P(release < 100 + lag)")
    bx.set(xlabel="T1-T2 lag (ms)", ylabel="probability", ylim=(0, 1.05),
           title="The recovery limb is the release time put in")
    bx.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 05/04 -v`:

```text
lag  100 ms: P(T2 seen) = 0.40
lag  175 ms: P(T2 seen) = 0.39
lag  250 ms: P(T2 seen) = 0.53
lag  325 ms: P(T2 seen) = 0.63
lag  400 ms: P(T2 seen) = 0.72
lag  475 ms: P(T2 seen) = 0.84
lag  550 ms: P(T2 seen) = 0.92
lag  625 ms: P(T2 seen) = 0.95
lag  700 ms: P(T2 seen) = 0.98
lag  775 ms: P(T2 seen) = 0.98
lag  850 ms: P(T2 seen) = 0.99
lag  925 ms: P(T2 seen) = 1.00
lag 1000 ms: P(T2 seen) = 1.00
median T1 episode = 331 ms; the blink recovers around that lag, which is circular: that lag was put in as a parameter.
T2's drive is 0.35; the fold is 0.22494, so inhibition above 0.1251 already keeps an ignited T1 from letting T2 through. This toy uses 0.6, which is 4.8 times that.
  inhibition 0.050: P(T2 seen) at a 200 ms lag = 0.76
  inhibition 0.100: P(T2 seen) at a 200 ms lag = 0.44
  inhibition 0.125: P(T2 seen) at a 200 ms lag = 0.44
  inhibition 0.200: P(T2 seen) at a 200 ms lag = 0.43
  inhibition 0.600: P(T2 seen) at a 200 ms lag = 0.46
From a 400 ms lag on, P(T2 seen) matches P(release < 100 + lag) to within 0.07: the recovery limb is the release-time distribution this toy was given, not a result.
  dynamical noise 0.05: blink floor at a 175 ms lag = 0.22
  dynamical noise 0.10: blink floor at a 175 ms lag = 0.37
  dynamical noise 0.20: blink floor at a 175 ms lag = 0.44
  dynamical noise 0.30: blink floor at a 175 ms lag = 0.45
So the floor is set by the noise and the recovery by the release time, both chosen, and the inhibition that is supposed to do the explaining is saturated. The serial-workspace claim is testable all the same, and this is the test it needs: the recovery limb should be the distribution of T1's own processing time, measurable as T1's reaction times in the same subjects.
```

![the attentional blink from a workspace that holds one thing at a time](../figures/05_global_workspace/04_attentional_blink.png)

*Limits:* Single-slot workspace by construction; blink duration set by a chosen parameter, which the mechanism block now measures rather than hides. Lag-1 sparing is omitted, and real blinks also depend on what the first target is, which this toy has no representation of. The release is an imposed signal, not a dynamical event, so nothing here derives when a workspace should let go. The critical inhibition assumes the first coalition is fully ignited at x = 1; with a partly ignited coalition the threshold is proportionally lower. The falsifier it points to, comparing the recovery limb with the first target's reaction times, has not been checked against any dataset here.

</details>

<details>
<summary><b>Level 5: <code>05_cogitate_predictions.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - the two theories' preregistered predictions in the 2025 adversarial test.
Status: [Contested] (labels as in the README's label table).

For stimuli shown for 0.5, 1.0 and 1.5 s, the toy generates what each theory
predicted (Cogitate Consortium, Nature 2025):
  * GNW: prefrontal ignition at stimulus onset AND a second ignition at
    offset, when the workspace content is updated;
  * IIT: posterior activity (and synchrony) sustained for as long as the
    stimulus is experienced.
It then prints what was reported: no offset ignition in prefrontal cortex,
and no sustained content-specific synchronisation in posterior cortex,
though some posterior activity did track duration. Both theories lost points.

DERIVED HERE (what the two nulls actually exclude):
  * a null's strength is set by three things the reports do not state together:
    the denominator, the unit that is really independent, and the Bayes factor.
    The two flagship nulls of this test differ on all three.
  * 0 of 655 prefrontal electrodes bounds the share of igniting sites at
    0.456 % (one-sided 95 %, Clopper-Pearson), or at most 2 of the 655.
    The paper's own exploratory pass found 1 such electrode, in the inferior
    frontal sulcus; at 1 of 655 the bound is 0.722 %, looser by 1.58.
  * ignition is predicted of a brain, not of a site, and the 655 electrodes
    came from 31 patients. On the patient as the unit, 0 of 31 bounds the
    share at 9.21 %, which is 20.2 times looser than the electrode count
    suggests. Which bound is right is a question about the theory, not the data.
  * the synchrony null runs from BF01 = 1.15 to 4.9, so at its weakest end it
    leaves the null at 53.5 % from even odds, against at least 75 % for the
    offset null (BF01 > 3 at every prefrontal electrode). The offset null
    has a Bayes factor at least 2.61 times the weakest synchrony null's.
  * the synchrony that was found lasted up to 0.75 s, which is longer than the
    shortest stimulus used. So only 2 of the 3 durations can bear on a
    prediction of synchrony lasting as long as the experience; on the 0.5 s
    trials the measured effect already met it.
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

# As reported by the Cogitate Consortium (2025).
PFC_ELECTRODES = 655          # prefrontal electrodes in the maintenance analysis
PFC_PATIENTS = 31             # patients those electrodes came from
EXPLORATORY_HITS = 1          # electrodes with the predicted pattern, exploratory pass
BF_OFFSET = 3.0               # BF01 > 3 at every prefrontal electrode
BF_SYNC = (1.15, 4.9)         # BF01 range for the posterior synchrony null
SYNC_WINDOW = 0.75            # s, the longest the synchrony effects lasted
DURATIONS = (0.5, 1.0, 1.5)   # s, the three stimulus durations
PARTICIPANTS = 237            # included participants across fMRI, MEG and iEEG


def cp_upper(k, n, alpha=0.05):
    """One-sided upper bound on a proportion for k hits in n, Clopper-Pearson.

    Bisects on the binomial lower tail P(X <= k), so it needs no special
    functions and no scipy.
    """
    def tail(p):
        return sum(math.comb(n, i) * p ** i * (1.0 - p) ** (n - i) for i in range(k + 1))

    lo, hi = 0.0, 1.0
    for _ in range(200):
        mid = 0.5 * (lo + hi)
        if tail(mid) > alpha:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def units_for_bound(target, alpha=0.05):
    """Smallest number of hit-free units whose upper bound reaches the target share."""
    n = 1
    while cp_upper(0, n, alpha) > target:
        n += 1
    return n


def posterior_from_bf(bf):
    """Posterior probability of the null from BF01, starting at even odds."""
    return bf / (1.0 + bf)


def covered_fraction(window, dur):
    """How much of a trial a synchrony effect of the given length covers."""
    return min(window, dur) / dur


def gnw_trace(t, dur):
    on = np.exp(-((t - 0.3) / 0.08)**2)
    off = np.exp(-((t - dur - 0.3) / 0.08)**2)
    return on + 0.8 * off


def iit_trace(t, dur):
    rise = 1 / (1 + np.exp(-(t - 0.1) / 0.02))
    fall = 1 / (1 + np.exp((t - dur - 0.1) / 0.02))
    return 0.8 * rise * fall


def null_prices_block():
    """Price the two nulls: the denominator, the unit, and the Bayes factor."""
    print()
    print("What the two nulls exclude (derived here)")
    print("  the offset null, by the electrode:")
    u0 = cp_upper(0, PFC_ELECTRODES)
    u1 = cp_upper(EXPLORATORY_HITS, PFC_ELECTRODES)
    print(f"    0 of {PFC_ELECTRODES} -> at most {u0 * 100:.3f} % of sites, "
          f"1 in {1.0 / u0:.0f}, or {u0 * PFC_ELECTRODES:.2f} electrodes")
    print(f"    {EXPLORATORY_HITS} of {PFC_ELECTRODES} (exploratory pass) -> at most {u1 * 100:.3f} %, "
          f"1 in {1.0 / u1:.0f}; the one electrode loosens it by {u1 / u0:.2f}")
    print("  the offset null, by the patient (ignition is predicted of a brain):")
    up = cp_upper(0, PFC_PATIENTS)
    print(f"    0 of {PFC_PATIENTS} -> at most {up * 100:.2f} %, 1 in {1.0 / up:.1f}")
    print(f"    the two bounds differ by {up / u0:.1f}, and only the theory says which unit is right")
    need = units_for_bound(0.01)
    print(f"    to bound the share at 1 % by the patient takes {need} patients with no offset ignition,")
    print(f"    which is {need / PFC_PATIENTS:.1f} times this test's iEEG sample of {PFC_PATIENTS}")
    print("  evidential weight, from even odds:")
    p_off = posterior_from_bf(BF_OFFSET)
    p_lo, p_hi = (posterior_from_bf(b) for b in BF_SYNC)
    print(f"    offset, BF01 > {BF_OFFSET:.0f} at every electrode -> null at {p_off * 100:.1f} % or better")
    print(f"    synchrony, BF01 = {BF_SYNC[0]:.2f} to {BF_SYNC[1]:.1f} -> null at "
          f"{p_lo * 100:.1f} % to {p_hi * 100:.1f} %")
    print(f"    so the offset null carries at least {BF_OFFSET / BF_SYNC[0]:.2f} times "
          f"the weakest synchrony null")
    print(f"  the synchrony found lasted up to {SYNC_WINDOW:.2f} s:")
    informative = 0
    for dur in DURATIONS:
        frac = covered_fraction(SYNC_WINDOW, dur)
        if SYNC_WINDOW < dur:
            informative += 1
            print(f"    {dur:.1f} s stimulus: covers {frac * 100:.0f} %, "
                  f"short by {dur - SYNC_WINDOW:.2f} s")
        else:
            print(f"    {dur:.1f} s stimulus: covers the whole trial, so the prediction was met")
    print(f"    {informative} of the {len(DURATIONS)} durations can bear on "
          f'"as long as the experience"')
    print(f"  for scale, the whole test included {PARTICIPANTS} participants across all three methods.")
    return u0, u1, up


def main(quick=False):
    t = np.linspace(-0.2, 2.2, 600 if quick else 2400)
    fig, ax = plt.subplots(1, 3, figsize=(16, 4))
    for dur, col in [(0.5, "tab:blue"), (1.0, "tab:green"), (1.5, "tab:red")]:
        ax[0].plot(t, gnw_trace(t, dur), color=col, label=f"{dur} s stimulus")
        ax[1].plot(t, iit_trace(t, dur), color=col)
        for a in ax:
            a.axvline(dur, color=col, ls=":", lw=0.8)
    ax[0].set(title="GNW prediction: prefrontal onset + offset ignition", xlabel="time (s)",
              ylabel="activity (a.u.)")
    ax[1].set(title="IIT prediction: sustained posterior activity", xlabel="time (s)")
    ax[0].legend()

    ns = np.unique(np.round(np.logspace(0.5, 3.1, 40 if quick else 140)).astype(int))
    bounds = [cp_upper(0, int(n)) * 100.0 for n in ns]
    bx = ax[2]
    bx.plot(ns, bounds, color="tab:purple", label="bound on the share, 0 hits")
    for n, lab, col in ((PFC_PATIENTS, f"{PFC_PATIENTS} patients", "tab:orange"),
                        (PFC_ELECTRODES, f"{PFC_ELECTRODES} electrodes", "tab:blue")):
        u = cp_upper(0, n) * 100.0
        bx.plot([n], [u], "o", color=col)
        bx.annotate(f"{lab}\n{u:.2f} %", (n, u), textcoords="offset points", xytext=(6, 6),
                    fontsize=8, color=col)
    bx.set(xscale="log", yscale="log", xlabel="independent units with no hit",
           ylabel="upper bound on the share (%)",
           title="What a null excludes depends on the unit")
    bx.legend(fontsize=8)
    savefig(fig, __file__)

    print("Reported (Cogitate Consortium 2025):")
    print(f"  GNW: onset responses in PFC, but no offset ignition in any of {PFC_ELECTRODES} PFC electrodes,")
    print(f"       from {PFC_PATIENTS} patients, with BF01 > {BF_OFFSET:.0f} at every prefrontal electrode.")
    print("  IIT: no sustained content-specific synchronisation in posterior cortex;")
    print(f"       the effects were brief (under {SYNC_WINDOW:.2f} s) and low-frequency (2 to 25 Hz),")
    print(f"       with BF01 = {BF_SYNC[0]:.2f} to {BF_SYNC[1]:.1f}, and gamma connectivity was found but not sustained;")
    print("       some posterior activity did track stimulus duration.")
    null_prices_block()


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 05/05 -v`:

```text
Reported (Cogitate Consortium 2025):
  GNW: onset responses in PFC, but no offset ignition in any of 655 PFC electrodes,
       from 31 patients, with BF01 > 3 at every prefrontal electrode.
  IIT: no sustained content-specific synchronisation in posterior cortex;
       the effects were brief (under 0.75 s) and low-frequency (2 to 25 Hz),
       with BF01 = 1.15 to 4.9, and gamma connectivity was found but not sustained;
       some posterior activity did track stimulus duration.

What the two nulls exclude (derived here)
  the offset null, by the electrode:
    0 of 655 -> at most 0.456 % of sites, 1 in 219, or 2.99 electrodes
    1 of 655 (exploratory pass) -> at most 0.722 %, 1 in 138; the one electrode loosens it by 1.58
  the offset null, by the patient (ignition is predicted of a brain):
    0 of 31 -> at most 9.21 %, 1 in 10.9
    the two bounds differ by 20.2, and only the theory says which unit is right
    to bound the share at 1 % by the patient takes 299 patients with no offset ignition,
    which is 9.6 times this test's iEEG sample of 31
  evidential weight, from even odds:
    offset, BF01 > 3 at every electrode -> null at 75.0 % or better
    synchrony, BF01 = 1.15 to 4.9 -> null at 53.5 % to 83.1 %
    so the offset null carries at least 2.61 times the weakest synchrony null
  the synchrony found lasted up to 0.75 s:
    0.5 s stimulus: covers the whole trial, so the prediction was met
    1.0 s stimulus: covers 75 %, short by 0.25 s
    1.5 s stimulus: covers 50 %, short by 0.75 s
    2 of the 3 durations can bear on "as long as the experience"
  for scale, the whole test included 237 participants across all three methods.
```

![the two theories' preregistered predictions in the 2025 adversarial test](../figures/05_global_workspace/05_cogitate_predictions.png)

*Limits:* Schematic encoding of the published predictions; the outcomes shown are summaries, not raw data. The bounds added here treat the reported counts as a binomial sample, which the electrodes are not: they are clustered in patients and placed where clinical need put them, so the electrode bound is a floor on the uncertainty and the patient bound a ceiling. The Bayes factors are read off the paper at even prior odds, which is a convention, not the authors' prior. The duration arithmetic takes 0.75 s as the longest effect because that is the figure the paper gives as an example, so the real window may be longer.

</details>
