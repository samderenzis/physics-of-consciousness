# What was expected and what happened

The guesses are in `rules-and-guesses.md`, fingerprinted in `LOCK.txt` before sorting. They have not been edited.

| Guess | Happened | |
|---|---|---|
| Origin 0, made 7 (5 to 9), can't tell 16 | origin 1, made 3, can't tell 19 | **wrong** on all three. By the letter of the rules it would be 1, 7 and 15 |
| T1: no sign belongs to nearing death | none | right |
| T1: the order is alike in all groups, 0.90 or more | 0.79 to 0.96 | **failed**, and the mark was too high for groups this small |
| T1: DMT just fails 0.70 | 0.81, passes | wrong |
| T2: nearly all "not known" | 23 of 26 | right |
| Toy 1 (now the stone in the insert): gauge explains over half of the carbon and under a tenth of the oxygen number | 76 % and 9 % | right, not blind |
| Toy 2: about 200 witnesses at 40 against 30 % | 204 | right |
| Toy 3: about 400 accounts | 67, or 15 if half are fresh | **wrong** |
| Toy 4: six details | eight | wrong |
| Toy 5: 60 people a road | 60 catch 62 %, 120 catch 82 % | wrong |

## Departures from the plan
- **The clock "being asked" was dropped.** Silence isn't a no.
- **A move had to go the way the ordinary route predicts.** The rules didn't say so. Without this the light and the tunnel would be "made", because people who had heard of such things tell them less.
- **The comparison of late and early tellings (called T3 in `tests.py`) was not planned.** The numbers were seen first; the rule applied to them was already fixed.
- **The read-back of 13 real signs in toy 3 was not planned.**
- **The stone was to be toy 1.** It is a worked example in section 89 instead (`tools/the_stone.py`), and the published counts took its place.
- Toy 3 first assumed that the rate of growth was known (61 accounts). That was too kind and was changed.
