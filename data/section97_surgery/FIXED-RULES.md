# Fixed rules for the surgery-recording test of recurring structure 1

Written 2026-12-31, **before any measurement on the sealed set**. Everything below was fixed
while only the building set (12 % of patients, chosen by a hash of the patient identifier)
had been looked at. The building set was used to write and debug the reader and the
measures, and to learn the geometry of the recordings; no pass mark below was chosen after
seeing a sealed-set number.

## The claim under test

`study/synthesis.md`, recurring structure 1: "The brain sits near one bifurcation, and the
level of consciousness is set by its distance from it." Its stated prediction: near loss and
recovery of consciousness slow fluctuations should grow (critical slowing down), and
recovery should need a different dose from loss (hysteresis) if the switch is a fold but not
if it is continuous. Its stated test: "measure the autocorrelation time of cortical signals
as a dose ramps down and then up, in the same subjects, with the hysteresis width and $z$ as
the readouts: a fold predicts $z\approx\tfrac12$ and $H>0$, a continuous switch $z\approx1$
and $H=0$."

This is a claim about how the brain switches. It cannot show whether consciousness is
fundamental or emergent, and no result here is to be read that way.

## The data

VitalDB, the Seoul National University Hospital intraoperative dataset, 6,388 surgical
cases, read from PhysioNet's copy (v1.0.0, doi:10.13026/czw8-9p62), which carries a
Creative Commons Attribution 4.0 licence. Each downloaded file is checked against the
published SHA256SUMS before it is read. Tracks used: `BIS/EEG1_WAV` (one forehead channel,
128 Hz), `BIS/BIS`, `BIS/SQI`, `BIS/SR`, `BIS/EMG`, `Orchestra/PPF20_CE`, `PPF20_CP`,
`PPF20_RATE`, `Primus/EXP_SEVO`, `Primus/EXP_DES`, and the clinical table.

## Split

Patients (not cases) are split by `sha256("tipping-2026-12-31:" + subjectid) % 100`: under 12
is the building set, the rest is sealed. General anaesthesia only (`ane_type == "General"`).
706 cases fall in the building set and 5,337 in the sealed set. The sealed set is measured
once, with the rules below.

## Inclusion, per case

1. BIS EEG present over the window being measured, with no missing samples in the window.
2. `BIS/SQI` at least 50 at the window's centre.
3. Window peak amplitude under 200 uV (electrocautery and movement).
4. Window variance over 1 uV^2 (a detached sensor reads a flat line).
5. `BIS/SR` equal to 0 at the window's centre. Burst suppression raises any autocorrelation
   measure for a reason that has nothing to do with a threshold, so suppressed windows are
   excluded rather than counted.
6. For the slowing test: an awake baseline, meaning at least 60 s of clean windows with
   BIS above 80 before the first fall below 60.
7. For the hysteresis test: `Orchestra/PPF20_CE` present on both limbs.

## Measures

Each window is 20 s, stepped 10 s, detrended by removing its mean, band-passed 1 to 45 Hz by
zeroing Fourier coefficients outside the band.

- **Primary, $\tau$:** the lag at which the autocorrelation of the 1 to 45 Hz window first
  falls to $1/e$, interpolated between samples, in milliseconds. This is the study's own
  "autocorrelation time of cortical signals".
- **Control A, $\tau_{4-45}$:** the same, from a 4 to 45 Hz window. Propofol and sevoflurane
  add slow waves, and slow waves lengthen an autocorrelation on their own; section 65 already
  records that this is how the study's earlier slowing test came apart.
- **Control B, residual autocorrelation:** lag-1 autocorrelation of what an AR(2) fit to the
  window leaves over.
- **Reported beside them:** window variance and band powers 1-4, 4-8, 8-14, 14-30, 30-45 Hz.

## The four tests and their pass marks

**Test 1, slowing on the way in.** Compare the median $\tau$ of the clean windows in the 60 s
before the first BIS fall below 60 with the median $\tau$ of the awake baseline windows, in
the same patient. **Passes** only if all three hold: $\tau$ rises in at least 60 % of
included patients; the median rise is at least 20 % of the awake value; and **both** controls
also rise, in at least 55 % of patients and with a positive median rise. If the raw measure
rises and the controls do not, the result is recorded as slow waves and not as slowing.

**Test 2, the shape of a crossing.** A system pushed past a threshold should be slowest near
it, so $\tau$ should peak around the transition and fall again deeper. **Passes** if the
window of largest $\tau$ lies within 120 s of the BIS crossing in at least 50 % of patients,
against 33 % expected if the three thirds of the descent were equally likely.

**Test 3, hysteresis.** $H = C_e(\text{first BIS}<60) - C_e(\text{last return above } 70)$,
propofol effect-site concentration, same patient. Reported as the median and the share
positive. **Declared in advance:** this number cannot by itself show neural inertia, because
$C_e$ is a model's output and not a measurement, and the model's error is largest when the
drug is given fast. So the rival is tested in the same pass: Spearman correlation between $H$
and the duration of the descent. If the correlation is positive with $p<0.05$, the
hysteresis is recorded as consistent with a drug lag and uninformative about the fold, even
if $H>0$ in most patients. A further subset is fixed now: patients given no volatile agent at
all (no sevoflurane and no desflurane track above 0.1 %), so that the same drug carries both
limbs.

**Test 4, the exponent $z$.** $\tau$ against distance from the threshold dose, fitted as a
power law over the induction limb. **Declared in advance:** if the median descent in the
sealed set is shorter than 600 s, or if fewer than 8 clean windows per patient fall between
the start of the descent and the crossing, $z$ is **not estimable** from these recordings and
no fit is reported. A fit over three or four points of a bolus is not a measurement of a
critical exponent, and reporting one would be the worst thing this test could do.

## Rivals carried through every test

1. **Slow waves.** Covered by Control A and Control B above.
2. **Drug lag.** Covered by the correlation in Test 3, and by comparing $C_e$ with $C_p$.
3. **Burst suppression.** Excluded by rule 5; the share of excluded windows is reported.
4. **Muscle and noise.** `BIS/EMG` is reported beside $\tau$ for every bin, and windows over
   200 uV are dropped.
5. **Circularity.** BIS is computed from the same EEG that $\tau$ is computed from, so BIS
   cannot serve as an independent mark of the transition. Where BIS locates a crossing, the
   readout is a **drug concentration** and not an EEG measure. Test 1 and Test 2, whose
   readouts are EEG measures, are therefore recorded as partly circular whatever they show,
   and that is stated with the result.
6. **Can the method see a real slowing at all?** Before the sealed set is read, the same
   estimator is run on two made-up series of the same length, window count and sampling rate:
   an AR(1) series whose time constant rises by a factor of 3 along the descent, and one
   whose time constant is flat. The test is only meaningful if the first is detected and the
   second is not.

## What counts as the answer

Pass, fail or can't tell, whichever the rules give, with the can't-tell spelled out as what
the recordings cannot show and what data could. A can't-tell is a result and is reported as
one.
