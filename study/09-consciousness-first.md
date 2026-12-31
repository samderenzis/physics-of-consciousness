## 9. Consciousness-first theories

**Status: Speculative.** These are metaphysical frameworks; the mathematical parts (Hoffman's agent kernels) are well defined, but no experiment yet distinguishes them from physicalism.

### Plain summary

These views turn the usual question around. Instead of asking how matter produces mind, they take consciousness as the basic thing and ask how the appearance of a physical world arises from it.

- **Hoffman's conscious realism and interface theory.** Evolution shapes perception for fitness, not truth, so spacetime and objects are a species-specific "user interface", not reality itself. Reality is a network of interacting conscious agents, each a loop of perceiving, deciding and acting (Hoffman & Prakash 2014; Hoffman, Singh & Prakash 2015).
- **Kastrup's analytic idealism.** There is one universal consciousness. Individual minds are dissociated parts of it, like the alters of a person with dissociative identity disorder; the body is what a dissociated mind looks like from outside (Kastrup 2018).
- **Cosmopsychism.** The universe as a whole is the basic subject, and smaller subjects are derived from it. This swaps panpsychism's combination problem (section 7) for a "decombination" problem (Shani 2015; Nagasawa & Wager 2016).
- **Russellian monism.** Physics captures only the structure of matter; its intrinsic nature may be experiential (Russell 1927; Eddington 1928). This is the common ground of panpsychism and idealism.
- **Wheeler's participatory universe.** "It from bit": physical things get their existence from the yes-or-no answers that observation elicits (Wheeler 1990). Wheeler did not say that only human minds count as observers.

### Core formula

Hoffman and Prakash define a conscious agent by three Markov kernels between experiences $X$, actions $G$ and a world $W$:

$$P: W\to X,\qquad D: X\to G,\qquad A: G\to W,\qquad E = D\ A\ P\quad(\text{experience-to-experience kernel})$$

- $P$ (perceive), $D$ (decide), $A$ (act): matrices whose rows are probability distributions.
- The order is $DAP$ and not $PDA$: with row-stochastic kernels acting on a row vector, a distribution over experiences passes through $D$ to actions, $A$ to the world and $P$ back to experiences. $PDA$ composes to a world-to-world kernel instead, and gives $\pi=(0.519,0.481)$ with $h=0.967$, which is not what the toy computes.
- The stationary vector $\pi$ of $E$ ($\pi E=\pi$) gives the long-run distribution of experiences; the entropy rate $h=-\sum_i\pi_i\sum_j E_{ij}\log_2E_{ij}$ gives how much new experience arrives per step.

In toy 9.1 the stationary distribution is (0.563, 0.437) and the entropy rate 0.956 bits per step, matched by simulating 20,000 loops. Two agents "join" by making each one's world the other's experience; the mutual information between them falls from 1.585 bits to 0 as noise is added (toy 9.2).

The fitness-beats-truth argument (Hoffman, Singh & Prakash 2015) compares a perceptual strategy that reports the true resource quantity with one tuned to payoff. When payoff is a non-monotonic function of the quantity, the payoff strategy wins: toy 9.3 gets average payoffs 0.530 versus 0.375 and drives the truth strategy below 1 % of the population in 27 generations. The toy is the worst case for truth: its two colours split exactly at the best quantity, so seeing "more" says nothing about payoff and the truth strategy does no better than a blind pick (0.375 is the average payoff).

### Extrapolated properties

- **[S]** Physical particles would be stable patterns in the dynamics of agent networks. Hoffman and Prakash conjecture that a kernel with period $d$ corresponds to a particle with momentum $h/d$; toy 9.4 shows only the mathematical part (eigenvalues near $e^{2\pi ik/d}$), not the physics.
- **[S]** Separate minds are dissociated regions of one mind; the number of minds changes as associations fade (toy 9.5: 4 minds when the between-community weight $b\le10^{-2}$, 1 mind when $b\ge1.8\times10^{-2}$).
- **[S]** Spacetime is emergent, which these authors link to the same idea in quantum gravity (section 12).

### Predictions and falsifiers

- **[S]** Interface theory predicts that no perceptual category matches the objective world, and that physics' basic objects will turn out to be derived. Hoffman and colleagues map the dynamics of conscious agents onto the decorated permutations that label the "amplituhedron" of particle physics, as a route to spacetime emerging from more basic structures (Hoffman, Prakash & Prentner 2023); no specific experiment yet.
- **[S]** Analytic idealism predicts no measurable departure from physics, so its support must come from parsimony and from facts about dissociation.
- **[S]** Any framework here would be in trouble if a fully physical theory derived experience, or if the mathematics of agent networks proved unable to reproduce quantum theory and relativity.

### Evidence for

- **Preprint.** **[S]** Barrett, Seth and colleagues, writing as critics of parts of IIT, argue that the panpsychism IIT implies (substrates of proto-consciousness everywhere) is philosophically defensible (2026, arXiv:2604.11482 [preprint]), which gives Russellian and cosmopsychist views a respectable neighbour in neuroscience.
- **Peer-reviewed.** **[E]** The evolutionary game results are mathematical and robust within their assumptions.
- **Peer-reviewed.** **[C]** Dissociative identity disorder shows that one brain can host apparently separate streams of experience (Strasburger & Waldvogel 2015, a case where visual cortex activity tracked which identity was present).

### Criticism

- Experiments and analyses that give observers no special role in quantum mechanics (Yu & Nikolić 2011, arXiv:1009.2404; local-friendliness tests on quantum computers, section 3) remove one traditional motivation for consciousness-first readings of physics, although they do not refute idealism, which predicts no difference.
- A 2026 preprint shows a learning agent given only quantum-probe data rebuilding the light-cone structure of spacetime in its memory (LeMaitre & Perche 2026, arXiv:2611.03596 [preprint]). This fits the interface idea that spacetime is a structure an agent constructs, but the agent and the field it probes are ordinary physics, so it equally supports a physicalist reading; it does not mention Hoffman.
- The fitness-beats-truth argument assumes that payoff is a non-monotonic function of the truth; where they are aligned, truth-tracking perception is favoured, and critics say science itself shows our perception is not wholly misleading.
- If physics is only an interface, it is unclear why it is so precise and so universal across species.
- Idealism must explain why the universal mind follows mathematical laws and why it dissociates.

### Further in

**What this section left out.** The sharpest recent mathematics of the family, and a mistake in it.

- **Preprint.** **[C]** Hoffman, Prakash and Chattopadhyay (2024 [preprint], read through a reading tool) define a smaller mind as one that watches a larger one: it takes a step only when the larger passes through its own few states. Minds then form an order under a rule much like logic. They conjecture that the smaller mind's rate of news is never above the larger's.
- **[E]** **The conjecture is false as stated.** Three states settle it. Let 1 and 2 always lead to 3, and let 3 toss a coin between 1 and 2. The whole gets half a bit a step, because every second step is certain. The part living in 1 and 2 only gets a full bit a step. Among 20,000 random chains the part beats the whole in 19 %. What holds instead is that the part's *share of the time* times its rate is never above the whole's rate (toy 84.5). The authors' own institute has since published the same correction, with another example (*Trace Logic and Theory of Computation*, section 6.6, a working paper).

**Strongest case.** It starts from the only thing nobody can doubt and doesn't have to conjure it from something else.

**Worst problem.** Eleven of the twelve recent results weighed in toy 85.5 say nothing about it. It gives up being wrong in order not to be wrong.

**One term further.** Toy 84.5 turns the corrected law into a statement about slivers. **[P]**

**Beside the author's picture.** The best fit of the eleven: eight of nine points. The ninth is the author's own. Here consciousness is *all* of the fundamental. For the author it is a small sliver of it. That one difference is enough that the author's picture should not be filed under this heading.

**A nearer neighbour.** Algom and colleagues (2026, *Neuroscience of Consciousness*, abstract read) revive Spinoza. There is one substance, and mind and matter are two of its sides. They tie it to brains poised at a tipping point. One thing beneath, with mind and matter as faces of it, is closer to the author than anything else found. It differs in that Spinoza's mind is a complete side, running all the way through, and not a sliver.

### Constraint ledger

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6, read as how experience appears: physics is the interface, not the reality behind it | none, provided agents do not change physical outcomes | The programme has to recover these constraints from its own agent dynamics, which it has not yet done in full. |

### In light of the others

**What only this view says.** Consciousness is fundamental and physics describes how it appears (Kastrup's idealism) or the interface it uses (Hoffman's conscious agents). The hard problem does not arise in it, as it does not in illusionism (section 27) for the opposite reason; the problem it gets instead is decombination: why one mind appears as many separate brains, and why each view comes from one place and one moment.

**What it shares.** IIT (section 2) treats experience as intrinsic, gives the boundary rule (exclusion) both this view and panpsychism need, and Barrett, Seth and colleagues, though critics of parts of IIT, argue that the panpsychism it implies is defensible. Panpsychism (section 7) shares Russellian monism; toy 9.5 is the panpsychist fusion toys (7.3 and 7.5) run in reverse. Section 6 agrees that perception is a model. Kastrup's dissociation strength plays the role of the coupling $\kappa$ of section 15. Telepathy becomes re-association inside one mind (section 13), and Hoffman's interface is mechanism M6 plus a selection step (section 18). Section 21 takes the same starting point to many universes. Section 23 gives decombination a geometric picture (one higher object meeting our space as separate slices), and section 24 treats the self as one observable face of a larger mind and asks what traces the rest would leave.

**Where it conflicts.** Section 7: decombination against combination. Section 19: the cosmic web exchanges signals far too rarely to be one mind, so a cosmic subject would need its unity from the fundamental level these views posit. Local-friendliness work and Yu and Nikolić remove one quantum motivation for it (section 3). It does not need the anomalies of sections 13 and 20; if they existed they would fit it more easily than physicalist views, and their absence does not refute it.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_conscious_agent.py`](../toys/09_consciousness_first/01_conscious_agent.py) | one conscious agent as three Markov kernels (Hoffman & Prakash 2014). |
| 2 | [`02_two_agents_join.py`](../toys/09_consciousness_first/02_two_agents_join.py) | two conscious agents as each other's world, and their join. |
| 3 | [`03_fitness_beats_truth.py`](../toys/09_consciousness_first/03_fitness_beats_truth.py) | "fitness beats truth" (Mark, Marion & Hoffman 2010; Hoffman et al. 2015). |
| 4 | [`04_markov_particle_spectrum.py`](../toys/09_consciousness_first/04_markov_particle_spectrum.py) | Hoffman & Prakash's formal "particles" from periodic agent dynamics. |
| 5 | [`05_dissociation_partition.py`](../toys/09_consciousness_first/05_dissociation_partition.py) | Kastrup's dissociation as graph partitioning. |

<details>
<summary><b>Level 1: <code>01_conscious_agent.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - one conscious agent as three Markov kernels (Hoffman & Prakash 2014).
Status: [Speculative] (labels as in the README's label table).

A conscious agent has experiences X, actions G and a world W, linked by
    perceive P: W -> X,   decide D: X -> G,   act A: G -> W,
each a Markov kernel (rows are probability distributions). Going once round
the loop gives a kernel on the world, K = A_after_D_after_P, and on the
agent's experiences, E = D A P. The toy builds a 2-state example, finds the
long-run experience distribution (stationary vector of E) and the entropy
rate of the experience stream, then checks both by direct simulation.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

P = np.array([[0.9, 0.1], [0.2, 0.8]])    # world state -> experience
D = np.array([[0.7, 0.3], [0.1, 0.9]])    # experience -> action
A = np.array([[0.8, 0.2], [0.3, 0.7]])    # action -> world state


def stationary(M):
    w, v = np.linalg.eig(M.T)
    s = np.real(v[:, np.argmin(np.abs(w - 1))])
    return s / s.sum()


def entropy_rate(M):
    pi = stationary(M)
    return -np.sum(pi[:, None] * M * np.log2(np.where(M > 0, M, 1)))


def main(quick=False):
    gen = rng(51)
    E = D @ A @ P                           # experience -> next experience
    pi = stationary(E)
    h = entropy_rate(E)
    chains = 2000 if quick else 20000
    x = np.zeros(chains, int)

    def step(M, state):
        return (gen.random(len(state)) > M[state, 0]).astype(int)

    for _ in range(50):                      # many independent agents, 50 cycles each
        x = step(P, step(A, step(D, x)))
    counts = np.bincount(x, minlength=2)
    steps = chains
    print("experience kernel E = D A P:\n", np.round(E, 3))
    print(f"stationary experience distribution: {np.round(pi, 3)}; simulated: {np.round(counts / steps, 3)}")
    print(f"entropy rate of the experience stream: {h:.3f} bits per cycle")
    fig, ax = plt.subplots(figsize=(5, 4))
    ax.bar([0, 1], pi, width=0.4, label="theory")
    ax.bar([0.4, 1.4], counts / steps, width=0.4, label="simulation")
    ax.set(xticks=[0.2, 1.2], xticklabels=["x1", "x2"], ylabel="long-run probability", title="One conscious agent")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 09/01 -v`:

```text
experience kernel E = D A P:
 [[0.655 0.345]
 [0.445 0.555]]
stationary experience distribution: [0.563 0.437]; simulated: [0.565 0.435]
entropy rate of the experience stream: 0.956 bits per cycle
```

![one conscious agent as three Markov kernels (Hoffman & Prakash 2014)](../figures/09_consciousness_first/01_conscious_agent.png)

*Limits:* Two-state example with chosen kernels.

</details>

<details>
<summary><b>Level 2: <code>02_two_agents_join.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - two conscious agents as each other's world, and their join.
Status: [Speculative] (labels as in the README's label table).

In Hoffman's network picture there is no separate physical world: agent 1's
actions are agent 2's perceptual input and vice versa. The pair forms a
Markov chain on X1 x X2. The toy sweeps how sharp the kernels are (noise e)
and reports the mutual information between one agent's experience and the
experience it causes in the other, and the entropy rate of the loop. Strongly coupled agents share
information and can be treated as one combined agent (a "join"), the
consciousness-first version of the combination problem.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def noisy_copy(e, d=3):
    return (1 - e) * np.eye(d) + e * np.ones((d, d)) / d


def stationary(M):
    w, v = np.linalg.eig(M.T)
    s = np.real(v[:, np.argmin(np.abs(w - 1))])
    return s / s.sum()


def kernels(e, d=3):
    shift = np.roll(np.eye(d), 1, axis=1)      # agent 1 acts to push agent 2 one step on
    K12 = noisy_copy(e, d) @ shift             # X1 -> X2: 1 decides and acts, 2 perceives
    K21 = noisy_copy(e, d)                     # X2 -> X1: 2 decides and acts, 1 perceives
    return K12, K21


def stats(e, d=3):
    K12, K21 = kernels(e, d)
    C = K12 @ K21                              # agent 1's experience, one full round
    pi1 = stationary(C)
    J = pi1[:, None] * K12                     # joint of (x1, the x2 it causes)
    p2 = J.sum(0)
    with np.errstate(divide="ignore", invalid="ignore"):
        mi = np.nansum(J * np.log2(J / np.outer(pi1, p2)))
    h = -np.sum(pi1[:, None] * C * np.log2(np.where(C > 0, C, 1)))
    return mi, abs(h)


def main(quick=False):
    es = np.linspace(0.0, 1.0, 6 if quick else 21)
    out = [stats(e) for e in es]
    for e, (mi, h) in zip(es, out):
        print(f"kernel noise e = {e:.2f}: I(X1; X2) = {mi:.3f} bits, entropy rate of agent 1's stream = {h:.3f} bits/round")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(es, [o[0] for o in out], "o-", label="I(X1; X2)")
    ax.plot(es, [o[1] for o in out], "s-", label="entropy rate of the loop")
    ax.set(xlabel="kernel noise e", ylabel="bits", title="Two agents as each other's world")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 09/02 -v`:

```text
kernel noise e = 0.00: I(X1; X2) = 1.585 bits, entropy rate of agent 1's stream = 0.000 bits/round
kernel noise e = 0.05: I(X1; X2) = 1.341 bits, entropy rate of agent 1's stream = 0.412 bits/round
kernel noise e = 0.10: I(X1; X2) = 1.165 bits, entropy rate of agent 1's stream = 0.675 bits/round
kernel noise e = 0.15: I(X1; X2) = 1.016 bits, entropy rate of agent 1's stream = 0.876 bits/round
kernel noise e = 0.20: I(X1; X2) = 0.885 bits, entropy rate of agent 1's stream = 1.035 bits/round
kernel noise e = 0.25: I(X1; X2) = 0.768 bits, entropy rate of agent 1's stream = 1.163 bits/round
kernel noise e = 0.30: I(X1; X2) = 0.663 bits, entropy rate of agent 1's stream = 1.265 bits/round
kernel noise e = 0.35: I(X1; X2) = 0.568 bits, entropy rate of agent 1's stream = 1.346 bits/round
kernel noise e = 0.40: I(X1; X2) = 0.482 bits, entropy rate of agent 1's stream = 1.411 bits/round
kernel noise e = 0.45: I(X1; X2) = 0.404 bits, entropy rate of agent 1's stream = 1.461 bits/round
kernel noise e = 0.50: I(X1; X2) = 0.333 bits, entropy rate of agent 1's stream = 1.500 bits/round
kernel noise e = 0.55: I(X1; X2) = 0.270 bits, entropy rate of agent 1's stream = 1.529 bits/round
kernel noise e = 0.60: I(X1; X2) = 0.214 bits, entropy rate of agent 1's stream = 1.550 bits/round
kernel noise e = 0.65: I(X1; X2) = 0.164 bits, entropy rate of agent 1's stream = 1.564 bits/round
kernel noise e = 0.70: I(X1; X2) = 0.122 bits, entropy rate of agent 1's stream = 1.574 bits/round
kernel noise e = 0.75: I(X1; X2) = 0.085 bits, entropy rate of agent 1's stream = 1.579 bits/round
kernel noise e = 0.80: I(X1; X2) = 0.055 bits, entropy rate of agent 1's stream = 1.583 bits/round
kernel noise e = 0.85: I(X1; X2) = 0.031 bits, entropy rate of agent 1's stream = 1.584 bits/round
kernel noise e = 0.90: I(X1; X2) = 0.014 bits, entropy rate of agent 1's stream = 1.585 bits/round
kernel noise e = 0.95: I(X1; X2) = 0.004 bits, entropy rate of agent 1's stream = 1.585 bits/round
kernel noise e = 1.00: I(X1; X2) = 0.000 bits, entropy rate of agent 1's stream = 1.585 bits/round
```

![two conscious agents as each other's world, and their join](../figures/09_consciousness_first/02_two_agents_join.png)

*Limits:* Two small agents; kernel sharpness is the only variable.

</details>

<details>
<summary><b>Level 3: <code>03_fitness_beats_truth.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - "fitness beats truth" (Mark, Marion & Hoffman 2010; Hoffman et al. 2015).
Status: [Contested] (labels as in the README's label table).

Resources have a quantity q in [0, 100]; their payoff is non-monotonic,
f(q) = exp(-(q - 50)^2 / (2 * 15^2)) (too little or too much is bad). Two
perceptual strategies see only two colours:
  * Truth: colour = "more" if q > 50 else "less" (it tracks the quantity);
  * Fitness: colour = "good" if f(q) > 0.5 else "bad" (it tracks payoff).
Each round an agent sees two resources and takes the one whose colour it
prefers (ties broken at random). Expected payoffs are estimated, then
replicator dynamics run. The fitness-tuned interface drives the truthful one
extinct. Hoffman reads this as evidence that perception is an interface, not
a window on reality; critics reply that it depends on the payoff chosen.
Here the truth strategy scores exactly what blind choice scores, because its
one colour boundary sits at the payoff's peak, so "more" tells it nothing
about payoff. That is built into the set-up and is the worst case for truth.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def f(q):
    return np.exp(-(q - 50)**2 / (2 * 15**2))


def payoff(strategy, gen, n):
    q = gen.uniform(0, 100, size=(n, 2))
    if strategy == "truth":
        colour = (q > 50).astype(int)          # truth agent prefers "more"
    else:
        colour = (f(q) > 0.5).astype(int)
    tie = colour[:, 0] == colour[:, 1]
    pick = np.where(tie, gen.integers(0, 2, size=n), np.argmax(colour, axis=1))
    return f(q[np.arange(n), pick]).mean()


def main(quick=False):
    gen = rng(53)
    n = 20000 if quick else 200000
    pt, pf = payoff("truth", gen, n), payoff("fitness", gen, n)
    print(f"mean payoff: truth interface {pt:.3f}, fitness interface {pf:.3f}")
    x, xs = 0.99, []                     # start with 99 % truth agents
    for _ in range(300):
        mean = x * pt + (1 - x) * pf
        x = x * pt / mean
        xs.append(x)
    gen_extinct = int(np.argmax(np.array(xs) < 0.01)) + 1      # xs[0] is generation 1
    print(f"replicator dynamics from 99 % truth: truth share falls below 1 % after {gen_extinct} generations")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(xs, label="truth")
    ax.plot(1 - np.array(xs), label="fitness")
    ax.set(xlabel="generation", ylabel="population share", title="Fitness beats truth")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 09/03 -v`:

```text
mean payoff: truth interface 0.375, fitness interface 0.530
replicator dynamics from 99 % truth: truth share falls below 1 % after 27 generations
```

!["fitness beats truth" (Mark, Marion & Hoffman 2010; Hoffman et al. 2015)](../figures/09_consciousness_first/03_fitness_beats_truth.png)

*Limits:* One payoff function and two colours, with the truth strategy's boundary at the payoff's peak, so it scores exactly what blind choice does: the worst case for truth, by construction. Does not test perception in real organisms.

</details>

<details>
<summary><b>Level 4: <code>04_markov_particle_spectrum.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - Hoffman & Prakash's formal "particles" from periodic agent dynamics.
Status: [Speculative] (labels as in the README's label table).

Hoffman & Prakash (2014) propose that a conscious agent whose kernel is
periodic with period d could be identified, formally, with a particle with
momentum p = h / d and energy E = h c / d. This toy shows only the
mathematical part: a Markov chain that cycles through d states (with a
small probability s of staying put) has eigenvalues lambda_k close to
exp(2 pi i k / d), so its slowest oscillation has "frequency" 1/d, and the
stay probability damps it, like a line width. Whether this maps onto real
particle physics is untested; the identification is the authors' conjecture.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def cycle(d, s):
    return s * np.eye(d) + (1 - s) * np.roll(np.eye(d), 1, axis=1)


def main(quick=False):
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    th = np.linspace(0, 2 * np.pi, 200)
    ax[0].plot(np.cos(th), np.sin(th), "k:", lw=0.8)
    for d in [3, 5, 8]:
        lam = np.linalg.eigvals(cycle(d, 0.1))
        ax[0].plot(lam.real, lam.imag, "o", label=f"d = {d}")
    ax[0].set(aspect="equal", title="Eigenvalues of periodic agent kernels (s = 0.1)")
    ax[0].legend()
    ds = np.arange(2, 13)
    freqs, damp = [], []
    for d in ds:
        lam = np.linalg.eigvals(cycle(d, 0.1))
        k = np.argmin(np.abs(np.angle(lam) - 2 * np.pi / d))
        freqs.append(np.angle(lam[k]) / (2 * np.pi))
        damp.append(-np.log(np.abs(lam[k])))
    for d, fr, dm in zip(ds, freqs, damp):
        print(f"period d = {d:2d}: slowest oscillation frequency {fr:.4f} (1/d = {1/d:.4f}), damping {dm:.4f}")
    ax[1].plot(1 / ds, freqs, "o-")
    ax[1].plot([0, 0.5], [0, 0.5], "k:", lw=0.8)
    ax[1].set(xlabel="1 / d", ylabel="frequency of slowest mode", title="'E ~ 1/d' is a property of the chain")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 09/04 -v`:

```text
period d =  2: slowest oscillation frequency 0.5000 (1/d = 0.5000), damping 0.2231
period d =  3: slowest oscillation frequency 0.3172 (1/d = 0.3333), damping 0.1574
period d =  4: slowest oscillation frequency 0.2324 (1/d = 0.2500), damping 0.0992
period d =  5: slowest oscillation frequency 0.1838 (1/d = 0.2000), damping 0.0664
period d =  6: slowest oscillation frequency 0.1522 (1/d = 0.1667), damping 0.0472
period d =  7: slowest oscillation frequency 0.1300 (1/d = 0.1429), damping 0.0351
period d =  8: slowest oscillation frequency 0.1134 (1/d = 0.1250), damping 0.0271
period d =  9: slowest oscillation frequency 0.1007 (1/d = 0.1111), damping 0.0215
period d = 10: slowest oscillation frequency 0.0905 (1/d = 0.1000), damping 0.0175
period d = 11: slowest oscillation frequency 0.0822 (1/d = 0.0909), damping 0.0145
period d = 12: slowest oscillation frequency 0.0753 (1/d = 0.0833), damping 0.0122
```

![Hoffman & Prakash's formal "particles" from periodic agent dynamics](../figures/09_consciousness_first/04_markov_particle_spectrum.png)

*Limits:* Formal analogy only; the periodic modes are not shown to match any particle data.

</details>

<details>
<summary><b>Level 5: <code>05_dissociation_partition.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - Kastrup's dissociation as graph partitioning.
Status: [Speculative] (labels as in the README's label table).

In analytic idealism (Kastrup 2018) individual minds are dissociated
"alters" of one universal consciousness, as in dissociative identity
disorder. Model the universal mind as one network of mental processes with
K communities. Associations inside a community have weight 1; between
communities they are scaled by b. Dissociation means b -> 0. The number of
separate minds is read from the graph Laplacian: each near-zero eigenvalue
marks a nearly disconnected component. The toy sweeps b and counts
components (eigenvalues below 5 % of the median), showing one mind
splitting into K as associations between communities fade. This models the
metaphor; it does not test idealism.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def graph(K, m, b, gen, p_in=0.4, p_out=0.4):
    n = K * m
    labels = np.repeat(np.arange(K), m)
    same = labels[:, None] == labels[None, :]
    prob = np.where(same, p_in, p_out)
    A = (gen.random((n, n)) < prob).astype(float)
    A = np.triu(A, 1)
    A = A + A.T
    return A * np.where(same, 1.0, b)


def n_minds(A):
    L = np.diag(A.sum(1)) - A
    ev = np.sort(np.linalg.eigvalsh(L))
    return int(np.sum(ev < 0.05 * np.median(ev))), ev


def main(quick=False):
    gen = rng(55)
    K, m = 4, 15 if quick else 25
    bs = np.logspace(-4, 0, 9 if quick else 17)
    counts = []
    for b in bs:
        c, ev = n_minds(graph(K, m, b, gen))
        counts.append(c)
        print(f"between-community strength b = {b:.1e}: {c} separate mind(s); smallest eigenvalues "
              + ", ".join(f"{abs(v) if abs(v) < 5e-4 else v:.3f}" for v in ev[:5]))
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.semilogx(bs, counts, "o-")
    ax.invert_xaxis()
    ax.set(xlabel="association between communities b (dissociation increases to the right)",
           ylabel="number of separate minds", yticks=range(K + 1), title="One mind dissociating into alters")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 09/05 -v`:

```text
between-community strength b = 1.0e-04: 4 separate mind(s); smallest eigenvalues 0.000, 0.004, 0.004, 0.004, 2.398
between-community strength b = 1.8e-04: 4 separate mind(s); smallest eigenvalues 0.000, 0.007, 0.007, 0.007, 4.210
between-community strength b = 3.2e-04: 4 separate mind(s); smallest eigenvalues 0.000, 0.012, 0.012, 0.013, 2.822
between-community strength b = 5.6e-04: 4 separate mind(s); smallest eigenvalues 0.000, 0.021, 0.022, 0.023, 3.619
between-community strength b = 1.0e-03: 4 separate mind(s); smallest eigenvalues 0.000, 0.039, 0.040, 0.042, 3.243
between-community strength b = 1.8e-03: 4 separate mind(s); smallest eigenvalues 0.000, 0.069, 0.071, 0.074, 3.979
between-community strength b = 3.2e-03: 4 separate mind(s); smallest eigenvalues 0.000, 0.124, 0.126, 0.131, 3.452
between-community strength b = 5.6e-03: 4 separate mind(s); smallest eigenvalues 0.000, 0.220, 0.223, 0.233, 3.415
between-community strength b = 1.0e-02: 4 separate mind(s); smallest eigenvalues 0.000, 0.391, 0.395, 0.429, 3.748
between-community strength b = 1.8e-02: 1 separate mind(s); smallest eigenvalues 0.000, 0.690, 0.694, 0.744, 2.991
between-community strength b = 3.2e-02: 1 separate mind(s); smallest eigenvalues 0.000, 1.224, 1.251, 1.319, 4.260
between-community strength b = 5.6e-02: 1 separate mind(s); smallest eigenvalues 0.000, 2.173, 2.256, 2.317, 5.211
between-community strength b = 1.0e-01: 1 separate mind(s); smallest eigenvalues 0.000, 3.768, 3.858, 3.981, 6.838
between-community strength b = 1.8e-01: 1 separate mind(s); smallest eigenvalues 0.000, 6.839, 6.915, 6.993, 7.272
between-community strength b = 3.2e-01: 1 separate mind(s); smallest eigenvalues 0.000, 11.089, 11.538, 11.692, 12.067
between-community strength b = 5.6e-01: 1 separate mind(s); smallest eigenvalues 0.000, 17.284, 17.909, 18.142, 18.238
between-community strength b = 1.0e+00: 1 separate mind(s); smallest eigenvalues 0.000, 25.257, 26.186, 27.406, 27.678
```

![Kastrup's dissociation as graph partitioning](../figures/09_consciousness_first/05_dissociation_partition.png)

*Limits:* Graph partitioning on a random graph; dissociation is a metaphor in the model, not a measurement.

</details>
