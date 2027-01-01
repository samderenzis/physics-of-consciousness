## 97. The switch, tested on a thousand surgeries

**Status: Proposed here, on an established record.** The recordings and their licence are
**Established**. The measures, the marks and the verdicts are **Proposed here**. Every reading
of the result as bearing on a fundamental consciousness is **Speculative**, and none is offered.

### Plain summary

[Recurring structure 1](#recurring-unexplained-structure) is the
study's central testable claim: nearly every account it holds needs a threshold for
consciousness, and the accounts disagree on what kind. A fold jumps, slows down as it is
approached with an exponent near one half, and needs a different dose to come back. A continuous
switch slides, slows with an exponent near one, and needs no different dose. The study's own test
was written out in full: measure the autocorrelation time of cortical signals as a dose ramps
down and then up in the same people, and read off the exponent and the width of the hysteresis.

That test has now been run on the largest body of recordings that could be found for it: VitalDB,
6,388 operations at one Korean hospital, freely licensed, each carrying a forehead
electroencephalogram at 128 samples a second together with the drug the pump was giving. 1,460
cases were read, 504 of them with a clean waking baseline. The marks were written down first (`data/section97_surgery/FIXED-RULES.md`, fingerprint fe0a8e6b199fd649), and the file is unchanged. One fault in it was found afterwards and is recorded beside it rather than fixed in it (`data/section97_surgery/CORRECTIONS.md`): it named the wrong sign for one rival. A second fault was claimed there and has been taken back, and a later check of the sums is recorded there too.

**The slowing missed its mark, and there is no verdict on the rest.** In the minute before
consciousness goes, the autocorrelation time of the 1 to 45 Hz signal is 4 % longer than it is
awake (95 % range 1 to 6), where the mark was 20 %. It reads higher in 57 % of patients (52 to 61),
where 60 % was the mark and nothing at all would give 50 %. So there is a small rise, and it is no sign of a
threshold: in a signal with no rhythm, the study's own law for a fold over a three-minute induction would have shown as +105 % in the same test, and a rhythm that drifts a
little gives a rise with no slowing. **What the miss rules out is narrow.** It rules out
a climb by a half or more in a signal with no rhythm. It can't rule out a rhythm that takes longer to
die away, because the measure hardly sees one: a 10 Hz rhythm that lasts three times longer moves it by 3 % (toy 97.4). The one test that did pass its mark, a peak
in the measure near the crossing, turns out on the same data to be the slow waves of anaesthesia
arriving, and it disappears when the slow waves are taken out. The different dose going in and
coming out is large and nearly universal, 2.5 ug/mL of propofol in 96 % of patients, and it is
also worthless as evidence: reading the dose 75 seconds earlier going in and 75 seconds later
coming out takes the median to +0.03 ug/mL and the share above zero to 51 %, a coin toss. Patient by
patient, 455 of the 600 are wiped out by a delay of under three minutes, at a median of 67 s. The monitor that marks the crossing is itself a trailing
average of tens of seconds. A late monitor is late both times, so the dose should be read earlier coming out too, and not later. Done that way
the difference goes a little sooner, to -0.08 ug/mL at 75 seconds.

The useful result is about the test rather than the brain. **On a resting signal the
autocorrelation time can't tell a slower recovery from a slower rhythm.** An autocorrelation is the
spectrum written another way (the Wiener-Khinchin theorem), so anything read from it moves with the spectrum. Across 3,096
windows it tracks the centre of the power with a rank correlation of -0.85. Made-up signals with a recovery time and
no rhythm at all track it at -1.00 (toy 97.2). So the
test as the study wrote it cannot separate a fold from a continuous switch while any anaesthetic
is moving the spectrum, which is the whole of the interval it asks to be measured over. Toy 97.5
puts a number on the damage: a measure that drifts threefold along the ramp for its own reasons
turns a fold's exponent of 0.50 into 1.30, past the 1.00 of a continuous switch. The threefold is how much the
slow-wave power rises. The measure itself moved far less before the crossing, so that is a what-if and not a finding.

### Core formula

Near a threshold the relaxation time of a disturbance grows as a power of the distance from it:

$$\tau(d) = \tau_0\left|1 - \frac{d}{d_c}\right|^{-z}$$

with $d$ the dose, $d_c$ the threshold dose, $z = \tfrac12$ at a fold and $z = 1$ at a continuous
(supercritical) onset, as the [synthesis](#recurring-unexplained-structure) derives for the study's own models. The
hysteresis width is $H = d_c^{\text{under}} - d_c^{\text{awake}}$, the dose at which consciousness goes less the dose at
which it comes back. A fold makes it positive, and a continuous switch makes it zero if the dose moves slowly enough. Two other readings
are possible, a jump that slows with $z=1$ on the way in and a continuous switch swept too fast, and the synthesis sets them out.

The measured quantity is the lag $\tau$ at which the autocorrelation of a 20 s window of the 1 to
45 Hz signal first falls to $1/e$. For a signal made of one steady rhythm of frequency $f$ the autocorrelation is $\cos(2\pi ft)$, so that lag is

$$\tau=\frac{\arccos(1/e)}{2\pi f}=\frac{0.190}{f}$$

which says nothing about a relaxation time. For a signal with a relaxation time and no rhythm the lag *is* the relaxation time, as far as the
filter allows. A real signal is between the two, and the lag alone doesn't say where. That is the trap the
measurement falls into. Real windows read 1.08 to 2.06 times the one-rhythm value, and signals with no rhythm 1.03 to 1.71 times (toy 97.2).

### What would have to be true

- Consciousness has to go at a threshold in the dose, not over a broad range of it.
- The dose the pump reports has to stand in for the quantity the brain's threshold is in.
- The resting signal has to carry the relaxation time of the thing that is near threshold.
- The moment consciousness goes has to be visible in something other than the signal being
  measured, or the test reads its own output.

### What stops it

- **The measure follows the spectrum, as it must.** Rank correlation -0.85 with the centre of the power and
  +0.94 with the share of power below 4 Hz (toy 97.2). A slower recovery would do the same, so while the
  spectrum moves the two can't be told apart this way.
- **Induction is a bolus, emergence is a cliff.** In 1,052 cases the median fall from a waking
  index to an unconscious one takes 180 s; in 1,219 cases the median return takes 20 s. The study's test
  asks for a ramp down and up; the recordings hold neither. By the rule fixed beforehand, the
  exponent is **not estimable** here and none is reported.
- **The two limbs are different drugs.** Propofol carries nearly every induction; a volatile
  agent carries most of the maintenance and the emergence.
- **The marker is made of the signal.** The bispectral index is computed from the same forehead
  EEG, so it cannot serve as an independent mark of the crossing. Any test whose readout is also
  an EEG measure is partly circular, and is recorded as such whatever it shows.

### Evidence for

- **Peer-reviewed.** **[E]** VitalDB holds 6,388 operations with time-synchronised waveform and
  drug data, including a 128 Hz forehead EEG in 5,566 of them (Lee et al. 2022, full text read).
  Its PhysioNet release carries a Creative Commons Attribution 4.0 licence; every file read here
  was checked against the published SHA-256 list.
- **Derived here.** **[P]** In 504 patients with a waking baseline, the autocorrelation time in
  the minute before the crossing is a median 4 % above the waking value and higher in 57 % of
  them. The mark fixed beforehand was 20 % and 60 % (toy 97.1).
- **Derived here.** **[P]** Made-up recordings with no slowing in them read higher in 50 % of 4,000 runs, so 57 % of 504 patients is a
  real excess, and a small one. A slowing that climbs bit by bit to three times its start reads +78 % and passes the 20 % mark in every run. One that climbs by a half
  reads +24 % and passes in 69 % of runs, and one that climbs by a fifth reads +11 % and passes in 13 % (toy 97.4).
- **Derived here.** **[P]** The same test gives a false alarm, +23 %, when a rhythm drifts from 10 to 6 Hz with no slowing, and reads +3 % when a 10 Hz rhythm comes to last three times longer, which is a slowing it ought to see (toy 97.4).
- **Derived here.** **[P]** Aligned on the crossing, the measure is flat from 6 minutes before to
  1 minute before, rises 4 % at the crossing, and then **falls** to 0.46 of its waking value as
  anaesthesia deepens. A quantity that is supposed to diverge at a threshold instead halves past
  it (toy 97.1).
- **Derived here.** **[P]** Across 3,096 windows the measure tracks the centre of the power at
  Spearman -0.85 and the share below 4 Hz at +0.94, and reads 1.08 to 2.06 times what one rhythm there would give, while the time itself
  moves by a factor of 4.5 (toy 97.2). Signals with a recovery time and no rhythm do the same, so this shows what the measure can't tell apart and not which of the two was there.
- **Derived here.** **[P]** In 600 patients the modelled propofol concentration at the crossing is
  2.53 ug/mL higher going in than coming out, positive in 96 %. The dose moves 7.6 times faster
  going in than coming out, so a reading delay takes it away: at 75 s the difference is +0.03 ug/mL
  and positive in 51 %, a coin toss, and 455 of the 600 patients lose their own within three
  minutes, at a median of 67 s. Read earlier on both limbs, as a late monitor calls for, it is -0.08 and 48 %, and 463 lose theirs, at a median of 66 s (toy 97.3).
- **Peer-reviewed.** **[E]** That hysteresis exists in humans is not new and its cause is
  contested: a deliberate test of neural inertia under slow ramps found the asymmetry largely
  accounted for by the lag between blood and brain (Kuizenga et al. 2018, abstract read). In mice
  the asymmetry survives a correction for brain concentration (Friedman et al. 2010, full text
  read), which is why [section 29](#29-altered-states-psychedelics-meditation-sleep-and-dreams) still carries it.
- **Derived here.** **[P]** The miss is not a matter of too few people. [Section
  65](#65-how-subtle-things-announce-themselves) missed the same sign in 12 people; this misses it in 504 (57 %,
  +4 %), in the second forehead channel of 170 of them (61 %, +13 %), in the 264 patients given no
  volatile agent at all (52 %, +1 %), and in the 90 patients whose induction took ten minutes or
  more, where the measure in fact falls (41 %, -7 %). No subset reaches the mark of 60 % and +20 %.

### Predictions and falsifiers

- **[P]** **A slow ramp would show slowing.** On a dose ramped over 20 minutes or more, with the
  moment of unconsciousness marked by something outside the EEG, the relaxation time of a
  perturbation should rise by more than the 20 % mark. **Falsified** if it is flat there too.
- **[P]** **The fall past the crossing is the spectrum.** The halving of the measure after the
  crossing should vanish when the measure is taken from the response to a knock rather than from
  the resting signal. **Falsified** if a perturbational relaxation time also halves under deeper
  anaesthesia.
- **[P]** **The hysteresis is a clock.** With the crossing marked by a behavioural response
  instead of an index computed from the EEG, the dose difference between going in and coming out
  should fall below 1 ug/mL. **Falsified** if it stays near 2.5 ug/mL with a behavioural marker
  and a slow ramp on both limbs.

### Constraint ledger

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 for the recordings, the rules and all five toys | none | the test is about the brain's own switching and carries nothing about a fundamental layer either way |

### In light of the others

**What only this section says.** The study's single most testable claim has now been put to the
largest suitable public record, and the measure it named cannot carry it: on a resting signal an
autocorrelation time is the spectrum in another form, so an exponent read from it mixes the anaesthetic's
effect on the rhythms with whatever the threshold does.

**What it shares.** [Section 65](#65-how-subtle-things-announce-themselves) missed the same sign in 12 people
and named slow waves as the likeliest reason; this misses it again in 504, and finds the measure tied to slow waves
as closely as it would be to a real slowing. [Section 5](#5-global-neuronal-workspace-gnw) and [section 29](#29-altered-states-psychedelics-meditation-sleep-and-dreams) hold the fold
and the mouse asymmetry that recurring structure 1 rests on; neither is touched, because nothing
here measures what they measure. [Section 2](#2-integrated-information-theory-iit) records that readings which make
consciousness a change of phase meet this miss.

**Where it conflicts.** With any reading of the anaesthesia literature that takes a measured
hysteresis in the index-to-dose relation as evidence of a fold.

### Toys

<!-- TOYS 97 -->

### What would settle it

One experiment, and the recordings say what it has to have. A dose ramped over 20 minutes or more
and then ramped back, in the same people. The moment of unconsciousness marked by something
outside the EEG, such as a hand squeeze to a recorded command, so that the readout is not the
input. And a relaxation time measured from a knock, a brief stimulus, rather than from the
resting signal, because a resting autocorrelation can't tell a slower recovery from a slower rhythm. Two speeds of ramp would show whether a width
shrinks when the dose moves slower, as a continuous switch's would.

**How many people.** It depends on how much people differ, and nobody has measured that. Take a 20 minute ramp, one fitted
exponent a person, and a t-test of the group's mean against the rival's value at $p<0.025$, with a 90 % chance of success and a fifth of the
recordings lost. Then 5 people are enough if they differ by 0.1 in the exponent, 9 if by 0.3 and 18 if by 0.5 (toy 97.5). More people
don't help against a measure that drifts, since every one of them would be wrong the same way. That is the obstacle, and not scatter.
