# Rules, fixed before the numbers were read

## Test A. Does a brain give back a third beat nobody played? (the echo theory)

Written 2026-12-31, before any recording was opened. Only the README, the channel list and the first lines of the tone list had been seen.

**The physics.** Many rhythms with slightly different speeds, all started by one kick, drift apart and the sum fades. A second kick after a wait T turns the drift round, and at 2T after the first kick the sum comes back by itself. Shown in theory for coupled oscillators by Ott and others (2008, arXiv:0807.4499).

**Data.** OpenNeuro ds003082: magnetic brain recording (MEG) of one listener, about 1,795 tones at random times, about three a second.

**Preparation.** 1 to 40 Hz, 200 samples a second. The parts of the signal that follow tones most reliably are picked out by a standard step (denoising source separation on the average response), fitted on the plain response to single tones only; the first 3 are kept. The plain response to every tone, 0 to 1.2 s, is fitted by regression and taken away.

**Measure.** Take every pair of tones a time T apart, with T from 0.25 to 0.60 s, neighbours in the list or not. Line up what is left of the signal on the moment T after the second tone. Average in odd and in even pairs separately, over 0.1 s either side, and multiply the two. A real echo makes the product positive.

**Compared with.** The same, 2,000 times, with the T's shuffled among the pairs, so that every lined-up moment is still a normal distance after a real second tone, but the wrong one for that pair.

**Pass mark.** The real value is above 95 % of the shuffled ones. One person is one person: a pass would ask for a repeat, and would fit ordinary rhythm expectation too. **Also reported:** how large a planted echo would have to be to pass.

## Test B. Felt speed of the last five years (the ageing glass)

Written 2026-12-31. **Already seen:** the table in Wittmann and others (2015) for the last week, month, year and ten years, so a fit to that table proves nothing. **Not seen:** any number for the last five years. Winkler and others (2017) are said to have asked about it.

**The rule.** In the glass, how different things are now from a time D ago has a quick part that does not depend on age and a slow part that goes as D divided by age A. So the effect of age on felt speed grows in step with the length asked about: 10 years to 5 years to 1 year as 10 to 5 to 1.

**Pass mark.** The age effect for five years lies between one third and two thirds of the one for ten years, on the same scale, in the same study. The old proportional idea (every span shrinks as one over age, whatever its length) says the two should be equal.

## Test A, what went wrong first, and the new rule (written before the second run)

**The first run is void.** It scraped past the mark (p = 0.034). Its plain response to the tones was far too weak and peaked at 0.48 s where a tone response peaks near 0.1 s, so the timing was checked against the recorded sound. The tone list published with this data set does not belong to the recording: the sound channel holds 840 bursts, 0.66 to 1.17 s apart, and not 1,795. The pass was chance on wrong times. It is recorded here so that nobody trusts it.

**New rule.** Tone times are read off the sound channel itself. T is the wait between neighbouring tones, 0.66 to 1.17 s. Everything else stays. Two gates come first: the plain response must peak between 0.03 and 0.25 s. A second listener is added: OpenNeuro ds000246, two runs, about 240 beeps a run, 0.7 to 1.7 s apart. **Supported only if both listeners pass.**

### Outcome of test A, 2026-12-31
**Missed.** Both gates were met (plain response at 0.11 and 0.175 s). First listener p = 0.217, second p = 0.083; both had to be under 0.05. A planted echo a tenth as big as an ordinary tone response would have been caught every time in both, so at waits of 0.7 to 1.8 s an echo of that size is not there. Shorter waits were not tried.

### Outcome of test B, 2026-12-31
Winkler and others could not be opened. Another study with the same question was: Gagnon-Harvey and others (2021), 894 people, seven spans, a table not seen before the rule was written. The rule did not say how to turn a table of age groups into one age effect. The slope against 1/age was used, since that is the rule's own formula; the choice was made after the table was seen, so the other ways are given too.

| span | predicted | all ages 15 and up | adults only, 18 and up |
|---|---|---|---|
| 10 years | 1 | 1 | 1 |
| 5 years | 0.50 | 0.47 (give or take 0.08) | 0.29 (0.08) |
| 3 years | 0.30 | 0.34 (0.08) | 0.16 (0.08) |
| 1 year | 0.10 | 0.11 (0.07) | -0.01 (0.08) |
| month | 0.01 | 0.20 (0.08) | -0.04 (0.08) |
| week | 0.00 | 0.31 (0.08) | 0.15 (0.08) |
| yesterday | 0.00 | 0.43 (0.10) | 0.33 (0.11) |

**Passed with all ages, just missed with adults only** (0.29 against a floor of 0.33). The proportional idea, which wants 1 in every row, fails either way. **Not predicted at all:** yesterday and last week also speed up with age. So the glass has the long spans about right and says nothing about the short ones.

## Test C. Does falling below a shaking limit go with losing awareness? (the upside-down pendulum)

Written 2026-12-31, before any of these recordings was opened. Only the file list and header had been seen.

**The physics.** A pendulum stands upside down when the shaking of its pivot is strong enough: the mean square speed of the shake must beat a limit. For a brain signal the matching number is the mean square rate of change, J, which is power at each rhythm times the square of its frequency.

**Data.** OpenNeuro ds005620: 20 people, propofol. Awake with eyes closed (first minute) against the last minute before the first awakening from sedation.

**Measure.** 1 to 30 Hz (higher is spoiled by muscle), referenced to the average, median over head electrodes and over 2 s pieces. J, plain power P, and J/P (the mean square frequency).

**Pass mark.** J is lower under sedation in at least 15 of 20 people. The limit story also needs one level of J that parts the two states in at least 80 % of recordings.

### Outcome of test C, 2026-12-31
**Failed outright, and the wrong way round.** The shaking number was lower under sedation in 0 of 20 people. It rose about 3.2 times, and plain power 4.9 times. No single limit parts the two states in the predicted direction. What did fall, in 15 of 20, is the mean square frequency (to 0.63 of its waking value), which is the well-known slowing of the brain's rhythms and needs no pendulum.
