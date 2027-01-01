# Fixed before building

Written 2026-12-31 20:03 UTC, before any of the three programs existed. Nothing below is changed afterwards; anything added later is marked with its time.

What had been done before this was written: the study's tunnel sections were read, the literature was searched, and two sums were done by hand (specks at 45 degrees thin out to about 1 / (1 + 1.5 x); a pipe's rings sit at odd multiples of the opening). Two of 47 open-list accounts had been seen to carry the code "vortex", and one "grey metal".

## The three, and their one "odd part"
| Key | Idea | The odd part | Dull version, with the odd part taken out |
|---|---|---|---|
| own_motion | cells that report "you are moving forward" fire by themselves | more cells for outward flow than for inward | as many cells for every kind of flow |
| shiny_pipe | light glances down a smooth tube | the shine | the same tube with a matt black wall |
| whirlpool | something drains away, spinning, and opens a funnel | the draining and the spin | the same stuff standing still |

## Settings, and where each comes from
**own_motion.** Cells by favourite flow: outward 24, outward spiral 16, turning 9, inward spiral 4, inward 4 (measured in monkeys, Graziano, Andersen & Snowden 1994). The spirals and turners are split evenly between the two hands (assumed). Every cell fires alike when it fires by itself (assumed). What is felt is the sum of the cells' votes (borrowed: population vector). Specks appear evenly over the view and live 0.5 s (chosen). Full drive is 10 tube widths' radii a second (chosen for "very fast"). The firing rises steadily from nothing to full. No light is put in. By dice: speed times life from 0.1 to 100, 300 draws.

**shiny_pipe.** From 15 radii to 0.3 radii, as toy 76.2 has it. A smooth glassy wall, index 1.5 (textbook), sends back light by Fresnel's law. Far end shines evenly, wall gives no light of its own. Eye on the middle line. By dice: start 5 to 60 radii, index 1.1 to 3, eye up to 0.8 of the way to the wall, 300 draws.

**whirlpool.** Free surface h = H (1 - a^2/r^2) (borrowed, Torres et al. 2017). H = 14 a (chosen, the length the study gives its plainest tube). The traveller goes down the middle at the speed water has falling from the surface, from where the funnel is 10 a wide until 0.3 a before the mouth. The far side of the mouth shines, the walls are dark. Swirl over drain is worked out from the measured flow in Torres et al. 2017. Two readings are run: (a) light that the flow does not carry, as section 40 assumed for its throat with a wind; (b) light that the flow carries, as in every laboratory black hole, with the flow at the mouth 0.3, 0.6, 0.9, 1.0 and 1.5 times as fast as the light. By dice: H 5 to 60 a, start 3 to 30 a wide, either reading, flow 0 to 2 times the light's speed, 300 draws.

## The tests, all borrowed from the study
- **A. A tunnel?** The study's own test (toys/_view.py, unchanged): one round light, 1 to 45 degrees in radius, dark round it, for 5 of 40 frames running.
- **B. Does the light grow?** It at least doubles, steadily (same file). The first run through the settings above decides, not the dice.
- **C. The dull version** must not also pass A and B.
- **D. Witness counts** of toy 40.1, seven of them. A model that contradicts one fails.

## The verdict
- **Still standing:** A, B, C and D.
- **Works, with a catch:** A and D, but not B or not C.
- **Didn't hold up:** not A, or not D.

If two readings of one model give different verdicts, the better one stands only if it is the one an older model of the study already used, and the other is told beside it.

## The scores that do not depend on the picture, set now (kind / harsh)
Section 17's rule: 2 by itself, 1 partly, inverted or with extra assumptions, 0 absent. The first three traits (shape; dark with a light; grows) are read off the programs.

| Trait | own_motion | shiny_pipe | whirlpool |
|---|---|---|---|
| speed or pull | 2 / 2 its whole content | 0 / 0 nothing moves you | 2 / 2 carried, no force felt |
| sounds | 0 / 0 | 1 / 0 a pipe carries and colours sound | 2 / 1 falling water roars; hearing it is assumed |
| time distortion | 0 / 0 | 0 / 0 | 1 / 0 signals stretch near the line, the wrong way |
| life review | 0 / 0 | 0 / 0 | 0 / 0 |
| no return | 0 / 0 | 0 / 0 | 2 / 0 only if the light isn't carried |
| place beyond | 0 / 0 | 2 / 1 the far end | 2 / 1 beyond the mouth |
| peace | 0 | 0 | 0 |
| coming back | 1 inward cells exist, few | 2 walk back | 1 only if the flow turns round |
| some have none | 2 the pull can come alone | 1 | 1 |

Witness counts (toward the light; mostly level; some go back, reversed; tunnel early; border after the light; noises only when circulation fails; leaves by the far end). +1 predicted, 0 silent, -1 contradicted.
- own_motion: 1, 0, 0, 1, 0, 0, 0
- shiny_pipe: 0, 0, 1, 0, 0, 0, 1
- whirlpool: 1, 0, 0, 0, 1, 0, 1. "Mostly level" is silent and not contradicted because a body falling as fast as the water feels no down. "Some go back" is silent because the same shape is allowed with the flow running outward, though no real drain does it.

## Guesses
- own_motion: a tunnel, and a light that shrinks as the pull grows. Works, with a catch.
- shiny_pipe: a tunnel whose light grows, and so does the matt pipe. Works, with a catch. Its rings are those of the squeezed link.
- whirlpool: still standing by reading (a), and a close relative of the throat with a wind. By reading (b) a light and a point of no return can't be had together.
