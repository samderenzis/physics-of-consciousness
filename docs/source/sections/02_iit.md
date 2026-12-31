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

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None in physics. $\Phi$ is a property of a system's causal structure, not a new force or field; IIT's claims are about which structures are conscious. |

### In light of the others

**What only this view says.** Experience is identical to a system's intrinsic causal structure, and $\Phi$ with the exclusion rule says exactly which elements form one subject. It is the only view on which two systems with the same behaviour can differ completely in experience, so a feed-forward copy of a brain, or a computer simulating one, need not be conscious.

**What it shares.** Integration is the theme of sections 4, 5, 6 and 8; Tegmark's integration principle (section 8) descends from IIT. Panpsychism (section 7) shares intrinsic, graded experience, and both section 7 (combination) and section 9 (decombination) borrow the exclusion rule; toy 9.5 is toys 7.3 and 7.5 run backwards. Chalmers and McQueen make $\Delta\Phi$ the collapse variable (section 3). The percolation model of section 5 finds an approximate $\Phi$ peaking at the ignition threshold, the one place the two views meet in a number. Section 19 uses integration to argue that the cosmic web is no mind of the brain's kind.

**Where it conflicts.** Section 5 on posterior against prefrontal cortex (Cogitate 2025 challenged both, though not equally: the synchrony null against IIT runs down to $\mathrm{BF}_{01}=1.15$, while the offset null against GNW holds at above 3 for every electrode). Section 6 and every functional view, on whether function is enough. Section 16: a scrambler has higher $\Phi$ than a brain, and complementarity gives two valid descriptions where IIT needs one fact. The unfolding argument is answered in section 4 by a field that is physically, not only causally, unified. The proxy of toy 2.3 and full $\Phi$ disagree for the XOR ring (cross-check above).

**Added in version 1.10.0.** The rule that only the largest whole counts is a choice, put in because experience seems to have one definite edge. Section 56 writes a softer rule beside it, in which every overlapping whole gets a share, and gives back the strict one at its limit. Section 57 lets the count depend on how long one looks.

**Added in version 1.12.0.** Readings that make consciousness a change of phase meet a miss fixed beforehand in [section 65](#65-how-subtle-things-announce-themselves): slowing at an edge showed in 4 of 12 people, where 9 were needed.

### Toys

<!-- TOYS 02 -->
