# No sign that crowds foresee the lottery

**[Read the paper](lottery-paper.pdf)** (eight pages, of which the last three are details and sources). A preprint of 31 December 2026, not peer reviewed. It's also a [preprint on rxiVerse, number 2612.0057](https://rxiverse.org/abs/2612.0057), not peer reviewed there either.

If people could sense what was coming, even faintly, a few too many lottery tickets would match the draw. In 2,485 draws of two lotteries, with about 31 billion tickets, they don't. A lean of 1 % a ball toward the coming numbers, shared by all tickets, is ruled out. A smaller one, or a few gifted people, is not. About half the tickets are reported to be picked by machine, and for the other half alone the limit is about 1.4 % in the French Loto and 0.8 % in EuroMillions.

![The leans found in both games. Every range covers zero, and none reaches the mark of 1 percent](figures/fig2_result.png)

This test was done largely by an AI. Two other AIs, Perplexity and ChatGPT, reviewed drafts. No human specialist has reviewed it. The paper says who did what.

## Repeat it

1. From the French lottery's own pages, download and unzip these history files into one folder:
   - Loto: `loto2017.csv` (March 2017 on), `loto_201902.csv` (February 2019 on), `loto_201911.csv` (November 2019 on)
   - EuroMillions: `euromillions_4.csv` (September 2016 on), `euromillions_201902.csv` (March 2019 on), `euromillions_202002.csv` (February 2020 on)
2. Run, with nothing but Python 3:
   - `python3 code/recheck.py FOLDER` for the Loto
   - `python3 code/recheck_euromillions.py FOLDER` for EuroMillions
3. Compare with `record/recheck_loto.txt` and `record/recheck_euromillions.txt`.

Both stop at the paper's last draw. Change `LAST` near the top of each to take in later ones.

The lottery's files aren't here, because its site claims rights over its databases.

## What else is here

| File | What it is |
|---|---|
| `code/loto_table.py`, `code/first_analysis.py` | the planned Loto sums: the first makes the table that the second reads (NumPy and SciPy) |
| `code/euromillions.py` | the planned EuroMillions sums, table and all (NumPy and SciPy) |
| `code/errors.py`, `code/more_sums.py` | where the errors come from, the five-ball sums, the limit for hand-picked tickets, the equivalence test, both games together (NumPy and SciPy) |
| `code/third_look.py` | both ends of the ranges, EuroMillions before and since February 2020, the quiet-day gap of both games together (NumPy and SciPy) |
| `code/made_up_crowd.py` | would the test have seen a lean? Appendix B of the paper (NumPy and SciPy). It replaces the made-up crowd at the end of `stress.py`, which swung a third too little |
| `code/quiet_days.py`, `code/quiet_hours.py`, `record/quiet-*-before-running.md` | the quiet magnetic days, section 7 and appendix C, with their rules and logs (NumPy and SciPy) |
| `code/stress.py`, `code/fair_balls.py` | other checks in section 6 of the paper (NumPy and SciPy). One line of `record/stress.txt` also needs an older copy of `loto_201911.csv`, saved in January 2023 |
| `code/figures.py` | the two pictures (Matplotlib) |
| `record/plan.md`, `record/first-run-LOCK.txt`, `record/euromillions-LOCK.txt` | the plan, and when each file was fixed, by our own clock |
| `record/first-run/` | the first run's programs and what they printed, Powerball included |
| the rest of `record/` | what each program printed |
| `lottery-paper.tex`, `figures/` | the paper's source. Run `pdflatex` on it twice |

For the quiet days, take `data/kp-daily.csv` from [DataHub's copy of the Kp index](https://github.com/datasets/kp-index) (GFZ Potsdam, CC BY 4.0) and keep the date and the daily Ap: `awk -F, 'NR>1{print $1","$3}' kp-daily.csv > ap.csv`. `quiet_hours.py` reads that file and `data/kp-3-hourly.csv` as they are.

SHA-256 of the lottery files we used. They were copies that other people had saved, not our own downloads. The first four cover closed periods and shouldn't change. The last two get new draws, so a newer one won't match:

```text
bb94c49747b0b8412f6461e0b6d40f811e411499ec0657f540f9dbdd4c503472  loto2017.csv
3bdfb1024ae42a44d4b29e92a5c049a7240cae707c7c099a948bf87013fd53da  loto_201902.csv
5e3c22f7ae33cb3133c4ebce23622135bd837df2464de514490976f12f3643ad  euromillions_4.csv
b0b827af547b0d1d47d5de7616859514e379c9bac208dd38c9f667a93cb21bbf  euromillions_201902.csv
3dd0e0ee5e5cb4cda05b359fe7a172d7db007015f10157b9a95919a77537a187  loto_201911.csv
e29d7bb89cf2db4b03d91bc6e297c4a4c22e648b4810ce9121ced2e52d59e702  euromillions_202002.csv
```

## Licence

Text and figures: CC BY 4.0. Programs: MIT. Neither covers the lottery's own files.
