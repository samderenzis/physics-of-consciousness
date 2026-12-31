## 15. A proposed base mathematics for the tunnel

**Status: Proposed here.** This section is new work for this study, not an existing theory. It is written so that it can be tested and, if the tests go against it, rejected. Everything in it is about the *geometry of experience* (awareness, in the sense of section 10). It does not claim a physical wormhole exists; section 14 shows that version is ruled out.

### Plain summary

The neural account of section 14 already contains a tunnel: the cortex represents the visual field as a cylinder ($w=\ln z$). This framework adds one thing: a **throat**, a narrowest circle where the middle of the field opens into a second region, when the brain's hold on experience weakens. From that single change it derives how the "light" should grow, how motion through the tunnel should feel, how subjective time should stretch, and when the tunnel should appear. The predictions differ from the purely cortical account in ways that existing data could test.

### Postulates

1. **[P]** **P1 (state space).** At each moment, the spatial content of awareness is laid out on a 2D surface $\Sigma$ with coordinates $(\rho,\theta)$: $\rho$ the distance along the tunnel, $\theta$ the angle around it. The viewpoint is a point on $\Sigma$. Far from $\rho=0$, $\Sigma$ is flat, like the visual field, and its log map is the cortical cylinder of section 14, so ordinary vision is unchanged.
2. **[P]** **P2 (coupling).** The brain holds experience to its local region with a coupling $\kappa\in[0,1]$, a physiological quantity (in the toys, the oxygen fraction from toy 14.5; in practice it could be a measure of cortical integration).
3. **[P]** **P3 (throat).** Below a critical coupling $\kappa_c$ the surface develops a throat of radius $b(\kappa)=b_0\sqrt{\max(0,\ 1-\kappa/\kappa_c)}$, the generic form near a continuous transition.
4. **[P]** **P4 (dynamics).** The viewpoint moves along geodesics of $\Sigma$ at constant speed $v$.
5. **[P]** **P5 (light).** Content from the far region reaches the viewpoint along geodesics, and its flux around each circle is conserved.
6. **[P]** **P6 (time).** Subjective time runs faster than clock time near the throat, at rate $1/N(\rho)$ with $N=R^2/(R^2+\ell^2)$.

An optional **strong version, P7**, adds that the far region carries information about the physical surroundings. P7 is what would make the framework clash with section 13's analysis, and it is kept separate so the weak version can be tested on its own.

### Core formula: metric and dynamics

$$ds^2=d\rho^2+R(\rho)^2\ d\theta^2,\qquad R(\rho)=\sqrt{\rho^2+b^2}$$

- $R$: circumference radius of the tube at $\rho$; its minimum, at the throat, is $b$.

**Units.** The lengths $b$, $\rho$, $R$ and $L$ and the speed $v$ are in **representational units** of experiential space, not metres: one unit is one throat radius as it appears in experience, and $v$ is in throat radii per second of **clock** time. That is a choice. The toys advance $\rho$ by $v\ dt$ in clock time while P6 stretches experienced time by $1/N$, and a speed in experienced time would be a different motion. Advancing in experienced time instead turns toy 15.4's 20.0 s clock passage into 15.9 s, a fifth shorter, and leaves the shapes alone. Which one P4 means is unsettled and has to be chosen before the framework is fitted to anything. Nothing in this section is a claim about physical distances in the brain or in space. Only dimensionless results (angles, ratios, turn counts, shapes) can be compared with reports; for example, a looming cap of $v/b$ reads as 57.3°/s when $v=1$ throat radius per second, and its size in deg/s depends only on that ratio.

This is the spatial slice of the Ellis–Morris–Thorne throat, embedded in 3D as $z=b\ \mathrm{asinh}(\rho/b)$ (toy 15.1). Far from the throat it is flat; a tube of constant radius ($R=b$) is conformally the punctured plane through $z=e^{\rho/b+i\theta}$, which is the inverse of the cortical map. Toy 15.1 checks this identity numerically (ratio 1.000001). The throat's own log coordinate is $x=\mathrm{asinh}(\rho/b)$. Far out it is $\ln(2\rho/b)$, the cortical map unchanged; near the throat it runs straight in $\rho$, which is why ring spacing should depart from even there (test T4).

Geodesics (P4) obey the Clairaut law:

$$L=R(\rho)^2\frac{d\theta}{ds}=\text{constant}$$

- $L$: conserved "spin" of the path; $s$: path length.

A path with $|L|\lt b$ passes through the throat; one with $|L|>b$ turns back. Paths with $L$ close to $b$ wind round many times near the throat, with the number of turns growing like $\ln(1/|b-L|)$ (toy 15.2: 1.76 turns at $|L-b|=10^{-4}$; speed stays constant to about $10^{-15}$).

### Conserved quantities

- **[P]** **Spin** $L$ along each path (P4).
- **[P]** **Speed:** $|d\mathbf x/ds|=1$, so the motion has no acceleration along the tube except what the geometry imposes.
- **[P]** **Flux:** with flux conserved around each circle (P5), brightness falls as $I\propto1/R$, so the light is **brightest at the throat**, where $R=b$.
- **[P]** **Energy:** none is exchanged with the physical world. The framework lives in representational space; its only link to physics is through $\kappa$ (P2).

### Extrapolated properties: derived observables

- **[P]** **Size of the light.** A ray leaving the viewpoint at angle $\alpha$ to the axis has $L=R(\rho_0)\sin\alpha$ and reaches the far side only if $L\lt b$. The far region therefore fills a disc of angular radius
$$\alpha(\rho_0)=\arcsin\frac{b}{\sqrt{\rho_0^2+b^2}}$$
which grows from 5.7° at ten throat radii to 84.3° a tenth of a throat radius away, and fills a hemisphere at the throat (toy 15.3).
- **[P]** **Looming rate, with the throat held fixed.** $d\alpha/dt=vb/(\rho^2+b^2)$, which is **capped at $v/b$** (57.3°/s for $v=1$ throat radius per second). The cortical account (toy 14.2) predicts an uncapped, exponential acceleration.
- **[P]** **But the throat is not fixed, and that removes the cap at onset.** P3 opens it as $b=b_0\sqrt{1-\kappa/\kappa_c}$, so while the viewpoint approaches, $b$ is growing and the rate carries a second term, $d\alpha/dt=(b\dot\rho-\rho\dot b)/(\rho^2+b^2)$, with $\rho$ rising from negative values to zero. At the moment of opening $\dot b$ diverges like $(t-t_{\rm onset})^{-1/2}$, so the rate diverges with it: **the coupled framework predicts a flash at onset, not a cap**, and no figure for its size is quotable because a finer time step raises it without limit. Once the opening is past the rate is capped again, at $v/b$ evaluated at the radius the throat has reached by the time the viewpoint passes it, which $\kappa(t)$ fixes rather than the modeller: for $b_0$ up to 2 that is the cap to within 1 %, and at $b_0=4$ the throat is still growing during the approach and the settled rate runs 1.57 times above it (toy 15.4 and the sweeps). The frozen cap belongs to toy 15.3's calculation, in which $b$ is a constant.
- **[P]** **Onset.** The throat opens when $\kappa$ crosses $\kappa_c$: at 3.6 s after arrest in toy 15.4's illustrative oxygen curve with the placeholder $\kappa_c=0.6$, before loss of consciousness (6.4 s in toy 14.5). That order holds only for $\kappa_c>0.40$ (see the sweeps below).
- **[P]** **Time.** In toy 15.4 a 20.0 s clock-time passage feels like 26.5 s, with a peak stretch of 2.3 times at the throat.

### Coupling to physics and to consciousness-first views

- **[P]** **To physics:** only through $\kappa$, which must be measured (oxygen, EEG integration measures, or $\Phi$-like quantities from section 2). The framework adds no force, field or energy, so it does not conflict with sections 8 or 13 unless P7 is assumed.
- **[P]** **To consciousness-first views (section 9):** $\kappa$ plays the role of the association weight between one mind and the rest in Kastrup's dissociation picture (toy 9.5). The throat opening is then a partial re-association, and P7 would be the claim that re-association gives access to information. A physicalist can read the same mathematics as a description of how a failing cortex represents space.

### Free parameters

$b_0$ (maximum throat radius), $\kappa_c$ (critical coupling), $\ell$ (time-stretch scale) and $v$ (speed), all in the representational units defined under the core formula. The toys use $b_0=1$, $\kappa_c=0.6$, $\ell=1$, $v=0.5$ or 1 as placeholders. The predictions below are about **shapes** that hold for any values.

**Sensitivity sweeps.** `python tools/sweep_section15.py` varies each placeholder over a wide range (b0, l and v from 0.25 to 4, kappa_c from 0.2 to 0.95) and shows which claims are shapes and which rest on the values chosen:

| Claim | Holds for every value? | What the sweep shows |
|---|---|---|
| Looming of the light is capped at $v/b$, with $b$ frozen | Yes | Peak rate divided by $v/b$ is 1.0000 everywhere; only its size in deg/s scales with $v/b$. |
| The same cap once the throat opens | **No** | At onset the rate diverges, so there is no cap there at all. After the opening the cap is $v/b$ at passage, good to 1 % for $b_0\le2$ and exceeded by 1.57 times at $b_0=4$. |
| Passage feels longer than clock time | Yes | Subjective over clock time is above 1 everywhere, from 1.00 ($b_0=4$, $\ell=0.25$) to 23.4 ($b_0=0.25$, $\ell=4$). The 26.5 s against 20.0 s of toy 15.4 is one point (1.32) in that range. |
| Peak time stretch at the throat | Shape yes, size no | Always at the throat, but from about 1.0 to 338 times. |
| Onset before loss of consciousness | **No** | Onset is $7\ \mathrm{s}\times\ln(1/\kappa_c)$ on the toy oxygen curve, so it precedes loss of consciousness (6.4 s, toy 14.5) only if $\kappa_c>0.40$. With $\kappa_c=0.35$ it comes at 7.4 s, after. This row of the table below is a prediction only once $\kappa_c$ is measured. |

![Section 15 sensitivity sweeps](figures/15_tunnel_framework/sensitivity_sweeps.png)

### Predictions and falsifiers

| Test | Cortical model (section 14) | Throat framework | Status |
|---|---|---|---|
| T1: tunnel rate in people blind from birth | low, but only if the map needs sight to form, and its wiring does not (section 14) | same as sighted | **[P]** |
| T2: tunnels from drugs or flicker without loss of coupling | same as arrest | rare | **[P]** |
| T3: hidden-target identification | chance | chance (weak) or above chance (P7) | **[P]** |
| T4: ring spacing | even in $\ln r$ | departs from even near the centre | **[P]** |
| Looming of the light | accelerates without limit | a flash at onset, then capped at $v/b$ measured at passage | **[P]** |
| Onset | when inhibition fails | when $\kappa<\kappa_c$; before loss of consciousness only if $\kappa_c>0.40$ (see sweeps) | **[P]** |
| Subjective duration | no prediction | longer than clock time, peak at throat | **[P]** |

Toy 15.5 simulates both models and asks how many well-documented reports each test needs to reach a Bayes factor of 30. With the placeholder rates, and the cortical model true, the four tests need about 12, 9, 53 and 4 reports; if the models are only a quarter as far apart, about 115, 275, 754 and 37. T1 is weaker than its numbers say, because people blind from birth keep the map's wiring and a cortical account could allow them a tunnel too (section 14). The ring-spacing test needs the fewest reports in both cases; the drug and flicker test (T2) is the cheapest to run, because lab tunnels need no one near death (section 29); the hidden-target test is the most expensive, which is why AWARE-type studies have not settled it.

**What would refute it:**

- **[P]** Tunnel reports from people blind from birth at a rate near zero, together with identical tunnels from drugs and flicker, would refute P2 and P3 and favour the cortical model.
- **[P]** Retrospective reports of an uncapped, exponentially accelerating light *after the light has appeared* would refute P4 and P5. Reports of a sudden flash at the moment the light appears would not, since the coupled framework predicts one. So the looming test is a test of the rate after onset and not of the onset itself.
- **[P]** If P7 is assumed, chance performance on hidden targets in a large prospective study would refute it.

### Evidence for

- **[P]** The arXiv search found no paper that supports the throat directly. The closest is formal: the surface used here is a 2D slice of the massless Ellis–Bronnikov wormhole, $ds^2=-dt^2+d\rho^2+(\rho^2+b^2)\ d\Omega^2$, whose light paths are worked out in detail. For a ray passing at impact parameter $p\gg b$ the bending angle is $\tfrac{\pi}{4}(b/p)^2+\tfrac{9\pi}{64}(b/p)^4+\dots$ (Cai et al. 2023, arXiv:2302.13704). So the optics of P5 rest on standard results, and the framework predicts a specific, weak distortion of the "tunnel walls" far from the throat that the purely cortical model does not.
- **[P]** None yet beyond consistency with the qualitative reports of section 14. The framework's strength is that it turns those reports into numbers that can be checked.

### Criticism

- The physics of real traversable wormholes (section 14; Freivogel et al. 2019, arXiv:1907.13140) gives no support to a physical reading: they open for less than a Planck time and carry information only with an ordinary signal alongside. The framework survives only as a description of experiential geometry.
- Neural-field models already reproduce tunnels, funnels, spirals and stimulus-driven variants from V1 dynamics and the log-polar map alone (Tamekue, Prandi & Chitour 2023, 2024), which raises the bar the throat must clear on tests T1, T2 and T4.
- It adds structure the cortical model does not need; by parsimony, it should be dropped unless T1, T2 or the looming test go its way. Retrospective NDE reports are a weak source for timing and rates.
- **A search that finds nothing cannot be priced, and this study says so rather than treating it as support.** The other nulls this study rests on can be priced, because each has a denominator: the 1999 ganzfeld null has 1,198 trials and the 2005 mediumship null has 25 readings, so each can be asked what effect it would have caught (sections 13 and 18). A literature search has no such denominator. Finding no paper that supports the throat bounds what has been written, not what is true, and no arithmetic turns one into the other, because there is no base rate for how many papers a correct idea attracts. The bullet above is therefore listed as evidence of the framework's novelty and of nothing else, and anyone reading it as support for the throat is reading it wrongly.

### Update from the physics comparison (section 17)

Section 17 scored the reported tunnel traits against nine physical and neural structures. Three results bear on this framework. Of the spacetime structures, only a throat approached from outside makes the light grow, so among those nine the throat (not a black hole or high-speed analogy) is the right geometry. Sections 40, 64, 75 and 76 have since added rivals that also grow. P6 is formally a Morris–Thorne redshift function $\Phi_{\rm MT}=-\ln N>0$, a potential hill, which in physics would push travellers away; P6 should therefore stay a postulate about experienced time, not a claim about geometry. And the throat gives no point of no return, so section 17 proposes **P8**: below a second threshold $\kappa_r<\kappa_c$ the coupling cannot recover, and boundary reports should track the depth and length of arrest. Sounds and the life review are matched by no geometry and are left to memory and auditory mechanisms. A fifth test follows: throat geometry gives one or two thin rings at the window edge, each about 0.043 times the last, while the cortical model gives several evenly spaced rings.

### Constraint ledger

Against the [physics held fixed](#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6. The throat lives in a representational space (the cortical map), not in physical spacetime, and the framework adds no force, field or energy. | none, unless postulate P7 (access to information through the throat) is assumed, which would bend F3 in the same way as section 13's receiver-only channel. | With P7, the cost of section 13; without it, none. |

### In light of the others

**What only this view says.** Postulates P1 to P7 (and P8 from section 17) give the tunnel a metric with a throat, a coupling $\kappa$ between brain and experience, conserved quantities and free parameters. It is the only section that writes the tunnel as a geometry with numerical predictions: ring spacing, a cap on looming, and an onset when $\kappa<\kappa_c$.

**What it shares.** Section 14's cylinder, as its log map far from the throat. The coupling $\kappa$ plays the role of Kastrup's dissociation strength (section 9) and of a $\Phi$-like quantity (section 2). In section 10's terms it models awareness, not why the stream is experienced. The throat law $b\propto\sqrt{1-\kappa/\kappa_c}$ is the same onset law as sections 4, 14 and 29.

**Where it conflicts.** Section 40: its best new model has something flowing through the throat, which makes the viewpoint speed up toward it, against P4's constant speed. Section 47: a fall into a black hole ends long before this throat could open. Section 17: P6 is formally a Morris-Thorne redshift hill, which pushes an infaller back, against the reported pull. Section 14: the cortical model gives the same far-field geometry with no throat. The sweeps above show the onset comes before loss of consciousness only if $\kappa_c>0.40$.

### Toys

<!-- TOYS 15 -->
