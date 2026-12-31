## 25. Higher-order theories and perceptual reality monitoring

**Status: Contested,** and one of the main mainstream contenders. The measures it uses (signal detection, meta-d′) are **Established**; whether prefrontal cortex is needed for experience is the open dispute.

### Plain summary

Higher-order theories say a mental state is conscious when the mind represents itself as being in it. Seeing red without any inner "I am seeing red" would be processing in the dark, as in blindsight. David Rosenthal's version needs a thought about the state (Rosenthal 2005). Richard Brown, Hakwan Lau and Joseph LeDoux set out the neural versions and argue that the higher-order states sit mainly in prefrontal cortex (Brown, Lau & LeDoux 2019). Lau's perceptual reality monitoring (PRM) is the most testable form: sensory cortex is active both when we perceive and when we imagine, so a higher-order discriminator must tag each sensory signal as "real, present now" or not, and a signal is experienced as perception when it gets that tag.

The theory therefore predicts that experience and performance can come apart. An observer can discriminate well while its read-out of its own perception is poor (blindsight), and the same discrimination can feel seen or unseen depending on a higher-order criterion.

### Core formula

The tools are from signal detection theory. First-order sensitivity is $d'=z(H)-z(F)$, with hit rate $H$, false-alarm rate $F$ and $z$ the inverse normal. Second-order (metacognitive) sensitivity asks how well confidence separates correct from incorrect answers. Maniscalco and Lau (2012) express it in the same units: **meta-d′** is the $d'$ an ideal observer would need to produce the observed type-2 ROC curve. Metacognitive efficiency is

$$M=\frac{\text{meta-}d'}{d'}$$

- $M=1$: confidence uses all the evidence the decision used; $M<1$: information is lost between decision and confidence.
- The study's toys estimate meta-d′ by matching the type-2 area under the ROC curve, $\mathrm{AUC}_2(d)=\int$ over the ideal observer's confidence, to its observed value (toys/_sdt.py); this is a simpler estimator than Maniscalco and Lau's maximum-likelihood fit and agrees with it for an ideal observer.

PRM adds one more criterion: a signal with source feature $f$ is tagged "real" when $f>c$. Lowering $c$ turns imagery into reported perception.

### Extrapolated properties

- **[E]** An observer whose confidence reads the same evidence as its decision has $M\approx1$ at every difficulty: in toy 25.1, $M=1.04$, 1.00 and 0.99 at $d'=0.5$, 1.5 and 2.5.
- **[C]** Blindsight as a broken read-out: in toy 25.2, adding noise only to the confidence path leaves accuracy at 0.77 and $d'$ at 1.51 while meta-d′ falls from 1.46 to 0.00. The observer performs well and "sees" nothing (Persaud, McLeod & Cowey 2007 used wagering to show this in a patient).
- **[C]** Matched performance, different experience: in toy 25.3, a stricter "seen" criterion lowers reported visibility from 0.44 to 0.28 with $d'$ and meta-d′ unchanged; a noisier higher-order read-out leaves $d'$ at 1.49 but halves meta-d′ (1.43 to 0.64). These are two different higher-order stories, and only the second changes metacognition.
- **[C]** Hallucination as a lax reality criterion: in toy 25.4 (source features 1, 0 and −1 for external, imagined and empty, SD 0.8), moving the criterion from $c=0.5$ to $c=0$ raises imagery tagged as real from 0.27 to 0.50 while real stimuli tagged real rise from 0.73 to 0.89.

### What it shares with the first-person account, and what the pair predicts [S]

Section 10 records this study's author describing a component that knows you exist, always present and unvarying. Higher-order theories make exactly that knowing a separate representation of a first-order state, rather than something built into the state itself, and that is the whole dispute between them and the reflexive view. The two sections share the question and neither states the shared prediction: if the knowing is a separate representation, it should be disruptable on its own, leaving the content intact but unaccompanied, and if it is built in, nothing should be able to separate them. Toy 10.4 prices the measurement, since any measure of the self-present component has to agree between states within 0.85 of its own standard deviation, which costs 24 subjects an arm. So the higher-order claim has a test it does not currently cite, and the first-person account has a literature it does not currently answer to.

### Predictions and falsifiers

- **[C]** Disrupting prefrontal cortex should lower metacognitive efficiency or reported visibility while first-order performance stays matched. Lau and Passingham (2006) and Rounis et al. (2010) reported such effects.
- **[C]** If careful experiments find experience intact and metacognition intact after prefrontal lesions or stimulation, and no-report designs show no prefrontal involvement, the neural higher-order view loses its main support. This is the Boly versus Odegaard dispute below.
- **[P]** A preregistered prefrontal TMS study with an equivalence test: toy 25.5 shows that detecting a 0.2 drop in $M$ needs 43 participants at 200 trials each, but showing that any drop is smaller than 0.1 needs 231. A null result settles nothing below the equivalence sample size.

### Evidence for

- **Peer-reviewed.** **[E]** Metacognitive efficiency varies between people and tasks and can be measured with meta-d′ (Maniscalco & Lau 2012).
- **Peer-reviewed.** **[C]** Lau and Passingham (2006) found a masking condition with matched performance but different visibility, with the difference in mid-dorsolateral prefrontal cortex (area 46). Rounis et al. (2010) found that theta-burst TMS to dorsolateral prefrontal cortex lowered metacognitive efficiency with performance held steady.
- **Replicated.** **[C]** Blindsight patients can discriminate above chance, and one did so while wagering as if guessing (Persaud, McLeod & Cowey 2007, a single patient).

### Criticism

- A replication of the Rounis et al. TMS result failed in two experiments, and showed that the original analysis depended on excluding participants with unstable signal-detection estimates (Bor et al. 2017). Authors of the original study criticised that replication, and Bor et al. (2018) replied defending it; the exchange turns on how to exclude unstable signal-detection data, and it is unresolved.
- Boly et al. (2017) argue that the neural correlates of experience are mainly posterior and that prefrontal activity tracks report and task, not experience. Odegaard, Knight and Lau (2017), in the same issue, argue that prefrontal lesion and stimulation data do show effects on experience when the right measures are used. The two papers read the same literature in opposite ways.
- Higher-order theories face the "targetless" problem: if the higher-order state misrepresents a first-order state that does not exist, what is experienced? Rosenthal says the higher-order state alone fixes experience, which critics find hard to square with the theory's own motivation.
- As with global workspace theory (section 5), critics say the theory explains report and confidence rather than experience (section 10).

### Further in

**What this section left out.** Experiences that feel *realer* than real. The theory says a signal counts as real when it clears a bar. It says nothing about a signal that clears it by far too much, which people report after coming close to death. Eight such patients' memories were richer than their memories of real events (Thonnard et al. 2013, abstract read).

**Newer results.**
- **Peer-reviewed.** **[E]** The bar has been found. In 26 people, activity in one mid-level visual area added up what was seen and what was imagined, and when the sum was strong enough people took imagination for sight. A region at the front of the insula went with the decision (Dijkstra et al. 2025, abstract read).
- **Preprint.** **[C]** Rival camps ran four experiments together, thirty people in each. Unattended things looked stronger than people's performance on them warranted, and did so exactly when attention helped performance more than it helped visibility (Tian et al. 2025 [preprint], abstract read, later version through a reading tool). The authors say it constrains the theories and doesn't settle between them.

**Strongest case.** It is the only theory that explains why seeing, imagining, hallucinating and guessing right with no sense of seeing feel different when the same visual areas are at work.

**Worst problem.** Take the watcher away and it says there is nobody home. Infants, most animals and people absorbed in something all press on that.

**One term further.** Toy 83.3 lets the bar move. **[P]**

**Beside the author's picture.** It clashes on three points. One is the point the author holds most firmly: this theory builds consciousness out of a kind of self-awareness. Read as a theory of awareness, the clashes go, and it becomes a good account of the part the author says *varies*.

### Constraint ledger

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Higher-order representation is ordinary neural computation. |

### In light of the others

**What only this view says.** A state is experienced only when the system represents itself as being in it, so experience can come apart from performance in a measurable way: same $d'$, different meta-d′ or visibility. PRM adds that experience as perception is a verdict of a reality monitor, which gives a single account of perception, imagery and hallucination.

**What it shares.** With global workspace theory (section 5) it places important machinery in prefrontal cortex and treats report seriously. With the attention schema and illusionism (section 27) it treats awareness as a model the brain builds of its own states. With predictive processing (section 6) PRM shares the idea of precision on a sensory signal; a reality tag is close to a precision estimate.

**Where it conflicts.** Recurrent processing theory (section 26) says local recurrence in sensory cortex is enough and prefrontal cortex is needed only for report: this is the sharpest disagreement in the field. IIT (section 2) places experience in a posterior hot zone and denies that a higher-order representation is needed. Block's overflow (section 10) says experience can outrun any higher-order access.

**Added in version 1.10.0.** One theory of hypnosis says that it is an intention one is not aware of having, and easily hypnotised people do place the moment of deciding later (section 55). Section 56 extends knowing that one knows into a ladder that loses a share at each rung, section 58 follows it, and section 54 has a model with a picture of itself and no claim to feeling.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_type1_type2_roc.py`](../toys/25_higher_order/01_type1_type2_roc.py) | type-1 and type-2 ROC curves from one signal-detection observer. |
| 2 | [`02_blindsight.py`](../toys/25_higher_order/02_blindsight.py) | blindsight as seeing without knowing that you see: d' > 0 with meta-d' near 0. |
| 3 | [`03_matched_performance.py`](../toys/25_higher_order/03_matched_performance.py) | matched performance, different awareness (after Lau & Passingham 2006). |
| 4 | [`04_reality_monitoring.py`](../toys/25_higher_order/04_reality_monitoring.py) | perceptual reality monitoring: a discriminator for real versus imagined signals. |
| 5 | [`05_tms_sample_size.py`](../toys/25_higher_order/05_tms_sample_size.py) | how many participants a prefrontal-TMS study needs to separate higher-order from first-order views. |

<details>
<summary><b>Level 1: <code>01_type1_type2_roc.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - type-1 and type-2 ROC curves from one signal-detection observer.
Status: [Established] (labels as in the README's label table).

An observer sees evidence x ~ N(+d'/2, 1) on signal trials and N(-d'/2, 1) on
noise trials, says "signal" when x > 0 and rates confidence by |x|.
  * The type-1 ROC plots hits against false alarms as the decision criterion
    moves; its area measures how well the observer sees (d').
  * The type-2 ROC plots P(high confidence | correct) against
    P(high confidence | error) as the confidence criterion moves; its area
    measures how well the observer knows when it is right (meta-d').
When confidence uses the same evidence as the decision, meta-d' equals d' and
the metacognitive efficiency M = meta-d' / d' is 1 (Maniscalco & Lau 2012).
Higher-order theories treat the second level, not the first, as the one that
matters for awareness.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _sdt import dprime, meta_d, simulate, type2_auc  # noqa: E402


def type1_roc(stim, x, crits):
    return ([np.mean(x[stim == 0] > c) for c in crits], [np.mean(x[stim == 1] > c) for c in crits])


def type2_roc(correct, conf, crits):
    return ([np.mean(conf[~correct] > c) for c in crits], [np.mean(conf[correct] > c) for c in crits])


def main(quick=False):
    n = 4000 if quick else 20000
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 4))
    for d, col in [(0.5, "tab:gray"), (1.5, "tab:blue"), (2.5, "tab:green")]:
        stim, resp, correct, x, conf = simulate(n, d, rng=rng(2501))
        f1, h1 = type1_roc(stim, x, np.linspace(-4, 4, 81))
        f2, h2 = type2_roc(correct, conf, np.linspace(0, 4, 81))
        a1.plot(f1, h1, color=col, label=f"d' = {d}")
        a2.plot(f2, h2, color=col, label=f"d' = {d}")
        dp, md = dprime(stim, resp), meta_d(correct, conf)
        print(f"true d' {d:.1f}: estimated d' {dp:.2f}, type-2 AUC {type2_auc(correct, conf):.3f}, "
              f"meta-d' {md:.2f}, M = {md / dp:.2f}")
    for a, t in [(a1, "Type 1: hits vs false alarms"), (a2, "Type 2: confident-correct vs confident-error")]:
        a.plot([0, 1], [0, 1], "k:", lw=0.8)
        a.set(xlim=(0, 1), ylim=(0, 1), title=t)
        a.legend(fontsize=8)
    a1.set(xlabel="P(yes | noise)", ylabel="P(yes | signal)")
    a2.set(xlabel="P(high conf | error)", ylabel="P(high conf | correct)")
    print("An observer whose confidence reads the same evidence as its decision has M close to 1.")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 25/01 -v`:

```text
true d' 0.5: estimated d' 0.49, type-2 AUC 0.584, meta-d' 0.51, M = 1.04
true d' 1.5: estimated d' 1.50, type-2 AUC 0.734, meta-d' 1.50, M = 1.00
true d' 2.5: estimated d' 2.52, type-2 AUC 0.853, meta-d' 2.48, M = 0.99
An observer whose confidence reads the same evidence as its decision has M close to 1.
```

![type-1 and type-2 ROC curves from one signal-detection observer](../figures/25_higher_order/01_type1_type2_roc.png)

*Limits:* Ideal Gaussian observer; meta-d' found by matching the type-2 AUC, a simpler estimator than the maximum-likelihood fit used in the literature.

</details>

<details>
<summary><b>Level 2: <code>02_blindsight.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - blindsight as seeing without knowing that you see: d' > 0 with meta-d' near 0.
Status: [Contested] (labels as in the README's label table).

Patients with damage to primary visual cortex can point to or discriminate
stimuli in the blind field well above chance while saying they see nothing
and wagering as if guessing (Weiskrantz; Persaud, McLeod & Cowey 2007).
In signal-detection terms the first-order channel still carries information
(d' > 0) but the channel that feeds confidence does not (meta-d' near 0).
Here confidence is read from the evidence plus extra noise of growing size;
d' stays fixed while meta-d' and M fall towards zero. Higher-order theories
read this as a missing higher-order representation; first-order theories
read it as degraded first-order experience, so the label is Contested.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _sdt import dprime, meta_d, simulate  # noqa: E402


def main(quick=False):
    n = 4000 if quick else 20000
    d = 1.5
    noises = [0.0, 0.5, 1.0, 2.0, 4.0, 8.0, 32.0]
    ds, mds = [], []
    for s in noises:
        stim, resp, correct, x, conf = simulate(n, d, conf_noise=s, rng=rng(2502))
        dp, md = dprime(stim, resp), meta_d(correct, conf)
        ds.append(dp)
        mds.append(md)
        print(f"confidence noise sd {s:5.1f}: d' {dp:.2f}, meta-d' {md:.2f}, M {md / dp:.2f}, "
              f"accuracy {np.mean(correct):.2f}")
    print("Accuracy and d' do not change; only the second-order read-out degrades. "
          "At large noise the observer performs at about 77 % correct while its confidence tells it nothing.")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.semilogx([max(s, 0.1) for s in noises], ds, "o-", label="d' (type 1)")
    ax.semilogx([max(s, 0.1) for s in noises], mds, "s-", label="meta-d' (type 2)")
    ax.set(xlabel="noise added to the confidence channel (sd; 0 shown at 0.1)", ylabel="sensitivity",
           title="Blindsight: performance without metacognitive access")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 25/02 -v`:

```text
confidence noise sd   0.0: d' 1.51, meta-d' 1.46, M 0.97, accuracy 0.77
confidence noise sd   0.5: d' 1.51, meta-d' 1.11, M 0.73, accuracy 0.77
confidence noise sd   1.0: d' 1.51, meta-d' 0.66, M 0.44, accuracy 0.77
confidence noise sd   2.0: d' 1.51, meta-d' 0.26, M 0.17, accuracy 0.77
confidence noise sd   4.0: d' 1.51, meta-d' 0.08, M 0.05, accuracy 0.77
confidence noise sd   8.0: d' 1.51, meta-d' 0.02, M 0.02, accuracy 0.77
confidence noise sd  32.0: d' 1.51, meta-d' 0.00, M 0.00, accuracy 0.77
Accuracy and d' do not change; only the second-order read-out degrades. At large noise the observer performs at about 77 % correct while its confidence tells it nothing.
```

![blindsight as seeing without knowing that you see: d' > 0 with meta-d' near 0](../figures/25_higher_order/02_blindsight.png)

*Limits:* Blindsight modelled as noise added only to the confidence path; real blindsight also lowers first-order sensitivity.

</details>

<details>
<summary><b>Level 3: <code>03_matched_performance.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - matched performance, different awareness (after Lau & Passingham 2006).
Status: [Contested] (labels as in the README's label table).

Lau & Passingham (2006) used metacontrast masking to find two conditions
where observers discriminated targets equally well but reported seeing them
on different proportions of trials; the difference went with activity in
mid-dorsolateral prefrontal cortex (area 46). A higher-order reading: the
first-order signal is the same, and what changes is the higher-order
evaluation of it. Here two conditions share the same type-1 sensitivity but
differ in (a) the higher-order criterion for calling a stimulus "seen" and
(b) the noise between first-order evidence and the higher-order read-out.
Both give equal d' with different visibility; only (b) also changes meta-d',
so a study that measures meta-d' can tell the two higher-order stories apart.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _sdt import dprime, meta_d, simulate  # noqa: E402


def block(n, d, seen_k, conf_noise, g):
    stim, resp, correct, x, conf = simulate(n, d, conf_noise=conf_noise, rng=g)
    seen = conf > seen_k
    return dprime(stim, resp), meta_d(correct, conf), np.mean(seen), np.mean(correct)


def main(quick=False):
    n = 2000 if quick else 8000
    d = 1.5
    conds = {"A: baseline": (1.0, 0.0), "B: stricter 'seen' criterion": (1.4, 0.0),
             "C: noisier higher-order read-out": (1.0, 1.0)}
    res = {}
    for i, (name, (k, s)) in enumerate(conds.items()):
        res[name] = block(n, d, k, s, rng(2503 + 10 * i))
        dp, md, vis, acc = res[name]
        print(f"{name:34s} d' {dp:.2f}  accuracy {acc:.3f}  'seen' {vis:.2f}  meta-d' {md:.2f}")
    print("A and B: same d', same meta-d', different visibility (criterion story).")
    print("A and C: same d', different meta-d' (read-out story). Both keep performance matched.")
    fig, ax = plt.subplots(figsize=(7, 4))
    names = list(res)
    w = 0.25
    xs = np.arange(len(names))
    ax.bar(xs - w, [res[k][0] for k in names], w, label="d'")
    ax.bar(xs, [res[k][1] for k in names], w, label="meta-d'")
    ax.bar(xs + w, [res[k][2] * 2 for k in names], w, label="P(seen) x 2")
    ax.set_xticks(xs, [k.split(":")[0] for k in names])
    ax.set(title="Equal performance, different awareness", ylabel="value")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 25/03 -v`:

```text
A: baseline                        d' 1.48  accuracy 0.771  'seen' 0.44  meta-d' 1.43
B: stricter 'seen' criterion       d' 1.48  accuracy 0.771  'seen' 0.28  meta-d' 1.47
C: noisier higher-order read-out   d' 1.49  accuracy 0.772  'seen' 0.53  meta-d' 0.64
A and B: same d', same meta-d', different visibility (criterion story).
A and C: same d', different meta-d' (read-out story). Both keep performance matched.
```

![matched performance, different awareness (after Lau & Passingham 2006)](../figures/25_higher_order/03_matched_performance.png)

*Limits:* Two higher-order stories shown with chosen criteria and noise; no fit to any data set.

</details>

<details>
<summary><b>Level 4: <code>04_reality_monitoring.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - perceptual reality monitoring: a discriminator for real versus imagined signals.
Status: [Contested] (labels as in the README's label table).

Lau's perceptual reality monitoring (PRM) view: sensory cortex is active both
when we perceive and when we imagine or remember, so the brain needs a
higher-order discriminator that tags a sensory signal as "real, present now".
A signal is conscious as perception when it is so tagged. Here each trial's
sensory signal carries a source feature f: external input gives f ~ N(1, 0.8),
self-generated imagery gives f ~ N(0, 0.8), and an empty trial gives
f ~ N(-1, 0.8). The monitor says "real" when f > c. Lowering c (a laxer
criterion, as PRM proposes for some psychoses) turns imagery into reported
perception: hallucination. Raising it makes real stimuli feel unreal.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _sdt import norm_cdf  # noqa: E402

SD = 0.8
MEANS = {"external": 1.0, "imagined": 0.0, "empty": -1.0}


def p_real(source, c):
    return 1 - norm_cdf((c - MEANS[source]) / SD)


def main(quick=False):
    cs = np.linspace(-1.5, 2.0, 141)
    g = rng(2504)
    n = 5000 if quick else 50000
    f = g.normal(MEANS["imagined"], SD, n)
    print(f"Monte Carlo check at c = 0.5: imagery called real {np.mean(f > 0.5):.3f} "
          f"(analytic {float(p_real('imagined', 0.5)):.3f})")
    for c in [1.0, 0.5, 0.0, -0.5]:
        print(f"criterion c = {c:+.1f}: real stimuli tagged real {float(p_real('external', c)):.2f}, "
              f"imagery tagged real (hallucination) {float(p_real('imagined', c)):.2f}, "
              f"empty trials tagged real {float(p_real('empty', c)):.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for s, st in [("external", "-"), ("imagined", "--"), ("empty", ":")]:
        ax.plot(cs, p_real(s, cs), st, label=f"P('real' | {s})")
    ax.axvline(0.5, color="gray", lw=0.8)
    ax.set(xlabel="reality criterion c (lower = laxer)", ylabel="probability tagged as real",
           title="Reality monitoring: a lax criterion turns imagery into perception")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 25/04 -v`:

```text
Monte Carlo check at c = 0.5: imagery called real 0.265 (analytic 0.266)
criterion c = +1.0: real stimuli tagged real 0.50, imagery tagged real (hallucination) 0.11, empty trials tagged real 0.01
criterion c = +0.5: real stimuli tagged real 0.73, imagery tagged real (hallucination) 0.27, empty trials tagged real 0.03
criterion c = +0.0: real stimuli tagged real 0.89, imagery tagged real (hallucination) 0.50, empty trials tagged real 0.11
criterion c = -0.5: real stimuli tagged real 0.97, imagery tagged real (hallucination) 0.73, empty trials tagged real 0.27
```

![perceptual reality monitoring: a discriminator for real versus imagined signals](../figures/25_higher_order/04_reality_monitoring.png)

*Limits:* Three Gaussian source distributions with chosen means and spread; perceptual reality monitoring is not this simple.

</details>

<details>
<summary><b>Level 5: <code>05_tms_sample_size.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - how many participants a prefrontal-TMS study needs to separate higher-order from first-order views.
Status: [Proposed here] (labels as in the README's label table).

Rounis et al. (2010) reported that theta-burst TMS to dorsolateral prefrontal
cortex lowered metacognitive sensitivity without changing d'; Bor et al.
(2017) failed to replicate it in two experiments. Higher-order theories
predict a drop in metacognitive efficiency M; first-order theories predict
none. The design here is within-subject (sham and active TMS). Each
participant's M is measured with noise that shrinks with the number of
trials (sd 0.35 at 200 trials, scaling as 1/sqrt(trials); an assumption),
plus a person-by-session interaction of sd 0.15 (an assumption). The toy
gives the number of participants for 80 % power to detect a drop of 0.1,
0.2 or 0.3 in M (one-sided, alpha 0.05), and for a first-order result, the
number needed to show the drop is smaller than 0.1 (equivalence test, two
one-sided tests). Monte Carlo checks the analytic numbers.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

Z95, Z80 = 1.6449, 0.8416


def sd_diff(trials, inter=0.15):
    est = 0.35 * np.sqrt(200 / trials)
    return np.sqrt(2 * est**2 + inter**2)


def n_detect(delta, trials):
    return int(np.ceil(((Z95 + Z80) * sd_diff(trials) / delta) ** 2)) + 1


def n_equiv(bound, trials):
    # TOST with true difference 0, 80 % power: n = ((z_a + z_{b/2}) sd / bound)^2
    return int(np.ceil(((Z95 + 1.2816) * sd_diff(trials) / bound) ** 2)) + 1


def mc_power(n, delta, trials, g, reps=2000):
    d = g.normal(delta, sd_diff(trials), (reps, n))
    t = d.mean(1) / (d.std(1, ddof=1) / np.sqrt(n))
    crit = Z95 + (Z95**3 + Z95) / (4 * (n - 1))   # t quantile, Cornish-Fisher style
    return float(np.mean(t > crit))


def main(quick=False):
    g = rng(2505)
    reps = 500 if quick else 4000
    for trials in [200, 400, 800]:
        row = [f"{trials} trials per session:"]
        for delta in [0.1, 0.2, 0.3]:
            n = n_detect(delta, trials)
            row.append(f"drop {delta}: n = {n} (MC power {mc_power(n, delta, trials, g, reps):.2f})")
        row.append(f"equivalence within 0.1: n = {n_equiv(0.1, trials)}")
        print("  ".join(row))
    fig, ax = plt.subplots(figsize=(6.5, 4))
    deltas = np.linspace(0.05, 0.4, 50)
    for trials in [200, 400, 800]:
        ax.plot(deltas, [n_detect(dl, trials) for dl in deltas], label=f"{trials} trials/session")
    ax.set(yscale="log", xlabel="true drop in metacognitive efficiency M", ylabel="participants for 80 % power",
           title="Prefrontal TMS and metacognition: sample size")
    ax.legend(fontsize=8)
    print("A null result separates the views only at the equivalence sample size, which is larger than the "
          "sample needed to detect a drop of 0.2 at every trial count.")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 25/05 -v`:

```text
200 trials per session:  drop 0.1: n = 167 (MC power 0.82)  drop 0.2: n = 43 (MC power 0.80)  drop 0.3: n = 20 (MC power 0.80)  equivalence within 0.1: n = 231
400 trials per session:  drop 0.1: n = 91 (MC power 0.80)  drop 0.2: n = 24 (MC power 0.80)  drop 0.3: n = 11 (MC power 0.78)  equivalence within 0.1: n = 126
800 trials per session:  drop 0.1: n = 53 (MC power 0.81)  drop 0.2: n = 14 (MC power 0.79)  drop 0.3: n = 7 (MC power 0.80)  equivalence within 0.1: n = 73
A null result separates the views only at the equivalence sample size, which is larger than the sample needed to detect a drop of 0.2 at every trial count.
```

![how many participants a prefrontal-TMS study needs to separate higher-order from first-order views](../figures/25_higher_order/05_tms_sample_size.png)

*Limits:* Normal approximation for the sampling sd of M (0.35 at 200 trials, an assumption) and a between-subject sd of 0.15.

</details>
