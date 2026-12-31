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

Against the [physics held fixed](../README.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Recurrence is ordinary neural dynamics. |

### In light of the others

**What only this view says.** Experience is local recurrence in sensory cortex, after the first 100 ms, and needs neither frontal cortex nor report. It is the only view that puts the line between unconscious and conscious inside visual cortex.

**What it shares.** With IIT (section 2) it shares the posterior location and the emphasis on feedback; recurrence is what gives a system nonzero $\Phi$. With Block's overflow (section 10) it shares experience without access. With global workspace theory (section 5) it shares a two-stage picture, and differs only on which stage is experience. The masking threshold it explains is one more onset in "Recurring unexplained structure".

**Where it conflicts.** Higher-order theories (section 25) say prefrontal representation is needed and local recurrence is unconscious processing; this is the field's sharpest prefrontal-versus-sensory dispute. GNW (section 5) calls local recurrence "preconscious". Illusionism (section 27) denies there is unreportable phenomenal content to explain.

**Added in version 1.10.0.** Section 56 lets a signal come back turned as well as louder, so that only what returns unchanged stays. Section 57 tested whether news going round marks waking in mice, and it did not.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_feedforward_vs_recurrent.py`](../toys/26_recurrent_processing/01_feedforward_vs_recurrent.py) | the feedforward sweep and the recurrent modulation that follows it. |
| 2 | [`02_backward_masking.py`](../toys/26_recurrent_processing/02_backward_masking.py) | backward masking cuts recurrence, not the feedforward sweep. |
| 3 | [`03_boundary_then_interior.py`](../toys/26_recurrent_processing/03_boundary_then_interior.py) | figure-ground: boundaries are signalled first, the figure's interior later. |
| 4 | [`04_local_vs_global.py`](../toys/26_recurrent_processing/04_local_vs_global.py) | local recurrence versus global ignition: where RPT and GNW part company. |
| 5 | [`05_no_report_design.py`](../toys/26_recurrent_processing/05_no_report_design.py) | a no-report test of recurrent processing: participants and trials needed. |

<details>
<summary><b>Level 1: <code>01_feedforward_vs_recurrent.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - the feedforward sweep and the recurrent modulation that follows it.
Status: [Established] (labels as in the README's label table).

Two rate units stand for a patch of V1 and a higher visual area. A stimulus
reaches V1 at 40 ms. The higher area responds more to a texture "figure"
than to background, and feeds back to V1 with gain g. Conduction takes
10 ms each way (typical cortico-cortical delays, chosen, not fitted).
With feedback off (g = 0) V1 answers figure and background alike: the
feedforward sweep. With feedback on, the V1 response to the figure grows
after a delay: the figure-ground modulation Lamme (1995) recorded in macaque
V1, 30 to 40 ms after the response began. The physiology is Established;
that this late, recurrent part is what experience needs is section 26's
Contested claim.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

DT = 0.5  # ms


def run(g, figure, t_end=300.0, tau=10.0, d_ff=10.0, d_fb=10.0, onset=40.0):
    n = int(t_end / DT)
    t = np.arange(n) * DT
    v1, hi = np.zeros(n), np.zeros(n)
    w_hi = 1.0 if figure else 0.4          # the higher area prefers the figure
    kff, kfb = int(d_ff / DT), int(d_fb / DT)
    for i in range(1, n):
        inp = 1.0 if t[i] >= onset else 0.0
        fb = hi[i - kfb] if i >= kfb else 0.0
        ff = v1[i - kff] if i >= kff else 0.0
        v1[i] = v1[i - 1] + DT / tau * (-v1[i - 1] + inp + g * fb)
        hi[i] = hi[i - 1] + DT / tau * (-hi[i - 1] + w_hi * ff)
    return t, v1, hi


def onset_time(t, y, frac=0.1):
    idx = np.argmax(y > frac * y.max())
    return t[idx]


def main(quick=False):
    fig, ax = plt.subplots(figsize=(7, 4))
    for g, st in [(0.0, ":"), (0.6, "-")]:
        t, vf, _ = run(g, True)
        _, vg, _ = run(g, False)
        ax.plot(t, vf, st, color="tab:red", label=f"figure, feedback g = {g}")
        ax.plot(t, vg, st, color="tab:blue", label=f"background, g = {g}")
        mod = vf - vg
        r_on = onset_time(t, vf)
        if mod.max() > 1e-6:
            m_on = onset_time(t, mod)
            print(f"g = {g}: V1 response onset {r_on:.1f} ms; figure-ground modulation onset {m_on:.1f} ms "
                  f"({m_on - r_on:.1f} ms later); modulation {100 * mod[-1] / vg[-1]:.0f} % at 300 ms")
        else:
            print(f"g = {g}: V1 response onset {r_on:.1f} ms; no figure-ground modulation (feedforward only)")
    ax.set(xlabel="time (ms)", ylabel="V1 rate (arbitrary units)",
           title="Feedforward sweep, then recurrent figure-ground modulation")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 26/01 -v`:

```text
g = 0.0: V1 response onset 41.0 ms; no figure-ground modulation (feedforward only)
g = 0.6: V1 response onset 42.5 ms; figure-ground modulation onset 78.0 ms (35.5 ms later); modulation 84 % at 300 ms
```

![the feedforward sweep and the recurrent modulation that follows it](../figures/26_recurrent_processing/01_feedforward_vs_recurrent.png)

*Limits:* Two rate units with chosen 10 ms delays; latencies are illustrative, close to but not fitted to monkey data.

</details>

<details>
<summary><b>Level 2: <code>02_backward_masking.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - backward masking cuts recurrence, not the feedforward sweep.
Status: [Contested] (labels as in the README's label table).

A 20 ms target drives a V1 target channel; a mask arriving at onset
asynchrony SOA drives a mask channel that inhibits the target channel.
A higher area receives the target channel 10 ms later and feeds it back,
building a recurrent loop (feedback gain 1.6, saturating V1 rate,
higher-area time constant 30 ms; chosen, not fitted). The feedforward peak of the target channel is
reached before any mask arrives, so it hardly changes with SOA. The loop,
which needs the target channel to stay active, is cut when the mask lands
inside the recurrent window. Visibility is read from the peak of the
recurrent loop through a sigmoid. Fahrenfort, Scholte & Lamme (2007) found
this pattern in human EEG: masked, unseen targets kept their early
feedforward signals and lost the later recurrent ones. That masking acts
only this way is Contested; lateral inhibition accounts exist.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

DT = 0.5


def trial(soa, t_end=400.0, tau=10.0, d=10.0, g=1.6, k_mask=4.0, tau_h=30.0):
    n = int(t_end / DT)
    t = np.arange(n) * DT
    tg, mk, hi = np.zeros(n), np.zeros(n), np.zeros(n)
    kd = int(d / DT)
    for i in range(1, n):
        it = 1.0 if 0 <= t[i] < 20 else 0.0
        im = 1.0 if (soa is not None and soa <= t[i] < soa + 60) else 0.0
        fb = hi[i - kd] if i >= kd else 0.0
        ff = tg[i - kd] if i >= kd else 0.0
        drive = it + g * fb - k_mask * mk[i - 1]
        tg[i] = tg[i - 1] + DT / tau * (-tg[i - 1] + np.tanh(max(0.0, drive)))
        mk[i] = mk[i - 1] + DT / tau * (-mk[i - 1] + im)
        hi[i] = hi[i - 1] + DT / tau_h * (-hi[i - 1] + ff)
    early = tg[t < 40].max()
    return early, hi.max(), t, tg, hi


def visibility(loop_peak, theta=0.45, s=0.05):
    return 1 / (1 + np.exp(-(loop_peak - theta) / s))


def main(quick=False):
    soas = np.arange(20, 161, 10 if quick else 5)
    _, base_loop, *_ = trial(None)
    early, vis = [], []
    for s in soas:
        e, lp, *_ = trial(float(s))
        early.append(e)
        vis.append(visibility(lp))
    early, vis = np.array(early), np.array(vis)
    print(f"no mask: recurrent loop peak {base_loop:.2f}, visibility {visibility(base_loop):.2f}")
    for s in [20, 40, 60, 80, 100, 140]:
        j = np.argmin(abs(soas - s))
        print(f"SOA {s:3d} ms: feedforward peak {early[j]:.3f}, visibility {vis[j]:.2f}")
    half = soas[np.argmax(vis > 0.5)]
    print(f"visibility crosses 50 % at SOA = {half} ms; the feedforward peak varies by "
          f"{100 * (early.max() - early.min()) / early.max():.1f} % over the whole range")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(soas, early / early.max(), "o-", label="feedforward peak (normalised)")
    ax.plot(soas, vis, "s-", label="visibility (recurrent loop)")
    ax.set(xlabel="mask onset asynchrony SOA (ms)", ylabel="relative value",
           title="Masking removes recurrence, leaves the sweep")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 26/02 -v`:

```text
no mask: recurrent loop peak 0.88, visibility 1.00
SOA  20 ms: feedforward peak 0.659, visibility 0.03
SOA  40 ms: feedforward peak 0.659, visibility 0.03
SOA  60 ms: feedforward peak 0.659, visibility 0.06
SOA  80 ms: feedforward peak 0.659, visibility 0.15
SOA 100 ms: feedforward peak 0.659, visibility 0.34
SOA 140 ms: feedforward peak 0.659, visibility 0.83
visibility crosses 50 % at SOA = 115 ms; the feedforward peak varies by 0.0 % over the whole range
```

![backward masking cuts recurrence, not the feedforward sweep](../figures/26_recurrent_processing/02_backward_masking.png)

*Limits:* Feedback gain, mask strength and the visibility sigmoid are chosen, not fitted; lateral-inhibition accounts of masking are not modelled.

</details>

<details>
<summary><b>Level 3: <code>03_boundary_then_interior.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - figure-ground: boundaries are signalled first, the figure's interior later.
Status: [Established] (labels as in the README's label table).

A 1D row of 80 V1 units sees a texture whose middle 30 units (the figure)
differ in orientation from the rest. The feedforward response is the same
everywhere (same contrast). A higher area computes local orientation
contrast, which is large only at the two figure edges, and feeds it back.
Recurrent spreading (lateral and feedback, here a travelling front of
self-reinforcing "figure" labelling, confined to the region of matching
texture) then fills the interior. The model predicts
that the enhancement appears first at the edges and reaches the centre later,
with a delay that grows linearly with the figure's size: two signatures of
recurrent processing. Edge-before-interior timing is the standard
interpretation of the V1 recordings (Lamme 1995; Lamme & Roelfsema 2000);
the numbers here are from the model, not from data.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

DT = 0.5


def simulate(width=30, n=80, t_end=300.0, onset=40.0, tau=10.0, d_fb=20.0, D=0.3, r=0.05):
    lo = (n - width) // 2
    fig_mask = np.zeros(n)
    fig_mask[lo:lo + width] = 1
    ori = fig_mask.copy()                      # orientation label: 1 figure, 0 ground
    edge = np.abs(np.diff(ori, prepend=ori[0])) + np.abs(np.diff(ori, append=ori[-1]))
    edge = np.clip(edge, 0, 1)
    steps = int(t_end / DT)
    v = np.zeros(n)
    lab = np.zeros(n)                          # recurrent "figure label"
    hist = np.zeros((steps, n))
    for i in range(steps):
        t = i * DT
        inp = 1.0 if t >= onset else 0.0
        if t >= onset + d_fb:
            seed = edge * fig_mask             # feedback seeds the figure side of each edge
            lap = np.roll(lab, 1) + np.roll(lab, -1) - 2 * lab
            same = fig_mask                    # spreading only through matching texture
            lab += DT / tau * seed * (1 - lab) + (r * lab * (1 - lab) + D * lap) * same - DT / tau * lab * (1 - fig_mask)
            lab = np.clip(lab, 0, 1)
        v += DT / tau * (-v + inp * (1 + 0.5 * lab))
        hist[i] = v
    return np.arange(steps) * DT, hist, lo, width


def onset(t, y, base, thr=0.05):
    m = y - base
    return t[np.argmax(m > thr)] if np.any(m > thr) else np.nan


def main(quick=False):
    t, h, lo, w = simulate()
    ground = h[:, 5]
    edge_t = onset(t, h[:, lo], ground)
    centre_t = onset(t, h[:, lo + w // 2], ground)
    print(f"figure width 30: enhancement onset at the edge {edge_t:.1f} ms, at the centre {centre_t:.1f} ms "
          f"({centre_t - edge_t:.1f} ms later)")
    for width in [10, 20, 30, 40]:
        tt, hh, l2, w2 = simulate(width=width)
        e = onset(tt, hh[:, l2], hh[:, 5])
        c = onset(tt, hh[:, l2 + w2 // 2], hh[:, 5])
        print(f"width {width:2d} units: centre lags edge by {c - e:5.1f} ms")
    fig, ax = plt.subplots(figsize=(7, 4))
    im = ax.imshow((h - ground[:, None]).T, aspect="auto", origin="lower",
                   extent=[t[0], t[-1], 0, h.shape[1]], cmap="magma")
    ax.axhline(lo, color="w", lw=0.6)
    ax.axhline(lo + w, color="w", lw=0.6)
    ax.set(xlabel="time (ms)", ylabel="position (unit)", title="Enhancement spreads from the edges inward")
    fig.colorbar(im, ax=ax, label="response minus background")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 26/03 -v`:

```text
figure width 30: enhancement onset at the edge 74.0 ms, at the centre 104.0 ms (30.0 ms later)
width 10 units: centre lags edge by   5.5 ms
width 20 units: centre lags edge by  18.0 ms
width 30 units: centre lags edge by  30.0 ms
width 40 units: centre lags edge by  41.5 ms
```

![figure-ground: boundaries are signalled first, the figure's interior later](../figures/26_recurrent_processing/03_boundary_then_interior.png)

*Limits:* Filling-in as a Fisher-type travelling front with chosen rate and diffusion; real figure-ground spread is anisotropic.

</details>

<details>
<summary><b>Level 4: <code>04_local_vs_global.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - local recurrence versus global ignition: where RPT and GNW part company.
Status: [Contested] (labels as in the README's label table).

A local sensory loop with recurrent weight w_l = 0.6 amplifies its input in a
graded way: L = s / (1 - w_l). It feeds section 5's workspace unit,
tau dx/dt = -x + S(x + a L - 0.5), S(z) = 1/(1 + exp(-z/0.08)), which is bistable
and ignites only when its input passes the fold at +0.225. Recurrent
processing theory says local recurrence above a modest level is enough for
phenomenal experience; GNW says only ignition makes a content conscious.
The toy finds the band of stimulus strengths where the local loop is
strongly active but the workspace has not ignited: the cases on which the
two theories give opposite verdicts, and which no-report designs target.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def S(z, T=0.08):
    return 1 / (1 + np.exp(-z / T))


def local(s, wl=0.6):
    return s / (1 - wl)


def ignites(Lv, a=0.3, steps=4000, dt=0.05):
    x = 0.0
    for _ in range(steps):
        x += dt * (-x + S(x + a * Lv - 0.5))
    return x


def main(quick=False):
    ss = np.linspace(0, 1.2, 61 if quick else 241)
    L = local(ss)
    X = np.array([ignites(v) for v in L])
    local_thr = 0.5                         # RPT: "substantial local recurrence"
    rpt = L > local_thr
    gnw = X > 0.5
    band = ss[rpt & ~gnw]
    print(f"local loop gain 1/(1 - w_l) = {1 / (1 - 0.6):.1f}")
    print(f"RPT verdict 'conscious' from s = {ss[np.argmax(rpt)]:.3f}; GNW ignition from s = {ss[np.argmax(gnw)]:.3f}")
    print(f"the theories disagree for {band.min():.3f} <= s <= {band.max():.3f}, "
          f"{100 * len(band) / len(ss):.0f} % of the stimulus range shown")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(ss, L / L.max(), label="local recurrent activity (normalised)")
    ax.plot(ss, X, label="workspace x (ignited near 1)")
    ax.axvspan(band.min(), band.max(), color="tab:orange", alpha=0.2, label="RPT yes, GNW no")
    ax.set(xlabel="stimulus strength s", ylabel="activity", title="Graded local loop, all-or-none workspace")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 26/04 -v`:

```text
local loop gain 1/(1 - w_l) = 2.5
RPT verdict 'conscious' from s = 0.205; GNW ignition from s = 0.300
the theories disagree for 0.205 <= s <= 0.295, 8 % of the stimulus range shown
```

![local recurrence versus global ignition: where RPT and GNW part company](../figures/26_recurrent_processing/04_local_vs_global.png)

*Limits:* One local loop and one global node; the band where the verdicts differ depends on the chosen gains.

</details>

<details>
<summary><b>Level 5: <code>05_no_report_design.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - a no-report test of recurrent processing: participants and trials needed.
Status: [Proposed here] (labels as in the README's label table).

RPT predicts that a recurrence marker (for example figure-ground modulation
in EEG) is present for seen stimuli even when nothing has to be reported,
while ignition markers (for example a late P3b) may vanish once report is
removed. A design: in no-report blocks, compare unmasked (seen) and
strongly masked (unseen) figures; the marker difference per trial has
effect size d_trial against trial noise, and people differ in their true
effect with an sd equal to its mean (an assumption). The toy gives the number
of participants needed for 80 % power (one-sided paired test, alpha 0.05)
for d_trial = 0.05, 0.1, 0.2 and 100 to 400 trials per condition, and checks
one cell by Monte Carlo.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

Z95, Z80 = 1.6449, 0.8416


def subject_sd(d_trial, trials, het=1.0):
    # per-subject estimate of the mean difference (in trial-noise units): sampling + heterogeneity
    return np.sqrt(2 / trials + (het * d_trial) ** 2)


def n_subjects(d_trial, trials):
    return int(np.ceil(((Z95 + Z80) * subject_sd(d_trial, trials) / d_trial) ** 2)) + 1


def main(quick=False):
    g = rng(2605)
    for d in [0.05, 0.1, 0.2]:
        print(f"d_trial {d}: " + ", ".join(f"{tr} trials -> {n_subjects(d, tr)} participants"
                                         for tr in [100, 200, 400]))
    d, tr = 0.1, 200
    n = n_subjects(d, tr)
    reps = 500 if quick else 4000
    est = g.normal(d, subject_sd(d, tr), (reps, n))
    t = est.mean(1) / (est.std(1, ddof=1) / np.sqrt(n))
    print(f"Monte Carlo, d_trial 0.1, 200 trials, {n} participants: power {np.mean(t > Z95 + (Z95**3 + Z95) / (4 * (n - 1))):.2f}")
    print("Heterogeneity sets a floor: with a relative sd of 1, even infinite trials need "
          f"{int(np.ceil((Z95 + Z80) ** 2)) + 1} participants.")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    trs = np.arange(50, 801, 10)
    for d in [0.05, 0.1, 0.2]:
        ax.plot(trs, [n_subjects(d, x) for x in trs], label=f"d_trial = {d}")
    ax.set(yscale="log", xlabel="trials per condition", ylabel="participants for 80 % power",
           title="No-report test of recurrence: sample size")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 26/05 -v`:

```text
d_trial 0.05: 100 trials -> 57 participants, 200 trials -> 32 participants, 400 trials -> 20 participants
d_trial 0.1: 100 trials -> 20 participants, 200 trials -> 14 participants, 400 trials -> 11 participants
d_trial 0.2: 100 trials -> 11 participants, 200 trials -> 9 participants, 400 trials -> 8 participants
Monte Carlo, d_trial 0.1, 200 trials, 14 participants: power 0.80
Heterogeneity sets a floor: with a relative sd of 1, even infinite trials need 8 participants.
```

![a no-report test of recurrent processing: participants and trials needed](../figures/26_recurrent_processing/05_no_report_design.png)

*Limits:* Normal approximation with heterogeneity sd 1 relative to the effect; trial effects of 0.05 to 0.2 sd are assumptions.

</details>
