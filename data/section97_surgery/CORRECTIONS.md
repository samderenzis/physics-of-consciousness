# Corrections to the fixed rules, written after the sealed set was read

FIXED-RULES.md is left exactly as it was written, because a pre-registration that is edited
afterwards is worth nothing. Two things in it were wrong or incomplete (the second turned out not to be, see there), and both are recorded
here instead.

## 1. Test 3 names the wrong sign for the drug-lag rival

The rule says: "Spearman correlation between $H$ and the duration of the descent. If the
correlation is positive with $p<0.05$, the hysteresis is recorded as consistent with a drug lag."

That is backwards. A drug lag makes the apparent hysteresis **larger when the drug goes in
faster**, that is, when the descent is **shorter**, so the rival predicts a **negative**
correlation with duration.

What was measured: Spearman $r = +0.112$, $p = 0.0058$, $n = 600$. By the letter of the rule that
triggers the "consistent with a drug lag" verdict; by the rival's real prediction it points
weakly the other way. The correlation is small either way, so the rule's verdict does not rest on
a correlation that means what the rule said it meant, and the honest reading is that **this
particular test settled nothing**.

The hysteresis is still uninformative about a fold, for a reason the rules did anticipate under
Rival 5 and which toy 97.3 measures directly: the crossing is located by an index that is a
trailing average of the same EEG, the dose moves 7.6 times faster going in than coming out, and a
reading delay of a median 67 s removes the whole of the 2.53 ug/mL. That, and not the
correlation, is what carries the verdict.

## 2. Test 1 is read against the wrong null

The rule compares the share of patients in whom the measure rises against 60 %, with 50 % the
implied null. It is not 50 %. The waking baseline is drawn from a longer stretch of recording
than the minute before the crossing, and the measure is not symmetric under that, so made-up
recordings with nothing happening in them read higher in **52 %** of runs (200 runs, toy 97.4).
The measured 57 % is therefore about five points above a no-effect null and not seven above a
half, which changes nothing about the verdict (the size, +4 % against a mark of +20 %, is what
fails the test) but would have changed a reading that leaned on the share alone.

**This correction was itself wrong, and version 1.17.1 takes it back.** The 52 % was the luck of 200 runs, which
can't tell 52 from 50. In 40,000 runs 50.1 % read higher, give or take 0.25, with the filter of the fixed rules and without it, and toy 97.4
now uses 4,000. The longer waking stretch doesn't bias the share. So the implied null of a half was right, the measured 57 % (95 % range 52 to 61) is a
real excess, and a small one. The verdict doesn't change: the mark was 60 % and +20 %, and the size is +4 % (1 to 6).

## 2a. Four more, found in version 1.17.1

- **Rival 6 was checked with the wrong signal.** The rules ask for a made-up series whose time constant rises along the descent. Toy 97.4 compared a steady
  20 ms with a steady 60 ms and left out the 1 to 45 Hz filter. It gave +193 %. Done as the rules say, a climb from 20 to 60 ms in the last minute reads
  +78 % and passes the 20 % mark in every run, so the method does see a real slowing of that size. It passes a climb to 30 ms in 69 % of runs and a climb to
  24 ms in 13 %, and it reads +3 % when a 10 Hz rhythm comes to last three times longer.
- **The quarter period was wrong.** One steady rhythm of frequency f crosses 1/e at 0.190 / f, not 0.250 / f. The measured times did not change.
  `code/estimator.py` is left as it was run, and still prints the quarter period.
- **Following the spectrum proves no rhythm.** Signals with a recovery time and no rhythm follow it at Spearman -1.00. The measure can't tell the two apart,
  which is why it can't carry the test. That it *is* a frequency was never shown.
- **The dose was moved the wrong way on the way up.** A late monitor is late both times, so the dose should be read earlier on both limbs, and `code/lag.py` reads
  it later coming up. Read earlier both times, the hysteresis at 75 s is -0.08 ug/mL and not +0.03, and the median delay that removes it 66 s and not 67.

## 3. What was not pre-registered at all

These were found while trying to break the result and are **leads, not results**:

- that the measure tracks the centre of the power at Spearman -0.85 (toy 97.2);
- that the measure **falls** to 0.46 of waking past the crossing (toy 97.1);
- that a threefold spectral drift turns a fold's exponent of 0.50 into 1.30 (toy 97.5);
- the second forehead channel, the no-volatile subset and the slow-induction subset (toy 97.1 and
  `code/break.py`), all of which were chosen after the sealed set had been read once.

## 4. Which cases were read

The sealed set holds 5,337 cases. 1,460 were downloaded and read, taken in case-number order
rather than at random, because the download was stopped on time rather than on a count. Case
number runs roughly with date of operation, so the sample is the earlier part of the year. Nothing
in the result depends on a case's date as far as can be seen, but the sample is not a random draw
from the sealed set and is not described as one.
