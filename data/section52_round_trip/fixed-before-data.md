# The brain test, fixed before any recording was downloaded

Written 2026-12-26. Only the dataset's description, participant table and file headers had been read.

**What is tested.** The round-trip proposal says that in a conscious brain, going round a set of
places leaves something over that no per-place private clock can explain. The simplest measurable
version is the closure phase: for three places a, b, c, theta = arg(C_ab C_bc C_ca), where C is the
complex coherency. Any fixed private delay at each place cancels exactly, and so does one simple
travelling wave.

**Data.** OpenNeuro ds005620 v1.0.0 (Bajwa and others 2025), 21 people, 62 scalp channels, awake with
eyes closed (acq-EC) and under propofol sedation (task-sed, acq-rest, run-1, target RASS -4). The person
marked excluded (1037) is left out, so 20 people.

**Measure R.** Twelve channels: F7 Fz F8 T7 C3 C4 T8 P7 Pz P8 O1 O2, average reference over the 62
channels. Seconds 30 to 150 of each recording, resampled to 250 Hz, 2 s Hann windows with half overlap.
Windows whose peak exceeds 6 robust standard deviations of that channel in that recording are dropped,
and both conditions are cut to the same number of windows. Windows are split into odd and even blocks
of 10 s, T = C_ab C_bc C_ca is formed in each half for all 220 triangles and each frequency, and

    R = signed square root of [ sum of Im(T1) Im(T2) / sum of |T1||T2| ].

Noise in the two halves is independent, so it averages to zero and does not fake a remainder.

**Prediction.** R averaged over theta (4 to 8 Hz), alpha (8 to 13 Hz) and beta (13 to 30 Hz) is larger
awake than sedated. One-sided Wilcoxon signed-rank test over people, alpha 0.05.

**What counts against it.** No difference, or a difference the other way, counts against the claim
that this form of the remainder tracks consciousness. It would be reported as a failure.

**What it cannot show.** A nonzero closure phase needs two routes that disagree, not proof of a loop in
the wiring. Two independent waves mixed at the scalp can also give one. Awake scalp recordings carry
more muscle activity, mostly in beta, so theta and alpha are also reported alone. A pass would fit
the proposal and would fit ordinary accounts too.
Sat Dec 26 20:19:37 UTC 2026

## Result of the first test (run 2026-12-27)

R was higher awake in 14 of 20 people, median 0.135 against 0.104, one-sided p = 0.0715. **The
prediction missed its own bar.** Alone, alpha gave 13 of 20, p = 0.011, theta p = 0.139, beta p = 0.041.
Picking alpha after the fact would be choosing the winner, so it gets a test of its own.

## Second test, fixed before downloading the recordings it uses

Same code, same people, other recordings: awake with eyes open (acq-EO) against sedation run-2.
**Prediction:** alpha R is higher awake. One-sided Wilcoxon, alpha 0.05, everyone who has both files.
If it misses, the alpha result counts as chance. The three-band average is reported again beside it.
Sun Dec 27 00:55:59 UTC 2026

## Result of the second test (run 2026-12-27)

18 people (one file missing for 1036, no clean windows for 1061). Alpha R: 0.134 awake against 0.112
sedated, higher in 10 of 18, p = 0.152. **The second prediction missed too, so the alpha result counts
as chance.** The three-band average, reported beside it, was higher awake in 14 of 18, 0.135 against
0.098, p = 0.030, after 14 of 20 and p = 0.0715 the first time. So the average leans the predicted way
twice, in the same people, and neither planned test passed.

Not foreseen when the rule was written: channels that were bad among the twelve were kept rather than
replaced (10 of 40 recordings in test one, 15 of 36 in test two); bad channels were left out of the
average reference.
