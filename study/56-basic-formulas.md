## 56. The basic formulas, and one new term in each

**Status: mixed, and marked line by line.** The formulas under *Known* are **Established** as mathematics, whatever one thinks of the theory they serve. The terms under *New* are **Speculative** and proposed here **[P]**.

### Plain summary

Twelve theories in this study rest on a formula that can be written on one line. This section sets each one out as plainly as possible, sharpens it where a better form is known, and then adds **one** term nobody seems to have tried. Every new term follows the same rules: the units still work, the old formula comes back exactly when the term is switched off (checked in toy 56.1), and a number comes out. Then comes the part that matters: what it would mean if nature really used it.

The new terms are not claims. They are the smallest change that turns each theory into a different one.

### Core formula: the known one, with one thing added

$$\text{new}(x;\ s)\ \longrightarrow\ \text{known}(x)\quad\text{as}\quad s\to0$$

- $x$: whatever the theory is about; $s$: the strength of the one added thing. Where a new rule has no zero of its own, as in 2 and 6, the known rule comes back at a limit instead ($\beta\to\infty$, $M\to1$).
- **[P]** Each of the twelve below has this form, and each gives its size as a number.

### 1. The workspace: awareness as a fire that catches

**Known [E].** Activity $x$ in a workspace feeds back on itself:

$$\tau\frac{dx}{dt}=-x+S(wx+I-\theta)$$

- $\tau$: how fast activity fades alone (0.02 s). $w$: strength of the feedback. $I$: the input. $\theta$: the threshold. $S$: a smooth step from 0 to 1.
- *Sharper:* close to the threshold input $I_c$ the time to catch grows as $1/\sqrt{I-I_c}$. So faint things are not only missed more often, they are also seen later.

**New [P]: the answer is late.** A share $b$ of the feedback has to travel, and comes back after a delay $\Delta$:

$$\tau\dot x=-x+S\big(w(1-b)\ x(t)+w\ b\ x(t-\Delta)+I-\theta\big)$$

**Number.** With half the feedback 50 ms late, catching takes 106 ms and not 48 (toy 56.1). With six tenths travelling and answers 100 ms late, a flash must last 224 ms, so one that is over before its own echo comes back dies. That holds only while three tenths or more of the feedback travels. At two tenths the quick part holds the light by itself, and a flash of 75 ms lasts (toy 56.2).

**If it is true,** and if most of the feedback does travel, awareness is a thing meeting its own answer. The size of a brain sets the length of its *now*, bigger heads live in longer moments, and an unconscious flash is one that was gone before its answer came home. Shorten the wires and more of the world gets in.

**What is known.** Workspace models with delays between areas exist. Making the delay the thing that decides what is seen was not found in small searches.

### 2. Integrated information: who counts as a subject

**Known [E as maths, C as theory].** $\Phi(S)$ measures how much a set of parts $S$ does as a whole beyond what its pieces do. Exclusion then says that only the largest wins:

$$\text{subject}=\arg\max_S\Phi(S)$$

- *Sharper:* the working rule is a set of local winners, no two overlapping (section 7).

**New [P]: a soft maximum.** Every overlapping whole gets a share of being the subject:

$$p(S)=\frac{\Phi(S)^\beta}{\sum_{S'}\Phi(S')^\beta},\qquad n_\text{subjects}=e^{-\sum p\ln p}$$

- $\beta$ says how strictly the largest wins. $\beta\to\infty$ is the known rule, except that wholes that tie for largest share equally.
- *Limits.* No value may be below zero, which the integration measures of section 2 respect and some others don't. If every $\Phi$ is zero the formula is $0/0$ and says nothing; here that is read as no subject at all.

**Number.** An intact pair of halves holds 1.00 subjects under the strict rule, 1.02 at $\beta=6$ and 1.82 at $\beta=2$. Cutting the bridge flips the strict rule at one third of its strength. The soft one changes smoothly, and passes three on the way, when the whole and the two halves count equally. Crowds are its weak point. Let 100 lesser wholes, each a third as integrated, overlap the largest: it keeps 88 % at $\beta=6$ and 8 % at $\beta=2$. With 10,000 of them it keeps 7 % even at $\beta=6$ (toy 56.3). A brain holds far more overlapping sets than that, so a main you needs a $\beta$ that grows with the crowd, or a rule for which sets to count.

**If it is true.** You share your head. There is a main you and fainter ones beside it, all the time, and $\beta$ says how faint. Hypnosis, multiple personalities, the feeling of arguing with yourself and the second voice in a split brain become changes in one number. It would also let one mind sit partly inside another.

**What stands against it.** Exclusion was put in because experience seems to have one definite edge.

### 3. Gravity-timed collapse

**Known [S as physics, E as arithmetic].** Penrose's proposal gives a quantum state spread over two places a lifetime

$$\tau=\frac{\hbar}{E_G}$$

- $E_G$: the gravitational energy of the difference between the two arrangements, in joules. More mass or more spread, shorter life.
- *Sharper:* as a rate, $\Gamma=E_G/\hbar$, it adds to every other cause of collapse, and the fastest one wins. In a warm brain that is contact with water by a very wide margin (section 8).

**New [P]: being joined speeds it.**

$$\Gamma=\frac{E_G}{\hbar}\ (1+\kappa\ \Phi)$$

- $\Phi$: how integrated the system is, in bits. $\kappa$: a new constant of nature, per bit.

**Number.** One neuron's billion tubulins would take 250 s to collapse by gravity. To do it in one 25 ms moment the rate must rise ten thousand times, so $\kappa\Phi\approx10^4$.

**If it is true.** Mind would act on matter in the only place quantum theory leaves open, the moment of outcome. An integrated system would make the world definite faster than a pile of the same mass. That could be weighed: two equal quantum devices, one richly wired and one not, losing their quantum state at different speeds. It would be the first new law of physics with mind in it.

**What it breaks.** That depends on what $\Phi$ is read from. If it belongs to the wiring and stays put, nothing until measured, though quantum devices of growing size show no such speeding, and their wiring is known. If it is worked out from the quantum state itself, the rate depends on the state, the rule is no longer linear, and rules like that in general let messages outrun light (section 22). The number also takes $E_G$ to grow in step with the count of tubulins. Others have tied collapse to integrated information (section 3). What is added here is the plain sum with gravity.

### 4. Linked rhythms

**Known [E].** Rhythms that pull on each other fall into step:

$$\dot\theta_i=\omega_i+\frac KN\sum_j\sin(\theta_j-\theta_i)$$

- $\theta_i$: where rhythm $i$ is in its cycle. $\omega_i$: its own pace. $K$: strength of the links.
- *Sharper:* step begins suddenly, at $K_c=2/(\pi g(0))$, where $g(0)$ is how crowded the paces are around their middle.

**New [P]: links that answer back the other way.** Take two linked parts that each fade by themselves. Let the pull between them be $q$ and a one-way part be $a$, so that one chases as the other flees: $\dot x=-px+(q+a)y$ and $\dot y=(q-a)x-py$. The pair turns at $\Omega=\sqrt{a^2-q^2}$ once $a>q$. This is a linear pair and not the sine formula above. Put the same $a$ into two rhythms linked by sines and it drops out of the gap between them, so nothing starts at $a=q$.

**Number.** Nothing at $a=q$, and $1.73\ q$ at twice.

**If it is true.** Waking is the moment steering beats pulling. The full story, and the test in mice that it failed, is theory 2 in [section 57](57-new-theories.md#57-new-theories-from-crossing-the-old-ones). The mathematics is known in active matter; tying its threshold to awareness was not found elsewhere.

### 5. Free energy and the length of a moment

**Known [E as maths].** A brain keeps its guesses close to the world by lowering

$$F=\underbrace{D_{KL}[q\ \Vert\ p]}_{\text{how far the guess moved}}-\underbrace{\langle\ln p(\text{senses}\mid\text{guess})\rangle}_{\text{how well it fits}}$$

- In nats. Lowering $F$ by settling: $F(t)=F_0e^{-t/\tau}$.
- *Sharper:* **erasing** a nat of record costs at least $kT$, $4.3\times10^{-21}$ J at body heat (Landauer). A change of belief that throws nothing away has no such floor. $F$ here counts nats of misfit and isn't energy, so a price in joules needs that extra step.

**New [P]: felt time has a price.** Each second of experience costs $c$ nats, so a moment should last only as long as it pays:

$$F_\text{total}(t)=F_0e^{-t/\tau}+c\ t\quad\Rightarrow\quad T^\ast=\tau\ln\frac{F_0}{c\ \tau}$$

**Number.** With $\tau=0.1$ s, $F_0=10$ nats and $c=5$ nats a second, the best moment is 0.30 s (toy 56.5). Cheaper time gives longer moments, 0.53 s at a tenth of the price. The formula needs $F_0>c\ \tau$. At 100 nats a second here the price eats the whole gain, and the best moment is zero.

**If it is true.** The length of *now* is a bargain, struck by every creature for itself. Surprise lengthens it, since there is more to settle, which is what people report of shocks. Boredom is the brain refusing to pay. A mind for which time cost nothing would live in one endless moment.

### 6. Knowing that you know

**Known [E].** How well someone tells signal from noise is $d'=z(H)-z(F)$, from hits $H$ and false alarms $F$. How well their confidence tracks it is $\text{meta-}d'$, and $M=\text{meta-}d'/d'$.

- *Sharper:* $M$ is a ratio, so it can be compared between easy and hard tasks.

**New [P]: a ladder.** Each further look inward keeps the same share:

$$d'_k=d'\ M^k,\qquad k_\text{max}=\frac{\ln(d'/d'_\text{min})}{\ln(1/M)}$$

**Number.** From a clear view ($d'=2$) down to near guessing (0.5) there are 6.2 rungs at $M=0.8$, and 13.2 at 0.9. The ladder needs $0\lt M\lt 1$. At $M=0$ there is no first rung, at $M=1$ there is no last one, and above 1, which a ratio is free to reach, each look would sharpen the one before and the formula means nothing.

**If it is true.** Self-awareness has a height, it can be measured, and it can be trained. Consciousness is the ground the ladder stands on and does not need it. Anyone who loses a little at each look runs out of rungs.

**Close to it.** Tasks asking for confidence in one's confidence exist, and one paper on it could not be opened, so how new the formula is stays open.

### 7. The loop, and what comes back

**Known [E].** A signal of strength 1 that is fed back with strength $w$, below 1, builds up to

$$G=\frac1{1-w}$$

- *Sharper:* it also takes $1/(1-w)$ times as long to build. Strong loops are loud and slow.

**New [P]: it comes back changed.** Each lap turns the signal by an angle $\vartheta$ in the space of what it means:

$$G=\frac1{|1-we^{i\vartheta}|}$$

**Number.** At $w=0.9$ a clean loop echoes 10 times. If each lap turns it by 30° it echoes 2.0 times.

**If it is true.** What stays in mind is what comes home the same. Meaning is whatever survives the trip. Everything else is thought once and lost. Repeating a word until it goes dead would be the angle growing. A mantra would be a signal chosen so that its angle is zero.

### 8. How long a quantum state lives in a warm brain

**Known [E].** Tegmark's estimate for ions in a firing cell:

$$\tau_\text{dec}\approx\frac{\sqrt{m(kT)^3}}{Ng^2q^4n}\approx5\times10^{-20}\text{ s}$$

- *Sharper:* it grows as $T^{3/2}$, so cooling makes it **shorter**.

**New [P]: a gap that protects.** If the state sits behind an energy barrier $\Delta$, as in the matter used for some quantum computers, then

$$\tau=\tau_\text{dec}\ e^{\Delta/kT}$$

**Number.** For 25 ms at body heat, $\Delta=1.09$ eV. That is about a quarter of a typical chemical bond, and 41 times the energy of heat.

**If it is true.** The strongest argument against quantum minds would turn into a search with a number on it: find something in cells with a gap of one electronvolt. And it makes a prediction with the sign reversed: cooling would **lengthen** quantum life and not shorten it. Cold water, deep hibernation and cooled patients would hold their quantum states better. Living things would have found a room-temperature quantum computer three billion years before we looked for one.

**What stands against it.** The exponential is standard for errors that have to *pay* the gap, by lifting the state over it with heat. It does nothing against the commoner way to lose a quantum state, where the surroundings learn which state it is and no energy changes hands. Passing ions do just that here. So a gap helps only if the two states also look the same from nearby, which is what the matter used for quantum computers is built for, and it has to be built. The time in front of the exponential is a guess too. No tissue is known to have either.

### 9. Conscious agents

**Known [E as maths, S as theory].** Hoffman's agents are a chain: experience, decision, action, world, experience. One lap is $E=DAP$, a table of odds. Memory fades as $|\lambda_2|^n$ after $n$ laps, where $\lambda_2$ is the table's second eigenvalue.

- *Sharper:* memory in laps is $-1/\ln|\lambda_2|$, so an agent has a natural attention span.

**New [P]: a common well.** A share $\varepsilon$ of every step is drawn from one source that all agents share:

$$E'=(1-\varepsilon)E+\varepsilon\ \mathbf 1\pi^{\mathsf T}$$

- $\mathbf 1\pi^{\mathsf T}$ is a table whose rows are all the same odds $\pi$. Each row of $E$ adds to 1, and the chain has one settled state, so $\lambda_2$ is below 1.

**Number.** With $\lambda_2=0.6$ and $\varepsilon=0.3$, memory falls from 2.0 laps to 1.2, because the well shrinks $\lambda_2$ to $(1-\varepsilon)\lambda_2$, whatever $\pi$ is.

**If it is true.** Agents that never meet share their habits, and that is all the formula gives. Two of them agree no more than luck if each draws for itself. To agree they need one thing more, that the well hands both **the same draw**. With that added, two two-way agents agree 55 % of the time if they draw at moments of their own, and 70 % if at the same moment, where luck is 50 % (toy 56.1). The price is forgetting: the nearer the source, the less of one's own past one keeps. That matches the reports: loss of self and sense of a shared mind arrive together. It would also make the shared mind testable, as agreement between strangers that rises as their own memory falls.

### 10. Adding up small minds

**Known [E as counting].** If every part has a mind there are $N$ of them, and their random signs add to $\sqrt N$ and not $N$ (toy 7.1).

**New [P]: count by time.**

$$N(T)=\sum_ke^{-\lambda_kT}$$

- $\lambda_k$: settling rates of the wiring, per second. $N(0)$ is the number of parts, the old count. $N(\infty)$ is the number of joined pieces.

**Number.** 82 regions of a human brain count as 3.1 after 0.3 s and as one after a few seconds.

**If it is true.** "How do small minds make a big one?" has an answer: slowly. This is theory 1 in section 57, and the sum is a standard tool in geometry. Using it to count minds was not found elsewhere.

### 11. Feeling

**Known [E as definition, C as theory].** $V=-dF/dt$: things feel good while they are getting better.

- *Sharper:* over any stretch of time feelings add to $F_\text{start}-F_\text{end}$, whatever happened between.

**New [P]: a turning part.** Let feeling also depend on which need is being met while which other one waits:

$$V\ dt=-dF+\tfrac r2\ (v_1\ dv_2-v_2\ dv_1)$$

- $v_1,v_2$: two needs, scaled to have no units. $r$: strength of the new part, in the units of $F$.

**Number.** With $r=0.5$ a day in which two needs rise and are met out of step leaves $+0.57$, which is $r$ times the area it encloses (1.13). Reversed, it leaves $-0.57$. The known formula leaves 0 (toy 56.4).

**If it is true.** Happiness is partly a direction. See theory 14 in section 58.

### 12. At what size do causes live?

**Known [E as counting].** A group of $k$ on-off cells read only by its total can be set to $k+1$ levels, or $\log_2(1+k)$ bits. Per cell that falls as $k$ grows, so by this count single cells always win. Causal emergence (Hoel) shows that with **noise** larger units can win.

**New [P]: a fixed cost for being a unit.** A unit needs upkeep worth $c$ cells whatever its size:

$$\text{bits per cell}=\frac{\log_2(1+k)}{k+c}$$

**Number.** With $c=100$ cells the best unit has 37. That is what the chosen price gives and no forecast about brains: 7 cells at $c=10$, 15 at 30, 85 at 300 and 225 at 1,000. If upkeep also grows as $k^{0.8}$ or $k^{1.2}$ it is 93 or 20 (toy 56.1). What does not depend on the price is that there is one best size.

**If it is true.** There is a natural size for a thing that does things, set by the price of being one. Below it, parts are too dear; above it, too clumsy. Cortex's small columns, committees, companies and perhaps selves would share one formula, each with its own price. And it would end an old argument: causes do not live at the bottom or at the top but at the size that pays.

### The twelve together

| theory | the new term says |
|---|---|
| workspace | awareness meets its own answer |
| integration | the largest does not win outright |
| collapse | being joined makes the world definite |
| rhythms | steering must beat pulling |
| free energy | felt time is paid for |
| self-knowledge | each look inward costs a share |
| loops | meaning is what comes home unchanged |
| quantum life | a gap can hold off the heat |
| agents | there is one well |
| combination | how many depends on how long |
| feeling | order counts |
| scale | being a unit has a price |

Read down the right-hand column and three themes repeat: **time** (1, 5, 7, 10), **price** (5, 6, 12) and **direction** (4, 7, 11). The known theories mostly leave all three out. That is the best single hint this exercise gave about where a missing piece might be, and sections 57 and 58 follow it.

### Predictions and falsifiers

- **[P]** **Late answers (1).** A flash that ends before its own answer returns should not be seen. **Falsifier:** cooling or slowing the links between areas by 20 % leaves the shortest visible flash unchanged.
- **[P]** **Joined things collapse sooner (3).** **Falsifier:** two quantum devices of equal mass, one richly wired and one not, lose their state at the same rate to within 1 part in 100 once ordinary disturbance is subtracted.
- **[P]** **A protecting gap (8).** Cooling should lengthen a protected state and shorten an unprotected one. **Falsifier:** no tissue holds a gap within a factor of two of 1.09 eV around its quantum states.
- **[P]** **The ladder (6).** Confidence in one's confidence should lose the same share again. **Falsifier:** the second rung keeps a share more than 0.1 away from the first in 100 people.
- **[P]** **The price of a unit (12).** Bits per cell should peak at one group size. **Falsifier:** recordings read by group totals show bits per cell falling steadily from 1 cell upward, with no peak below 1,000.

### Evidence for

- **Textbook.** **[E]** The twelve known formulas are standard mathematics, and each new one gives its known one back when the added term is switched off (toy 56.1). Gravity-timed collapse is set out in section 1, linked rhythms in section 4, agents in section 9 and the scale of causes in section 10.
- **[E]** No evidence supports any of the twelve new terms. One of them, the steering in 4, was tested on recordings and missed ([section 57](57-new-theories.md#57-new-theories-from-crossing-the-old-ones)).

### Criticism

- **[P]** Any formula can take one more term. Seven of the twelve (1, 2, 5, 6, 8, 9 and 12) hold only inside the limits written beside them. A term that brings the old answer back at zero has passed a low bar and no more.
- **[P]** Nine of the twelve numbers (1, 2, 4, 5, 6, 7, 9, 11 and 12) use strengths chosen here. They show size and direction and are not predictions.
- **[P]** "Not found elsewhere" rests on small searches, a few for each term.

### Constraint ledger

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for 1, 2, 4 to 8 and 10 to 12 | 3 adds a constant to quantum theory and, by how outcomes are chosen, touches F4 and F5; 9 read literally strains F2 and not F1, since agreement with a common source carries no message | 5 and 12 charge for time and for being a unit, and nobody has seen the bill |

### In light of the others

**What only this section says.** Written side by side, the known formulas mostly leave out time, price and direction, and each of the three can be put back with one term.

**What it shares.** The known halves are those of section 2 (integration), section 5 (the workspace), section 6 (free energy), section 7 (combination), section 8 (quantum life in warm matter), section 25 (knowing that you know), section 26 (loops) and section 28 (feeling), each set out there. The homes of the other four stand under Evidence for. Section 3 has collapse tied to integration, the nearest thing to the new term in 3. Sections 57 and 58 follow the new terms into theories.

**Where it conflicts.** With section 2, whose rule that only the largest whole counts is replaced here by a share for every whole. With section 8's own estimate, if a protecting gap exists.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_twelve_formulas.py`](../toys/56_basic_formulas/01_twelve_formulas.py) | twelve known formulas, each with one new term. |
| 2 | [`02_late_answers.py`](../toys/56_basic_formulas/02_late_answers.py) | a workspace that has to wait for its answers. |
| 3 | [`03_shared_subjects.py`](../toys/56_basic_formulas/03_shared_subjects.py) | one mind or two, when the largest need not win outright. |
| 4 | [`04_leftover_feelings.py`](../toys/56_basic_formulas/04_leftover_feelings.py) | whether a day of feelings has to cancel out. |
| 5 | [`05_moments_and_mirrors.py`](../toys/56_basic_formulas/05_moments_and_mirrors.py) | how long a moment should last, and how deep self-knowledge can go. |

<details>
<summary><b>Level 1: <code>01_twelve_formulas.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - twelve known formulas, each with one new term.
Status: [Proposed here].

Every panel starts from a formula that is already in use and adds one term. The toy checks
that each new version returns the known answer when its term is switched off, works out one
number, and draws both. The known curves are established. The added terms are speculation.
At the end it shows what two of the numbers rest on: the best size of a unit follows the price chosen for it,
and strangers who share a source agree only if it hands them the same draw.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, QE, np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, clean, minds, rates, wiring  # noqa: E402


def ignite(drive, b=0.0, late=0.05, tau=0.02, w=1.0, th=0.5, soft=0.08, dt=0.0005):
    """Workspace: time to light up, with a share b of the feedback arriving only after `late` seconds."""
    k = int(late / dt)
    x = np.zeros(int(1.0 / dt) + k)
    for i in range(k, len(x) - 1):
        x[i + 1] = x[i] + dt / tau * (-x[i] + 1 / (1 + np.exp(-(w * (1 - b) * x[i] + w * b * x[i - k] + drive - th) / soft)))
        if x[i + 1] > 0.5:
            return (i + 1 - k) * dt
    return np.nan


def subjects(beta, phi=(1.38, 0.46, 0.46)):
    """Integrated information: effective number of subjects when the maximum wins only softly."""
    p = (np.array(phi) / max(phi)) ** beta
    p /= p.sum()
    p = p[p > 1e-300]
    return np.exp(-(p * np.log(p)).sum())


def collapse(units, gain=0.0):
    """Gravity-timed collapse of `units` tubulins; toy 1.2 needs 1e13 for 25 ms. gain multiplies the rate as (1 + gain)."""
    return 0.025 * 1e13 / units / (1 + gain)


def pair_turn(a, q=1.0):
    """Two linked parts: how fast they go round when the steer is a and the pull is q."""
    return np.sqrt(np.maximum(a * a - q * q, 0))


def moment_cost(t, price, start=10.0, tau=0.1):
    """Free energy left after settling for t seconds, plus a price per second of felt time."""
    return start * np.exp(-t / tau) + price * t


def know(depth, keep, d=2.0):
    """How well a person tells right from wrong at each level of thinking about thinking."""
    return d * keep ** depth


def echo(angle, w=0.9):
    """Gain of a loop of strength w whose signal comes back turned by an angle."""
    return 1 / np.abs(1 - w * np.exp(1j * angle))


def lifetime(temp, gap_ev=0.0, base=5e-20):
    """Life of a quantum state (toy 8.1), with a protecting gap."""
    return base * (temp / 310) ** 1.5 * np.exp(gap_ev * QE / (KB * temp))


def leak(eps, lam=0.6):
    """Conscious agents: steps before an experience is forgotten when a share eps of each step comes from a common source."""
    return -1 / np.log((1 - eps) * lam)


def day(extra, n=2000):
    """Running total of feeling round one day: two needs that rise and are met, out of step."""
    s = np.linspace(0, 2 * np.pi, n)
    x, y = 1 + 0.6 * np.cos(s), 1 + 0.6 * np.sin(s)
    f = 0.5 * (x ** 2 + y ** 2)
    turn = 0.5 * np.cumsum(np.r_[0, (x[1:] + x[:-1]) / 2 * np.diff(y) - (y[1:] + y[:-1]) / 2 * np.diff(x)])
    return s / (2 * np.pi) * 24, -(f - f[0]) + extra * turn


def grain(cells, overhead=0.0):
    """Causal emergence: bits steered per cell spent, when a unit of `cells` cells also costs a fixed overhead."""
    return np.log2(1 + cells) / (cells + overhead)


def strangers(eps, lam=0.6, draw="same moment"):
    """How often two two-way agents that never meet agree, if each takes a share eps of its steps from a source.

    The link c between them obeys c = taken + (1 - eps)^2 lam^2 c with moments of their own, and
    c = eps + (1 - eps) lam^2 c when the source reaches both at once. With draws of their own it is nought.
    """
    c = {"own draws": 0.0, "same draw, own moments": eps ** 2 / (1 - (1 - eps) ** 2 * lam ** 2),
         "same moment": eps / (1 - (1 - eps) * lam ** 2)}[draw]
    return (1 + c) / 2


def best_size(price, growth=1.0):
    """Cells in the best unit, when a unit costs k^growth cells and a fixed price."""
    k = np.arange(1, 20000)
    return int(k[np.argmax(np.log2(1 + k) / (k ** growth + price))])


def main(quick=False):
    print(toy_title(__file__), "\n")
    w, _ = wiring()
    eig = rates(w, w.sum(1).mean())
    need = KB * 310 * np.log(0.025 / lifetime(310)) / QE
    cells = np.arange(1, 4000)
    best = cells[np.argmax(grain(cells, 100))]
    tstar = 0.1 * np.log(10 / (5 * 0.1))
    ang = np.linspace(0.001, np.pi, 4000)
    rows = [
        ("workspace", ignite(0.3), ignite(0.3, b=1e-9), f"half the feedback 50 ms late: {1000*ignite(0.3):.0f} ms becomes {1000*ignite(0.3, b=0.5):.0f} ms"),
        ("integrated information", 1.0, subjects(1e4), f"with beta 2 there are {subjects(2):.2f} subjects, with beta 1 {subjects(1):.2f}"),
        ("gravity collapse", 0.025 * 1e13 / 1e9, collapse(1e9, 0.0), f"one neuron's 1e9 tubulins need the rate raised {collapse(1e9)/0.025:.0e} times"),
        ("linked rhythms", 0.0, pair_turn(0.0), f"at twice the pull they turn at {pair_turn(2.0):.2f} pulls"),
        ("free energy", 10 * np.exp(-0.2 / 0.1), moment_cost(0.2, 0.0), f"at 5 nats a second the best moment lasts {tstar:.2f} s"),
        ("higher-order", 2.0, know(3, 1.0), f"keeping 80 % a level, it falls below 0.5 after {int(np.ceil(np.log(0.25)/np.log(0.8)))} levels"),
        ("recurrent loop", 10.0, echo(0.0), f"a signal that comes back turned by 30 degrees echoes {echo(np.radians(30)):.1f} times, not 10"),
        ("quantum lifetime", 5e-20, lifetime(310, 0.0), f"25 ms at body heat needs a gap of {need:.2f} eV"),
        ("conscious agents", -1 / np.log(0.6), leak(0.0), f"a 30 % common share cuts memory from {leak(0):.1f} to {leak(0.3):.1f} steps"),
        ("combination", 82.0, minds(eig, np.array([0.0]))[0], f"after 0.3 s, 82 regions count as {minds(eig, np.array([0.3]))[0]:.1f}"),
        ("feeling", 0.0, day(0.0)[1][-1], f"with a turning term of 0.5 a day leaves {day(0.5)[1][-1]:+.2f}"),
        ("scale of cause", 1.0, grain(1, 0.0), f"with a fixed cost of 100 cells the best unit has {best} cells"),
    ]
    print("  formula                    known      new, term off   with the term on")
    for name, a, b, text in rows:
        ok = abs(a - b) <= 1e-6 * abs(a) if a else abs(b) < 1e-6      # relative, so tiny numbers are really compared
        print(f"  {name:24s} {a:9.3g} {b:13.3g} {'same' if ok else 'DIFFERS'}   {text}")
    print("\n  the best unit follows the price chosen for it, and is no forecast about brains:")
    print("    " + ", ".join(f"{best_size(c)} cells at {c:,}" for c in (10, 30, 100, 300, 1000)))
    print(f"    at 100, if the cost grows as the 0.8th power of the size it is {best_size(100, 0.8)}, and as the 1.2th, {best_size(100, 1.2)}")
    print("  two agents that never meet, a 30 % share from a common source, agree (50 % is luck):")
    print("    " + ", ".join(f"{d} {strangers(0.3, draw=d):.0%}" for d in ("own draws", "same draw, own moments", "same moment")))
    print()
    if quick:
        return
    fig, axs = plt.subplots(3, 4, figsize=(15, 10))
    ax = axs.ravel()
    kw, nw = dict(color=MUTED, lw=1.6, ls="--"), dict(color=BLUE, lw=2.3)
    dr = np.linspace(0.24, 0.6, 26)
    ax[0].plot(dr, [1000 * ignite(d) for d in dr], **kw)
    ax[0].plot(dr, [1000 * ignite(d, 0.5) for d in dr], **nw)
    clean(ax[0], "strength of the input", "time to awareness, ms", "1. Workspace: the answer is late")
    be = np.linspace(0, 8, 200)
    ax[1].axhline(1, **kw)
    ax[1].plot(be, [subjects(b) for b in be], **nw)
    ax[1].set_ylim(0.9, 3.1)
    clean(ax[1], "beta: how strictly the largest wins", "subjects", "2. Integration: a soft maximum")
    g = np.logspace(0, 6, 100)
    ax[2].loglog(g, np.full_like(g, collapse(1e9)), **kw)
    ax[2].loglog(g, collapse(1e9, g), **nw)
    ax[2].axhline(0.025, color=INK, lw=0.8)
    ax[2].text(1.3, 0.03, "one moment, 25 ms", fontsize=8.5, color=INK)
    clean(ax[2], "extra collapse from integration", "life of the state, s", "3. Collapse: integration speeds it")
    a = np.linspace(0, 2.5, 300)
    ax[3].plot(a, 0 * a, **kw)
    ax[3].plot(a, pair_turn(a), **nw)
    clean(ax[3], "steer, in units of the pull", "how fast it goes round", "4. Rhythms: a one-way part")
    t = np.linspace(0, 0.8, 200)
    ax[4].plot(t, moment_cost(t, 0), **kw)
    ax[4].plot(t, moment_cost(t, 5), **nw)
    ax[4].plot([tstar], [moment_cost(tstar, 5)], "o", color=BLUE, ms=8, mec="white")
    clean(ax[4], "length of the moment, s", "cost, nats", "5. Free energy: felt time has a price")
    k = np.arange(0, 11)
    ax[5].plot(k, know(k, 1.0), **kw)
    ax[5].plot(k, know(k, 0.8), "o-", ms=5, **nw)
    ax[5].axhline(0.5, color=INK, lw=0.8)
    clean(ax[5], "levels of thinking about thinking", "how well you can tell", "6. Higher-order: a leaky ladder")
    ax[6].plot(np.degrees(ang), 0 * ang + 10, **kw)
    ax[6].plot(np.degrees(ang), echo(ang), **nw)
    clean(ax[6], "turn on coming round, degrees", "echo of the loop", "7. Loops: it comes back changed")
    te = np.linspace(280, 320, 100)
    ax[7].semilogy(te - 273.15, lifetime(te), **kw)
    ax[7].semilogy(te - 273.15, lifetime(te, need), **nw)
    clean(ax[7], "temperature, C", "life of the state, s", "8. Quantum states: a protecting gap")
    e = np.linspace(0, 1, 200)[:-1]
    ax[8].axhline(leak(0), **kw)
    ax[8].plot(e, leak(e), **nw)
    clean(ax[8], "share from a common source", "steps remembered", "9. Agents: a shared well")
    tt = np.logspace(-3, 1, 200)
    ax[9].semilogx(tt, 0 * tt + 82, **kw)
    ax[9].semilogx(tt, minds(eig, tt), **nw)
    clean(ax[9], "time you look for, s", "how many wholes", "10. Combining: count by time")
    h, v0 = day(0.0)
    ax[10].plot(h, v0, **kw)
    ax[10].plot(h, day(0.5)[1], **nw)
    clean(ax[10], "hour of the day", "feeling so far", "11. Feeling: a day can leave some over")
    ax[11].loglog(cells, grain(cells), **kw)
    ax[11].loglog(cells, grain(cells, 100), **nw)
    clean(ax[11], "cells in one unit", "bits steered per cell", "12. Scale: a best size appears")
    fig.legend([plt.Line2D([], [], **kw), plt.Line2D([], [], **nw)], ["known formula", "with the new, speculative term"],
               loc="upper right", ncol=2, frameon=False, fontsize=10.5)
    fig.suptitle("Twelve known formulas (grey), each with one new, speculative term (blue)", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 56/01 -v`:

```text
Twelve known formulas, each with one new term 

  formula                    known      new, term off   with the term on
  workspace                   0.0475        0.0475 same   half the feedback 50 ms late: 48 ms becomes 106 ms
  integrated information           1             1 same   with beta 2 there are 1.82 subjects, with beta 1 2.59
  gravity collapse               250           250 same   one neuron's 1e9 tubulins need the rate raised 1e+04 times
  linked rhythms                   0             0 same   at twice the pull they turn at 1.73 pulls
  free energy                   1.35          1.35 same   at 5 nats a second the best moment lasts 0.30 s
  higher-order                     2             2 same   keeping 80 % a level, it falls below 0.5 after 7 levels
  recurrent loop                  10            10 same   a signal that comes back turned by 30 degrees echoes 2.0 times, not 10
  quantum lifetime             5e-20         5e-20 same   25 ms at body heat needs a gap of 1.09 eV
  conscious agents              1.96          1.96 same   a 30 % common share cuts memory from 2.0 to 1.2 steps
  combination                     82            82 same   after 0.3 s, 82 regions count as 3.1
  feeling                          0             0 same   with a turning term of 0.5 a day leaves +0.57
  scale of cause                   1             1 same   with a fixed cost of 100 cells the best unit has 37 cells

  the best unit follows the price chosen for it, and is no forecast about brains:
    7 cells at 10, 15 cells at 30, 37 cells at 100, 85 cells at 300, 225 cells at 1,000
    at 100, if the cost grows as the 0.8th power of the size it is 93, and as the 1.2th, 20
  two agents that never meet, a 30 % share from a common source, agree (50 % is luck):
    own draws 50%, same draw, own moments 55%, same moment 70%

```

![twelve known formulas, each with one new term](../figures/56_basic_formulas/01_twelve_formulas.png)

*Limits:* The known formulas are textbook; each new term is one choice among many, with a strength picked here. Returning the old answer at zero is a low bar. The best size of a unit follows the price chosen for it, and the two strangers are two-way chains with the same source.

</details>

<details>
<summary><b>Level 2: <code>02_late_answers.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - a workspace that has to wait for its answers.
Status: [Proposed here].

The usual workspace feeds itself at once. Here part of the feedback has to travel round the
brain first, so it arrives late. The known model comes back when that part is zero. The toy
prints how much later awareness then comes, and how short a flash can still light it up. It then
lowers the share that travels: once most of the feedback comes at once, a flash needs no answer.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

TAU, TH, SOFT, DT = 0.02, 0.5, 0.08, 0.0005


def light_up(drive, late, share, flash=1.0):
    """Time for activity to pass one half, or nan if it never does; the input lasts `flash` seconds."""
    k = max(int(late / DT), 1)
    x = np.zeros(int(0.9 / DT) + k)
    for i in range(k, len(x) - 1):
        now = (1 - share) * x[i] + share * x[i - k] + (drive if (i - k) * DT < flash else 0.0)
        x[i + 1] = x[i] + DT / TAU * (-x[i] + 1 / (1 + np.exp(-(now - TH) / SOFT)))
    up = np.flatnonzero(x > 0.5)
    return (up[0] - k) * DT if len(up) and x[-1] > 0.5 else np.nan


def shortest(drive, late, share):
    """Shortest flash that still ends in a lasting lit state."""
    lo, hi = 0.0, 0.5
    for _ in range(11):
        mid = (lo + hi) / 2
        lo, hi = (lo, mid) if np.isfinite(light_up(drive, late, share, mid)) else (mid, hi)
    return hi


def main(quick=False):
    print(toy_title(__file__), "\n")
    lates = [0.0, 0.05, 0.1] if quick else [0.0, 0.025, 0.05, 0.1, 0.15]
    print("  answers arrive after   aware after   shortest flash that lasts")
    got = []
    for d in lates:
        got.append((light_up(0.3, d, 0.6), shortest(0.3, d, 0.6)))
        print(f"  {1000*d:17.0f} ms {1000*got[-1][0]:10.0f} ms {1000*got[-1][1]:19.0f} ms")
    print("\n  with answers 100 ms late, by the share of the feedback that travels:")
    for share in ((0.1, 0.6) if quick else (0.1, 0.2, 0.25, 0.3, 0.4, 0.6)):
        need = shortest(0.3, 0.1, share)
        print(f"    {share:4.0%}: shortest flash {1000*need:4.0f} ms, {'over before' if need < 0.1 else 'still on when'} the first answer comes")
    print("\n  In the table six tenths of the feedback travels; the input is 0.3. With no travel the known model returns.\n")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(8.5, 4.6))
    x = 1000 * np.array(lates)
    y = 1000 * np.array(got)
    ax.plot(x, y[:, 0], "o-", color=BLUE, lw=2.3, ms=8, mec="white", label="aware after")
    ax.plot(x, y[:, 1], "s--", color=ORANGE, lw=2.3, ms=8, mec="white", label="shortest flash that lasts")
    ax.axhline(y[0, 0], color=MUTED, lw=1, ls=":")
    ax.text(x[-1], y[0, 0] - 16, "known model: no waiting", ha="right", fontsize=9.5, color=MUTED)
    ax.axvspan(15, 50, color=INK, alpha=0.05, lw=0)
    ax.text(32, y.max() * 0.97, "most routes\nin a human brain", ha="center", va="top", fontsize=9.5, color=MUTED)
    ax.legend(frameon=False, loc="upper left", bbox_to_anchor=(0.36, 1.0))
    clean(ax, "time an answer takes to come back, ms", "ms", "")
    ax.set_ylim(0, None)
    fig.suptitle("If awareness waits for answers, it is later, and very short flashes are lost", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 56/02 -v`:

```text
A workspace that has to wait for its answers 

  answers arrive after   aware after   shortest flash that lasts
                  0 ms         48 ms                  48 ms
                 25 ms         91 ms                  99 ms
                 50 ms        123 ms                 142 ms
                100 ms        173 ms                 224 ms
                150 ms        222 ms                 320 ms

  with answers 100 ms late, by the share of the feedback that travels:
     10%: shortest flash   58 ms, over before the first answer comes
     20%: shortest flash   75 ms, over before the first answer comes
     25%: shortest flash   89 ms, over before the first answer comes
     30%: shortest flash  105 ms, still on when the first answer comes
     40%: shortest flash  146 ms, still on when the first answer comes
     60%: shortest flash  224 ms, still on when the first answer comes

  In the table six tenths of the feedback travels; the input is 0.3. With no travel the known model returns.

```

![a workspace that has to wait for its answers](../figures/56_basic_formulas/02_late_answers.png)

*Limits:* One activity stands for a whole workspace. Six tenths late and an input of 0.3 are chosen, and another mix gives other times.

</details>

<details>
<summary><b>Level 3: <code>03_shared_subjects.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - one mind or two, when the largest need not win outright.
Status: [Proposed here].

Integrated information theory lets only the largest whole count, so a mind flips from one to
two at a sharp point. The new term lets wholes share, with weight phi ** beta. The known
rule returns as beta grows without limit. The values for the two halves come from section 2's
toy measure (0.46 bits each, 1.38 together); the bridge between them is then weakened.

The rule needs values that are not below zero, and at least one above it: with all of them at zero it
says nothing (0 / 0), and here that means no subject. The last lines show what a crowd of lesser wholes does to it.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

HALF, WHOLE = 0.46, 1.38


def weights(bridge, beta):
    """Share of 'being the subject' held by the whole and by each half, for a bridge of strength 0 to 1."""
    return shares(np.array([WHOLE * bridge, HALF, HALF]), beta)


def shares(phi, beta):
    """The soft rule for any list of wholes. Nothing integrated means no subject, so every share is zero."""
    phi = np.asarray(phi, float)
    if (phi < 0).any():
        raise ValueError("the soft rule is not defined for a whole that integrates less than nothing")
    if phi.max() == 0:
        return np.zeros(len(phi))
    p = (phi / phi.max()) ** beta
    return p / p.sum()


def count(p):
    """Effective number of subjects."""
    p = p[p > 1e-300]
    return np.exp(-(p * np.log(p)).sum())


def main(quick=False):
    print(toy_title(__file__), "\n")
    print("  bridge left   strict rule   beta 6   beta 2   share held by the whole at beta 2")
    for b in (1.0, 0.6, 0.4, 0.3333, 0.2, 0.0):
        print(f"  {b:11.0%} {count(weights(b, 2000)):13.2f} {count(weights(b, 6)):8.2f} {count(weights(b, 2)):8.2f} {weights(b, 2)[0]:20.0%}")
    print("\n  share left to the largest whole when others, each a third as integrated, overlap it")
    for others in (2, 100, 10000):
        phi = np.r_[1.0, np.full(others, 1 / 3)]
        print(f"  {others:10,} others: beta 6 {shares(phi, 6)[0]:5.0%}, beta 2 {shares(phi, 2)[0]:6.2%}")
    print(f"\n  The strict rule flips at {HALF/WHOLE:.0%} of the bridge. The soft one has a middle ground of shared minds.\n")
    if quick:
        return
    x = np.linspace(0, 1, 500)
    fig, ax = plt.subplots(figsize=(8.8, 4.6))
    ax.plot(100 * x, [1 if v > HALF / WHOLE else 2 for v in x], color=MUTED, lw=1.8, ls="--", label="strict rule (known)")
    ax.plot(100 * x, [count(weights(v, 6)) for v in x], color=BLUE, lw=2.3, label="soft rule, beta 6")
    ax.plot(100 * x, [count(weights(v, 2)) for v in x], color=ORANGE, lw=2.3, ls="-.", label="softer rule, beta 2")
    ax.set_ylim(0.9, 3.35)
    ax.text(33.5, 3.14, "middle ground: two halves and a whole at once", ha="center", fontsize=9.5, color=INK)
    ax.legend(frameon=False, loc="upper right")
    clean(ax, "strength of the bridge between two halves, %", "effective number of subjects", "")
    fig.suptitle("With a soft rule, a partly cut brain could be one and two at the same time", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 56/03 -v`:

```text
One mind or two, when the largest need not win outright 

  bridge left   strict rule   beta 6   beta 2   share held by the whole at beta 2
         100%          1.00     1.02     1.82                  82%
          60%          1.00     1.29     2.53                  62%
          40%          1.00     2.59     2.95                  42%
          33%          2.99     3.00     3.00                  33%
          20%          2.00     2.19     2.76                  15%
           0%          2.00     2.00     2.00                   0%

  share left to the largest whole when others, each a third as integrated, overlap it
           2 others: beta 6  100%, beta 2 81.82%
         100 others: beta 6   88%, beta 2  8.26%
      10,000 others: beta 6    7%, beta 2  0.09%

  The strict rule flips at 33% of the bridge. The soft one has a middle ground of shared minds.

```

![one mind or two, when the largest need not win outright](../figures/56_basic_formulas/03_shared_subjects.png)

*Limits:* Three possible subjects with made-up integration values. It shows how a soft rule behaves, not what beta is.

</details>

<details>
<summary><b>Level 4: <code>04_leftover_feelings.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - whether a day of feelings has to cancel out.
Status: [Proposed here].

A known formula says pleasure is need falling and displeasure is need rising: V = -dF/dt.
It has a consequence that is seldom stated. Over any stretch that ends with the needs where
they began, the feelings add up to exactly zero. One turning term breaks that: what is left
is then the area enclosed by the path, so the order in which needs are met matters.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, GREEN, INK, ORANGE, clean  # noqa: E402


def feelings(x, y, turn):
    """Total feeling along a path of two needs, with the turning term of strength `turn`."""
    f = 0.5 * (x ** 2 + y ** 2)
    mid = lambda v: (v[1:] + v[:-1]) / 2  # noqa: E731
    return -(f[-1] - f[0]) + turn * 0.5 * np.sum(mid(x) * np.diff(y) - mid(y) * np.diff(x))


def wander(gen, n=600):
    """A random smooth day in which both needs end where they began."""
    s = np.linspace(0, 2 * np.pi, n)
    x = 1.5 + sum(gen.normal(0, 0.3 / k) * np.cos(k * s + gen.uniform(0, 6.28)) for k in range(1, 5))
    y = 1.5 + sum(gen.normal(0, 0.3 / k) * np.cos(k * s + gen.uniform(0, 6.28)) for k in range(1, 5))
    return x, y


def main(quick=False):
    print(toy_title(__file__), "\n")
    gen = rng(904)
    days = [wander(gen) for _ in range(50 if quick else 2000)]
    known = np.array([feelings(x, y, 0.0) for x, y in days])
    new = np.array([feelings(x, y, 1.0) for x, y in days])
    back = np.array([feelings(x[::-1], y[::-1], 1.0) for x, y in days])
    print(f"  {len(days):,} random days that end where they began")
    print(f"  known formula: the largest leftover is {left_over(np.abs(known).max())}")
    print(f"  with the turning term: leftovers spread by {new.std():.2f}, and average {new.mean():+.2f}")
    print(f"  the same day lived in reverse order leaves the opposite: correlation {np.corrcoef(new, back)[0, 1]:.2f}\n")
    if quick:
        return
    s = np.linspace(0, 2 * np.pi, 400)
    x, y = 1.5 + 0.8 * np.cos(s), 1.5 + 0.6 * np.sin(s)
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.7))
    ax[0].fill(x, y, color=GREEN, alpha=0.15, lw=0)
    ax[0].plot(x, y, color=BLUE, lw=2.4)
    for i in (40, 140, 240, 340):
        ax[0].annotate("", (x[i + 6], y[i + 6]), (x[i], y[i]), arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=2.4))
    ax[0].text(1.5, 1.5, "area = what the\nday leaves behind", ha="center", va="center", fontsize=10, color=INK)
    ax[0].plot([x[0]], [y[0]], "o", ms=10, color=ORANGE, mec="white")
    ax[0].text(x[0] - 0.06, y[0], "start\nand end", ha="right", va="center", fontsize=9.5, color=INK)
    clean(ax[0], "hunger", "loneliness", "A day is a loop through your needs")
    ax[1].hist(new, bins=50, color=BLUE)
    ax[1].axvline(0, color=ORANGE, lw=2.6)
    ax[1].text(0.03, ax[1].get_ylim()[1] * 0.97, "known formula:\nevery day sums to 0", fontsize=9.5, color=INK, va="top")
    clean(ax[1], "feeling left over at the end of the day", "days out of 2,000", "2,000 made-up days, all ending where they began")
    fig.suptitle("In the known formula good and bad always cancel; one new term lets a day leave something", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 56/04 -v`:

```text
Whether a day of feelings has to cancel out 

  2,000 random days that end where they began
  known formula: the largest leftover is rounding only
  with the turning term: leftovers spread by 0.23, and average +0.00
  the same day lived in reverse order leaves the opposite: correlation -1.00

```

![whether a day of feelings has to cancel out](../figures/56_basic_formulas/04_leftover_feelings.png)

*Limits:* Two needs, smooth random days, and a turning strength of 0.5. No feeling was measured.

</details>

<details>
<summary><b>Level 5: <code>05_moments_and_mirrors.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - how long a moment should last, and how deep self-knowledge can go.
Status: [Proposed here].

Two more added terms, each with a number. If a moment costs something for every instant it is
held open, there is a best length: tau * ln(F0 / (price * tau)). And if each level of
thinking about thinking keeps only a share M of what the level below knew, the ladder has
a last rung: ln(d0 / d_min) / ln(1 / M).

Both have edges. If the price is so high that price * tau reaches F0, settling never pays and the best moment
is nought. The ladder has a last rung only for M between 0 and 1: at 1 it never ends, and above 1, which
a ratio is free to reach, the formula says nothing.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402


def best_moment(price, tau=0.1, start=10.0):
    """Length of moment that costs least, seconds."""
    return tau * np.log(max(start / (price * tau), 1.0))


def rungs(keep, d0=2.0, floor=0.5):
    """Levels of self-knowledge before it falls below what can be told from guessing."""
    if keep <= 0 or d0 <= floor:
        return 0.0
    return np.log(d0 / floor) / np.log(1 / keep) if keep < 1 else np.inf


def main(quick=False):
    print(toy_title(__file__), "\n")
    print("  price of felt time   best moment      price of felt time in slower tissue (tau 0.2 s)")
    for p in (0.5, 1, 5, 20, 100):
        print(f"  {p:10.1f} nats/s {best_moment(p):12.2f} s {best_moment(p, tau=0.2):25.2f} s")
    print("\n  share kept per level   levels before guessing")
    for m in (0.5, 0.7, 0.8, 0.9):
        print(f"  {m:20.0%} {rungs(m):24.1f}")
    print(f"  {1:20.0%} {'no last rung':>24s}" if np.isinf(rungs(1.0)) else "  wrong")
    print()
    if quick:
        return
    fig, ax = plt.subplots(1, 2, figsize=(11.5, 4.5))
    p = np.logspace(-0.5, 1.7, 100)
    ax[0].semilogx(p, [best_moment(v) for v in p], color=BLUE, lw=2.4)
    ax[0].axhspan(0.2, 0.5, color=MUTED, alpha=0.12, lw=0)
    ax[0].text(0.36, 0.215, "0.2 to 0.5 s, the usual estimates", fontsize=9.5, color=MUTED)
    ax[0].set_xticks([0.5, 1, 5, 20])
    ax[0].set_xticklabels(["0.5", "1", "5", "20"])
    ax[0].minorticks_off()
    clean(ax[0], "price of felt time, nats a second", "best length of a moment, s", "Moments end because holding them open costs")
    k = np.arange(0, 13)
    for m, c, s in ((0.9, BLUE, "-"), (0.8, INK, "--"), (0.6, ORANGE, "-.")):
        ax[1].plot(k, 2 * m ** k, color=c, ls=s, lw=2.2, marker="o", ms=5, mec="white")
        ax[1].text(k[4] + 0.15, 2 * m ** 4 + 0.05, f"keeps {m:.0%}", fontsize=9.5, color=INK)
    ax[1].axhline(0.5, color=MUTED, lw=1.2)
    ax[1].text(12, 0.53, "below this it is guessing", ha="right", fontsize=9.5, color=MUTED)
    clean(ax[1], "levels: I see, I know I see, I know I know ...", "how well you can tell right from wrong", "Self-knowledge has a last rung")
    fig.suptitle("Two limits that follow from one added term each", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 56/05 -v`:

```text
How long a moment should last, and how deep self-knowledge can go 

  price of felt time   best moment      price of felt time in slower tissue (tau 0.2 s)
         0.5 nats/s         0.53 s                      0.92 s
         1.0 nats/s         0.46 s                      0.78 s
         5.0 nats/s         0.30 s                      0.46 s
        20.0 nats/s         0.16 s                      0.18 s
       100.0 nats/s         0.00 s                      0.00 s

  share kept per level   levels before guessing
                   50%                      2.0
                   70%                      3.9
                   80%                      6.2
                   90%                     13.2
                  100%             no last rung

```

![how long a moment should last, and how deep self-knowledge can go](../figures/56_basic_formulas/05_moments_and_mirrors.png)

*Limits:* The settling time, the starting surprise and the price of time are chosen. Only the shape of the trade is general.

</details>
