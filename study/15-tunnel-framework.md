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

![Section 15 sensitivity sweeps](../figures/15_tunnel_framework/sensitivity_sweeps.png)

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

Against the [physics held fixed](about.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6. The throat lives in a representational space (the cortical map), not in physical spacetime, and the framework adds no force, field or energy. | none, unless postulate P7 (access to information through the throat) is assumed, which would bend F3 in the same way as section 13's receiver-only channel. | With P7, the cost of section 13; without it, none. |

### In light of the others

**What only this view says.** Postulates P1 to P7 (and P8 from section 17) give the tunnel a metric with a throat, a coupling $\kappa$ between brain and experience, conserved quantities and free parameters. It is the only section that writes the tunnel as a geometry with numerical predictions: ring spacing, a cap on looming, and an onset when $\kappa<\kappa_c$.

**What it shares.** Section 14's cylinder, as its log map far from the throat. The coupling $\kappa$ plays the role of Kastrup's dissociation strength (section 9) and of a $\Phi$-like quantity (section 2). In section 10's terms it models awareness, not why the stream is experienced. The throat law $b\propto\sqrt{1-\kappa/\kappa_c}$ is the same onset law as sections 4, 14 and 29.

**Where it conflicts.** Section 40: its best new model has something flowing through the throat, which makes the viewpoint speed up toward it, against P4's constant speed. Section 47: a fall into a black hole ends long before this throat could open. Section 17: P6 is formally a Morris-Thorne redshift hill, which pushes an infaller back, against the reported pull. Section 14: the cortical model gives the same far-field geometry with no throat. The sweeps above show the onset comes before loss of consciousness only if $\kappa_c>0.40$.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_throat_geometry.py`](../toys/15_tunnel_framework/01_throat_geometry.py) | the proposed "throat" geometry and its link to the log-polar map. |
| 2 | [`02_geodesics_clairaut.py`](../toys/15_tunnel_framework/02_geodesics_clairaut.py) | motion through the throat: geodesics and the conserved spin L. |
| 3 | [`03_first_person_view.py`](../toys/15_tunnel_framework/03_first_person_view.py) | what the traveller sees: the exit's angular size and looming. |
| 4 | [`04_coupling_and_time.py`](../toys/15_tunnel_framework/04_coupling_and_time.py) | opening the throat as brain coupling fails, and subjective time. |
| 5 | [`05_model_discrimination.py`](../toys/15_tunnel_framework/05_model_discrimination.py) | which account of the tunnel do the data favour? A simulator. |

<details>
<summary><b>Level 1: <code>01_throat_geometry.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - the proposed "throat" geometry and its link to the log-polar map.
Status: [Proposed here] (labels as in the README's label table).

PROPOSED FRAMEWORK (section 15): the experiential space near the tunnel is a
2D surface with metric
    ds^2 = d rho^2 + R(rho)^2 d theta^2,   R(rho) = sqrt(rho^2 + b^2),
the spatial slice of an Ellis-Morris-Thorne throat of radius b. Embedded in
3D it is the catenoid-like surface z = b asinh(rho / b). Far from the
throat it is flat; at rho = 0 the circumference is minimal, 2 pi b. A
uniform cylinder (R = b) is conformally the punctured plane via
w = rho / b + i theta -> z = exp(w): exactly the complex-log map that
turns cortical stripes into tunnels (toy 14/01). The toy prints
circumference and embedding height and checks the conformal identity.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def R(rho, b):
    return np.sqrt(rho**2 + b**2)


def main(quick=False):
    b = 1.0
    rho = np.linspace(-5, 5, 401)
    z = b * np.arcsinh(rho / b)
    for r in [0, 0.5, 1, 2, 5]:
        print(f"rho = {r:3.1f}: circumference {2*np.pi*R(r, b):6.2f} (flat plane at same radius would be {2*np.pi*abs(r):6.2f}),"
              f" embedding height {b*np.arcsinh(r/b):.3f}")
    # conformal check: cylinder metric d rho^2 + b^2 d theta^2 equals |dz|^2 / |z|^2 * b^2 for z = exp(rho/b + i theta)
    w = 0.7 + 0.3j
    dw = 1e-6 * (1 + 2j)
    zz = np.exp(w)
    ratio = abs(np.exp(w + dw) - zz)**2 / abs(zz)**2 / abs(dw)**2
    print(f"conformal factor check |dz|^2 / (|z|^2 |dw|^2) = {ratio:.6f} (exactly 1 for the log map)")
    fig = plt.figure(figsize=(11, 4.5))
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    th = np.linspace(0, 2 * np.pi, 60)
    RR, TT = np.meshgrid(rho, th)
    ax.plot_surface(R(RR, b) * np.cos(TT), R(RR, b) * np.sin(TT), b * np.arcsinh(RR / b), alpha=0.6, cmap="viridis")
    ax.set(title="Proposed throat (embedding)", xticks=[], yticks=[], zticks=[])
    ax2 = fig.add_subplot(1, 2, 2)
    ax2.plot(rho, 2 * np.pi * R(rho, b), label="throat circumference")
    ax2.plot(rho, 2 * np.pi * np.abs(rho), "--", label="flat plane")
    ax2.set(xlabel="rho", ylabel="circumference", title="Minimal circle at the throat")
    ax2.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 15/01 -v`:

```text
rho = 0.0: circumference   6.28 (flat plane at same radius would be   0.00), embedding height 0.000
rho = 0.5: circumference   7.02 (flat plane at same radius would be   3.14), embedding height 0.481
rho = 1.0: circumference   8.89 (flat plane at same radius would be   6.28), embedding height 0.881
rho = 2.0: circumference  14.05 (flat plane at same radius would be  12.57), embedding height 1.444
rho = 5.0: circumference  32.04 (flat plane at same radius would be  31.42), embedding height 2.312
conformal factor check |dz|^2 / (|z|^2 |dw|^2) = 1.000001 (exactly 1 for the log map)
```

![the proposed "throat" geometry and its link to the log-polar map](../figures/15_tunnel_framework/01_throat_geometry.png)

*Limits:* Placeholder parameters (b0 = 1); geometry of the proposed framework, not of physical space.

</details>

<details>
<summary><b>Level 2: <code>02_geodesics_clairaut.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - motion through the throat: geodesics and the conserved spin L.
Status: [Proposed here] (labels as in the README's label table).

PROPOSED FRAMEWORK, postulate P4: the viewpoint moves along geodesics of the
throat metric. On any surface of revolution the Clairaut quantity
    L = R(rho)^2 d theta / d s
is conserved (s = path length). Since R >= b, a geodesic with |L| < b
passes through the throat, and one with |L| > b turns back before it.
Paths that pass with L close to b wind around many times near the throat:
the model's version of the reported spiral or rotating motion (the number
of turns grows like ln(1 / |b - L|)). The toy integrates geodesics with
RK4, uses L as a first integral, checks the unit-speed constraint stays
exact, and reports pass/turn and winding.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, savefig, quick_flag  # noqa: E402

B = 1.0


def rhs(y, L):
    rho, th, prho = y
    R2 = rho**2 + B**2
    # unit-speed geodesic: rho' = prho, theta' = L / R^2, prho' = L^2 R R' / R^4 = L^2 rho / R2^2
    return np.array([prho, L / R2, L**2 * rho / R2**2])


def integrate(L, rho0=-6.0, ds=0.005, smax=40.0):
    R2 = rho0**2 + B**2
    prho = np.sqrt(max(0.0, 1 - L**2 / R2))        # unit speed
    y = np.array([rho0, 0.0, prho])
    out = [y]
    for _ in range(int(smax / ds)):
        k1 = rhs(y, L)
        k2 = rhs(y + ds / 2 * k1, L)
        k3 = rhs(y + ds / 2 * k2, L)
        k4 = rhs(y + ds * k3, L)
        y = y + ds / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        out.append(y)
    return np.array(out)


def main(quick=False):
    Ls = [0.0, 0.5, 0.9, 0.99, 0.9999, 1.0001, 1.01, 1.5]
    fig, ax = plt.subplots(figsize=(6, 6))
    for L in Ls:
        Y = integrate(L, ds=0.01 if quick else 0.005)
        rho, th, prho = Y.T
        passed = rho[-1] > 0
        print(f"L = {L:6.4f}: {'passes through' if passed else 'turns back'}; winding {th[-1]/(2*np.pi):.2f} turns; "
              f"speed drift: {left_over(prho[-1]**2 + L**2/(rho[-1]**2+B**2) - 1)}")
        ax.plot(rho, th, label=f"L = {L}")
    ax.axvline(0, color="k", lw=0.8)
    ax.set(xlabel="rho (throat at 0)", ylabel="theta (radians)", title="Geodesics: |L| < b pass, |L| > b turn back")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 15/02 -v`:

```text
L = 0.0000: passes through; winding 0.00 turns; speed drift: rounding only
L = 0.5000: passes through; winding 0.25 turns; speed drift: rounding only
L = 0.9000: passes through; winding 0.63 turns; speed drift: rounding only
L = 0.9900: passes through; winding 1.03 turns; speed drift: rounding only
L = 0.9999: passes through; winding 1.76 turns; speed drift: rounding only
L = 1.0001: turns back; winding 1.76 turns; speed drift: rounding only
L = 1.0100: turns back; winding 1.04 turns; speed drift: rounding only
L = 1.5000: turns back; winding 0.53 turns; speed drift: rounding only
```

![motion through the throat: geodesics and the conserved spin L](../figures/15_tunnel_framework/02_geodesics_clairaut.png)

*Limits:* Placeholder parameters; geodesics of the proposed surface, not of spacetime.

</details>

<details>
<summary><b>Level 3: <code>03_first_person_view.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - what the traveller sees: the exit's angular size and looming.
Status: [Proposed here] (labels as in the README's label table).

PROPOSED FRAMEWORK, postulates P4-P5: light from the far region reaches the
viewpoint along geodesics. A ray leaving the viewpoint at angle alpha to
the throat axis has Clairaut constant L = R(rho0) sin(alpha), and it reaches
the far side only if L < b. So the far region ("the light") fills a disc of
angular radius
    alpha(rho0) = arcsin( b / sqrt(rho0^2 + b^2) ),
surrounded by a ring of directions that wrap around the throat (the "tunnel
walls"). Approaching at constant speed, alpha grows slowly and then
quickly: the light rushes toward and around the traveller, the looming
profile reported in NDE tunnel accounts. The toy computes alpha(t), the
looming rate, and compares the shape with the cortical-wave account
(toy 14/02), where apparent ring speed grows exponentially.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def alpha(rho, b=1.0):
    return np.arcsin(b / np.sqrt(rho**2 + b**2))


def main(quick=False):
    v = 1.0                                       # throat radii per second (free parameter)
    t = np.linspace(0, 9.99, 400 if quick else 2000)
    rho = -10 + v * t                             # approach from rho = -10
    a = np.degrees(alpha(rho))
    da = np.gradient(a, t)
    for tt in [0, 5, 8, 9, 9.9]:
        i = np.argmin(abs(t - tt))
        print(f"t = {tt:4.1f} s (rho = {rho[i]:6.2f}): exit radius {a[i]:5.1f} deg, growing {da[i]:6.1f} deg/s")
    print(f"at the throat the 'light' fills a hemisphere (alpha = {np.degrees(alpha(0.0)):.0f} deg)")
    print(f"looming rate is capped at v / b = {np.degrees(v / 1.0):.1f} deg/s at the throat; the cortical-wave account "
          "has no cap (exponential growth), a difference reports of speed could test")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(t, a)
    ax[0].set(xlabel="time (s)", ylabel="angular radius of the exit (deg)", title="Looming exit (proposed throat)")
    ax[1].plot(rho, da)
    ax[1].set(xlabel="rho", ylabel="d alpha / dt (deg/s)", title="Looming rate peaks at the throat")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 15/03 -v`:

```text
t =  0.0 s (rho = -10.00): exit radius   5.7 deg, growing    0.6 deg/s
t =  5.0 s (rho =  -5.00): exit radius  11.3 deg, growing    2.2 deg/s
t =  8.0 s (rho =  -2.00): exit radius  26.6 deg, growing   11.5 deg/s
t =  9.0 s (rho =  -1.00): exit radius  45.0 deg, growing   28.7 deg/s
t =  9.9 s (rho =  -0.10): exit radius  84.3 deg, growing   56.7 deg/s
at the throat the 'light' fills a hemisphere (alpha = 90 deg)
looming rate is capped at v / b = 57.3 deg/s at the throat; the cortical-wave account has no cap (exponential growth), a difference reports of speed could test
```

![what the traveller sees: the exit's angular size and looming](../figures/15_tunnel_framework/03_first_person_view.png)

*Limits:* Placeholder parameters (v = 1, b = 1); only the cap v / b is a shape (see the sweeps). The throat is frozen here, which the framework's own P3 does not allow: with b opening there is no cap at onset at all, and toy 15.4 prices what is left of it.

</details>

<details>
<summary><b>Level 4: <code>04_coupling_and_time.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - opening the throat as brain coupling fails, and subjective time.
Status: [Proposed here] (labels as in the README's label table).

PROPOSED FRAMEWORK, postulates P2, P3 and P6:
  * the brain couples experience to its local region with strength kappa;
  * below a critical kappa_c the throat opens, with radius
        b(kappa) = b0 sqrt( max(0, 1 - kappa / kappa_c) )
    (the generic form near a continuous transition);
  * subjective time runs at rate 1 / N(rho) relative to clock time, with
        N(rho) = R^2 / (R^2 + l^2),  R^2 = rho^2 + b^2,
    so time stretches near the throat (reports of "timelessness").
kappa(t) is taken from the oxygen curve of toy 14/05 (kappa = oxygen
fraction), so the onset is tied to physiology. The toy prints onset time,
throat size and clock versus subjective duration of the passage. The
parameters b0, kappa_c and l are free and must be fitted; the shapes are
the prediction.

It also prices what the opening throat does to the looming cap of toy 15.3,
which is a correction of 25 December 2026. That cap, v / b, was derived with
the throat radius held fixed. Here b is growing while the viewpoint approaches,
so the angular radius alpha = atan2(b, -rho) has a second term,

    d alpha / dt = (b rho_dot - rho b_dot) / (rho^2 + b^2),

and the b_dot part is missing from the frozen result. The peak rate over an
approach is then set by the radius at the moment of passage rather than by b0,
and since b has not finished growing it can exceed v / b0 severalfold. The cap
is still a cap, but it is a cap at v / b(passage), which the framework does not
choose freely: it follows from kappa(t). The toy prints the ratio.

Two further conflicts belong with it and are recorded rather than resolved.
The units note calls v a speed in throat radii per second of EXPERIENCED time,
while this toy advances rho with CLOCK time; the two differ by the same factor
1/N that the section reports as time stretch, and running the passage the other
way changes the clock duration by about a fifth. And the square-root opening is
called the generic form near a continuous transition, which is mean-field
behaviour and not universal.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def main(quick=False):
    b0, kappa_c, ell, v = 1.0, 0.6, 1.0, 0.5
    dt = 0.01 if quick else 0.002
    t = np.arange(0, 40, dt)
    kappa = np.exp(-t / 7.0)
    b = b0 * np.sqrt(np.clip(1 - kappa / kappa_c, 0, None))
    onset = t[np.argmax(b > 0)]
    print(f"throat opens when kappa < {kappa_c}: at t = {onset:.1f} s after arrest; b reaches "
          f"{b[np.argmin(abs(t - 10))]:.2f} by 10 s and {b[-1]:.2f} by 40 s")
    rho = np.where(t >= onset, -5 + v * (t - onset), -5)
    R2 = rho**2 + b**2
    N = np.where(t >= onset, R2 / (R2 + ell**2), 1.0)
    subj = np.cumsum(dt / N)
    passage = (t >= onset) & (rho <= 5)
    clock = passage.sum() * dt
    subjective = np.sum(dt / N[passage])
    print(f"passage from rho = -5 to +5: clock time {clock:.1f} s, subjective time {subjective:.1f} s "
          f"(x{subjective/clock:.1f})")
    print(f"peak time stretch at the throat: x{1 / N[passage].min():.1f}")

    alpha = np.arctan2(b, np.maximum(-rho, 0.0))
    rate = np.gradient(alpha, t)
    approach = (t > onset + 1e-9) & (rho < 0)
    settled = approach & (t > onset + 0.5)
    b_pass = b[np.argmin(np.abs(rho))]
    rho_dot = np.gradient(rho, t)
    b_dot = np.gradient(b, t)
    check = (b * rho_dot - rho * b_dot) / (rho ** 2 + b ** 2)
    worst = float(np.abs(check[settled] - rate[settled]).max())
    assert worst < 1e-3, worst

    print("looming, with the throat opening as P3 says it does:")
    print("  the frozen calculation of toy 15.3 gives d alpha / dt = v b / (rho^2 + b^2),")
    print(f"  capped at v / b. Here b is growing too, so the rate is")
    print("    (b rho_dot - rho b_dot) / (rho^2 + b^2),")
    print(f"  which matches the numerical derivative to {worst:.1e} rad/s once the opening")
    print("  transient is past.")
    print("  AT THE OPENING THERE IS NO CAP AT ALL. P3 opens the throat as")
    print("  b = b0 sqrt(1 - kappa/kappa_c), so at the moment it opens b_dot diverges like")
    print("  1/sqrt(t - t_onset), and with rho still far away the rate goes with it. The")
    print("  peak measured over the whole approach is therefore set by the time step and")
    print("  not by the physics, and no figure for it is printed here for that reason:")
    print("  halving the step raises it every time, which is what a divergence looks like")
    print("  on a grid. What the framework predicts at onset is a flash, not a cap.")
    print(f"  After the first half second the rate is capped, and the cap is v / b at")
    print(f"  passage ({np.degrees(v / b_pass):.1f} deg/s here), not v / b0 "
          f"({np.degrees(v / b0):.1f} deg/s): the ratio is "
          f"{rate[settled].max() / (v / b_pass):.2f}.")
    print("  Both halves are corrections of 25 December 2026. Toy 15.3's cap was derived")
    print("  with b held fixed and the section quoted it as a prediction of the coupled")
    print("  model, which it is not.")

    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(t, kappa, label="coupling kappa")
    ax[0].plot(t, b, label="throat radius b")
    ax[0].axhline(kappa_c, color="k", ls=":", lw=0.8)
    ax[0].set(xlabel="time after arrest (s)", title="Throat opens below kappa_c")
    ax[0].legend()
    ax[1].plot(t, subj, label="subjective time")
    ax[1].plot(t, t, "k:", label="clock time")
    ax[1].set(xlabel="clock time (s)", ylabel="subjective time (s)", title="Time stretches near the throat")
    ax[1].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 15/04 -v`:

```text
throat opens when kappa < 0.6: at t = 3.6 s after arrest; b reaches 0.77 by 10 s and 1.00 by 40 s
passage from rho = -5 to +5: clock time 20.0 s, subjective time 26.5 s (x1.3)
peak time stretch at the throat: x2.3
looming, with the throat opening as P3 says it does:
  the frozen calculation of toy 15.3 gives d alpha / dt = v b / (rho^2 + b^2),
  capped at v / b. Here b is growing too, so the rate is
    (b rho_dot - rho b_dot) / (rho^2 + b^2),
  which matches the numerical derivative to 2.5e-07 rad/s once the opening
  transient is past.
  AT THE OPENING THERE IS NO CAP AT ALL. P3 opens the throat as
  b = b0 sqrt(1 - kappa/kappa_c), so at the moment it opens b_dot diverges like
  1/sqrt(t - t_onset), and with rho still far away the rate goes with it. The
  peak measured over the whole approach is therefore set by the time step and
  not by the physics, and no figure for it is printed here for that reason:
  halving the step raises it every time, which is what a divergence looks like
  on a grid. What the framework predicts at onset is a flash, not a cap.
  After the first half second the rate is capped, and the cap is v / b at
  passage (32.9 deg/s here), not v / b0 (28.6 deg/s): the ratio is 1.00.
  Both halves are corrections of 25 December 2026. Toy 15.3's cap was derived
  with b held fixed and the section quoted it as a prediction of the coupled
  model, which it is not.
```

![opening the throat as brain coupling fails, and subjective time](../figures/15_tunnel_framework/04_coupling_and_time.png)

*Limits:* Placeholder parameters; onset before loss of consciousness holds only for kappa_c > 0.40 (see the sweeps). The looming block prints no peak rate, because the opening diverges and any peak over the whole approach is set by the time step; only the settled rate after the opening is physical. The viewpoint advances in clock time while P6 stretches experienced time, and which one P4 means is unsettled: the other reading shortens the passage by about a fifth.

</details>

<details>
<summary><b>Level 5: <code>05_model_discrimination.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - which account of the tunnel do the data favour? A simulator.
Status: [Proposed here] (labels as in the README's label table).

Two models make different predictions on four observable tests:

  test                                          cortical model   throat model
  T1 tunnel rate in congenitally blind NDErs    low  (0.05)      as sighted (0.30)
  T2 tunnel rate with drugs/flicker, no arrest  as arrest (0.30) low (0.05)
  T3 hidden-target identification (4 choices)   chance (0.25)    above (0.40)
  T4 ring spacing uniform in ln(eccentricity)   yes (0.90)       no (0.30)

The numbers are placeholders chosen to make the models distinct; the
literature does not yet pin them down (blind NDErs: few, mixed reports;
hidden targets: AWARE studies have so far had too few cases to test).
The toy simulates data from each model in turn, computes the log Bayes
factor from binomial likelihoods as reports accumulate, and prints how many
reports each test needs on its own to reach strong evidence (|ln BF| >
ln 30), both for the placeholder gap and for models only a quarter as far
apart. With large gaps a handful of well-documented cases per test would
decide; with subtle gaps the hidden-target test needs hundreds, which is
why it has not been settled.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

TESTS = ["T1 blind", "T2 drugs", "T3 targets", "T4 log spacing"]
CORTICAL = np.array([0.05, 0.30, 0.25, 0.90])
THROAT = np.array([0.30, 0.05, 0.40, 0.30])


def loglik(k, n, p):
    return k * np.log(p) + (n - k) * np.log(1 - p)


def reports_needed(pc, pt, gen, reps, nmax=3000):
    """Median reports (one test alone) until |ln BF| > ln 30, data from the cortical model."""
    obs = gen.random((reps, nmax)) < pc
    k = np.cumsum(obs, axis=1)
    n = np.arange(1, nmax + 1)
    lbf = loglik(k, n, pc) - loglik(k, n, pt)
    hit = np.abs(lbf) > np.log(30)
    first = np.where(hit.any(1), hit.argmax(1) + 1, nmax)
    return np.median(first)


def main(quick=False):
    gen = rng(115)
    nmax = 300
    reps = 100 if quick else 1000
    fig, ax = plt.subplots(figsize=(7, 4))
    for truth_name, truth in [("cortical", CORTICAL), ("throat", THROAT)]:
        traj = np.zeros(nmax)
        for _ in range(reps):
            obs = gen.random((nmax, 4)) < truth
            k = np.cumsum(obs, axis=0)
            n = np.arange(1, nmax + 1)[:, None]
            traj += (loglik(k, n, CORTICAL) - loglik(k, n, THROAT)).sum(1)
        traj /= reps
        print(f"all four tests, data from the {truth_name} model: mean ln BF(cortical:throat) after {nmax} "
              f"reports per test = {traj[-1]:.0f}")
        ax.plot(np.arange(1, nmax + 1), traj, label=f"data generated by {truth_name} model")
    subtle = CORTICAL + 0.25 * (THROAT - CORTICAL)        # models only a quarter as far apart
    print("reports needed per test on its own (strong evidence, cortical model true):")
    for i, name in enumerate(TESTS):
        big = reports_needed(CORTICAL[i], THROAT[i], gen, reps // 2)
        small = reports_needed(CORTICAL[i], subtle[i], gen, reps // 2)
        print(f"  {name:15s}: placeholder gap {big:5.0f}; quarter-size gap {small:5.0f}")
    ax.axhline(np.log(30), color="k", ls=":")
    ax.axhline(-np.log(30), color="k", ls=":")
    ax.set(xlabel="reports per test", ylabel="mean ln BF (cortical : throat)", title="Discriminating tunnel models")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 15/05 -v`:

```text
all four tests, data from the cortical model: mean ln BF(cortical:throat) after 300 reports per test = 411
all four tests, data from the throat model: mean ln BF(cortical:throat) after 300 reports per test = -485
reports needed per test on its own (strong evidence, cortical model true):
  T1 blind       : placeholder gap    12; quarter-size gap   115
  T2 drugs       : placeholder gap     9; quarter-size gap   275
  T3 targets     : placeholder gap    53; quarter-size gap   754
  T4 log spacing : placeholder gap     4; quarter-size gap    37
```

![which account of the tunnel do the data favour? A simulator](../figures/15_tunnel_framework/05_model_discrimination.png)

*Limits:* Placeholder report rates for both models; the numbers of reports scale with how far apart the models are.

</details>
