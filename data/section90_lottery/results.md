# What was planned and what happened

31 December 2026, UTC. Fingerprints and times are in `LOCK.txt`. Full printouts are in `papers/lottery/record/`. **Since this was written** EuroMillions has been read too: 948 draws, -0.25 +- 0.38 by totals, ceiling 0.38, a loss like the French one. The paper there also gives the limit for hand-picked tickets alone, about 1.4 % in the Loto and 0.8 % in EuroMillions, puts both games together (+0.03 +- 0.24, ceiling 0.42), and repairs the made-up crowd. Two other AIs have reviewed drafts of that paper, and no human specialist has. Section SB below is section 87 of the study.

| Step | Planned | Happened |
|---|---|---|
| Plan | written before any new draw | locked 05:07 |
| Method check | give back a planted 0 and 1 % to within 0.1 | totals gave +0.03 and +0.96: passed. The first way gave -1.47 and -0.52 |
| France | every nine-prize regular draw | 1,537 draws, none left out |
| Powerball | every draw since 1 Sept 2025, 209 | **39 read.** The page reader caps visits to that site. Stopped before anything was worked out |
| EuroMillions | every draw since Sept 2016 | **not reached.** The lottery's files are public, but the tools here couldn't open them |
| **Verdict, France** | loss if both ceilings are under 1 % | **-0.75 and 0.73: loss** |
| **Verdict, Powerball** | the same marks | 0.39 and 1.87: undecided |
| Shape | 2 and 4 balls agree within 3 errors | apart by -0.19, give or take 0.19: passed |

## Main numbers (lean toward the numbers to come, % a ball)

| Draws | First way, averaged logs | Totals | Ceiling, totals |
|---|---|---|---|
| France 2017 to 2026 | -1.22 +- 0.28 | **+0.21 +- 0.31** | **0.73** |
| Powerball, 39 draws | -1.36 +- 1.04 | +0.30 +- 0.91 | 1.87 |

The first way's -1.22 is 4.3 errors below zero. It isn't people avoiding the draw. It is half the variance of a swing of 11 % a ball from one draw to the next.

**A planned figure that came out badly.** The plan's correction by the numbers drawn, on the log scale, gives -0.88 +- 0.20 even after its own fix. Its fix put back only the leftover swing and not the swing it had taken out, so it still leans low. It is printed in `run_france.txt` and not used. The extra below does the job without logs.

## Extras, thought of afterwards. None changes the verdict

- **Share of all tickets with the right Chance number, numbers drawn taken out.** Total tickets don't depend on the balls drawn, so no logs and no ratio trouble. 4 balls: +0.20 +- 0.19. 3 balls: +0.07 +- 0.09, ceiling 0.23. 2 balls: -0.04 +- 0.07, ceiling 0.07. In made-up draws this gives back a planted 0 and 0.5 % to within 0.03. If it is believed, the limit is several times tighter than the verdict's.
- **A false alarm, traced.** One extra used ten times the Chance winners as a stand-in for all tickets, draw by draw, and gave a lean of +1.0 % at 4.7 errors. People love Chance number 7 (1.42 times the average) and shun 1 (0.76), so the stand-in swings, and averaging one over it lifts every prize by about 3 %. A real lean lifts 4 balls far more than 2, and here all three rose alike. In totals it is +0.09 +- 0.35.
- **Older French draws,** October 2008 to March 2017, 1,317 of them, 4 balls against 2: -0.18 +- 0.55.
- **Two halves of the main set:** +0.07 +- 0.27 and +0.27 +- 0.27.
- **Was the machine fair?** Yes as far as this shows: chi-square 39.5 on 48, p = 0.80.
- **All five balls:** 3,371 tickets against 3,383 expected.

## Against the laboratory
Section SB puts the laboratory's edge near 0.01 in effect size. On an even choice that is half a point, or odds up by 2 %. If everybody who picks their own French numbers had that edge on each ball, the crowd's lean would be about 1 %. That is above the ceiling of 0.73. So a gift of that size, spread evenly over ordinary people, doesn't fit these draws. This is a rough match of two different tasks.

## What wasn't done
- 170 Powerball draws and all of EuroMillions.
- The French counts come from a public copy that is rebuilt from the lottery's own files. One draw, 30 December 2026, was checked against the lottery's own page: the balls and all nine counts match. The six older ones picked for checking couldn't be opened.
- Nobody else has checked the arithmetic.
