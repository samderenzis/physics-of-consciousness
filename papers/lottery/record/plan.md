# Plan for finishing the lottery test, written before any new draw was opened

Written 31 December 2026, UTC (time stamp and fingerprint in `LOCK.txt`). PM2 in `boldest-ideas/pass-marks.md` stays as written. What had been seen when this was written: the 16 Powerball draws of the first run; the list of download links on the French lottery's two history pages (periods and file sizes, no results).

## What will be gathered

| Set | Game | Which draws | Where |
|---|---|---|---|
| **P** | Powerball (United States), 5 of 69 and 1 of 26 | every draw from 1 September 2025 to 30 December 2026. This takes in all 16 draws already used | published winners by prize, one page a draw |
| **F** | Loto (France), 5 of 49 and 1 of 10 | every draw in the lottery's own history files that has nine ranks, one of them "4 and Chance" and one "Chance with 0 or 1 ball" (decided from rules and column names, never from counts). Regular Loto only, first drawing only | the French lottery's own download files |
| **E** | EuroMillions, 5 of 50 and 2 of 12 | every draw since 27 September 2016, winners in all countries together | the same site |

**Stopping point:** the last draw dated 30 December 2026 or before. Nothing is added or dropped after the counts are seen. A draw is left out only if its page can't be read, or if a count is missing or plainly impossible (a lower prize with fewer winners than a higher one of at least 10 times longer odds). Each one left out is listed with the reason. If a set can't be reached, that is said and the others stand.

## What is worked out
For each draw, *a* is the number of tickets matching 4 balls and the bonus, *b* the lowest prize that needs the bonus (P: bonus and 0 balls. F: Chance and 0 or 1. E: both stars and 1). A lean *e* a ball multiplies the tickets matching *k* balls by (1+e)^k, so the expected *a/b* is known for every *e*.

- **Way 1, PM2 as written.** Log of (*a/b* over its known odds) for each draw, turned into *e*, then the mean and its standard error from the spread between draws. A draw with *a* = 0 can't be used in this way; if there are any, that is reported.
- **Way 2, totals.** Add up *a* over all draws and *b* over all draws, then take one ratio. Error by leaving out one block of 10 draws in a row at a time.

**Why a second way.** People like some numbers better than others, so *a* swings from draw to draw. If the numbers drawn are fair, those swings average out *exactly* in the totals, whatever people like: every ticket has the same chance over all possible draws. They do not average out in a log. A log pulls the mean down by half the variance. So Way 1 leans low when crowds have favourites, which makes a "loss" too easy and a "win" too hard. In the first run the spread was about 7.6 % a ball for one draw, or 30 % in the log, and half the variance is then about 1.1 % a ball. **That is the size of the lean the first run reported (-1.15 %).** This was noticed while planning, before any new draw.

## Marks
- **Loss** (ruled out at 1 %): the one-sided 95 % ceiling on *e* is under 1 % in **both** ways.
- **Win:** *e* is above zero by 2.5 standard errors in **both** ways, and it is also above zero in the other two games.
- Anything else is undecided.
- **P answers PM2 as it was worded.** F is the stronger test, because more French players choose their own numbers and there are more draws. F and E are judged by the same marks and reported separately. P, F and E are not pooled for the verdict.

## Checks the method must pass first
1. In made-up draws with a crowd that has strong favourites (birthday numbers up to twice as popular), Way 2 must give back a planted lean of 0 and of 1 % to within 0.1 % on average.
2. **Shape.** A real lean raises the 2-, 3- and 4-ball prizes in step: (1+e)^2, (1+e)^3, (1+e)^4. If a set shows a deviation of another shape (the *e* from 2 balls and from 4 balls differ by more than 3 standard errors), the cause is more likely how winners are counted than foresight, and a "win" there does not count.

## Said beside the result, whatever it is
- **How big the favourites are.** Swing of *a/b* with how many of the five balls drawn are 31 or lower, and the same swing as a false lean.
- **Correction by the numbers drawn.** The log ratio with the count of balls up to 12 and from 13 to 31 taken out, each set at its known fair average (not the average of these draws). This should narrow the error.
- **Quick picks.** If a share *s* of tickets is chosen by people, their own lean can be up to the ceiling divided by *s*.
- **A few who know it all.** Tickets with all five balls (with or without the bonus) against the number expected: a ceiling on the share of tickets bought by somebody who simply knows.

Anything else is an extra and is marked so.
