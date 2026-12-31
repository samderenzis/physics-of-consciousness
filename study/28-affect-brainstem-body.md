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

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Homeostasis and interoception are ordinary physiology. |

### In light of the others

**What only this view says.** Consciousness starts with feeling, not seeing, and its root is in the upper brainstem's regulation of the body. Valence has a formula: the rate at which homeostatic error is falling.

**What it shares.** It is the free-energy principle (section 6) applied to the body's own variables. G-LOC (sections 16 and 17) is a case in point: when blood leaves the brain under high g, experience changes in a fixed order, a direct effect of body physiology on consciousness. The hypoxic cortical model of near-death tunnels (section 14) makes the same link between bodily state and experience in a dying brain.

**Where it conflicts.** With every cortical theory, global workspace (section 5), higher-order (section 25) and recurrent processing (section 26), on where consciousness begins. With illusionism (section 27), for which feelings are representations of bodily states with no extra felt quality. With machine-consciousness claims (section 30): if consciousness needs a body with something at stake, a system without homeostatic needs lacks its root.

**Added in version 1.10.0.** On $V=-dF/dt$ any stretch of time that ends where it began adds up to exactly nothing, whatever happened in it. That is a fact about the formula and has not been stated here before. Section 56 adds the smallest term that would let order count, and section 58 follows what it would mean for a day.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_homeostat_valence.py`](../toys/28_affect_brainstem_body/01_homeostat_valence.py) | a homeostat whose feeling tone is the rate of change of its free energy. |
| 2 | [`02_interoceptive_precision.py`](../toys/28_affect_brainstem_body/02_interoceptive_precision.py) | where attention goes: precision on body signals versus world signals. |
| 3 | [`03_lesion_wiring.py`](../toys/28_affect_brainstem_body/03_lesion_wiring.py) | cortex-sparing versus brainstem lesions in a wiring diagram. |
| 4 | [`04_heartbeat_evoked.py`](../toys/28_affect_brainstem_body/04_heartbeat_evoked.py) | the heartbeat-evoked response and whether it predicts seeing. |
| 5 | [`05_interoception_correlation_power.py`](../toys/28_affect_brainstem_body/05_interoception_correlation_power.py) | sample size for linking interoceptive accuracy to felt emotion. |

<details>
<summary><b>Level 1: <code>01_homeostat_valence.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - a homeostat whose feeling tone is the rate of change of its free energy.
Status: [Contested] (labels as in the README's label table).

Solms and Friston (2018) and Joffily and Coricelli (2013) treat affect as the
felt side of homeostasis: an organism must keep a few variables (here blood
glucose x and core temperature y) inside viable bounds, and valence tracks
whether its prediction error about them is going down (good) or up (bad).
Here free energy is approximated by the precision-weighted squared error
F = sum_i pi_i (v_i - set_i)^2 / 2, and valence is V = -dF/dt.
An agent acts (eats, moves to shade) to reduce F. A meal and a hot spell
arrive at set times; food and shade take a while to reach. The toy shows that V is negative as a need builds and
turns positive the moment action starts to fix it, before the need is gone:
relief is felt on the way back, not on arrival.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

SET = np.array([5.0, 37.0])        # glucose mmol/L, temperature deg C
PREC = np.array([1.0, 4.0])        # precision of each homeostatic prior


def simulate(steps=600, dt=1.0, act=True, g=None):
    """Glucose falls until food is found at step FOOD; a hot spell starts at HOT and
    shade is reached SHADE_DELAY steps later. Action is rate-limited."""
    g = g if g is not None else rng(2801)
    v = SET.copy()
    hist = np.zeros((steps, 2))
    F = np.zeros(steps)
    for t in range(steps):
        drift = np.array([-0.008, 0.0])               # glucose used up
        if HOT <= t < HOT + 120:
            drift[1] += 0.010                          # hot spell
        err = v - SET
        u = np.zeros(2)
        if act:
            if t >= FOOD and err[0] < -0.05:
                u[0] = 0.03                            # eating, at a fixed rate
            if t >= HOT + SHADE_DELAY and err[1] > 0.02:
                u[1] = -min(0.020, 0.2 * err[1])       # in the shade, cooling
            if t < FOOD and err[0] < 0:
                u[0] = 0.0
        v = v + dt * (drift + u) + g.normal(0, [0.003, 0.001])
        hist[t] = v
        F[t] = 0.5 * np.sum(PREC * (v - SET) ** 2)
    V = -np.gradient(F, dt)
    return hist, F, V


FOOD, HOT, SHADE_DELAY = 200, 380, 40


def main(quick=False):
    steps = 600
    hist, F, V = simulate(steps)
    _, F0, _ = simulate(steps, act=False)
    Vs = np.convolve(V, np.ones(9) / 9, mode="same")
    for name, start, stop in [("hunger", 150, 330), ("heat", 380, 520)]:
        i = int(np.argmax(F[start:stop])) + start
        before = np.mean(Vs[i - 30:i - 2] < 0)
        after = np.mean(Vs[i + 2:i + 30] > 0)
        print(f"{name}: free energy peaks at step {i} (F = {F[i]:.2f}); smoothed valence negative "
              f"{before:.0%} of the 28 steps before, positive {after:.0%} of the 28 steps after, "
              f"while 10 steps after the peak F is still {F[i + 10]:.2f} (relief comes before the need is met)")
    print(f"mean free energy over the run: acting {F.mean():.2f}, not acting {F0.mean():.2f}")
    fig, ax = plt.subplots(2, 1, figsize=(7, 5.5), sharex=True)
    ax[0].plot(F, label="free energy F, acting")
    ax[0].plot(F0, "--", color="tab:gray", label="F, not acting")
    ax[0].set_ylabel("F"); ax[0].set_ylim(0, 1.3 * F.max()); ax[0].legend(fontsize=8)
    ax[1].plot(Vs, color="tab:red"); ax[1].axhline(0, color="k", lw=0.5)
    ax[1].set(xlabel="time step", ylabel="valence -dF/dt (smoothed)")
    ax[0].set_title("Valence as the rate of change of homeostatic free energy")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 28/01 -v`:

```text
hunger: free energy peaks at step 199 (F = 1.19); smoothed valence negative 100% of the 28 steps before, positive 100% of the 28 steps after, while 10 steps after the peak F is still 0.88 (relief comes before the need is met)
heat: free energy peaks at step 419 (F = 0.31); smoothed valence negative 100% of the 28 steps before, positive 100% of the 28 steps after, while 10 steps after the peak F is still 0.16 (relief comes before the need is met)
mean free energy over the run: acting 0.20, not acting 4.51
```

![a homeostat whose feeling tone is the rate of change of its free energy](../figures/28_affect_brainstem_body/01_homeostat_valence.png)

*Limits:* Two homeostatic variables with chosen set points, precisions and drifts; valence is -dF/dt smoothed over 9 steps.

</details>

<details>
<summary><b>Level 2: <code>02_interoceptive_precision.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - where attention goes: precision on body signals versus world signals.
Status: [Contested] (labels as in the README's label table).

Seth (2013) casts feeling as precision-weighted interoceptive prediction
error. In a predictive coder the weight given to a channel is its Kalman
gain K = P / (P + R), where R is the channel's sensory noise and the prior
variance P settles at P = (Q + sqrt(Q^2 + 4 Q R)) / 2 for a random-walk
signal with drift variance Q. Here two channels compete: a heartbeat-like
interoceptive signal and an exteroceptive visual signal. When the body's
state becomes volatile (Q_intero rises, as in exertion, fear or illness)
the gain, and so the share of updating that goes to the body, rises.
The prediction is that felt bodily intensity should rise with interoceptive
volatility even when the external scene is unchanged.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402


def steady_gain(Q, R):
    P = (Q + np.sqrt(Q**2 + 4 * Q * R)) / 2
    return P / (P + R)


def simulate_gain(Q, R, steps, g):
    """Run a scalar Kalman filter and return the mean gain after burn-in (a check on the formula)."""
    P, ks = 1.0, []
    x, est = 0.0, 0.0
    for t in range(steps):
        x += g.normal(0, np.sqrt(Q))
        P += Q
        K = P / (P + R)
        est += K * (x + g.normal(0, np.sqrt(R)) - est)
        P *= 1 - K
        ks.append(K)
    return float(np.mean(ks[50:]))


def main(quick=False):
    R_int, R_ext, Q_ext = 1.0, 0.25, 0.05
    g = rng(2802)
    k_check = simulate_gain(0.2, R_int, 300 if quick else 2000, g)
    print(f"check: simulated gain {k_check:.4f}, formula {steady_gain(0.2, R_int):.4f} (Q 0.2, R 1)")
    Qs = np.array([0.01, 0.05, 0.2, 0.5, 1.0, 2.0])
    for Q in Qs:
        ki, ke = steady_gain(Q, R_int), steady_gain(Q_ext, R_ext)
        share = ki / (ki + ke)
        print(f"interoceptive volatility Q = {Q:4.2f}: gain on body {ki:.2f}, on world {ke:.2f}, "
              f"share of updating on the body {share:.0%}")
    qq = np.logspace(-2.5, 0.7, 200)
    share = steady_gain(qq, R_int) / (steady_gain(qq, R_int) + steady_gain(Q_ext, R_ext))
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.semilogx(qq, share)
    ax.axhline(0.5, color="k", lw=0.5)
    ax.set(xlabel="interoceptive volatility Q", ylabel="share of updating on body signals",
           title="Precision moves to the body when the body becomes unpredictable")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 28/02 -v`:

```text
check: simulated gain 0.3583, formula 0.3583 (Q 0.2, R 1)
interoceptive volatility Q = 0.01: gain on body 0.10, on world 0.36, share of updating on the body 21%
interoceptive volatility Q = 0.05: gain on body 0.20, on world 0.36, share of updating on the body 36%
interoceptive volatility Q = 0.20: gain on body 0.36, on world 0.36, share of updating on the body 50%
interoceptive volatility Q = 0.50: gain on body 0.50, on world 0.36, share of updating on the body 58%
interoceptive volatility Q = 1.00: gain on body 0.62, on world 0.36, share of updating on the body 63%
interoceptive volatility Q = 2.00: gain on body 0.73, on world 0.36, share of updating on the body 67%
```

![where attention goes: precision on body signals versus world signals](../figures/28_affect_brainstem_body/02_interoceptive_precision.png)

*Limits:* Steady-state scalar Kalman gains for two independent channels; real interoceptive inference is hierarchical.

</details>

<details>
<summary><b>Level 3: <code>03_lesion_wiring.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - cortex-sparing versus brainstem lesions in a wiring diagram.
Status: [Contested] (labels as in the README's label table).

Merker (2007) and Parvizi and Damasio (2001) argue that arousal and basic
affect depend on upper-brainstem structures (reticular formation, PAG,
superior colliculus), while cortex supplies detailed content. The toy builds
a small rate network: a brainstem hub (B) drives a thalamic relay (T), which
drives four cortical modules (C1 to C4) that excite each other; the hub and
two tectal orienting units (S) also drive behaviour directly. Removing the
cortex leaves the hub's arousal and the orienting response; removing the
upper brainstem (hub and tectum) leaves a cortex with intact wiring but almost
no activity and no orienting. The result follows
from the wiring that was assumed, so the toy shows what the theory says
should happen, not that it does. The real test is lesion data (see the
research programme).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

NAMES = ["B", "T", "C1", "C2", "C3", "C4", "S1", "S2"]


def weights():
    n = len(NAMES)
    W = np.zeros((n, n))
    i = {k: j for j, k in enumerate(NAMES)}
    W[i["T"], i["B"]] = 1.2
    for c in ["C1", "C2", "C3", "C4"]:
        W[i[c], i["T"]] = 0.8
        for d in ["C1", "C2", "C3", "C4"]:
            if c != d:
                W[i[c], i[d]] = 0.15
        W[i["B"], i[c]] = 0.05                     # weak cortical feedback to the hub
    for s in ["S1", "S2"]:
        W[i[s], i["B"]] = 0.9
    W[i["B"], i["S1"]] = W[i["B"], i["S2"]] = 0.1
    return W, i


def run(remove=(), steps=400, g=None, drive=1.0):
    W, i = weights()
    alive = np.ones(len(NAMES))
    for r in remove:
        alive[i[r]] = 0
    x = np.zeros(len(NAMES))
    ext = np.zeros(len(NAMES))
    ext[i["B"]] = drive                          # body and brainstem input to the hub
    hist = []
    for t in range(steps):
        stim = np.zeros(len(NAMES))
        if 200 <= t < 220:
            stim[i["S1"]] = 1.0                      # a sudden stimulus in the visual field
            stim[i["C1"]] = 1.0
        inp = W @ x + ext + stim + g.normal(0, 0.02, len(NAMES))
        x = x + 0.1 * (-x + np.tanh(np.maximum(inp, 0))) 
        x *= alive
        hist.append(x.copy())
    return np.array(hist), i


def main(quick=False):
    g = rng(2803)
    rows = []
    for label, rem in [("intact", ()), ("cortex removed", ("C1", "C2", "C3", "C4")),
                       ("upper brainstem removed", ("B", "S1", "S2"))]:
        h, i = run(rem, g=g)
        arousal = h[150:200, i["B"]].mean()
        cortex = h[150:200, [i[c] for c in ["C1", "C2", "C3", "C4"]]].mean()
        orient = h[200:230, i["S1"]].max() - h[150:200, i["S1"]].mean()
        rows.append((label, arousal, cortex, orient))
        print(f"{label:24s}: hub (arousal) {arousal:.2f}, mean cortex {cortex:.2f}, "
              f"orienting response to the stimulus {orient:.2f}")
    print("these numbers follow from the wiring assumed above; they restate the theory, they do not test it")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    x = np.arange(3)
    for k, (lab, col) in enumerate([("hub (arousal)", "tab:red"), ("cortex", "tab:blue"),
                                    ("orienting", "tab:green")]):
        ax.bar(x + (k - 1) * 0.25, [r[k + 1] for r in rows], 0.25, label=lab, color=col)
    ax.set_xticks(x); ax.set_xticklabels([r[0] for r in rows], fontsize=8)
    ax.set(ylabel="activity", title="What each lesion leaves, under the brainstem-first wiring")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 28/03 -v`:

```text
intact                  : hub (arousal) 0.86, mean cortex 0.74, orienting response to the stimulus 0.26
cortex removed          : hub (arousal) 0.81, mean cortex 0.00, orienting response to the stimulus 0.28
upper brainstem removed : hub (arousal) 0.00, mean cortex 0.02, orienting response to the stimulus 0.00
these numbers follow from the wiring assumed above; they restate the theory, they do not test it
```

![cortex-sparing versus brainstem lesions in a wiring diagram](../figures/28_affect_brainstem_body/03_lesion_wiring.png)

*Limits:* A hand-wired eight-unit network; the lesion results follow from the wiring assumed and are not a test.

</details>

<details>
<summary><b>Level 4: <code>04_heartbeat_evoked.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - the heartbeat-evoked response and whether it predicts seeing.
Status: [Contested] (labels as in the README's label table).

Park et al. (2014) reported that the brain's response to each heartbeat
(the heartbeat-evoked response, HER), measured just before a faint grating,
was larger on trials where the grating was then detected. The toy simulates
EEG epochs time-locked to heartbeats: a small HER (amplitude a, here 0.5
microvolts against 10 microvolts of background noise) that is larger by a
fraction delta on hit trials. Averaging N trials shrinks the noise as
1/sqrt(N). It reports how many trials a single participant needs for 80 % power
to detect the hit-minus-miss difference, which is why
such effects are usually tested across a group rather than one person.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

FS = 250
T = np.arange(-0.1, 0.6, 1 / FS)
A, NOISE = 0.5, 10.0


def her_shape():
    return np.exp(-((T - 0.3) ** 2) / (2 * 0.05**2))


def epochs(n, delta, g):
    return (A * (1 + delta)) * her_shape() + g.normal(0, NOISE, (n, T.size))


def trials_needed(delta, z=2.8):  # 1.96 + 0.84: two-sided 5 %, 80 % power
    # difference of window means; window 0.25-0.35 s has about 25 samples, noise averaged within it
    w = (T > 0.25) & (T < 0.35)
    sig = A * delta * her_shape()[w].mean()
    se_one = NOISE / np.sqrt(w.sum())
    # two groups of n/2 each: se of difference = se_one * sqrt(2/(n/2)) = 2 se_one / sqrt(n)
    return int(np.ceil((z * 2 * se_one / sig) ** 2))


def main(quick=False):
    g = rng(2804)
    w = (T > 0.25) & (T < 0.35)
    for delta in [0.2, 0.5, 1.0]:
        n = trials_needed(delta)
        sims = 50 if quick else 400
        hits = 0
        for _ in range(sims):
            a = epochs(n // 2, delta, g)[:, w].mean()
            b = epochs(n // 2, 0.0, g)[:, w].mean()
            se = NOISE / np.sqrt(w.sum()) * np.sqrt(4 / n)
            hits += (a - b) / se > 1.96
        print(f"HER larger by {delta:.0%} on hit trials: about {n} trials in one person for 80 % power; "
              f"simulated power {hits / sims:.2f}")
    avg = epochs(400, 0.0, g).mean(0)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(T * 1000, avg, color="tab:gray", label="average of 400 epochs")
    ax.plot(T * 1000, A * her_shape(), "k", label="true HER")
    ax.set(xlabel="ms after the R-peak", ylabel="microvolts", title="A heartbeat-evoked response under noise")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 28/04 -v`:

```text
HER larger by 20% on hit trials: about 17128 trials in one person for 80 % power; simulated power 0.81
HER larger by 50% on hit trials: about 2741 trials in one person for 80 % power; simulated power 0.76
HER larger by 100% on hit trials: about 686 trials in one person for 80 % power; simulated power 0.78
```

![the heartbeat-evoked response and whether it predicts seeing](../figures/28_affect_brainstem_body/04_heartbeat_evoked.png)

*Limits:* HER amplitude 0.5 microvolts against 10 microvolts of independent noise per sample; real EEG noise is correlated in time.

</details>

<details>
<summary><b>Level 5: <code>05_interoception_correlation_power.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - sample size for linking interoceptive accuracy to felt emotion.
Status: [Proposed here] (labels as in the README's label table).

Affect theories predict that people who track their own body more accurately
feel emotions more intensely or label them more finely. Heartbeat-tracking
scores are noisy (Garfinkel et al. 2015 separate accuracy, sensibility and
awareness), and an unreliable measure shrinks any true correlation: the
observed r is the true r times sqrt(rel_x * rel_y). The toy gives the sample
size for 80 % power (two-sided alpha 0.05) using the Fisher z transform,
n = ((z_a + z_b) / atanh(r_obs))^2 + 3, and checks one cell by simulation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
from _sdt import norm_ppf  # noqa: E402

ZA, ZB = norm_ppf(0.975), norm_ppf(0.80)


def n_needed(r_true, rel_x, rel_y):
    r_obs = r_true * np.sqrt(rel_x * rel_y)
    return int(np.ceil(((ZA + ZB) / np.arctanh(r_obs)) ** 2 + 3))


def main(quick=False):
    for rel_x in [0.9, 0.7, 0.5]:
        cells = [n_needed(r, rel_x, 0.8) for r in (0.2, 0.3, 0.4)]
        print(f"heartbeat-measure reliability {rel_x}: participants needed for true r 0.2, 0.3, 0.4 "
              f"= {cells[0]}, {cells[1]}, {cells[2]} (emotion-measure reliability 0.8)")
    g = rng(2805)
    r, rx, ry = 0.3, 0.5, 0.8
    n = n_needed(r, rx, ry)
    sims = 300 if quick else 3000
    hit = 0
    for _ in range(sims):
        tx = g.normal(size=n)
        ty = r * tx + np.sqrt(1 - r**2) * g.normal(size=n)
        x = np.sqrt(rx) * tx + np.sqrt(1 - rx) * g.normal(size=n)
        y = np.sqrt(ry) * ty + np.sqrt(1 - ry) * g.normal(size=n)
        ro = np.corrcoef(x, y)[0, 1]
        hit += abs(np.arctanh(ro)) * np.sqrt(n - 3) > ZA
    print(f"check by simulation at true r 0.3, reliabilities 0.5 and 0.8, n = {n}: power {hit / sims:.2f}")
    rr = np.linspace(0.15, 0.5, 50)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for rel_x in [0.9, 0.7, 0.5]:
        ax.plot(rr, [n_needed(r_, rel_x, 0.8) for r_ in rr], label=f"reliability {rel_x}")
    ax.set_yscale("log")
    ax.set(xlabel="true correlation", ylabel="participants for 80 % power",
           title="Unreliable heartbeat measures need far larger samples")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 28/05 -v`:

```text
heartbeat-measure reliability 0.9: participants needed for true r 0.2, 0.3, 0.4 = 271, 119, 66 (emotion-measure reliability 0.8)
heartbeat-measure reliability 0.7: participants needed for true r 0.2, 0.3, 0.4 = 349, 154, 86 (emotion-measure reliability 0.8)
heartbeat-measure reliability 0.5: participants needed for true r 0.2, 0.3, 0.4 = 489, 216, 121 (emotion-measure reliability 0.8)
check by simulation at true r 0.3, reliabilities 0.5 and 0.8, n = 216: power 0.82
```

![sample size for linking interoceptive accuracy to felt emotion](../figures/28_affect_brainstem_body/05_interoception_correlation_power.png)

*Limits:* Fisher-z power with classical attenuation by reliability; reliabilities of 0.5 to 0.9 are assumptions.

</details>
