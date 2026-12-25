## Sampler equations

This study's author asked for a few sampler equations, meant as more thought-provoking maths
than the sections' own formulas: exploratory combinations, equations that join one area to
another through a symbol they share, and speculative extensions written out rather than
described. Every equation on this page was written here. None is taken from the literature,
none has been tested, and none should be cited as though it were established. What each one
does have is a reading in plain words, a check that it reduces to something known in the right
limit, and a number where a number can be got. `tools/sampler_equations.py` computes them, so
nothing here is typed by hand.

A sampler earns its place by being wrong in a useful way. An equation that cannot be checked
against anything is decoration; these can each be pushed until they break, and where the
breaking point is already known it is given.

### 1. A collapse rate that depends on how integrated a system is

$$\lambda_{\rm eff} = \lambda_{\rm CSL}\left(1 + \kappa\,\frac{\Phi}{\Phi_0}\right)$$

$\Phi$ is integrated information, $\Phi_0$ a reference value, $\kappa$ the coupling between
them. **Reading.** A system that is more integrated collapses its own superpositions faster.
**Limit check.** At $\Phi = 0$ it becomes the ordinary collapse rate, as any honest extension
must. **Where it breaks.** The germanium measurement bounds the rate at $5.2\times10^{-13}$ per
second against the usual $10^{-16}$, which leaves $\kappa$ at most 5,199 at $\Phi = \Phi_0$. So
the term is bounded rather than excluded, and the place to look is a system with large $\Phi$,
which is a brain and nothing else anyone has built. This joins sections 1, 2 and 3 through a
symbol each of them uses separately.

### 2. The channel a fully accurate telepathy would need

$$C = B\log_2\!\left(1 + \frac{S}{N}\right) \ge R$$

$B$ is the bandwidth, $S/N$ the signal against the noise it arrives in, $R$ the rate a thought
carries. **Reading.** Shannon's capacity has to cover the rate, whatever the carrier is.
**Limit check.** As $S/N$ falls to zero the capacity falls to zero, as it must. **The number.**
With the alpha rhythm's 4 Hz and this study's 10 bits a second for a thought, the signal must
stand 4.66 times its noise, which is 6.7 dB and not faint at all. The record's measured 0.0178
bits a trial corresponds to $3.1\times10^{-3}$, so the claim and the record differ by a factor
of about 1,500 in signal-to-noise rather than by a little. That is the sharpest form this
study has found of the gap between what is claimed and what is measured, and it joins sections
13 and 22 through a quantity neither states.

### 3. The two-component account, as an equation

$$M(t) = aC + bA(t), \qquad \operatorname{Var}(M) = b^2\operatorname{Var}(A)$$

$M$ is whatever is measured, $C$ the component held to be constant, $A(t)$ the one that varies
by state, with $a$ and $b$ how much of each the measure picks up. **Reading.** If one component
never varies, every bit of variance in any measure of the pair comes from the other one.
**Limit check.** At $b = 0$ the measure is flat and therefore tests nothing. **Why that
matters.** A usable measure of the constant component has to be insensitive to the varying one,
and that is the whole difficulty of section 10's first-person account rather than a detail of
it: the equation makes the difficulty explicit instead of leaving it in words.

### 4. Build and release, as a stick-slip equation

$$\frac{dQ}{dt} = s, \qquad \text{release when } Q \ge Q_c, \qquad \text{then } Q \to 0$$

$s$ is the rate at which a store fills and $Q_c$ what it holds before letting go. **Reading.**
A faint influence that cannot move anything directly can still load a store that later releases
on its own. **Limit check.** As $s$ falls to zero the quiet interval goes to infinity, as it
must. **The numbers.** Against the 0.05 J in a thrown cup, a steering rate of
$5\times10^{-7}$ W gives one release every 27.8 hours, $5\times10^{-8}$ W every 278 hours and
$5\times10^{-9}$ W every 2,778 hours. **What it predicts.** A quiet interval set by the ratio,
and a size distribution with many small releases and few large ones. Both are measurable from
timestamps alone, and section 38 records that no published case carries them.

### 5. A ground that shows itself only where coarse-graining fails

$$O_{\rm ours} = T[G]$$

$G$ is a ground state and $T$ a coarse-graining that throws detail away, leaving what we can
measure. **Reading.** Our physics is what survives the map, not what the ground is.
**Limit check.** Where $T$ keeps everything, our physics is the ground's physics and the
picture adds nothing at all. **Where it breaks.** So the proposal stands or falls on naming the
scale at which $T$ starts losing something, which is exactly the test section 33 arrived at
independently: name the dimensionless number that is small here and large there. Writing the
ground as a map rather than a place makes that demand unavoidable, which is the one thing this
sampler does that the prose version did not.

### What these are for

Four of the five can be pushed until they break, and the fifth says what it would take to make
it breakable. That is a low bar and it is the right one for exploratory work: an equation that
no measurement could ever embarrass is not a sampler, it is an ornament. Anyone extending this
page is asked to keep the same three parts, a reading, a limit check and a number, because a
formula without them tells a reader less than a sentence would.
