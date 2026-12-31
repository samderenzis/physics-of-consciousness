## 6. The free-energy principle and predictive processing

**Status: Established** as a mathematical framework for inference and learning; **Contested** as a theory of consciousness, which it does not claim to be on its own.

### Plain summary

Karl Friston's free-energy principle says that any system that keeps itself in a limited set of states (a living thing) must, in effect, minimise surprise about its sensory input. Since surprise cannot be computed directly, the system minimises an upper bound on it, the variational free energy, by improving its internal model (perception) and by changing the world to match its predictions (action) (Friston 2010). Predictive processing is the neural version: the brain is a hierarchy that predicts its inputs and passes up only the errors, weighted by their reliability ("precision"). Accounts of consciousness built on this (for example Clark 2013; Hohwy 2013; Seth 2021) say that what we experience is the brain's best prediction, especially predictions about the body.

### Core formula

$$F(q)=\sum_s q(s)\big[\ln q(s)-\ln p(o,s)\big]=\underbrace{-\ln p(o)}_{\text{surprise}}+D_{\mathrm{KL}}\big(q(s)\ \Vert\ p(s\mid o)\big)\ \ge -\ln p(o)$$

- $o$: observations; $s$: hidden states of the world; $q(s)$: the system's belief.
- $p(o,s)$: generative model; $p(s\mid o)$: exact posterior.

Because the KL term is never negative, $F$ is an upper bound on surprise and reaches it exactly when $q$ is the posterior (toy 6.1 checks this numerically: minimum $F=1.2208$ nats, equal to the surprise). For Gaussian beliefs, gradient descent on $F$ gives neural update rules driven by precision-weighted prediction errors (Bogacz 2017):

$$\dot\varphi=\frac{v_p-\varphi}{\Sigma_p}+\frac{u-g(\varphi)}{\Sigma_u}\ g'(\varphi)$$

- $\varphi$: current estimate; $v_p$, $\Sigma_p$: prior mean and variance; $u$: sensory sample; $\Sigma_u$: sensory variance; $g$: how hidden causes generate input.

With Bogacz's numbers ($v_p=3$, $\Sigma_p=1$, $u=2$, $\Sigma_u=1$, $g(v)=v^2$) both this rule and a network of explicit error units converge to the exact posterior mode 1.567 (toy 6.2).

### Extrapolated properties

- **[C]** Perception is controlled guessing: the percept is the prior and the senses combined in proportion to their precisions (toy 6.3; with sensory precision ten times the prior's, 91 % of the weight is on the senses).
- **[C]** Attention is the setting of precision; hallucination-like states arise when priors are too precise relative to the senses.
- **[C]** Action and perception are the same process (toy 6.4: an agent that acts keeps its body at 36.5 °C in a cold spell; one that only perceives ends at 30 °C believing it is 31.4 °C).
- **[C]** Hierarchies learn how volatile the world is, so surprise at a change point raises the learning rate (toy 6.5).

### Predictions and falsifiers

- **[C]** Neural responses should scale with precision-weighted prediction error (for example, mismatch responses that grow with surprise and shrink with expectation).
- **[C]** Disrupting precision (pharmacologically or in disorders such as psychosis) should change perception in the direction the model predicts.
- **[E]** As a principle it is not falsifiable on its own (Friston says so); specific process models built on it are.

### Evidence for

- **Replicated.** **[E]** Mismatch negativity and repetition suppression behave in ways that hierarchical predictive models capture; predictive coding has been proposed as the framework that unifies the adaptation and model-adjustment accounts of the mismatch negativity (Garrido et al. 2009).
- **Peer-reviewed.** **[E]** The hierarchical Gaussian filter gives a framework for learning under volatility driven by precision-weighted prediction errors (Mathys et al. 2011).

### Measured correlations

The principle's own quantities, prediction error and precision, are not measured directly. What
is measured is the mismatch negativity, the extra scalp response to a sound that breaks a
pattern, read here as a precision-weighted prediction error. The three results below are the
ones with numbers attached.

- **Peer-reviewed.** **[E]** Ketamine, which blocks the NMDA receptor, cut the mismatch
  negativity in 20 healthy volunteers: peak amplitude to a pitch change fell 27 % and to a
  duration change 21 %, against placebo in a single-blind crossover (Umbricht et al. 2000,
  according to PubMed). Falsifier: a drug that lowers the mismatch negativity without changing
  how much weight the senses get in a fitted perceptual model.
- **Peer-reviewed.** **[E]** The mismatch negativity is not usually affected by where attention is
  directed, which is why it is read as an automatic comparison rather than a report (Tiitinen
  et al. 1994, abstract read). Falsifier: a design in which the response tracks attention as
  closely as it tracks surprise.
- **Peer-reviewed.** **[E]** Two kinds of violation come apart. A local violation, one odd tone
  in a five-tone group, gives an early response in auditory cortex whether or not the listener
  attends. A global violation, an odd group in a sequence of groups, gives a late distributed
  response only when the listener attends and is aware of the pattern; among eight
  non-communicating patients only those judged conscious showed it (Bekinschtein et al. 2009,
  abstract read). Falsifier: a reliable global-violation response in a patient with no other
  sign of awareness.
- **Derived here.** **[C]** Mapping the drug effect onto the model's own parameter: in Bogacz's
  network the sensory error unit settles at 0.4570 with his numbers, and reproducing the 27 %
  drop needs the sensory variance $\Sigma_u$ multiplied by 3.71, the 21 % drop by 2.87 (toy
  6.2). That is a sensory precision 73 % below baseline, and it drags the estimate from 1.567
  to 1.799, toward the prior. Falsifier: a measured perceptual shift under ketamine in the
  opposite direction, away from the prior.

What this does and does not settle. The first two results are about a mechanism, not about
consciousness: an anaesthetised brain and an inattentive brain both produce a mismatch
negativity. Only the third touches awareness, and it does so by showing that the late,
distributed response needs it. That is the signature
[global workspace theory](05-global-workspace.md#5-global-neuronal-workspace-gnw) predicts as well, from ignition
rather than from precision, so the local-global result supports section 5 at least as strongly
as it supports this section. Nothing here separates the two, and the study does not claim it
does.

### Criticism

- Aguilera, Millidge, Tschantz & Buckley (2022, arXiv:2105.11203) worked through the principle's assumptions for simple linear stochastic systems and found that a Markov blanket, the boundary that lets internal states be read as inferring external ones, exists only in a narrow range of parameters, and that a key step equating average dynamics with the dynamics of the average fails in general. In a reply, Heins & Da Costa (2022, arXiv:2205.10190) accepted that blankets are not guaranteed by sparse coupling alone and derived exact conditions under which sparse coupling does or does not give a blanket, for Gaussian steady states of linear and non-linear systems; whether realistic models meet those conditions is left open (abstract read). The disagreement is about how general the principle is, not about its use as a modelling tool.
- The principle is so general that almost any adaptive behaviour can be described in its terms; critics say this makes it a modelling language rather than a theory.
- It explains what the brain computes but not why that computation is experienced; for consciousness it must be combined with a further claim (for example, that experience is the content of the top-level model of the self).

### Further in

**What this section left out.** That a principle for all living things needs an extra claim before it speaks of consciousness, and that such a claim now exists in testable form.

**Newer results.**
- **Peer-reviewed.** **[C]** Whyte and colleagues (2026, *Physics of Life Reviews* 56, 4; preprint arXiv:2410.06633, read through a reading tool) set out a minimal theory. A content is conscious when the brain's best guess about it is precise enough, slow enough and settled enough to steer what the creature does next. It lists what would refute it: experience of something the brain's guess never settled on, or a settled, steering guess with no experience. Two groups of commentators object, among other things, that it explains reach and not feel.
- **Peer-reviewed.** **[E]** This theory and integrated information can't be one theory. Networks can be built that predict their next step identically, and so have the same expected free energy, while some are integrated and others score zero (Tanabe 2026, abstract read).
- In the made-up mind of section 85 this theory gives the same verdict as the workspace in all twelve states. That may be the toy's crudeness. It may also be that the two are one theory in two vocabularies, and nobody has named the experiment that separates them. **[P]**

**Strongest case.** It joins perceiving, acting, learning and staying alive in one line of mathematics.

**Worst problem.** A line that fits everything alive picks out nothing as conscious. Everything specific comes from the added claim.

**One term further.** Toy 83.2 asks which surprise can never be predicted away. **[P]**

**Beside the author's picture.** It clashes on two points as a theory of consciousness and on none as a theory of awareness. Its nested levels fit the author's thought that the fundamental may have levels of its own.

### Constraint ledger

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6. Free-energy minimisation runs on a real thermodynamic budget, consistent with F3. | none | None. The mathematics is established; its claim to explain consciousness is the contested part. |

### In light of the others

**What only this view says.** Anything with a Markov blanket behaves as if it minimised free energy, so the line between self and world is a statistical boundary. It is the only view that treats perception, action and attention as one process, and the only one that applies the same bound to a boundary at any scale.

**What it shares.** With section 5, attention as selection (here, precision). With section 18, priors and precision drive mechanism M6 (rendering on the receiver's side). With section 16 and section 19 (parallel 5), the blanket meets the horizon and the holographic screen. With section 20, expectation (a prior) is the ordinary explanation of presentiment. With section 9, perception is a model and not a copy.

**Where it conflicts.** Section 5: no threshold. Section 2: function is not enough for IIT. Section 9: Hoffman says fitness beats truth, while free energy rewards models that track hidden causes. Section 19: the cosmic horizon lets nothing in, so it has no sensory states and is not a blanket in this sense.

**Added in version 1.10.0.** Section 56 puts a price on felt time, which gives a moment a best length. Section 55 has trances in which the guess "I am doing this" fails and awareness stays. Section 59 disagrees at the root if this is a theory of consciousness. Read as a theory of awareness alone, the two can stand together.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_discrete_free_energy.py`](../toys/06_free_energy/01_discrete_free_energy.py) | variational free energy on a three-state world. |
| 2 | [`02_bogacz_perception.py`](../toys/06_free_energy/02_bogacz_perception.py) | perception as gradient descent on free energy (Bogacz 2017 example). |
| 3 | [`03_precision_weighting.py`](../toys/06_free_energy/03_precision_weighting.py) | precision weighting: how much a percept follows the senses. |
| 4 | [`04_active_inference_thermostat.py`](../toys/06_free_energy/04_active_inference_thermostat.py) | active inference: acting to make observations match a prior. |
| 5 | [`05_hierarchical_predictive_coding.py`](../toys/06_free_energy/05_hierarchical_predictive_coding.py) | two-level predictive coding tracking a world that changes. |

<details>
<summary><b>Level 1: <code>01_discrete_free_energy.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - variational free energy on a three-state world.
Status: [Established] (labels as in the README's label table).

Hidden state s in {rain, cloud, sun}; observation o = "wet grass". For any
belief q(s), F(q) = sum_s q(s) [ln q(s) - ln p(o, s)]. The toy checks the two
facts the free-energy principle rests on:
  * F(q) >= -ln p(o) (surprise) for every q, and
  * the minimum is reached exactly at the Bayesian posterior q = p(s | o).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

PRIOR = np.array([0.2, 0.3, 0.5])        # rain, cloud, sun
LIK = np.array([0.9, 0.3, 0.05])         # p(wet | s)


def F(q):
    joint = PRIOR * LIK
    q = np.clip(q, 1e-12, 1)
    return np.sum(q * (np.log(q) - np.log(joint)))


def main(quick=False):
    gen = rng(21)
    surprise = -np.log(np.sum(PRIOR * LIK))
    post = PRIOR * LIK / np.sum(PRIOR * LIK)
    qs = gen.dirichlet(np.ones(3), size=2000 if quick else 20000)
    Fs = np.array([F(q) for q in qs])
    print(f"surprise -ln p(o)        = {surprise:.4f}")
    print(f"min F over random beliefs = {Fs.min():.4f}  (never below surprise: {bool(Fs.min() >= surprise - 1e-12)})")
    print(f"F at exact posterior      = {F(post):.4f}")
    print("posterior p(s|o)          = " + ", ".join(f"{v:.3f}" for v in post))
    dist = np.linalg.norm(qs - post, axis=1)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(dist, Fs, ".", ms=1, alpha=0.4)
    ax.axhline(surprise, color="r", label="surprise  -ln p(o)")
    ax.set(xlabel="distance of q from the posterior", ylabel="free energy F(q)", title="F is an upper bound on surprise")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 06/01 -v`:

```text
surprise -ln p(o)        = 1.2208
min F over random beliefs = 1.2208  (never below surprise: True)
F at exact posterior      = 1.2208
posterior p(s|o)          = 0.610, 0.305, 0.085
```

![variational free energy on a three-state world](../figures/06_free_energy/01_discrete_free_energy.png)

*Limits:* Three discrete states with a chosen prior and likelihood.

</details>

<details>
<summary><b>Level 2: <code>02_bogacz_perception.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - perception as gradient descent on free energy (Bogacz 2017 example).
Status: [Established] (labels as in the README's label table).

An animal infers the size v of a food item from light intensity u.
Generative model: prior v ~ N(v_p, S_p), likelihood u ~ N(g(v), S_u), g(v) = v^2.
With v_p = 3, S_p = 1, u = 2, S_u = 1 (Bogacz's numbers), the toy:
  * computes the exact posterior on a grid (its mode),
  * runs the neural update dphi/dt = (v_p - phi)/S_p + (u - g(phi)) g'(phi)/S_u,
    whose fixed point is that mode, and
  * runs the prediction-error network version with eps_p and eps_u nodes.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

VP, SP, U, SU = 3.0, 1.0, 2.0, 1.0


def g(v):
    return v**2


def dg(v):
    return 2 * v


# measured reductions in mismatch negativity under ketamine (Umbricht et al. 2000)
MMN_DROPS = {"MMN to pitch": 0.27, "MMN to duration": 0.21}


def settle(su_factor, steps=4000, dt=0.01):
    """Steady state of the error network with the sensory variance scaled."""
    su = SU * su_factor
    phi, ep, eu = VP, 0.0, 0.0
    for _ in range(steps):
        phi += dt * (-ep + eu * dg(phi))
        ep += dt * (phi - VP - SP * ep)
        eu += dt * (U - g(phi) - su * eu)
    return phi, eu


def factor_for_drop(drop, lo=1.0, hi=1e4):
    """Sensory-variance factor that cuts the sensory error unit by `drop`."""
    base = abs(settle(1.0)[1])
    target = base * (1.0 - drop)
    for _ in range(80):
        mid = np.sqrt(lo * hi)
        if abs(settle(mid)[1]) > target:
            lo = mid
        else:
            hi = mid
    return np.sqrt(lo * hi)


def precision_block():
    base_phi, base_eu = settle(1.0)
    print()
    print("what a measured drop in prediction error costs the model's precision")
    print("  baseline: estimate %.3f, sensory error unit %.4f" % (base_phi, abs(base_eu)))
    for name, drop in MMN_DROPS.items():
        k = factor_for_drop(drop)
        phi, eu = settle(k)
        print("  %-16s measured drop %4.0f %% -> sensory variance x%.2f, "
              "estimate moves %.3f -> %.3f"
              % (name, drop * 100, k, base_phi, phi))
        assert abs(abs(eu) / abs(base_eu) - (1.0 - drop)) < 0.02, \
            "the solved factor must reproduce the measured drop"
    k27 = factor_for_drop(0.27)
    k21 = factor_for_drop(0.21)
    assert k27 > k21 > 1.0, "a larger drop needs a larger variance"
    print("  so in this model the larger drop is equivalent to a sensory precision")
    print("  %.0f %% lower than baseline, and the estimate slides toward the prior."
          % ((1.0 - 1.0 / k27) * 100))


def main(quick=False):
    v = np.linspace(0.01, 5, 5000)
    logpost = -(v - VP)**2 / (2 * SP) - (U - g(v))**2 / (2 * SU)
    post = np.exp(logpost - logpost.max())
    post /= np.trapezoid(post, v)
    mode = v[np.argmax(post)]
    dt, T = 0.01, 10.0
    phi, path = VP, []
    for _ in range(int(T / dt)):
        phi += dt * ((VP - phi) / SP + (U - g(phi)) * dg(phi) / SU)
        path.append(phi)
    # prediction-error network (Bogacz section 2.3)
    phi2, ep, eu, path2 = VP, 0.0, 0.0, []
    for _ in range(int(T / dt)):
        phi2 += dt * (-ep + eu * dg(phi2))
        ep += dt * (phi2 - VP - SP * ep)
        eu += dt * (U - g(phi2) - SU * eu)
        path2.append(phi2)
    print(f"posterior mode (grid)              = {mode:.3f}")
    print(f"gradient-descent estimate          = {path[-1]:.3f}")
    print(f"prediction-error network estimate  = {path2[-1]:.3f}")
    precision_block()
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(v, post)
    ax[0].axvline(mode, color="k", ls=":")
    ax[0].set(xlabel="food size v", ylabel="p(v | u)", title="Exact posterior")
    t = np.arange(len(path)) * dt
    ax[1].plot(t, path, label="gradient on F")
    ax[1].plot(t, path2, "--", label="prediction-error nodes")
    ax[1].axhline(mode, color="k", ls=":")
    ax[1].set(xlabel="time", ylabel="estimate phi", title="Neural inference converges to the mode")
    ax[1].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 06/02 -v`:

```text
posterior mode (grid)              = 1.567
gradient-descent estimate          = 1.567
prediction-error network estimate  = 1.567

what a measured drop in prediction error costs the model's precision
  baseline: estimate 1.567, sensory error unit 0.4570
  MMN to pitch     measured drop   27 % -> sensory variance x3.71, estimate moves 1.567 -> 1.799
  MMN to duration  measured drop   21 % -> sensory variance x2.87, estimate moves 1.567 -> 1.742
  so in this model the larger drop is equivalent to a sensory precision
  73 % lower than baseline, and the estimate slides toward the prior.
```

![perception as gradient descent on free energy (Bogacz 2017 example)](../figures/06_free_energy/02_bogacz_perception.png)

*Limits:* One-dimensional Gaussian example; parameters from Bogacz's tutorial. The drug mapping identifies the mismatch negativity's peak amplitude with this network's sensory error unit, which is a reading of the measurement, not a measurement: ketamine is not known to act only on sensory variance, and a single scalp response is the sum of many such units. The solved factors reproduce the reported percentages by construction; their value is the size of the precision change implied, not a test of it.

</details>

<details>
<summary><b>Level 3: <code>03_precision_weighting.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - precision weighting: how much a percept follows the senses.
Status: [Contested] (labels as in the README's label table).

Linear-Gaussian case: prior mu_p with precision pi_p, sensory sample u with
precision pi_u. Free-energy minimisation gives the percept
    mu = (pi_p mu_p + pi_u u) / (pi_p + pi_u),
so the sensory weight is pi_u / (pi_p + pi_u). The toy sweeps the ratio
pi_u / pi_p and also simulates the noisy-gradient version to show the same
result. In predictive-processing accounts, attention is the setting of pi_u,
and altered precision has been proposed for hallucination-like states
(strong priors, weak sensory precision).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def descend(mu_p, pi_p, u, pi_u, steps=2000, dt=0.01):
    mu = mu_p
    for _ in range(steps):
        mu += dt * (pi_p * (mu_p - mu) + pi_u * (u - mu))
    return mu


def main(quick=False):
    gen = rng(22)
    mu_p, u = 0.0, 1.0
    ratios = np.logspace(-2, 2, 9 if quick else 25)
    w_exact = ratios / (1 + ratios)
    w_sim = np.array([descend(mu_p, 1.0, u, r, steps=4000) for r in ratios])
    for r, a, b in zip(ratios[::2], w_exact[::2], w_sim[::2]):
        print(f"pi_u/pi_p = {r:8.3f}: sensory weight exact {a:.3f}, descent {b:.3f}")
    # perceived value of a noisy stimulus under weak vs strong sensory precision
    true = 1.0
    samples = true + gen.normal(0, 0.5, size=500 if quick else 5000)
    for r, label in [(0.1, "weak sensory precision (prior dominates)"), (10.0, "strong sensory precision")]:
        perc = (0 * 1.0 + r * samples) / (1.0 + r)
        print(f"{label:42s}: mean percept {perc.mean():.2f}, spread {perc.std():.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.semilogx(ratios, w_exact, label="exact")
    ax.semilogx(ratios, w_sim, "o", label="gradient descent on F")
    ax.set(xlabel="sensory / prior precision", ylabel="weight on the senses", title="Precision weighting")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 06/03 -v`:

```text
pi_u/pi_p =    0.010: sensory weight exact 0.010, descent 0.010
pi_u/pi_p =    0.022: sensory weight exact 0.021, descent 0.021
pi_u/pi_p =    0.046: sensory weight exact 0.044, descent 0.044
pi_u/pi_p =    0.100: sensory weight exact 0.091, descent 0.091
pi_u/pi_p =    0.215: sensory weight exact 0.177, descent 0.177
pi_u/pi_p =    0.464: sensory weight exact 0.317, descent 0.317
pi_u/pi_p =    1.000: sensory weight exact 0.500, descent 0.500
pi_u/pi_p =    2.154: sensory weight exact 0.683, descent 0.683
pi_u/pi_p =    4.642: sensory weight exact 0.823, descent 0.823
pi_u/pi_p =   10.000: sensory weight exact 0.909, descent 0.909
pi_u/pi_p =   21.544: sensory weight exact 0.956, descent 0.956
pi_u/pi_p =   46.416: sensory weight exact 0.979, descent 0.979
pi_u/pi_p =  100.000: sensory weight exact 0.990, descent 0.990
weak sensory precision (prior dominates)  : mean percept 0.09, spread 0.05
strong sensory precision                  : mean percept 0.91, spread 0.45
```

![precision weighting: how much a percept follows the senses](../figures/06_free_energy/03_precision_weighting.png)

*Limits:* Gaussian cues with fixed precisions; no learning of precision.

</details>

<details>
<summary><b>Level 4: <code>04_active_inference_thermostat.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - active inference: acting to make observations match a prior.
Status: [Contested] (labels as in the README's label table).

An agent believes ("prefers") that its temperature is 37 C. It senses the
temperature with noise and can act by changing heat output a. It updates
its belief mu by descending free energy and chooses actions that descend
the same quantity, da/dt = -dF/da = -pi_u (o - mu) do/da. The environment
drifts colder (a cold spell at t = 40). A purely perceiving agent ends up
believing it is cold; the acting agent keeps the world near 37 C.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def run(act, gen, T=100.0, dt=0.01):
    pref, pi_p, pi_u = 37.0, 1.0, 4.0
    temp, mu, a = 37.0, 37.0, 0.0
    ts, temps, mus = [], [], []
    for k in range(int(T / dt)):
        t = k * dt
        ambient = 30.0 if t > 40 else 36.0
        temp += dt * (0.5 * (ambient - temp) + a)
        o = temp + gen.normal(0, 0.3)
        mu += dt * 5 * (pi_p * (pref - mu) + pi_u * (o - mu))
        if act:
            a += dt * 2.0 * (-pi_u * (o - mu) - 0.2 * a + 0.5 * (pref - mu))
        ts.append(t)
        temps.append(temp)
        mus.append(mu)
    return np.array(ts), np.array(temps), np.array(mus)


def main(quick=False):
    gen = rng(23)
    T = 60.0 if quick else 100.0
    fig, ax = plt.subplots(figsize=(7, 4))
    for act, ls in [(False, "--"), (True, "-")]:
        t, temp, mu = run(act, gen, T=T)
        lab = "acting agent" if act else "perceiving only"
        print(f"{lab:16s}: final temperature {temp[-1]:.2f} C, final belief {mu[-1]:.2f} C")
        ax.plot(t, temp, ls, label=f"{lab}: true temperature")
        ax.plot(t, mu, ls, alpha=0.6, label=f"{lab}: belief")
    ax.axvline(40, color="k", lw=0.8)
    ax.set(xlabel="time", ylabel="temperature (C)", title="Active inference keeps the preferred state")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 06/04 -v`:

```text
perceiving only : final temperature 30.00 C, final belief 31.37 C
acting agent    : final temperature 36.47 C, final belief 36.61 C
```

![active inference: acting to make observations match a prior](../figures/06_free_energy/04_active_inference_thermostat.png)

*Limits:* One-dimensional thermostat with a fixed generative model and a single preferred temperature.

</details>

<details>
<summary><b>Level 5: <code>05_hierarchical_predictive_coding.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - two-level predictive coding tracking a world that changes.
Status: [Contested] (labels as in the README's label table).

Level 1 estimates a hidden signal x_t from noisy samples; level 2 estimates
the volatility (how fast x drifts), which sets level 1's learning rate.
This is a minimal hierarchical Gaussian filter in the spirit of Mathys et
al. 2011: a jump in the world raises prediction errors, level 2 raises its
volatility estimate, level 1 learns faster, and both relax once the world
is stable. Prediction-error size is printed before and after change points.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(24)
    n = 400 if quick else 1200
    x = np.zeros(n)
    jumps = np.arange(n // 4, n, n // 4)
    for k in range(1, n):
        x[k] = x[k - 1] + (3.0 * gen.choice([-1, 1]) if k in jumps else 0.0)
    obs = x + gen.normal(0, 0.5, size=n)
    mu1, s1, mu2 = 0.0, 1.0, np.log(0.01)
    noise_var, kappa = 0.25, 0.5
    m1, m2, pe = [], [], []
    for o in obs:
        s1_pred = s1 + np.exp(mu2)            # predicted variance includes volatility
        k_gain = s1_pred / (s1_pred + noise_var)
        delta = o - mu1
        mu1 += k_gain * delta
        s1 = (1 - k_gain) * s1_pred
        vol_pe = (delta**2) / (s1_pred + noise_var) - 1    # volatility prediction error
        mu2 += kappa * 0.1 * vol_pe
        mu2 = np.clip(mu2, np.log(1e-4), np.log(10))
        m1.append(mu1)
        m2.append(mu2)
        pe.append(abs(delta))
    pe = np.array(pe)
    for j in jumps:
        print(f"change at t={j:4d}: |PE| before {pe[j-20:j].mean():.2f}, just after {pe[j:j+5].mean():.2f}, "
              f"volatility estimate rises to {np.exp(max(m2[j:j+20])):.3f}")
    fig, ax = plt.subplots(2, 1, figsize=(8, 5), sharex=True)
    ax[0].plot(obs, ".", ms=2, alpha=0.4, label="observations")
    ax[0].plot(x, "k", label="true signal")
    ax[0].plot(m1, "r", label="level-1 estimate")
    ax[0].legend(fontsize=8)
    ax[1].plot(np.exp(m2))
    ax[1].set(xlabel="time step", ylabel="volatility estimate")
    ax[0].set(title="Hierarchical predictive coding")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 06/05 -v`:

```text
change at t= 300: |PE| before 0.35, just after 2.16, volatility estimate rises to 0.219
change at t= 600: |PE| before 0.41, just after 1.71, volatility estimate rises to 0.145
change at t= 900: |PE| before 0.45, just after 1.60, volatility estimate rises to 0.184
```

![two-level predictive coding tracking a world that changes](../figures/06_free_energy/05_hierarchical_predictive_coding.png)

*Limits:* Minimal two-level Gaussian filter on one signal; parameters chosen, not fitted.

</details>
