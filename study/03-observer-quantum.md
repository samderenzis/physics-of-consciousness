## 3. Observer-based quantum mechanics

**Status: Speculative.** These are interpretations of quantum mechanics plus, in a few cases, proposals that consciousness causes collapse. Standard quantum predictions are not in question; what they mean is.

### Plain summary

Quantum mechanics predicts the probabilities of measurement outcomes with extraordinary accuracy, but it does not say what a measurement is. John von Neumann (1932) showed that the boundary between the measured system and the "observer" can be moved anywhere along the chain of apparatus, nerves and brain without changing the predictions. London and Bauer (1939) and later Eugene Wigner (1961) suggested the chain ends in the observer's consciousness, which causes collapse. Modern relatives include QBism, where the quantum state is an agent's degree of belief and the Born rule is a rule of rational betting (Fuchs, Mermin & Schack 2014), and collapse models in which the collapse rate depends on a measure of consciousness (Chalmers & McQueen 2021).

### Core formula

The Born rule gives outcome probabilities, and QBism rewrites it as a constraint linking an agent's expectations for an actual measurement $D$ to those for a reference measurement $H$ (a symmetric informationally complete measurement in dimension $d$):

$$P(D_j)=\sum_{i=1}^{d^2}\Big[(d+1)\,P(H_i)-\frac{1}{d}\Big]\,P(D_j\mid H_i)$$

The consciousness-weighted collapse model used in toy 3.5 adds dephasing in the basis of "conscious states":

$$\frac{d\rho}{dt}=-\frac{i}{\hbar}[H,\rho]+\gamma\,(\sigma_z\rho\,\sigma_z-\rho),\qquad \gamma=\lambda\,(\Delta\Phi)^2$$

- $P(H_i)$, $P(D_j\mid H_i)$: the agent's probabilities for the reference outcomes and for $D$ given each.
- $\rho$, $H$: density matrix and Hamiltonian; $\sigma_z$: the operator that distinguishes the two conscious states.
- $\gamma$: collapse rate, in s$^{-1}$; $\Delta\Phi$: difference in integrated information between the branches, in bits; $\lambda$: free parameter, in s$^{-1}$ bit$^{-2}$. The bit is a convention here rather than a physical dimension, in the way a second is: it is carried in the notation so that the units of $\lambda$ record which measure of integrated information was used. Normalising $\Delta\Phi$ against a stated reference would make $\lambda$ a plain rate, at the cost of a second free scale, so it is not done here.

For strong collapse ($\gamma\gg\Omega$) the transitions between conscious states slow down (quantum Zeno effect). The coherence decays at $2\gamma$, so each transition occurs at rate $W=\Omega^2/4\gamma$ in the rate equation $\dot p=W(1-2p)$, and the population difference decays at $2W=\Omega^2/2\gamma$. Toy 3.5 measures it: with $\gamma=16$ the system first reaches 25 % occupation at $t=22.2$, against the analytic $\ln2/2W=2\gamma\ln2/\Omega^2=22.2$. The estimate fails when $\gamma$ is not large ($\gamma=0.25$ would give 0.35 against a simulated 1.16), so the toy prints it only for $\gamma\ge2\Omega$.

### Extrapolated properties

- **[S]** Unobserved systems would stay in superposition until a conscious system interacts with them, so physics before the first observers would be indeterminate.
- **[S]** If collapse rate grows with $\Delta\Phi$, brains would collapse their own superpositions almost instantly, freezing transitions between experiences through the Zeno effect (toys 3.4-3.5). Chalmers and McQueen note that this makes the simplest versions of their model fail.
- **[S]** In QBism there is no observer-independent quantum state; every state belongs to an agent. Consciousness is presupposed rather than explained.

### What it shares with the telepathy sections [S]

This section and section 22 both touch the same measured constraint: how far the probabilities of quantum outcomes may depart from the Born rule. The three-slit experiment bounds the normalised three-path term below a hundredth of the two-path term (Sinha et al. 2010; $\kappa=0.0034\pm0.0038$ on the attenuated-laser run, read in full for this study). Until v1.8.2 this subsection read that one number as constraining both areas at once, concluded that an observer-collapse mechanism could not be the carrier for the telepathy sections, and offered a tighter multi-path measurement as the joint falsifier. None of that follows. The Sorkin parameter bounds one specific kind of departure, multi-path interference, and is an approximate measure of Born-rule violation rather than a general one, so it does not bound a mind biasing which outcome occurs: a bias that produced no extra interference would leave $\kappa$ untouched. What the two sections share is a suggestive overlap and not a joint limit. A joint falsifier would need an experiment that bounds outcome bias itself, and neither section cites one. Section 20 has the nearest thing, the experiments that asked random devices to lean, and they found no such bias.

### Predictions and falsifiers

- **[S]** Consciousness-caused collapse predicts that an interference pattern recorded by an apparatus but never looked at by anyone would differ from one looked at. All such tests so far find the standard predictions; most versions of the idea predict no difference at all, which makes them hard to falsify.
- **[S]** Collapse models with a $\Phi$-dependent rate predict extra noise in systems with high $\Phi$ and can in principle be bounded by the same experiments that bound other collapse models (section 1).
- **[E]** Wigner's-friend scenarios test whether "observed events" are absolute. Bong et al. (2020) showed that three assumptions (no superdeterminism, locality and absoluteness of observed events) jointly imply inequalities that quantum mechanics violates, and observed violations in a small photonic experiment.

### Evidence for

- **Textbook.** **[E]** The predictions all these views share with standard quantum mechanics are among the best tested in science, but that evidence does not favour any interpretation.
- **Replicated.** **[E]** The quantum Zeno effect is real and observed in trapped ions (Itano et al. 1990).
- **Peer-reviewed.** **[C]** Local-friendliness violations, which rule out combining absolute observed events with local agency, have now been shown with "friends" that are increasingly observer-like circuits on quantum computers: from a branch factor of 0 to 16 (Zeng, Labib & Russo 2025, arXiv:2409.15302), and with agents that store outcomes, act on them and bet on future results using the Born rule, on an IBM processor (Laux & Cavalcanti 2026, arXiv:2609.12527 [preprint]). These keep quantum mechanics intact; they push the question of what counts as an observer toward systems that could one day be tested.
- **Argument.** **[S]** Chalmers & McQueen (2021, arXiv:2105.02314) combine IIT with continuous spontaneous localisation; they accept that simple versions are falsified by the Zeno effect (toy 3.5) and argue more complex versions could be tested on quantum computers.

### Criticism

- Decoherence (section 8) explains why we never see macroscopic superpositions without invoking consciousness.
- If consciousness collapses wavefunctions, the theory has to say what counts as conscious, which brings back the problems of sections 2 and 7.
- QBism is internally consistent but changes the question: it says how agents should bet, not why there are agents.
- McQueen, Durham & Müller (2026, *Entropy* 28, 394; preprint arXiv:2309.13826, 2023) prove that a single Lindblad collapse operator cannot make collapse rates track the differences between conscious states; a two-node "Schrödinger's dyad" already needs 27 operators (99 for its quantum version), and the count explodes with size. This makes IIT-based collapse (toy 3.5's $\gamma=\lambda\Delta\Phi^2$ is the single-operator simplification) far harder to state and to separate from ordinary decoherence.
- Yu & Nikolić (2011, arXiv:1009.2404) argue that existing which-path experiments already show interference is lost when path information exists but is never consciously registered, so conscious registration is not needed for collapse.

### Further in

**What this section left out.** Two things. The first is that the idea *was* tested directly, by asking whether one person can tell that another has already looked.

- **Peer-reviewed.** **[C]** In 1977 a second observer guessed exactly at chance whether a first had seen each click of a radioactive source (Hall, Kim, McElroy & Shimony 1977, *Foundations of Physics*, not opened; described by Bierman).
- **Preprint.** **[C]** Bierman (2003, arXiv:physics/0312115 [preprint], read through a reading tool) said the delay had been too short. The new version used one second and recorded brain waves instead of guesses. In 30 people it gave a small early difference, about 1 in 50 by chance, with the most important control still to come. No independent repeat was found in this search.

The second is a consequence. Every idea here that lets noticing change the odds, however gently, is also a telephone faster than light. Take two linked particles far apart. If an outcome somebody will notice comes up a little more often than its odds, then choosing what to notice here shifts the counts there. No version escapes by being small: it only gets slower (toy 84.2).

**Newer results.** No new experiment of 2026 beyond those in this section was found.

**Strongest case.** Nobody has a settled account of what a measurement is, and tests with ever better stand-ins for an observer keep showing that "everyone's facts are simply facts" can't be held together with two other plain assumptions.

**Worst problem.** It must choose. Either noticing changes nothing, and the idea can't be tested, or it changes something, and messages outrun light.

**One term further.** Toy 84.2 gives outcomes a pull toward being noticed and sizes the search. **[P]**

**Beside the author's picture.** It fits on two points and clashes on none. If consciousness is a small sliver of something vast, though, it is hard to see why the vast part should wait on the sliver to become definite. The two pictures pull against each other there.

### Constraint ledger

Against the [physics held fixed](../README.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for the interpretations (von Neumann's movable cut, QBism, relational views) | F5, only in consciousness-dependent collapse models (Chalmers & McQueen 2021): a collapse rate set by a measure of consciousness predicts departures from unitary evolution in brain-like systems. | New dynamics that no experiment has seen; Wigner's-friend tests constrain the joint assumptions but have found no departure. |

### In light of the others

**What only this view says.** Consciousness takes part in measurement itself: on the von Neumann-Wigner reading it completes the collapse, and in the Chalmers-McQueen model the collapse rate is $\gamma=\lambda\Delta\Phi^2$. It is the only view in which mind acts on physics rather than riding on it, and so the only one with a direct bench-top test of mind on matter.

**What it shares.** With section 1, that collapse is real and tied to mind (in the opposite direction). With section 2, $\Phi$ as the variable that decides. With section 12, QBism and relational quantum mechanics also put observers at the centre, without requiring that they be conscious. Adlam's relational version meets its own combination problem (section 7). The double-slit and random-generator studies of section 20 are this view's experiments.

**Where it conflicts.** Section 8: decoherence explains why outcomes look definite without any mind. Section 3's own Zeno problem and McQueen's 27-operator result make the strong form hard to state. Section 20: none of the direct tests has replicated. Section 21 needs the opposite reading, in which nothing collapses and every branch is received.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_born_rule_qbism.py`](../toys/03_observer_quantum/01_born_rule_qbism.py) | the Born rule, sampled, and QBism's rewriting of it as a coherence rule. |
| 2 | [`02_von_neumann_chain.py`](../toys/03_observer_quantum/02_von_neumann_chain.py) | von Neumann's chain: system -> apparatus -> observer, and the movable cut. |
| 3 | [`03_wigners_friend.py`](../toys/03_observer_quantum/03_wigners_friend.py) | Wigner's friend: where the two stories make different predictions. |
| 4 | [`04_quantum_zeno.py`](../toys/03_observer_quantum/04_quantum_zeno.py) | the quantum Zeno effect: watching often enough freezes change. |
| 5 | [`05_consciousness_collapse.py`](../toys/03_observer_quantum/05_consciousness_collapse.py) | a consciousness-weighted collapse model (after Chalmers & McQueen 2021). |

<details>
<summary><b>Level 1: <code>01_born_rule_qbism.py</code></b> (code, output)</summary>

```python
"""Level 1 - the Born rule, sampled, and QBism's rewriting of it as a coherence rule.
Status: [Established] (labels as in the README's label table).

Part 1 samples measurements of a qubit and shows frequencies approach
|<k|psi>|^2. Part 2 checks QBism's "urgleichung" numerically: with a
tetrahedral SIC measurement H for a qubit (d = 2), the probability of any
other measurement outcome D_j obeys
    P(D_j) = sum_i [ (d + 1) P(H_i) - 1/d ] P(D_j | H_i)
which QBists read as a consistency rule on an agent's beliefs, not a law of
the world. Both sides are computed and agree to machine precision.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, rng, quick_flag  # noqa: E402

SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]])
SZ = np.array([[1, 0], [0, -1]], complex)
I2 = np.eye(2)


def projector(n):
    return 0.5 * (I2 + n[0] * SX + n[1] * SY + n[2] * SZ)


def main(quick=False):
    gen = rng(6)
    theta = 1.1
    psi = np.array([np.cos(theta / 2), np.sin(theta / 2)])
    p0 = abs(psi[0])**2
    for n in [10, 100, 1000, 10000] + ([] if quick else [100000]):
        freq = (gen.random(n) < p0).mean()
        print(f"N = {n:6d}: frequency of 0 = {freq:.4f}  (Born rule {p0:.4f})")

    tet = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / np.sqrt(3)
    H = [projector(n) / 2 for n in tet]                         # SIC POVM, sums to I
    v = gen.normal(size=3)
    rho = projector(0.8 * v / np.linalg.norm(v))                # a mixed state, Bloch length 0.8
    u = np.linalg.qr(gen.normal(size=(2, 2)) + 1j * gen.normal(size=(2, 2)))[0]
    D = [np.outer(u[:, j], u[:, j].conj()) for j in range(2)]   # arbitrary von Neumann measurement
    d = 2
    pH = np.array([np.trace(rho @ h).real for h in H])
    for j in range(2):
        direct = np.trace(rho @ D[j]).real
        cond = np.array([np.trace(2 * h @ D[j]).real for h in H])  # P(D_j | H_i): post-state = 2 H_i
        qbism = np.sum(((d + 1) * pH - 1 / d) * cond)
        print(f"P(D_{j}): Born rule {direct:.6f}   urgleichung {qbism:.6f}")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 03/01 -v`:

```text
N =     10: frequency of 0 = 0.9000  (Born rule 0.7268)
N =    100: frequency of 0 = 0.6400  (Born rule 0.7268)
N =   1000: frequency of 0 = 0.7220  (Born rule 0.7268)
N =  10000: frequency of 0 = 0.7316  (Born rule 0.7268)
N = 100000: frequency of 0 = 0.7259  (Born rule 0.7268)
P(D_0): Born rule 0.163122   urgleichung 0.163122
P(D_1): Born rule 0.836878   urgleichung 0.836878
```

*Limits:* Single qubit, ideal measurements; QBism is shown as a rewrite, not tested.

</details>

<details>
<summary><b>Level 2: <code>02_von_neumann_chain.py</code></b> (code, output)</summary>

```python
"""Level 2 - von Neumann's chain: system -> apparatus -> observer, and the movable cut.
Status: [Established] (labels as in the README's label table).

A qubit in a|0> + b|1> is copied (CNOT) into an apparatus qubit and then
into an "observer" qubit. After each link the reduced state of the system
loses its coherence in exactly the same way, so the statistics do not tell
you where the collapse (the "Heisenberg cut") happens. This neutrality is why
von Neumann could place the cut at the observer's consciousness, as Wigner
later did, without contradicting any experiment, and why the idea cannot be
tested by measuring the system alone.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, quick_flag  # noqa: E402


def cnot(n, control, target):
    dim = 2**n
    U = np.zeros((dim, dim))
    for s in range(dim):
        t = s ^ (1 << (n - 1 - target)) if (s >> (n - 1 - control)) & 1 else s
        U[t, s] = 1
    return U


def reduced_first(psi, n):
    m = psi.reshape(2, 2**(n - 1))
    return m @ m.conj().T


def reduced(psi, n, keep):
    """Reduced density matrix on the qubits listed in keep."""
    t = psi.reshape([2] * n)
    traced = tuple(i for i in range(n) if i not in keep)
    r = np.tensordot(t, t.conj(), axes=(traced, traced))
    return r.reshape(2**len(keep), 2**len(keep))


def vn_bits(rho):
    """von Neumann entropy in bits."""
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-12]
    s = -(w * np.log2(w)).sum()
    return float(s) if s > 0 else 0.0


def main(quick=False):
    a, b = np.sqrt(0.7), np.sqrt(0.3)
    psi = np.kron(np.kron([a, b], [1, 0]), [1, 0]).astype(complex)  # system, apparatus, observer
    n = 3
    stages = [("before any measurement", psi)]
    psi = cnot(n, 0, 1) @ psi
    stages.append(("apparatus entangled", psi))
    psi = cnot(n, 1, 2) @ psi
    stages.append(("observer entangled", psi))
    for label, state in stages:
        rho = reduced_first(state, n)
        s_sys = vn_bits(reduced(state, n, (0,)))
        s_app = vn_bits(reduced(state, n, (1,)))
        s_pair = vn_bits(reduced(state, n, (0, 1)))
        print(f"{label:24s} system rho = [[{rho[0,0].real:.2f}, {abs(rho[0,1]):.2f}], "
              f"[{abs(rho[1,0]):.2f}, {rho[1,1].real:.2f}]]   S(system) = {s_sys:.2f} bits"
              f"   I(system;apparatus) = {s_sys + s_app - s_pair:.2f} bits")
    print("P(0) for the system is 0.70 at every stage; only the off-diagonal coherence moves outward.")
    print("S(system) goes from 0 to 0.88 bits when the apparatus entangles, and stays there.")
    print("I(system;apparatus) falls from 1.76 to 0.88 bits when the observer entangles: the")
    print("coherence has moved outward and only the classical correlation is left behind.")
    print("Until v1.8.2 this toy printed the whole chain's purity here. That is |<psi|psi>|^2,")
    print("which is 1 for any normalised state, so it read as a result and was an identity.")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 03/02 -v`:

```text
before any measurement   system rho = [[0.70, 0.46], [0.46, 0.30]]   S(system) = 0.00 bits   I(system;apparatus) = 0.00 bits
apparatus entangled      system rho = [[0.70, 0.00], [0.00, 0.30]]   S(system) = 0.88 bits   I(system;apparatus) = 1.76 bits
observer entangled       system rho = [[0.70, 0.00], [0.00, 0.30]]   S(system) = 0.88 bits   I(system;apparatus) = 0.88 bits
P(0) for the system is 0.70 at every stage; only the off-diagonal coherence moves outward.
S(system) goes from 0 to 0.88 bits when the apparatus entangles, and stays there.
I(system;apparatus) falls from 1.76 to 0.88 bits when the observer entangles: the
coherence has moved outward and only the classical correlation is left behind.
Until v1.8.2 this toy printed the whole chain's purity here. That is |<psi|psi>|^2,
which is 1 for any normalised state, so it read as a result and was an identity.
```

*Limits:* Ideal unitary chain with no environment; the cut's placement is a choice the toy cannot decide.

</details>

<details>
<summary><b>Level 3: <code>03_wigners_friend.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - Wigner's friend: where the two stories make different predictions.
Status: [Contested] (labels as in the README's label table).

The friend measures a qubit in (|0> + |1>)/sqrt2 inside a sealed lab. If the
friend's measurement is unitary, the lab ends in (|0,F0> + |1,F1>)/sqrt2 and
Wigner, measuring the whole lab in the basis containing that state, gets the
"+" outcome every time. If the friend's consciousness collapsed the state,
the lab is in a 50/50 mixture and Wigner gets "+" only half the time. The
difference is real in principle; it is untestable in practice because the
"friend" would need full quantum control. Bong et al. (2020) ran a version
with a photon as the "friend".
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(7)
    n = 1000 if quick else 10000
    plus = np.array([1, 0, 0, 1]) / np.sqrt(2)          # |0,F0> + |1,F1>
    unitary_state = plus
    p_unitary = abs(np.vdot(plus, unitary_state))**2
    rho_collapse = 0.5 * (np.outer([1, 0, 0, 0], [1, 0, 0, 0]) + np.outer([0, 0, 0, 1], [0, 0, 0, 1]))
    p_collapse = float(plus @ rho_collapse @ plus)
    hits_u = (gen.random(n) < p_unitary).mean()
    hits_c = (gen.random(n) < p_collapse).mean()
    print(f"Wigner's '+' rate, friend unitary : {hits_u:.3f} (theory {p_unitary:.2f})")
    print(f"Wigner's '+' rate, friend collapses: {hits_c:.3f} (theory {p_collapse:.2f})")
    print("The unitary rate is an identity, not a measurement: the unitary lab state IS the '+'")
    print("state, so p = |<+|+>|^2 = 1 for any normalised state, and sampling against 1 cannot")
    print("return anything else. The collapse arm is a real draw: p = <+|rho|+> = 0.50 and the")
    print("sampled rate differs from it. Only the second arm shows the toy computing anything.")
    fig, ax = plt.subplots(figsize=(5, 3.5))
    ax.bar(["friend unitary", "friend collapses"], [hits_u, hits_c], color=["tab:blue", "tab:red"])
    ax.set(ylabel="P(Wigner sees '+')", ylim=(0, 1.05), title="Wigner's friend")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 03/03 -v`:

```text
Wigner's '+' rate, friend unitary : 1.000 (theory 1.00)
Wigner's '+' rate, friend collapses: 0.493 (theory 0.50)
The unitary rate is an identity, not a measurement: the unitary lab state IS the '+'
state, so p = |<+|+>|^2 = 1 for any normalised state, and sampling against 1 cannot
return anything else. The collapse arm is a real draw: p = <+|rho|+> = 0.50 and the
sampled rate differs from it. Only the second arm shows the toy computing anything.
```

![Wigner's friend: where the two stories make different predictions](../figures/03_observer_quantum/03_wigners_friend.png)

*Limits:* Textbook Wigner's-friend set-up; no extended no-go scenario or real experiment.

</details>

<details>
<summary><b>Level 4: <code>04_quantum_zeno.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - the quantum Zeno effect: watching often enough freezes change.
Status: [Established] (labels as in the README's label table).

A qubit driven at Rabi frequency Omega would flip fully in T = pi / Omega.
Measuring it N times during T gives survival P = cos^2(Omega T / 2N)^N,
which tends to 1 as N grows. This is the main obstacle Chalmers & McQueen
(2021) identify for "consciousness collapses the wave function": a mind
that collapsed its own state continually would never change.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(8)
    omega, T = 1.0, np.pi
    ns = np.unique(np.logspace(0, 3, 30).astype(int))
    theory = np.cos(omega * T / (2 * ns))**(2 * ns)
    trials = 300 if quick else 2000
    mc = []
    for n in ns:
        p_step = np.cos(omega * T / (2 * n))**2
        mc.append((gen.random((trials, n)) < p_step).all(axis=1).mean())
    for n, t in list(zip(ns, theory))[::6]:
        print(f"N = {n:5d} measurements: survival {t:.4f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.semilogx(ns, theory, "k-", label="cos^2(Omega T/2N)^N")
    ax.semilogx(ns, mc, "o", ms=4, label="Monte Carlo")
    ax.set(xlabel="measurements during one Rabi flip", ylabel="P(still in |0>)", title="Quantum Zeno effect")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 03/04 -v`:

```text
N =     1 measurements: survival 0.0000
N =     8 measurements: survival 0.7331
N =    35 measurements: survival 0.9319
N =   148 measurements: survival 0.9835
N =   621 measurements: survival 0.9960
```

![the quantum Zeno effect: watching often enough freezes change](../figures/03_observer_quantum/04_quantum_zeno.png)

*Limits:* Two-level system with ideal instantaneous measurements.

</details>

<details>
<summary><b>Level 5: <code>05_consciousness_collapse.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - a consciousness-weighted collapse model (after Chalmers & McQueen 2021).
Status: [Speculative] (labels as in the README's label table).

A two-state system stands in for a brain that can be in one of two conscious
states. It is driven between them at Rabi frequency Omega and also undergoes
continuous collapse (Lindblad dephasing) in the basis of conscious states at
rate gamma = lambda * (Delta Phi)^2, where Delta Phi is how different the two
states are in integrated information. The density matrix obeys
    d rho / dt = -i [H, rho] + gamma (sz rho sz - rho)
Small Delta Phi: normal oscillation, superpositions survive. Large Delta Phi:
Zeno freezing, the transition is suppressed. For gamma >> Omega the populations
obey a rate equation dp/dt = W (1 - 2p) with W = Omega^2 / (4 gamma) per
direction (coherences decay at 2 gamma), so the population difference decays
at 2W = Omega^2 / (2 gamma) and P = 0.25 is reached at t = 2 gamma ln2 / Omega^2.
The estimate is printed only where it applies (gamma >= 2 Omega).
The model's free parameter lambda is what an experiment would have to fix.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

SX = np.array([[0, 1], [1, 0]], complex)
SZ = np.array([[1, 0], [0, -1]], complex)


def evolve(gamma, omega=1.0, t_max=30.0, dt=0.01):
    H = 0.5 * omega * SX
    rho = np.array([[1, 0], [0, 0]], complex)
    def f(r):
        return -1j * (H @ r - r @ H) + gamma * (SZ @ r @ SZ - r)
    ts, p1, coh = [], [], []
    for k in range(int(t_max / dt)):
        k1 = f(rho); k2 = f(rho + dt / 2 * k1); k3 = f(rho + dt / 2 * k2); k4 = f(rho + dt * k3)
        rho = rho + dt / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        ts.append((k + 1) * dt); p1.append(rho[1, 1].real); coh.append(abs(rho[0, 1]))
    return np.array(ts), np.array(p1), np.array(coh)


def main(quick=False):
    lam = 1.0
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for dphi in [0.0, 0.5, 1.5, 4.0]:
        gamma = lam * dphi**2
        t, p1, coh = evolve(gamma, t_max=15 if quick else 30)
        reach = t[np.argmax(p1 >= 0.25)] if np.any(p1 >= 0.25) else np.inf
        omega = 1.0
        # t = ln2 / (2W), W = Omega^2 / (4 gamma); valid only when gamma >> Omega
        zeno = f"{2 * gamma * np.log(2) / omega**2:5.2f}" if gamma >= 2 * omega else "  n/a"
        print(f"Delta Phi = {dphi:3.1f}  gamma = {gamma:5.2f}: first reaches P = 0.25 at t = {reach:5.2f}"
              f" (Zeno estimate {zeno}); max coherence after t=5: {coh[t > 5].max():.3f}")
        ax[0].plot(t, p1, label=f"Delta Phi = {dphi}")
        ax[1].plot(t, coh, label=f"Delta Phi = {dphi}")
    print("Zeno estimate shown only for gamma >= 2 Omega; below that the rate-equation picture fails.")
    ax[0].set(xlabel="time (1/Omega)", ylabel="P(second conscious state)", title="Transitions")
    ax[1].set(xlabel="time (1/Omega)", ylabel="|rho_01| (superposition)", title="Superposition survival")
    ax[0].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 03/05 -v`:

```text
Delta Phi = 0.0  gamma =  0.00: first reaches P = 0.25 at t =  1.05 (Zeno estimate   n/a); max coherence after t=5: 0.500
Delta Phi = 0.5  gamma =  0.25: first reaches P = 0.25 at t =  1.16 (Zeno estimate   n/a); max coherence after t=5: 0.146
Delta Phi = 1.5  gamma =  2.25: first reaches P = 0.25 at t =  3.20 (Zeno estimate  3.12); max coherence after t=5: 0.038
Delta Phi = 4.0  gamma = 16.00: first reaches P = 0.25 at t = 22.20 (Zeno estimate 22.18); max coherence after t=5: 0.013
Zeno estimate shown only for gamma >= 2 Omega; below that the rate-equation picture fails.
```

![a consciousness-weighted collapse model (after Chalmers & McQueen 2021)](../figures/03_observer_quantum/05_consciousness_collapse.png)

*Limits:* Two-level stand-in for a brain; the collapse rate gamma = lambda (Delta Phi)^2 has lambda free.

</details>
