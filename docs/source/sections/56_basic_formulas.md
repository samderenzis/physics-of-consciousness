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

**If it is true.** Waking is the moment steering beats pulling. The full story, and the test in mice that it failed, is theory 2 in [section 57](#57-new-theories-from-crossing-the-old-ones). The mathematics is known in active matter; tying its threshold to awareness was not found elsewhere.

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
- **[E]** No evidence supports any of the twelve new terms. One of them, the steering in 4, was tested on recordings and missed ([section 57](#57-new-theories-from-crossing-the-old-ones)).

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

<!-- TOYS 56 -->
