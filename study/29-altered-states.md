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

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Pharmacology, sleep and neural pattern formation are ordinary neuroscience. |

### In light of the others

**What only this view says.** Experience can be changed on purpose and the changes measured: complexity, precision and harmonic spread move together with reports. It is the study's main source of within-person, repeatable tests.

- **Derived here.** **[D]** The same asymmetry in humans, measured on 600 surgical recordings, is 2.53 ug/mL of propofol, and it goes when the dose is read 75 s earlier going in and later coming out, which is inside the averaging window of the monitor that marks the crossing ([section 97](97-the-switch-in-surgery.md#97-the-switch-tested-on-a-thousand-surgeries)). It is not a second piece of support for neural inertia, and the mouse result, which was corrected for brain concentration, still is.

**What it shares.** REBUS is the free-energy principle (section 6) with one parameter changed. The form constants are section 14's cortical model of near-death tunnels, and lab tunnels are section 15's tests T2 and T4. Complexity measures are cousins of IIT's $\Phi$ (section 2) and of PCI. Ketamine and dreams are cases of experience without behaviour, which section 10 needs. The onset of form constants at a gain threshold is one more onset in "Recurring unexplained structure".

**Where it conflicts.** REBUS and FEP use the same mathematics for different targets: FEP says brains minimise prediction error, REBUS says psychedelics let it run high on purpose. Complexity-based readings conflict with global workspace theory (section 5), which ties consciousness to a stable broadcast rather than to diversity. The throat framework (section 15) is in direct conflict wherever lab tunnels match near-death tunnels.

**Added in version 1.10.0.** Section 55 has a case that counts against variety as a gauge of richness: reports of trance ran nearly three times as long as reports of rest while the variety of the signal fell.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_lempel_ziv.py`](../toys/29_altered_states/01_lempel_ziv.py) | Lempel-Ziv complexity of signals from four brain states. |
| 2 | [`02_rebus.py`](../toys/29_altered_states/02_rebus.py) | REBUS: relaxed high-level priors let evidence revise a stuck belief. |
| 3 | [`03_connectome_harmonics.py`](../toys/29_altered_states/03_connectome_harmonics.py) | connectome harmonics: activity as a mix of the network's own standing waves. |
| 4 | [`04_form_constants_gain.py`](../toys/29_altered_states/04_form_constants_gain.py) | form constants appear when cortical gain crosses a threshold. |
| 5 | [`05_complexity_and_report.py`](../toys/29_altered_states/05_complexity_and_report.py) | does complexity track reported experience across states? |

<details>
<summary><b>Level 1: <code>01_lempel_ziv.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - Lempel-Ziv complexity of signals from four brain states.
Status: [Established] (labels as in the README's label table).

Schartner et al. (2017) found that the Lempel-Ziv complexity of MEG signals
rises under psilocybin, ketamine and LSD, above normal waking, while sleep and
anaesthesia lower it (Casali et al. 2013 use a related measure, PCI). The
recipe: take each channel's amplitude envelope (Hilbert transform), binarise
it at its median, and count the distinct phrases the LZ76 parser finds
(Kaspar and Schuster 1987), normalised by n / log2(n). Here four signal
generators stand in for the states, differing in spectral slope (1/f^alpha
with alpha 2.4, 2.0, 1.4 and 1.0) and in a 1 Hz slow oscillation present
only in anaesthesia and NREM sleep. Complexity is computed per channel, as
in Schartner's single-channel measure. The ordering is built into the
generators; what the toy shows is that the measure reads it back out, and
how large the gaps are.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

FS = 250


def hilbert_envelope(x):
    n = x.size
    X = np.fft.fft(x)
    h = np.zeros(n)
    h[0] = 1
    if n % 2 == 0:
        h[n // 2] = 1
        h[1:n // 2] = 2
    else:
        h[1:(n + 1) // 2] = 2
    return np.abs(np.fft.ifft(X * h))


def lz76(s):
    """Kaspar-Schuster count of LZ76 phrases in a 0/1 sequence."""
    n = len(s)
    c, l, i, k, kmax = 1, 1, 0, 1, 1
    while True:
        if s[i + k - 1] == s[l + k - 1]:
            k += 1
            if l + k > n:
                c += 1
                break
        else:
            kmax = max(k, kmax)
            i += 1
            if i == l:
                c += 1
                l += kmax
                if l + 1 > n:
                    break
                i, k, kmax = 0, 1, 1
            else:
                k = 1
    return c


def lz_norm(x):
    env = hilbert_envelope(x - x.mean())
    b = (env > np.median(env)).astype(int).tolist()
    n = len(b)
    return lz76(b) / (n / np.log2(n))


def coloured(n, alpha, g):
    """Noise with power spectrum 1/f^alpha."""
    f = np.fft.rfftfreq(n, 1 / FS)
    f[0] = f[1]
    spec = g.normal(size=f.size) + 1j * g.normal(size=f.size)
    x = np.fft.irfft(spec / f ** (alpha / 2), n)
    return x / x.std()


def generate(state, n_ch, n, g):
    t = np.arange(n) / FS
    shared = {"anaesthesia": 0.95, "NREM sleep": 0.7, "waking": 0.3, "psychedelic": 0.15}[state]
    alpha = {"anaesthesia": 2.4, "NREM sleep": 2.0, "waking": 1.4, "psychedelic": 1.0}[state]
    common = coloured(n, alpha, g)
    if state in ("anaesthesia", "NREM sleep"):
        common = common + 2.0 * np.sin(2 * np.pi * 1.0 * t)          # slow oscillation
    common /= common.std()
    out = []
    for _ in range(n_ch):
        own = coloured(n, alpha, g)
        out.append(np.sqrt(shared) * common + np.sqrt(1 - shared) * own)
    return np.array(out)


STATES = ["anaesthesia", "NREM sleep", "waking", "psychedelic"]


def main(quick=False):
    g = rng(2901)
    print(f"check: LZ of a random 0/1 string of length 2000, normalised: "
          f"{lz76(g.integers(0, 2, 2000).tolist()) / (2000 / np.log2(2000)):.2f} (should be close to 1)")
    n_ch, n = (4, 1000) if quick else (8, 2500)
    vals = {}
    for s in STATES:
        reps = [np.mean([lz_norm(ch) for ch in generate(s, n_ch, n, g)]) for _ in range(3 if quick else 10)]
        vals[s] = reps
        print(f"{s:12s}: mean normalised LZ complexity {np.mean(reps):.3f} (sd over runs {np.std(reps):.3f})")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.bar(STATES, [np.mean(vals[s]) for s in STATES], yerr=[np.std(vals[s]) for s in STATES],
           color=["tab:gray", "tab:blue", "tab:green", "tab:purple"])
    ax.set(ylabel="normalised LZ complexity", title="Lempel-Ziv complexity reads back the built-in ordering")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 29/01 -v`:

```text
check: LZ of a random 0/1 string of length 2000, normalised: 1.05 (should be close to 1)
anaesthesia : mean normalised LZ complexity 0.079 (sd over runs 0.012)
NREM sleep  : mean normalised LZ complexity 0.164 (sd over runs 0.021)
waking      : mean normalised LZ complexity 0.548 (sd over runs 0.020)
psychedelic : mean normalised LZ complexity 0.857 (sd over runs 0.012)
```

![Lempel-Ziv complexity of signals from four brain states](../figures/29_altered_states/01_lempel_ziv.png)

*Limits:* Synthetic signals whose state ordering is built in; single-channel LZ only.

</details>

<details>
<summary><b>Level 2: <code>02_rebus.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - REBUS: relaxed high-level priors let evidence revise a stuck belief.
Status: [Contested] (labels as in the README's label table).

Carhart-Harris and Friston (2019) propose that psychedelics reduce the
precision (confidence) of high-level priors ("relaxed beliefs under
psychedelics", REBUS). In a Gaussian update the posterior mean is
mu_post = (pi_prior * mu_prior + pi_data * x) / (pi_prior + pi_data),
so lowering pi_prior lets the same evidence move the belief further. Here a
prior belief sits at 0 while the evidence keeps saying 3; after each trial the
long-term prior moves a fraction eta of the way toward that trial's
posterior. The toy counts trials until the prior has revised halfway during
a 40-trial session at a given prior precision, then restores normal
precision (8) for 40 more trials. Nothing pulls the belief back, so what
changed in the session stays, and slow learning carries on from there. That
is the therapeutic claim in miniature: the drug's effect on precision is
temporary, the belief it lets change is not. Whether real beliefs behave
this way is the open question.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

ETA, PI_DATA, TRUTH = 0.05, 1.0, 3.0


def run(pi_prior_session, n_session=40, n_after=40, g=None):
    g = g if g is not None else rng(2902)
    mu = 0.0
    trace = []
    for t in range(n_session + n_after):
        pi_p = pi_prior_session if t < n_session else 8.0      # precision restored afterwards
        x = TRUTH + g.normal(0, 1)
        post = (pi_p * mu + PI_DATA * x) / (pi_p + PI_DATA)
        mu += ETA * (post - mu)
        trace.append(mu)
    return np.array(trace)


def main(quick=False):
    rows = []
    for pi in [8.0, 2.0, 0.5, 0.125]:
        tr = run(pi)
        half = np.argmax(tr >= TRUTH / 2)
        half = int(half) + 1 if tr.max() >= TRUTH / 2 else None
        rows.append((pi, tr))
        print(f"prior precision {pi:5.3f}: prior after the 40-trial session {tr[39]:.2f}, "
              f"halfway after {half if half else 'more than 80'} trials, "
              f"40 trials after precision is restored {tr[-1]:.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for pi, tr in rows:
        ax.plot(tr, label=f"prior precision {pi:g}")
    ax.axvline(40, color="k", lw=0.5)
    ax.axhline(TRUTH, color="k", ls=":", lw=0.8)
    ax.set(xlabel="trial (precision restored after trial 40)", ylabel="long-term belief",
           title="Lower prior precision lets evidence revise the belief")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 29/02 -v`:

```text
prior precision 8.000: prior after the 40-trial session 0.61, halfway after more than 80 trials, 40 trials after precision is restored 1.10
prior precision 2.000: prior after the 40-trial session 1.51, halfway after 40 trials, 40 trials after precision is restored 1.82
prior precision 0.500: prior after the 40-trial session 2.32, halfway after 22 trials, 40 trials after precision is restored 2.46
prior precision 0.125: prior after the 40-trial session 2.63, halfway after 18 trials, 40 trials after precision is restored 2.71
```

![REBUS: relaxed high-level priors let evidence revise a stuck belief](../figures/29_altered_states/02_rebus.png)

*Limits:* Gaussian beliefs with fixed precisions and a chosen learning rate; no measurement of prior precision in brains.

</details>

<details>
<summary><b>Level 3: <code>03_connectome_harmonics.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - connectome harmonics: activity as a mix of the network's own standing waves.
Status: [Contested] (labels as in the README's label table).

Atasoy, Donnelly and Pearson (2016) decompose cortical activity into the
eigenvectors of the connectome's graph Laplacian L = D - A ("connectome
harmonics"); low eigenvalues are smooth, large-scale patterns, high ones are
fine-grained. Atasoy et al. (2017) reported that under LSD energy shifts
toward the higher harmonics and the repertoire of active harmonics widens.
Here the connectome is a Watts-Strogatz small-world graph (100 nodes, 6
neighbours, rewiring 0.1). Activity snapshots are drawn with power in mode
k proportional to exp(-lambda_k / lambda_0); a larger lambda_0 stands for the
psychedelic state. The toy reports the share of energy above the median
eigenvalue and the entropy of the mode-power distribution.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402


def watts_strogatz(n, k, p, g):
    A = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(1, k // 2 + 1):
            A[i, (i + j) % n] = A[(i + j) % n, i] = 1
    for i in range(n):
        for j in range(1, k // 2 + 1):
            if g.random() < p:
                old = (i + j) % n
                choices = [m for m in range(n) if m != i and A[i, m] == 0]
                new = choices[g.integers(len(choices))]
                A[i, old] = A[old, i] = 0
                A[i, new] = A[new, i] = 1
    return A


def harmonics(A):
    L = np.diag(A.sum(1)) - A
    lam, V = np.linalg.eigh(L)
    return lam, V


def snapshot_stats(lam, V, lam0, n_snap, g):
    amp = np.exp(-lam / (2 * lam0))
    X = (V * amp) @ g.normal(size=(len(lam), n_snap))       # node activity, n_nodes x n_snap
    coef = V.T @ X                                            # back to harmonic space
    power = (coef**2).mean(1)
    power /= power.sum()
    upper = power[lam > np.median(lam)].sum()
    entropy = -(power * np.log2(power + 1e-300)).sum()
    return power, upper, entropy


def main(quick=False):
    g = rng(2903)
    A = watts_strogatz(100, 6, 0.1, g)
    lam, V = harmonics(A)
    print(f"graph: 100 nodes, {A.sum() // 2} edges; Laplacian eigenvalues from {abs(lam[0]):.2f} to {lam[-1]:.2f}; "
          f"smallest is zero (one connected component): {abs(lam[0]) < 1e-9}")
    n_snap = 500 if quick else 4000
    out = {}
    for name, lam0 in [("placebo", 1.5), ("psychedelic", 4.0)]:
        p, up, H = snapshot_stats(lam, V, lam0, n_snap, g)
        out[name] = p
        print(f"{name:11s} (lambda_0 {lam0}): energy above the median eigenvalue {up:.1%}, "
              f"mode-power entropy {H:.2f} bits (maximum {np.log2(100):.2f})")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for name, p in out.items():
        ax.semilogy(lam, p, ".", label=name)
    ax.set(xlabel="harmonic eigenvalue (spatial frequency)", ylabel="share of power",
           title="A flatter harmonic spectrum under the psychedelic setting")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 29/03 -v`:

```text
graph: 100 nodes, 300 edges; Laplacian eigenvalues from 0.00 to 10.54; smallest is zero (one connected component): True
placebo     (lambda_0 1.5): energy above the median eigenvalue 3.2%, mode-power entropy 4.77 bits (maximum 6.64)
psychedelic (lambda_0 4.0): energy above the median eigenvalue 24.7%, mode-power entropy 6.29 bits (maximum 6.64)
```

![connectome harmonics: activity as a mix of the network's own standing waves](../figures/29_altered_states/03_connectome_harmonics.png)

*Limits:* A Watts-Strogatz graph stands in for the human connectome; power per harmonic is set by a chosen exponential law.

</details>

<details>
<summary><b>Level 4: <code>04_form_constants_gain.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - form constants appear when cortical gain crosses a threshold.
Status: [Established] (labels as in the README's label table).

Ermentrout and Cowan (1979) and Bressloff et al. (2001) explain the
geometric patterns of drug and flicker hallucinations (tunnels, spirals,
lattices) as Turing patterns in visual cortex: when excitability crosses a
threshold, a stripe pattern of a preferred wavelength grows, with RMS
amplitude near onset A = sqrt(2 mu / 3) for a reduced gain
mu = (gain - g_c) / g_c (a stripe a cos(kx) in the Swift-Hohenberg
normalisation has peak amplitude a = sqrt(4 mu / 3), so its RMS amplitude
A = a / sqrt(2) obeys dA/dt = mu A - (3/2) A^3). The log-polar map (section 14) turns cortical stripes into rings or spirals in
the visual field. Rings from stripes are evenly spaced in ln r: each ring's
radius is a fixed multiple of the next one in. That even spacing is section
15's test T4, and tunnels from psychedelics or flicker, with no threat to
life, are its test T2. A ring set measured in such reports can test both.
"""
import os
import sys
import importlib.util

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

_here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_spec = importlib.util.spec_from_file_location(
    "logpolar", os.path.join(_here, "14_nde_tunnel", "01_log_polar_map.py"))
_lp = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_lp)
visual_field_image = _lp.visual_field_image


def normal_form(mu, steps=100000, dt=0.01, a0=1e-3):
    """Integrate dA/dt = mu A - (3/2) A^3 (RMS amplitude) to steady state."""
    a = a0
    for _ in range(steps):
        a += dt * (mu * a - 1.5 * a**3)
    return a


def ring_radii(kx, n=801):
    img = visual_field_image(kx, 0, n=n, rmin=0.005)
    mid = n // 2
    prof = img[mid, mid:]
    rs = np.linspace(0, 1, prof.size)
    peaks = [i for i in range(1, prof.size - 1)
             if np.isfinite(prof[i]) and prof[i] > prof[i - 1] and prof[i] >= prof[i + 1] and prof[i] > 0.9]
    return rs[peaks]


def main(quick=False):
    for gain in [0.9, 1.0, 1.05, 1.1, 1.3]:
        mu = (gain - 1.0) / 1.0
        a = normal_form(mu)
        theory = np.sqrt(2 * mu / 3) if mu > 0 else 0.0
        slow = (f"; growth time 1/mu = {1 / mu:.0f} time units" if mu > 0 else
                "; at threshold a seed decays only as 1/sqrt(t)" if mu == 0 else "")
        print(f"gain {gain:.2f} x threshold: RMS pattern amplitude {a:.3f} (normal form predicts {theory:.3f}){slow}")
    kx = 12.0
    radii = ring_radii(kx)
    ratios = radii[1:] / radii[:-1]
    print(f"rings from cortical stripes with kx = {kx:g}: radii {', '.join(f'{x:.3f}' for x in radii)}")
    print(f"ratio of successive radii {ratios.mean():.3f} +/- {ratios.std():.3f} "
          f"(expected exp(2 pi / kx) = {np.exp(2 * np.pi / kx):.3f}); even spacing in ln r is section 15's T4")
    fig, ax = plt.subplots(1, 2, figsize=(9, 4))
    gains = np.linspace(0.8, 1.4, 61)
    ax[0].plot(gains, [np.sqrt(2 * max(g_ - 1, 0) / 3) for g_ in gains])
    ax[0].set(xlabel="gain / threshold", ylabel="RMS pattern amplitude", title="Onset of a cortical pattern")
    ax[1].imshow(visual_field_image(kx, 0), cmap="gray", origin="lower", extent=[-1, 1, -1, 1])
    ax[1].set_title("Stripes seen through the log-polar map: a tunnel")
    ax[1].set_xticks([]); ax[1].set_yticks([])
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 29/04 -v`:

```text
gain 0.90 x threshold: RMS pattern amplitude 0.000 (normal form predicts 0.000)
gain 1.00 x threshold: RMS pattern amplitude 0.001 (normal form predicts 0.000); at threshold a seed decays only as 1/sqrt(t)
gain 1.05 x threshold: RMS pattern amplitude 0.183 (normal form predicts 0.183); growth time 1/mu = 20 time units
gain 1.10 x threshold: RMS pattern amplitude 0.258 (normal form predicts 0.258); growth time 1/mu = 10 time units
gain 1.30 x threshold: RMS pattern amplitude 0.447 (normal form predicts 0.447); growth time 1/mu = 3 time units
rings from cortical stripes with kx = 12: radii 0.015, 0.025, 0.043, 0.072, 0.122, 0.208, 0.350, 0.593
ratio of successive radii 1.691 +/- 0.012 (expected exp(2 pi / kx) = 1.688); even spacing in ln r is section 15's T4
```

![form constants appear when cortical gain crosses a threshold](../figures/29_altered_states/04_form_constants_gain.png)

*Limits:* Normal-form amplitude of a supercritical pitchfork and an ideal log-polar map; no neural-field simulation.

</details>

<details>
<summary><b>Level 5: <code>05_complexity_and_report.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - does complexity track reported experience across states?
Status: [Contested] (labels as in the README's label table).

Casali et al. (2013) showed that the perturbational complexity index (PCI)
separates conscious from unconscious conditions, and Siclari et al. (2017)
found that dreaming in NREM sleep goes with less slow-wave activity in a
posterior "hot zone". Ketamine anaesthesia keeps complexity high and people
often report dreams afterwards. The toy invents per-trial complexity values
for seven conditions (means and spread chosen to match the direction of
those findings, not their numbers) and asks how well one threshold on
complexity predicts whether experience is reported. It then adds a
psychedelic condition with complexity above waking, which a threshold rule
calls "more conscious than awake": whether that reading is right is the
contested part.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

# condition: (mean complexity, report rate of any experience)
CONDS = {
    "waking": (0.50, 1.00),
    "REM sleep": (0.46, 0.85),
    "NREM, dream reported": (0.40, 1.00),
    "NREM, nothing reported": (0.30, 0.00),
    "ketamine": (0.44, 0.80),
    "propofol": (0.24, 0.05),
    "xenon": (0.25, 0.05),
}
SD = 0.05


def auc(pos, neg):
    allv = np.concatenate([pos, neg])
    ranks = allv.argsort(kind="stable").argsort(kind="stable") + 1.0
    rp = ranks[:pos.size].sum()
    return (rp - pos.size * (pos.size + 1) / 2) / (pos.size * neg.size)


def main(quick=False):
    g = rng(2905)
    n = 200 if quick else 2000
    C, Rep = [], []
    for name, (m, pr) in CONDS.items():
        c = g.normal(m, SD, n)
        rep = g.random(n) < pr
        C.append(c); Rep.append(rep)
    C, Rep = np.concatenate(C), np.concatenate(Rep)
    a = auc(C[Rep], C[~Rep])
    ths = np.linspace(0.2, 0.55, 351)
    acc = [np.mean((C > t) == Rep) for t in ths]
    tbest = ths[int(np.argmax(acc))]
    print(f"area under the ROC curve for complexity predicting a report: {a:.3f}")
    print(f"best single threshold {tbest:.3f}: classifies {max(acc):.1%} of trials correctly")
    for name, (m, pr) in CONDS.items():
        c = g.normal(m, SD, n)
        print(f"  {name:24s}: above threshold {np.mean(c > tbest):5.1%}, experience reported {pr:.0%}")
    psy = g.normal(0.62, SD, n)
    print(f"psychedelic condition (mean 0.62): above threshold {np.mean(psy > tbest):.0%}, and above the waking "
          f"mean on {np.mean(psy > 0.50):.0%} of trials. A threshold rule cannot say whether that means "
          f"more experience, different experience or neither.")
    fig, ax = plt.subplots(figsize=(7, 4))
    for k, (name, (m, pr)) in enumerate(CONDS.items()):
        ax.scatter(m, pr, s=40)
        ax.annotate(name, (m, pr), fontsize=7, xytext=(3, 3), textcoords="offset points")
    ax.axvline(tbest, color="k", lw=0.6)
    ax.set(xlabel="mean complexity (invented values)", ylabel="share of trials with a report",
           title="One complexity threshold sorts the conditions")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 29/05 -v`:

```text
area under the ROC curve for complexity predicting a report: 0.922
best single threshold 0.351: classifies 88.2% of trials correctly
  waking                  : above threshold 100.0%, experience reported 100%
  REM sleep               : above threshold 98.5%, experience reported 85%
  NREM, dream reported    : above threshold 83.8%, experience reported 100%
  NREM, nothing reported  : above threshold 15.2%, experience reported 0%
  ketamine                : above threshold 96.0%, experience reported 80%
  propofol                : above threshold  1.3%, experience reported 5%
  xenon                   : above threshold  1.8%, experience reported 5%
psychedelic condition (mean 0.62): above threshold 100%, and above the waking mean on 99% of trials. A threshold rule cannot say whether that means more experience, different experience or neither.
```

![does complexity track reported experience across states?](../figures/29_altered_states/05_complexity_and_report.png)

*Limits:* Complexity values per condition are invented, matched to published findings in direction only.

</details>
