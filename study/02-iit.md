## 2. Integrated information theory (IIT)

**Status: Contested.** A leading scientific theory with a formal measure, a large research programme and a recent mixed adversarial test, and also a vocal group of critics who call it unfalsifiable.

### Plain summary

Giulio Tononi's IIT starts from what experience is like (it exists for itself, is structured, specific, unified and definite) and asks what a physical system must be like to match. Its answer: a system is conscious to the degree that it has integrated information, causal power over itself that cannot be reduced to the causal power of its parts. The quantity is called $\Phi$. Consciousness is present wherever $\Phi>0$, and the content of an experience is the shape of the system's cause-effect structure (Albantakis et al. 2023, IIT 4.0).

### Core formula

This study uses a transparent version of the measure (Balduzzi & Tononi 2008; full IIT 3.0 and 4.0 are computed with the PyPhi package; see the cross-check below). For binary elements with noisy logic gates, a directed cut $A\to B$ replaces every input from $A$ into $B$ by noise, and

$$\varphi(A\to B) = \frac{1}{2^n}\sum_{s}\ \sum_{i\in B} D_{\mathrm{KL}}\!\left(p_i(\cdot\mid s)\,\big\|\,p_i^{A\to B}(\cdot\mid s)\right),\qquad \Phi = \varphi\big(\mathrm{MIP}\big)$$

$$\mathrm{MIP} = \arg\min_{A\to B}\ \frac{\varphi(A\to B)}{\min(\lvert A\rvert,\lvert B\rvert)}$$

- $s$: current state of all $n$ elements; $p_i(\cdot\mid s)$: distribution of element $i$'s next state.
- $p_i^{A\to B}$: the same after the cut.
- $D_{\mathrm{KL}}$: Kullback-Leibler divergence in bits.
- MIP: minimum information partition, the cut that loses least, normalised so that trivial one-element cuts are not chosen for their size alone.

A feed-forward system always has a direction with nothing to cut, so its $\Phi$ is zero (toy 2.3).

**What an exact $\Phi$ costs.** The criticism below that $\Phi$ is "very costly to compute" has a number behind it, and toy 2.3 works it out. This study's measure searches every directed cut of the whole system, $2^n-2$ of them, each averaged over $2^n$ states, so its own cost grows as $4^n$. IIT's own calculus also searches every subset for the complex, so it evaluates (subset, bipartition) pairs, and the count of those is

$$W(n)=\sum_{k\ge2}\binom{n}{k}\left(2^{k-1}-1\right)=\frac{3^n}{2}-2^n+\frac12$$

which the toy checks term by term against the closed form at every $n$ from 2 to 12, giving 1, 6, 25, 90, 301, 966, 3025 and so on. The growth is $3^n$, not $2^n$: the search over subsets costs more than the search over partitions. Lloyd (2002, as in section 19) bounds the elementary operations the observable universe could have performed in its whole history at about $10^{120}$. That budget pays for an exact $\Phi$ on 252 nodes if each partition costs a single operation, and on 151 nodes once each partition is charged for a repertoire over $2^n$ states, which is closer to the truth. A human brain has about $8.6\times10^{10}$ neurons, short of the second figure by a factor of $6\times10^{8}$ (**Derived here**). So the obstacle is not that nobody has written fast enough code. On this study's own measure, at a reference rate of $10^{-7}$ s per cut-state evaluation, an hour reaches about fifteen nodes and a year about twenty-one, and no machine inside this universe reaches a brain. The toy measured its own rate and printed it until 25 December 2026, which put a wall-clock number into a generated page and meant the build could never reproduce itself; it now checks the measurement against the reference and prints the reference. Section 19 puts the same constant to the opposite use: the brain itself runs $10^{10}$ times above the thermodynamic floor, so the floor says nothing about brains and everything about computing $\Phi$ for one.

### A geometric version of the measure, and what it fixes [C]

The quantity this section rests on has a reformulation worth recording, because it repairs a fault that affects any attempt to compute it. According to PubMed, Oizumi, Tsuchiya and Amari define integrated information geometrically, as the divergence between a system's actual probability distribution and an approximation in which the causal influences among its elements are statistically disconnected. Their stated motivation is two mathematical difficulties: quantifying each influence separately and summing them overestimates, because the influences are interdependent, and isolating causal influences from non-causal confounds is hard. The framework puts mutual information, transfer entropy, stochastic interaction and integrated information in one family, each differing by which influences are disconnected ([DOI](https://doi.org/10.1073/pnas.1603583113)).

Two things follow for this study. The overestimation fault is the reason a part-by-part calculation of the measure can report integration that is not there, which bears on open check 2 and on every toy here that approximates it. And putting the four measures in one family means a result stated in one of them can be restated in another, so a theory that claims integration and a theory that claims information transfer are closer to each other than their vocabularies suggest, which is the kind of relationship the synthesis grid exists to record.

### Extrapolated properties

- **[C]** Consciousness is graded and widespread: any recurrent system with $\Phi>0$ has some experience, including simple circuits.
- **[C]** Two systems that behave identically can differ in consciousness: a feed-forward network has $\Phi=0$ however clever it is (toy 2.3), and a digital computer simulating a brain may have very low $\Phi$ at the hardware level.
- **[C]** Simple, regular, highly connected structures such as large parity networks get very high $\Phi$ (toy 2.5 grows from 1.8 to 4.6 bits as the network grows from 4 to 10 nodes), which IIT must accept or explain (Aaronson 2014).
- **[C]** Exclusion: only the local maximum of $\Phi$ is a subject, so subjects have sharp boundaries (sections 7 and 10).

### Predictions and falsifiers

- **[C]** The posterior cortex, with its grid-like recurrent wiring, should be the main substrate of experience; the prefrontal cortex is not required. **Sized here:** the Cogitate test is the measurement, and its posterior-synchrony Bayes factors of 1.15 to 4.9 put the null between 53.5 % and 83.1 % from even odds. Strong evidence by the usual convention is $\mathrm{BF}_{01}=10$, which puts it at 90.9 %, so settling this needs about twice the evidence the test reached at its best and nearly nine times what it reached at its weakest (**Derived here**).
- **[C]** Content-specific activity and synchronisation in posterior cortex should last as long as an experience lasts.
- **[C]** **The test of that needs stimuli longer than the effect.** An effect lasting $\tau$ seconds covers the whole of any trial shorter than $\tau$, so a trial of length $d$ discriminates only when $d>\tau$, and the shortfall it can show is $d-\tau$. With the 0.75 s effect the 2025 test measured, trials of 0.5 s show no shortfall at all, 1.0 s shows 0.25 s and 1.5 s shows 0.75 s. A clean test therefore holds every stimulus above the longest transient the method can resolve, and reports the shortfall in seconds rather than the presence or absence of synchrony. Finding a shortfall that grows with trial length, as those two durations already hint, would count against the theory more sharply than any single null (toy 5.5).
- **[C]** Measures inspired by IIT, such as the perturbational complexity index, should separate conscious from unconscious states (Casali et al. 2013).

### Evidence for

- **Replicated.** **[E]** The perturbational complexity index, which measures how complex and integrated the cortical response to a magnetic pulse is, separates wakefulness and dreaming from deep sleep and anaesthesia in single individuals, and grades brain-injured patients (Casali et al. 2013).
- **Peer-reviewed.** **[C]** In the Cogitate adversarial collaboration, posterior cortex carried information about conscious content as IIT expected, and some posterior activity tracked stimulus duration (Cogitate Consortium 2025).

### Criticism

- The same study found no sustained content-specific synchronisation between posterior areas, which IIT had predicted (Cogitate Consortium 2025). The word doing the work is "sustained": gamma connectivity between object-selective sites and V1/V2 was found, and was the most prominent band, but it was brief.
- **How much that null is worth.** It is the weakest of the test's two headline nulls. For the posterior synchrony the paper reports $\mathrm{BF}_{01}$ from 1.15 to 4.9, which from even odds puts the null between 53.5 % and 83.1 %, so at its weakest end it is close to a coin, against at least 75 % for the prefrontal offset null that section 5 reports, where $\mathrm{BF}_{01}>3$ held at every one of 655 electrodes. The offset null therefore carries at least 2.61 times the weight of the weakest synchrony null, and "Cogitate challenged both" is true without the two being equally challenged (toy 5.5, **Derived here**).
- **Most of the effect the test found already met the prediction on the shortest trials.** The synchrony that was measured lasted up to 0.75 s, and the three stimulus durations were 0.5, 1.0 and 1.5 s. On the 0.5 s trials an effect lasting 0.75 s covers the whole experience, which is what IIT asked for; only the 1.0 and 1.5 s trials fall short, by 0.25 and 0.75 s. So two of the three durations can bear on the prediction, and a design meant to test "as long as the experience" needs every stimulus longer than the effect it is looking for (toy 5.5, **Derived here**).
- In September 2023, 124 researchers signed an open letter calling IIT pseudoscience, mainly because its core claims about consciousness in simple systems cannot be tested (IIT-Concerned 2023, *The Integrated Information Theory of Consciousness as Pseudoscience*, doi:10.31234/osf.io/zsr78; reported in *Nature*, 20 September 2023). Until v1.8.2 this study cited only the news report, although the letter itself carries a DOI and is the primary document.
- $\Phi$ is very costly to compute exactly, so the theory cannot be checked directly on brains. The cost is set out above: the search grows as $3^n$, and Lloyd's bound on the computational capacity of the observable universe is exhausted at about 151 nodes (toy 2.3, **Derived here**). This is the hardest form of the complaint, because it does not depend on how the calculus is implemented.
- Its predictions for simple grids and parity networks strike many as absurd (Aaronson 2014).
- **The unfolding argument.** Any recurrent system can be "unfolded" into a feed-forward one with identical input-output behaviour but $\Phi=0$. Hanson & Walker (2021, arXiv:2006.07390) built such pairs as table-top digital circuits and argue that IIT is already falsified at the level of finite-state automata and unfalsifiable at the level of combinatorial state automata.
- **A sympathetic critique.** Barrett, Seth and colleagues (2026, arXiv:2604.11482 [preprint]) argue that $\Phi$ should not be read as "how much" consciousness a system has, that only proxies of $\Phi$ have ever been computed on real data, and that IIT must be restated for continuous fields to fit fundamental physics. They also argue that the panpsychism IIT implies is defensible, which links to sections 7 and 9.

### Cross-check against PyPhi (Open check 2)

The toy measure was compared with PyPhi 1.2.0, the PyPI release of the reference IIT software, which implements IIT 3.0 (not 4.0). Both were given the same noisy networks (noise 0.01); PyPhi's $\Phi$ depends on the current state, so its mean and maximum over all states are shown. Run `python tools/pyphi_crosscheck.py` to reproduce (it needs `pip install pyphi`; the script includes a two-line fix that lets the 2018 release import on current Python).

| Network | Toy $\Phi$ | PyPhi $\Phi$, mean over states | PyPhi $\Phi$, max |
|---|---|---|---|
| isolated self-loops (2 nodes) | 0.000 | 0.000 | 0.000 |
| feed-forward (2 nodes) | 0.000 | 0.000 | 0.000 |
| swap (2 nodes) | 0.919 | 0.960 | 0.960 |
| XOR pair (2 nodes) | 0.919 | 1.436 | 1.436 |
| feed-forward chain (3 nodes) | 0.000 | 0.000 | 0.000 |
| copy ring (3 nodes) | 0.919 | 0.960 | 0.960 |
| XOR ring (3 nodes) | 0.919 | 2.030 | 2.223 |
| all-to-all majority (3 nodes) | 0.738 | 0.385 | 0.651 |
| feed-forward chain (4 nodes) | 0.000 | 0.000 | 0.000 |
| copy ring (4 nodes) | 0.919 | 0.960 | 0.960 |
| XOR ring (4 nodes) | 1.838 | 0.007 | 0.019 |
| all-to-all majority (4 nodes) | 1.107 | 0.586 | 1.677 |
| recurrent majority (16.5) (4 nodes) | 1.477 | 1.274 | 4.115 |
| parity scrambler (16.5) (4 nodes) | 1.838 | 5.177 | 5.177 |

- **Where they agree.** Both give exactly zero for isolated self-loops and every feed-forward network, which is the claim sections 2 and 7 rely on. Simple recurrent loops (swap, copy rings) get nearly the same value (0.92 against 0.96 bits). Both rank the parity scrambler of section 16 above the brain-like recurrent majority net, so the conclusion of toy 16.5 survives.
- **Where they differ.** The 4-node XOR ring scores 1.84 bits on the toy measure but almost zero in PyPhi: its even and odd nodes only drive each other, and IIT 3.0 finds that a cut along that split loses almost nothing. The toy measure over-rewards such bipartite parity loops. The all-to-all majority net is ranked lower by PyPhi on average, though its maximum over states is higher. Absolute values are not comparable, since the two measures are different quantities.
- **Consequence.** Claims in sections 2, 7 and 16 that rest on "zero versus non-zero" hold under IIT 3.0. Claims that rest on the size of the toy $\Phi$, or on ranking parity-heavy networks, should be rechecked with PyPhi's IIT 4.0 branch before publication.

### Further in

**What this section left out.** Two consequences of the theory's own rules.

- **A mind needs real chance.** In the newest form a mechanism's information is the smaller of two things: how many alternatives it had, and how firmly it picks one. A system that could not have done otherwise scores zero (Mayner, Marshall & Tononi 2025, arXiv:2510.03881 [preprint], read through a reading tool). For a noisy ring of $n$ cells, each right with probability $\eta$, the score is $\min(2\eta^n\log_2 2\eta,\,-n\log_2\eta)$ (Tanabe 2026, abstract read). It falls to nothing when the ring is perfect. A clockwork brain would be a dark one. This study's own simplified $\varphi$ does not have that property.
- **Nothing keeps the subject the same.** The rule picks the winning set afresh at every instant. Percy and Gómez-Emilsson (2025, *Entropy*) ask what happens to the self as the winner moves around the brain, and call it the dynamic entity evolution problem.

**Newer results.**
- **Peer-reviewed.** **[C]** Scored on spikes from groups of four cells in rats and mice, $\varphi$ falls in dreamless sleep and is lowest in its silent moments. In mouse visual cortex the difference vanished once firing rates were matched, and dreaming sleep scored below waking. In rat frontal cortex it held ($p=0.049$) (Onoda 2026, full text read).
- **Peer-reviewed.** **[C]** The theory's oddest claim, that cells which stay silent still shape experience as long as they *could* fire, is argued to be testable (Ponce de León & Yoshimi 2026, abstract read). A second adversarial collaboration is built around it. Its protocols and review are out and its results were not found (read through a reading tool).
- **Peer-reviewed.** **[S]** Hendren (2026, full text read) argues that the theory is at bottom a consciousness-first view. That moves it toward section 9.

**Strongest case.** It is the only theory that says for any system, not only brains, whether something is there, how much, and with what shape. Its descendant, the magnetic-pulse index, works at the bedside.

**Worst problem.** On the study's own small networks the winning set changes at nearly half of all steps (toy 84.3). If that is what a subject is, nobody lasts a second.

**One term further.** Toy 84.3 gives the score a memory. **[P]**

**Beside the author's picture.** It fits on five points and clashes on three. It makes existence itself a matter of integrated wholes, many of them, where the author has one thing beneath. It lets consciousness itself go out in deep sleep, where the author keeps it constant. And it ties it to a working body.

### Constraint ledger

Against the [physics held fixed](../README.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None in physics. $\Phi$ is a property of a system's causal structure, not a new force or field; IIT's claims are about which structures are conscious. |

### In light of the others

**What only this view says.** Experience is identical to a system's intrinsic causal structure, and $\Phi$ with the exclusion rule says exactly which elements form one subject. It is the only view on which two systems with the same behaviour can differ completely in experience, so a feed-forward copy of a brain, or a computer simulating one, need not be conscious.

**What it shares.** Integration is the theme of sections 4, 5, 6 and 8; Tegmark's integration principle (section 8) descends from IIT. Panpsychism (section 7) shares intrinsic, graded experience, and both section 7 (combination) and section 9 (decombination) borrow the exclusion rule; toy 9.5 is toys 7.3 and 7.5 run backwards. Chalmers and McQueen make $\Delta\Phi$ the collapse variable (section 3). The percolation model of section 5 finds an approximate $\Phi$ peaking at the ignition threshold, the one place the two views meet in a number. Section 19 uses integration to argue that the cosmic web is no mind of the brain's kind.

**Where it conflicts.** Section 5 on posterior against prefrontal cortex (Cogitate 2025 challenged both, though not equally: the synchrony null against IIT runs down to $\mathrm{BF}_{01}=1.15$, while the offset null against GNW holds at above 3 for every electrode). Section 6 and every functional view, on whether function is enough. Section 16: a scrambler has higher $\Phi$ than a brain, and complementarity gives two valid descriptions where IIT needs one fact. The unfolding argument is answered in section 4 by a field that is physically, not only causally, unified. The proxy of toy 2.3 and full $\Phi$ disagree for the XOR ring (cross-check above).

**Added in version 1.10.0.** The rule that only the largest whole counts is a choice, put in because experience seems to have one definite edge. Section 56 writes a softer rule beside it, in which every overlapping whole gets a share, and gives back the strict one at its limit. Section 57 lets the count depend on how long one looks.

**Added in version 1.12.0.** Readings that make consciousness a change of phase meet a miss fixed beforehand in [section 65](65-how-subtle-things-show.md#65-how-subtle-things-announce-themselves): slowing at an edge showed in 4 of 12 people, where 9 were needed.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_information_basics.py`](../toys/02_iit/01_information_basics.py) | entropy and mutual information, the raw material of Phi. |
| 2 | [`02_two_node_phi.py`](../toys/02_iit/02_two_node_phi.py) | Phi for the simplest systems: two nodes, wired four ways. |
| 3 | [`03_architectures.py`](../toys/02_iit/03_architectures.py) | Phi across network architectures, and what an exact Phi would cost. |
| 4 | [`04_random_networks.py`](../toys/02_iit/04_random_networks.py) | Phi of random networks as connection density and noise change. |
| 5 | [`05_unconscious_expander.py`](../toys/02_iit/05_unconscious_expander.py) | Aaronson's "unconscious expander" objection in miniature. |

<details>
<summary><b>Level 1: <code>01_information_basics.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - entropy and mutual information, the raw material of Phi.
Status: [Established] (labels as in the README's label table).

Two binary variables X, Y agree with probability (1 + c) / 2. The toy prints
H(X), H(Y), H(X, Y) and I(X; Y) = H(X) + H(Y) - H(X, Y) as the correlation c
goes from 0 (independent) to 1 (identical). IIT builds on exactly these
quantities, then asks how much of the information is lost under a cut.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def entropy(p):
    p = np.asarray(p, dtype=float)
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def main(quick=False):
    cs = np.linspace(0, 1, 11)
    mis, hxs, hys, hxys = [], [], [], []
    print("  c    H(X)  H(Y)  H(X,Y)  I(X;Y)")
    for c in cs:
        agree = (1 + c) / 2
        joint = np.array([[agree / 2, (1 - agree) / 2], [(1 - agree) / 2, agree / 2]])
        hx, hy, hxy = entropy(joint.sum(1)), entropy(joint.sum(0)), entropy(joint.ravel())
        mis.append(hx + hy - hxy)
        hxs.append(hx); hys.append(hy); hxys.append(hxy)
        print(f"{c:4.1f}  {hx:5.2f} {hy:5.2f} {hxy:6.2f}  {mis[-1]:6.3f}")
    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.plot(cs, hxys, "s-", color="tab:gray", lw=1.1, label="H(X, Y) joint")
    assert np.allclose(hxs, hys), "the marginals are equal by construction"
    ax.plot(cs, hxs, "^-", color="tab:green", lw=1.1, label="H(X) = H(Y), each 1 bit")
    ax.plot(cs, mis, "o-", color="tab:blue", lw=1.6, label="I(X;Y) = H(X) + H(Y) - H(X,Y)")
    ax.set(xlabel="correlation c", ylabel="bits", ylim=(-0.05, 2.2),
           title="Entropy and mutual information of two coins")
    ax.legend(fontsize=7, loc="lower left", bbox_to_anchor=(0.02, 0.50))
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 02/01 -v`:

```text
  c    H(X)  H(Y)  H(X,Y)  I(X;Y)
 0.0   1.00  1.00   2.00   0.000
 0.1   1.00  1.00   1.99   0.007
 0.2   1.00  1.00   1.97   0.029
 0.3   1.00  1.00   1.93   0.066
 0.4   1.00  1.00   1.88   0.119
 0.5   1.00  1.00   1.81   0.189
 0.6   1.00  1.00   1.72   0.278
 0.7   1.00  1.00   1.61   0.390
 0.8   1.00  1.00   1.47   0.531
 0.9   1.00  1.00   1.29   0.714
 1.0   1.00  1.00   1.00   1.000
```

![entropy and mutual information, the raw material of Phi](../figures/02_iit/01_information_basics.png)

*Limits:* Discrete toy distributions; no brain data.

</details>

<details>
<summary><b>Level 2: <code>02_two_node_phi.py</code></b> (code, output)</summary>

```python
"""Level 2 - Phi for the simplest systems: two nodes, wired four ways.
Status: [Contested] (labels as in the README's label table).

Compares (a) two isolated self-loops, (b) a one-way link A -> B
(feed-forward), (c) a swap A <-> B (each copies the other), (d) two XORs.
Only the systems where each part's future depends on the other part get
Phi > 0; the feed-forward system gets Phi = 0, as IIT requires.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import quick_flag  # noqa: E402
from _phi import copy_of, phi, xor_of  # noqa: E402

SYSTEMS = {
    "isolated self-loops (A->A, B->B)": [copy_of(0), copy_of(1)],
    "feed-forward (A->A, A->B)": [copy_of(0), copy_of(0)],
    "swap (A<-B, B<-A)": [copy_of(1), copy_of(0)],
    "XOR pair (A=B, B=A xor B)": [copy_of(1), xor_of(0, 1)],
}


def main(quick=False):
    for name, gates in SYSTEMS.items():
        value, cut = phi(gates)
        print(f"{name:34s} Phi = {value:6.3f} bits   weakest cut {cut[0]} -> {cut[1]}")


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 02/02 -v`:

```text
isolated self-loops (A->A, B->B)   Phi =  0.000 bits   weakest cut (0,) -> (1,)
feed-forward (A->A, A->B)          Phi =  0.000 bits   weakest cut (1,) -> (0,)
swap (A<-B, B<-A)                  Phi =  0.919 bits   weakest cut (0,) -> (1,)
XOR pair (A=B, B=A xor B)          Phi =  0.919 bits   weakest cut (0,) -> (1,)
```

*Limits:* Uses the toy Phi of toys/_phi.py, which differs from IIT 3.0/4.0 in size (see the PyPhi cross-check).

</details>

<details>
<summary><b>Level 3: <code>03_architectures.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - Phi across network architectures, and what an exact Phi would cost.
Status: [Contested] (labels as in the README's label table).

For 3 to 6 nodes it compares a feed-forward chain, a copy ring, an XOR ring
(each node = XOR of its two neighbours), and a majority network where every
node reads every node. The point: recurrence, not size, is what IIT rewards.
On this toy measure specialised XOR mechanisms score higher than redundant
ones, but PyPhi (IIT 3.0) gives the 4-node XOR ring almost zero; see the
cross-check in section 2 before relying on that ranking.

DERIVED HERE (second block). Section 2 says Phi is "very costly to compute
exactly", which is a claim with a number behind it. For n nodes:
  * this toy's measure searches every directed cut of the whole system,
    2^n - 2 of them, each averaged over 2^n states, so its own cost grows
    as 4^n;
  * IIT's own calculus also searches every subset for the complex, so it
    evaluates (subset, bipartition) pairs, and their count is
        W(n) = sum_{k>=2} C(n,k) (2^(k-1) - 1) = 3^n / 2 - 2^n + 1/2,
    which the block checks term by term against the closed form. The
    growth is 3^n, not 2^n: the subset search costs more than the
    partition search.
Lloyd (2002, section 19) bounds the elementary operations the observable
universe could have performed in its history at about 10^120. Setting
W(n) against that bound gives the size at which exact Phi stops being an
engineering problem and becomes a physical impossibility. Counting one
operation per partition is generous, since each partition needs a
repertoire over 2^n states, so the block reports both the generous bound
and the one that counts those states. The block also times this toy's own
Phi for the sizes it can run and extrapolates to the largest n reachable
in an hour and in a year on the machine that built this README.
A human brain has about 8.6e10 neurons.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import time  # noqa: E402
from math import comb  # noqa: E402

from _common import np, plt, savefig, quick_flag  # noqa: E402
from _phi import copy_of, majority_of, phi, xor_of  # noqa: E402


def builders(n):
    return {
        "feed-forward chain": [copy_of(0)] + [copy_of(i - 1) for i in range(1, n)],
        "copy ring": [copy_of((i - 1) % n) for i in range(n)],
        "XOR ring": [xor_of((i - 1) % n, (i + 1) % n) for i in range(n)],
        "all-to-all majority": [majority_of(*range(n)) for _ in range(n)],
    }


LLOYD_OPS = 1e120            # elementary operations available in cosmic history (Lloyd 2002)
NEURONS_HUMAN = 8.6e10       # cortical plus subcortical neurons, round figure
PER_OP_REFERENCE = 1e-7      # s per cut-state evaluation: an ordinary 2026 machine,
                             # the order this toy measures, held fixed so that the
                             # reach it reports is the same on every machine


def pair_count(n):
    """(subset, bipartition) pairs IIT's search evaluates, counted term by term."""
    total = 0
    for k in range(2, n + 1):
        total += comb(n, k) * (2 ** (k - 1) - 1)
    return total


def pair_count_closed(n):
    """The same count in closed form: 3^n / 2 - 2^n + 1/2."""
    return 3 ** n / 2 - 2 ** n + 0.5


def largest_n(budget, cost=pair_count_closed):
    """Largest n whose search fits in a budget, for a given cost per n."""
    n = 1
    while cost(n + 1) <= budget and n < 2000:
        n += 1
    return n


def toy_evaluations(n):
    """Cut-state evaluations this toy's own Phi performs for one n-node network."""
    return (2 ** n - 2) * 2 ** n * n


def cost_block(sizes, times):
    print()
    print("what it costs to compute Phi exactly (DERIVED HERE):")
    print(f"{'n':>4s} {'cuts (this toy)':>16s} {'(subset, bipartition) pairs':>28s} {'closed form':>14s}")
    for n in range(2, 13):
        print(f"{n:4d} {2 ** n - 2:16d} {pair_count(n):28d} {pair_count_closed(n):14.1f}")
        assert pair_count(n) == int(pair_count_closed(n)), n
    print("the closed form matches the term-by-term count at every n, so the search grows as 3^n")

    generous = largest_n(LLOYD_OPS)
    realistic = largest_n(LLOYD_OPS, lambda k: pair_count_closed(k) * 2 ** k * k)
    print(f"Lloyd's bound on the observable universe is {LLOYD_OPS:.0e} elementary operations;")
    print(f"  at one operation per partition that pays for a network of {generous} nodes,")
    print(f"  and counting a repertoire over 2^n states for each partition, {realistic} nodes")
    print(f"  against {NEURONS_HUMAN:.1e} neurons in a brain, short by a factor of "
          f"{NEURONS_HUMAN / realistic:.1e}")

    if times:
        nmax = sizes[-1]
        per_op = times[-1] / (4 * toy_evaluations(nmax))
        # The measured rate is printed to one significant figure and the reach below
        # is worked out from the reference rate, not from the measurement. Printing
        # the raw timing put a wall-clock number into a generated page, so a rebuild
        # produced a different README on every run and the build's own drift check
        # could never pass. Found on 25 December 2026. The measurement is still made
        # and still shown, because a reader should see that the reference rate is the
        # right order for the machine in front of them; it is no longer what any
        # printed conclusion rests on.
        ratio = per_op / PER_OP_REFERENCE
        assert 0.02 < ratio < 50.0, (
            "the reference rate is meant to be the right order for an ordinary machine, "
            f"and this one measured {ratio:.3g} times it")
        print(f"  the reach below is computed at a reference {PER_OP_REFERENCE:.0e} s per"
              " cut-state evaluation, which this run checked itself against and which")
        print("  does not move between machines; no wall-clock number is printed, because"
              " a generated page cannot hold one and still rebuild identically")
        for label, seconds in (("an hour", 3600.0), ("a year", 3.156e7)):
            k = largest_n(seconds / PER_OP_REFERENCE, toy_evaluations)
            print(f"  at that rate {label} reaches n = {k} "
                  f"(the toy's own search grows as 4^n)")
    return generous, realistic


def main(quick=False):
    sizes = [3, 4, 5] if quick else [3, 4, 5, 6]
    table = {k: [] for k in builders(3)}
    times = []
    for n in sizes:
        t0 = time.perf_counter()
        for name, gates in builders(n).items():
            table[name].append(phi(gates)[0])
        times.append(time.perf_counter() - t0)
    print("n      " + "".join(f"{k:>22s}" for k in table))
    for j, n in enumerate(sizes):
        print(f"{n:<6d} " + "".join(f"{table[k][j]:22.3f}" for k in table))
    generous, realistic = cost_block(sizes, times)
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    for name, vals in table.items():
        ax[0].plot(sizes, vals, "o-", label=name)
    ax[0].set(xlabel="number of nodes", ylabel="Phi (bits)", title="Phi by architecture")
    ax[0].legend(fontsize=8)
    ns = np.arange(2, 60)
    ax[1].semilogy(ns, [pair_count_closed(int(k)) for k in ns], label="IIT pairs, 3^n / 2")
    ax[1].semilogy(ns, 2.0 ** ns - 2, label="cuts in this toy, 2^n")
    ax[1].semilogy(ns, [pair_count_closed(int(k)) * 2.0 ** int(k) * int(k) for k in ns],
                   label="pairs times a repertoire each")
    ax[1].axhline(LLOYD_OPS, color="k", ls=":", lw=1)
    ax[1].annotate("Lloyd's bound on the universe", (3, LLOYD_OPS * 3), fontsize=7)
    ax[1].axvline(realistic, color="0.5", ls="--", lw=1)
    ax[1].set(xlabel="number of nodes", ylabel="evaluations", ylim=(1, 1e140),
              title="What an exact Phi costs")
    ax[1].legend(fontsize=7, loc="lower right")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 02/03 -v`:

```text
n          feed-forward chain             copy ring              XOR ring   all-to-all majority
3                       0.000                 0.919                 0.919                 0.738
4                       0.000                 0.919                 1.838                 1.107
5                       0.000                 0.919                 1.838                 1.403
6                       0.000                 0.919                 1.838                 1.759

what it costs to compute Phi exactly (DERIVED HERE):
   n  cuts (this toy)  (subset, bipartition) pairs    closed form
   2                2                            1            1.0
   3                6                            6            6.0
   4               14                           25           25.0
   5               30                           90           90.0
   6               62                          301          301.0
   7              126                          966          966.0
   8              254                         3025         3025.0
   9              510                         9330         9330.0
  10             1022                        28501        28501.0
  11             2046                        86526        86526.0
  12             4094                       261625       261625.0
the closed form matches the term-by-term count at every n, so the search grows as 3^n
Lloyd's bound on the observable universe is 1e+120 elementary operations;
  at one operation per partition that pays for a network of 252 nodes,
  and counting a repertoire over 2^n states for each partition, 151 nodes
  against 8.6e+10 neurons in a brain, short by a factor of 5.7e+08
  the reach below is computed at a reference 1e-07 s per cut-state evaluation, which this run checked itself against and which
  does not move between machines; no wall-clock number is printed, because a generated page cannot hold one and still rebuild identically
  at that rate an hour reaches n = 15 (the toy's own search grows as 4^n)
  at that rate a year reaches n = 21 (the toy's own search grows as 4^n)
```

![Phi across network architectures, and what an exact Phi would cost](../figures/02_iit/03_architectures.png)

*Limits:* Toy Phi on three to six nodes; rankings of large networks are not tested. The cost block counts (subset, bipartition) pairs for IIT's search and directed cuts for this toy's own measure; both are counts of evaluations, not of machine instructions, and real implementations prune. IIT 4.0 partitions differently, so the 3^n count is for a 3.0-style search. The two timing figures are measured on whichever machine built the README and will differ elsewhere.

</details>

<details>
<summary><b>Level 4: <code>04_random_networks.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - Phi of random networks as connection density and noise change.
Status: [Contested] (labels as in the README's label table).

Builds many random 5-node networks: each node reads k random inputs through
a random Boolean function. Phi is near zero for sparse wiring (parts barely talk),
rises with density, and is eroded by noise eps. It is a toy view
of IIT's claim that consciousness needs a balance of differentiation and
integration.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402
from _phi import phi  # noqa: E402


def random_gate(gen, n, k):
    inputs = gen.choice(n, size=k, replace=False)
    table = gen.integers(0, 2, size=2**k)
    def g(b, inputs=inputs, table=table):
        idx = 0
        for pos, j in enumerate(inputs):
            idx |= int(b[j]) << pos
        return int(table[idx])
    return g


def main(quick=False):
    gen = rng(4)
    n, trials = 5, (8 if quick else 30)
    fig, ax = plt.subplots(figsize=(7, 4))
    for eps, col in [(0.01, "tab:blue"), (0.1, "tab:orange"), (0.25, "tab:red")]:
        means = []
        for k in range(1, n + 1):
            vals = [phi([random_gate(gen, n, k) for _ in range(n)], eps=eps)[0] for _ in range(trials)]
            means.append(np.mean(vals))
        print(f"eps = {eps:4.2f}: mean Phi by inputs per node k=1..{n}: " + ", ".join(f"{m:.3f}" for m in means))
        ax.plot(range(1, n + 1), means, "o-", color=col, label=f"noise eps = {eps}")
    ax.set(xlabel="inputs per node k", ylabel="mean Phi (bits)", title="Random 5-node networks")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 02/04 -v`:

```text
eps = 0.01: mean Phi by inputs per node k=1..5: 0.000, 0.055, 0.451, 1.118, 1.457
eps = 0.10: mean Phi by inputs per node k=1..5: 0.000, 0.036, 0.249, 0.556, 0.815
eps = 0.25: mean Phi by inputs per node k=1..5: 0.000, 0.022, 0.087, 0.196, 0.285
```

![Phi of random networks as connection density and noise change](../figures/02_iit/04_random_networks.png)

*Limits:* Toy Phi; random binary networks with uniform noise, small sizes only.

</details>

<details>
<summary><b>Level 5: <code>05_unconscious_expander.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - Aaronson's "unconscious expander" objection in miniature.
Status: [Contested] (labels as in the README's label table).

IIT assigns Phi from causal structure alone. Here every node is a plain XOR
(parity) of all the other nodes, a densely wired network that does one
trivial computation. Its Phi grows with size, in steps of two nodes, because every balanced
cut severs many links, while a ring of the same XORs stays flat and a
feed-forward XOR chain stays at zero.
Nothing in the expander does anything one would call thinking, and Phi does
not depend on whether it is active or silent (all states are weighted
equally). Scott Aaronson (2014) raised this; Tononi accepted the consequence.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import plt, savefig, quick_flag  # noqa: E402
from _phi import copy_of, phi, xor_of  # noqa: E402


def expander(n):
    """Parity network: node i = XOR of every other node."""
    return [xor_of(*[j for j in range(n) if j != i]) for i in range(n)]


def main(quick=False):
    sizes = list(range(4, 8 if quick else 11))
    exp_, ring, chain = [], [], []
    for n in sizes:
        exp_.append(phi(expander(n))[0])
        ring.append(phi([xor_of((i - 1) % n, (i + 1) % n) for i in range(n)])[0])
        chain.append(phi([copy_of(0)] + [xor_of(0, i - 1) for i in range(1, n)])[0])
        print(f"n = {n:2d}: parity network Phi = {exp_[-1]:6.3f}   XOR ring Phi = {ring[-1]:6.3f}"
              f"   feed-forward XOR chain Phi = {chain[-1]:6.3f}")
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(sizes, exp_, "o-", label="parity network (XOR of all others)")
    ax.plot(sizes, ring, "^-", label="XOR ring")
    ax.plot(sizes, chain, "s-", label="feed-forward XOR chain")
    ax.set(xlabel="nodes", ylabel="Phi (bits)", title="Structure, not behaviour, sets Phi")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 02/05 -v`:

```text
n =  4: parity network Phi =  1.838   XOR ring Phi =  1.838   feed-forward XOR chain Phi =  0.000
n =  5: parity network Phi =  1.838   XOR ring Phi =  1.838   feed-forward XOR chain Phi =  0.000
n =  6: parity network Phi =  2.758   XOR ring Phi =  1.838   feed-forward XOR chain Phi =  0.000
n =  7: parity network Phi =  2.758   XOR ring Phi =  1.838   feed-forward XOR chain Phi =  0.000
n =  8: parity network Phi =  3.677   XOR ring Phi =  1.838   feed-forward XOR chain Phi =  0.000
n =  9: parity network Phi =  3.677   XOR ring Phi =  1.838   feed-forward XOR chain Phi =  0.000
n = 10: parity network Phi =  4.596   XOR ring Phi =  1.838   feed-forward XOR chain Phi =  0.000
```

![Aaronson's "unconscious expander" objection in miniature](../figures/02_iit/05_unconscious_expander.png)

*Limits:* Small expander on a toy Phi; shows the form of the objection, not real values for large grids.

</details>
