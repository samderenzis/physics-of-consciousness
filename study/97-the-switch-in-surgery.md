## 97. The switch, tested on a thousand surgeries

**Status: Proposed here, on an established record.** The recordings and their licence are
**Established**. The measures, the marks and the verdicts are **Proposed here**. Every reading
of the result as bearing on a fundamental consciousness is **Speculative**, and none is offered.

### Plain summary

[Recurring structure 1](synthesis.md#recurring-unexplained-structure) is the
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
(supercritical) onset, as the [synthesis](synthesis.md#recurring-unexplained-structure) derives for the study's own models. The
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
  read), which is why [section 29](29-altered-states.md#29-altered-states-psychedelics-meditation-sleep-and-dreams) still carries it.
- **Derived here.** **[P]** The miss is not a matter of too few people. [Section
  65](65-how-subtle-things-show.md#65-how-subtle-things-announce-themselves) missed the same sign in 12 people; this misses it in 504 (57 %,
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

**What it shares.** [Section 65](65-how-subtle-things-show.md#65-how-subtle-things-announce-themselves) missed the same sign in 12 people
and named slow waves as the likeliest reason; this misses it again in 504, and finds the measure tied to slow waves
as closely as it would be to a real slowing. [Section 5](05-global-workspace.md#5-global-neuronal-workspace-gnw) and [section 29](29-altered-states.md#29-altered-states-psychedelics-meditation-sleep-and-dreams) hold the fold
and the mouse asymmetry that recurring structure 1 rests on; neither is touched, because nothing
here measures what they measure. [Section 2](02-iit.md#2-integrated-information-theory-iit) records that readings which make
consciousness a change of phase meet this miss.

**Where it conflicts.** With any reading of the anaesthesia literature that takes a measured
hysteresis in the index-to-dose relation as evidence of a fold.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_the_fixed_test.py`](../toys/97_the_switch_in_surgery/01_the_fixed_test.py) | does the brain slow down as it goes under, in 1,460 real surgeries? |
| 2 | [`02_what_the_measure_tracks.py`](../toys/97_the_switch_in_surgery/02_what_the_measure_tracks.py) | can an autocorrelation time tell a slow recovery from a slow rhythm? |
| 3 | [`03_the_hysteresis_and_the_clock.py`](../toys/97_the_switch_in_surgery/03_the_hysteresis_and_the_clock.py) | is the different dose going in and coming out a fold, or a clock? |
| 4 | [`04_can_it_see_a_real_slowing.py`](../toys/97_the_switch_in_surgery/04_can_it_see_a_real_slowing.py) | could this method have seen a slowing if one were there? |
| 5 | [`05_what_it_would_take.py`](../toys/97_the_switch_in_surgery/05_what_it_would_take.py) | what recording would actually settle whether the switch is a fold? |

<details>
<summary><b>Level 1: <code>01_the_fixed_test.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - does the brain slow down as it goes under, in 1,460 real surgeries?
Status: [Proposed here] as a test of the study's recurring structure 1.

The study's recurring structure 1 says the brain sits near one bifurcation and that the level
of consciousness is its distance from it. Near the switch, fluctuations should take longer to
die away. This runs that test on VitalDB, with the pass marks fixed before the sealed patients
were touched (data/section97_surgery/FIXED-RULES.md): the autocorrelation time of the 1 to 45 Hz
forehead signal in the minute before the BIS index crosses 60, against the same patient's awake
level. Passing needs a rise in 60 % of patients and a median rise of 20 %, and both controls
rising too.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402
import _surgery as sg  # noqa: E402

PASS_SHARE = 0.60
PASS_RISE = 0.20
CONTROL_SHARE = 0.55
NEAR_SHARE = 0.50

MEASURES = (("tau", "autocorrelation time, 1 to 45 Hz", "primary"),
            ("tnd", "the same with 1 to 4 Hz taken out", "control A"),
            ("res", "what an AR(2) fit leaves over", "control B"))


def verdicts(cases):
    """The share rising and the median change for the primary measure and both controls."""
    out = {}
    for key, _name, _role in MEASURES:
        rows = sg.with_both(cases, key + "_awake", key + "_pre")
        out[key] = sg.share_and_change(rows, key + "_awake", key + "_pre") + (len(rows),)
    return out


def give_or_take(rows, before, after, draws):
    """The 95 % range of the share rising and of the median change, by drawing patients again."""
    a, b = sg.column(rows, before), sg.column(rows, after)
    d = (b - a) / np.abs(a)
    again = d[rng(9710).integers(0, len(d), (draws, len(d)))]
    return np.percentile((again > 0).mean(1), [2.5, 97.5]), np.percentile(np.median(again, 1), [2.5, 97.5])


def main(quick=False):
    cases = sg.table("surgery_cases")
    aligned = sg.table("surgery_aligned")
    got = verdicts(cases)
    print(toy_title(__file__))
    print(f"  patients with an awake baseline and a clean minute before the crossing: {got['tau'][2]}")
    print("  TEST FIXED BEFOREHAND")
    for key, name, role in MEASURES:
        share, change, n = got[key]
        print(f"    {name:34s} ({role:9s}) rises in {share * 100:3.0f} % of {n}, median change {change * 100:+5.0f} %")
    primary = (got["tau"][0] >= PASS_SHARE) and (got["tau"][1] >= PASS_RISE)
    controls = all(got[k][0] >= CONTROL_SHARE and got[k][1] > 0 for k in ("tnd", "res"))
    print(f"    pass mark: primary in {PASS_SHARE * 100:.0f} % of patients and {PASS_RISE * 100:+.0f} %"
          f"  ->  {'met' if primary else 'NOT met'}")
    print(f"    both controls in {CONTROL_SHARE * 100:.0f} % and positive  ->  {'met' if controls else 'NOT met'}")
    passed = primary and controls
    print(f"    VERDICT: {'PASSED' if passed else 'MISSED'}")
    share, size = give_or_take(sg.with_both(cases, "tau_awake", "tau_pre"), "tau_awake", "tau_pre", 400 if quick else 4000)
    print(f"    how sure (95 %): rises in {share[0] * 100:.0f} to {share[1] * 100:.0f} %, change {size[0] * 100:+.0f} to {size[1] * 100:+.0f} %;"
          " with nothing slowing it would be 50 % and 0 (toy 97.4)")
    print("    so there is a rise, too small to pass. A rhythm that drifts a little gives one too (toy 97.4)")

    near = sg.column(cases, "peak_near")
    near = near[np.isfinite(near)]
    near_nd = sg.column(cases, "peak_near_nd")
    near_nd = near_nd[np.isfinite(near_nd)]
    band = sg.column(cases, "frac_near")
    band = band[np.isfinite(band)]
    peak_passed = float(near.mean()) >= NEAR_SHARE
    print("  SECOND TEST FIXED BEFOREHAND, the shape of a crossing")
    print(f"    largest autocorrelation time within 120 s of the crossing in {near.mean() * 100:.0f} %"
          f" of {len(near)} patients, against {np.median(band) * 100:.0f} % of the windows lying in that band")
    print(f"    the same on the 4 to 45 Hz measure: {near_nd.mean() * 100:.0f} %")
    print(f"    VERDICT: {'PASSED' if peak_passed else 'MISSED'} (pass mark {NEAR_SHARE * 100:.0f} %)")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    for (prefix, name, colour) in (("tau", "autocorrelation time, 1 to 45 Hz", "#b71c1c"),
                                   ("tnd", "the same with 1 to 4 Hz taken out", "#1565c0"),
                                   ("del", "power in 1 to 4 Hz", "#2e7d32")):
        med, lo, hi, n = sg.aligned_median(aligned, prefix)
        ax.plot(sg.BIN_MID, med, color=colour, lw=2, marker="o", ms=4, label=name)
        ax.fill_between(sg.BIN_MID, lo, hi, color=colour, alpha=0.12)
        if prefix == "tau":
            print(f"    patients per bin: {n.min()} to {n.max()}")
            print("    median over patients, awake = 1, from 6 minutes before the crossing to 5 after:")
            print("      " + "  ".join(f"{int(b):+4d} s {v:.2f}" for b, v in zip(sg.BIN_MID, med) if np.isfinite(v)))
    ax.axvline(0, color="k", ls="--", lw=1)
    ax.axhline(1, color="grey", lw=0.8)
    ax.set_xlabel("seconds from the crossing")
    ax.set_ylabel("median over patients, awake = 1")
    ax.set_title("Flat before the switch, and a fall after it", fontsize=10)
    ax.legend(fontsize=8, loc="lower left")
    ax.grid(alpha=0.3)

    width = 0.6
    names = [name for _k, name, _r in MEASURES]
    vals = [got[k][1] * 100 for k, _n, _r in MEASURES]
    ax2.bar(np.arange(3), vals, width=width, color=["#b71c1c", "#1565c0", "#455a64"])
    ax2.axhline(PASS_RISE * 100, color="#b71c1c", ls="--", lw=1, label="pass mark for the primary")
    ax2.axhline(0, color="k", lw=0.8)
    ax2.set_xticks(np.arange(3))
    ax2.set_xticklabels(["1 to 45 Hz", "4 to 45 Hz", "AR(2) left over"], fontsize=9)
    ax2.set_ylabel("median change from awake, %")
    ax2.set_title("Only the measure that is not a slowing measure moves", fontsize=10)
    ax2.legend(fontsize=8)
    ax2.grid(axis="y", alpha=0.3)
    savefig(fig, __file__)
    return {"passed": passed, "peak_passed": peak_passed, "measures": got}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: slowing {'PASSED' if result['passed'] else 'MISSED'}, "
          f"peak near the crossing {'PASSED' if result['peak_passed'] else 'MISSED'} "
          f"({result['measures']['tau'][2]} patients)")
```

Output of `python run_toys.py 97/01 -v`:

```text
Does the brain slow down as it goes under, in 1,460 real surgeries?
  patients with an awake baseline and a clean minute before the crossing: 504
  TEST FIXED BEFOREHAND
    autocorrelation time, 1 to 45 Hz   (primary  ) rises in  57 % of 504, median change    +4 %
    the same with 1 to 4 Hz taken out  (control A) rises in  60 % of 504, median change    +6 %
    what an AR(2) fit leaves over      (control B) rises in  88 % of 504, median change   +68 %
    pass mark: primary in 60 % of patients and +20 %  ->  NOT met
    both controls in 55 % and positive  ->  met
    VERDICT: MISSED
    how sure (95 %): rises in 52 to 61 %, change +1 to +6 %; with nothing slowing it would be 50 % and 0 (toy 97.4)
    so there is a rise, too small to pass. A rhythm that drifts a little gives one too (toy 97.4)
  SECOND TEST FIXED BEFOREHAND, the shape of a crossing
    largest autocorrelation time within 120 s of the crossing in 66 % of 1017 patients, against 28 % of the windows lying in that band
    the same on the 4 to 45 Hz measure: 48 %
    VERDICT: PASSED (pass mark 50 %)
    patients per bin: 163 to 504
    median over patients, awake = 1, from 6 minutes before the crossing to 5 after:
      -330 s 0.99  -270 s 0.98  -210 s 0.99  -150 s 0.99   -90 s 0.99   -30 s 1.04   +30 s 1.03   +90 s 0.60  +150 s 0.57  +210 s 0.50  +270 s 0.48  +330 s 0.46
```

![does the brain slow down as it goes under, in 1,460 real surgeries?](../figures/97_the_switch_in_surgery/01_the_fixed_test.png)

*Limits:* One forehead channel through a monitor's own filters, and the moment consciousness goes is taken from an index computed from that same signal, so the test is partly circular whatever it shows. The awake baseline is drawn from a longer stretch than the minute before the crossing, which does not bias the share that rises (toy 97.4). Patients, not recordings, were split, but the 1,460 read are the earlier case numbers rather than a random draw.

</details>

<details>
<summary><b>Level 2: <code>02_what_the_measure_tracks.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - can an autocorrelation time tell a slow recovery from a slow rhythm?
Status: [Proposed here] from the recordings, as a limit on the study's own test.

The study's test asks for "the autocorrelation time of cortical signals". For a pure rhythm of
frequency f the autocorrelation is cos(2 pi f t), which first falls to 1/e at

    arccos(1/e) / (2 pi f) = 0.190 / f ,

whatever the recovery time is. This puts the measured time of 3,096 single windows from the surgeries
beside that number. Then it does the same with made-up signals that have a recovery time and no rhythm
at all. They follow the spectrum just as closely, and they have to: an autocorrelation is the spectrum
written another way (the Wiener-Khinchin theorem). So the time can't say which of the two has changed.

Until version 1.17.1 this toy used a quarter of a period, 0.25 / f, and read the match as proof of a
rhythm. The number was wrong and the match proves nothing either way. The measured data are unchanged.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scipy.signal import lfilter  # noqa: E402
from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402
import _surgery as sg  # noqa: E402

QUINTILES = 5
FS, WINDOW_S = 128, 20
BANDS = ((1, 4, 2.5), (4, 8, 6.0), (8, 14, 11.0), (14, 30, 22.0), (30, 45, 37.5))    # Hz, and each band's middle
ONE_RHYTHM = 1000 * np.arccos(np.exp(-1)) / (2 * np.pi)      # ms times Hz, 190.0


def spearman(x, y):
    """Rank correlation, with no other library."""
    rx = np.argsort(np.argsort(x)).astype(float)
    ry = np.argsort(np.argsort(y)).astype(float)
    return float(np.corrcoef(rx, ry)[0, 1])


def by_frequency(centre, tau, parts=QUINTILES):
    """Median measured time in each band of centre frequency, with what one rhythm there would give."""
    edges = np.quantile(centre, np.linspace(0, 1, parts + 1))
    out = []
    for i in range(parts):
        sel = (centre >= edges[i]) & (centre <= edges[i + 1])
        f0 = float(np.median(centre[sel]))
        out.append((f0, float(np.median(tau[sel])), ONE_RHYTHM / f0, int(sel.sum())))
    return out


def no_rhythm(count):
    """Signals with a recovery time and nothing else, measured as the recordings were: time in ms and centre in Hz."""
    g, n = rng(9720), FS * WINDOW_S
    true = np.exp(g.uniform(np.log(0.008), np.log(0.120), count))
    x = np.array([lfilter([1.0], [1.0, -np.exp(-1 / (t * FS))], g.normal(size=n + 2 * FS))[2 * FS:] for t in true])
    hz, spec = np.fft.rfftfreq(n, 1 / FS), np.fft.rfft(x)
    spec[:, (hz < 1) | (hz > 45)] = 0
    power = np.array([(np.abs(spec[:, (hz >= lo) & (hz <= hi)]) ** 2).sum(1) for lo, hi, _ in BANDS])
    centre = (power * np.array([mid for *_, mid in BANDS])[:, None]).sum(0) / power.sum(0)
    ac = np.fft.irfft(np.abs(np.fft.rfft(np.fft.irfft(spec, n), 2 * n)) ** 2, 2 * n)[:, :FS + 1]
    ac = ac / ac[:, :1]
    k, row = np.argmax(ac < np.exp(-1), axis=1), np.arange(count)
    read = (k - 1 + (ac[row, k - 1] - np.exp(-1)) / (ac[row, k - 1] - ac[row, k])) / FS
    return 1000 * true, 1000 * read, centre


def main(quick=False):
    rows = sg.table("surgery_windows")
    tau = sg.column(rows, "tau_ms")
    centre = sg.column(rows, "centre_hz")
    slow = sg.column(rows, "share_1_4")
    alpha = sg.column(rows, "share_8_14")
    keep = np.isfinite(tau) & np.isfinite(centre) & (tau > 0)
    tau, centre, slow, alpha = tau[keep], centre[keep], slow[keep], alpha[keep]
    print(toy_title(__file__))
    print(f"  windows: {len(tau)}")
    print(f"  measured time against the centre of the power:  Spearman {spearman(tau, centre):+.3f}")
    print(f"  measured time against the share in 1 to 4 Hz:   Spearman {spearman(tau, slow):+.3f}")
    print(f"  measured time against the share in 8 to 14 Hz:  Spearman {spearman(tau, alpha):+.3f}")
    print(f"  one rhythm of frequency f crosses 1/e at arccos(1/e) / (2 pi f) = {ONE_RHYTHM / 1000:.3f} / f, not 0.250 / f")
    table = by_frequency(centre, tau, QUINTILES if not quick else 3)
    print("  band of centre frequency, measured time, and what one rhythm there would give:")
    ratios = []
    for f0, med, ideal, n in table:
        ratios.append(med / ideal)
        print(f"    {f0:5.1f} Hz (n {n:5d}):  measured {med:6.1f} ms,  one rhythm {ideal:6.1f} ms,  ratio {med / ideal:4.2f}")
    print(f"  the measured time is {min(ratios):.2f} to {max(ratios):.2f} times that, a spread of {max(ratios) / min(ratios):.2f},"
          f" while the time itself changes by a factor of {table[0][1] / table[-1][1]:.1f}")
    true, read, where = no_rhythm(600 if not quick else 120)
    plain = by_frequency(where, read, QUINTILES if not quick else 3)
    close = [med / ideal for _f, med, ideal, _n in plain]
    print(f"  made-up signals with a recovery time and NO rhythm ({len(true)}, 8 to 120 ms):")
    print(f"    read time against the centre of the power:    Spearman {spearman(read, where):+.3f}")
    print(f"    read time against the true recovery time:     Spearman {spearman(read, true):+.3f}")
    print(f"    read time is {min(close):.2f} to {max(close):.2f} times what one rhythm at their centre would give")
    print("  so following the spectrum is no sign of a rhythm. The measure can't tell a slower recovery from a slower rhythm")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    step = 1 if not quick else 3
    ax.scatter(centre[::step], tau[::step], s=4, alpha=0.18, color="#90a4ae", label="one window of a surgery")
    ax.plot([t[0] for t in table], [t[1] for t in table], "o-", color="#b71c1c", lw=2, label="median in each band")
    grid = np.linspace(max(2.5, centre.min()), min(14.0, centre.max()), 60)
    ax.plot(grid, ONE_RHYTHM / grid, ls="--", color="#455a64", lw=1.5, label="one rhythm and no recovery time, 0.190 / f")
    ax.plot([t[0] for t in plain], [t[1] for t in plain], "s-", color="#1565c0", lw=1.5, ms=5,
            label="made up: a recovery time and no rhythm")
    ax.set_xlim(2.5, 14)
    ax.set_ylim(0, 160)
    ax.set_xlabel("centre of the 1 to 45 Hz power, Hz")
    ax.set_ylabel("autocorrelation time, ms")
    ax.set_title("A slow rhythm and a slow recovery look alike", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    ax2.scatter(slow[::step], tau[::step], s=4, alpha=0.18, color="#2e7d32")
    ax2.set_xlabel("share of the power in 1 to 4 Hz")
    ax2.set_ylabel("autocorrelation time, ms")
    ax2.set_title(f"It moves with the share of slow waves (Spearman {spearman(tau, slow):+.2f})", fontsize=10)
    ax2.grid(alpha=0.3)
    savefig(fig, __file__)
    return {"rho_centre": spearman(tau, centre), "table": table, "ratios": ratios, "plain": spearman(read, where)}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: the measure follows the spectrum (Spearman {result['rho_centre']:+.2f}), and so does a signal with no"
          f" rhythm in it ({result['plain']:+.2f}), so it can't say which of the two it has measured")
```

Output of `python run_toys.py 97/02 -v`:

```text
Can an autocorrelation time tell a slow recovery from a slow rhythm?
  windows: 3096
  measured time against the centre of the power:  Spearman -0.850
  measured time against the share in 1 to 4 Hz:   Spearman +0.944
  measured time against the share in 8 to 14 Hz:  Spearman -0.788
  one rhythm of frequency f crosses 1/e at arccos(1/e) / (2 pi f) = 0.190 / f, not 0.250 / f
  band of centre frequency, measured time, and what one rhythm there would give:
      4.0 Hz (n   622):  measured   89.9 ms,  one rhythm   47.2 ms,  ratio 1.90
      5.6 Hz (n   621):  measured   70.2 ms,  one rhythm   34.0 ms,  ratio 2.06
      6.9 Hz (n   620):  measured   36.4 ms,  one rhythm   27.7 ms,  ratio 1.31
      8.2 Hz (n   619):  measured   25.7 ms,  one rhythm   23.3 ms,  ratio 1.10
     10.3 Hz (n   620):  measured   19.9 ms,  one rhythm   18.4 ms,  ratio 1.08
  the measured time is 1.08 to 2.06 times that, a spread of 1.91, while the time itself changes by a factor of 4.5
  made-up signals with a recovery time and NO rhythm (600, 8 to 120 ms):
    read time against the centre of the power:    Spearman -0.998
    read time against the true recovery time:     Spearman +0.988
    read time is 1.03 to 1.71 times what one rhythm at their centre would give
  so following the spectrum is no sign of a rhythm. The measure can't tell a slower recovery from a slower rhythm
```

![can an autocorrelation time tell a slow recovery from a slow rhythm?](../figures/97_the_switch_in_surgery/02_what_the_measure_tracks.png)

*Limits:* The centre of the power is a five-band weighted mean, not a spectral peak, and the windows are a one-in-eight sample. The value 0.190 / f holds only for a single steady rhythm; a signal with two rhythms, or one that dies away, crosses elsewhere. The made-up signals have one recovery time each. It shows what the measure can't tell apart, not which of the two a brain had.

</details>

<details>
<summary><b>Level 3: <code>03_the_hysteresis_and_the_clock.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - is the different dose going in and coming out a fold, or a clock?
Status: [Proposed here] from the recordings.

A fold predicts that recovery needs a different dose from loss. In 600 surgeries the modelled
propofol concentration at the crossing is 2.5 ug/mL higher going in than coming out, in 96 % of
patients. But the index that locates the crossing is a trailing average of the same EEG, and the
dose moves seven times faster going in than coming out, so a fixed delay in reading it makes a
one-sided difference out of nothing. This asks how large that delay would have to be.

The stored table moves the reading earlier going in and later coming out. A monitor that is late is
late both times, so the dose should be read earlier both times. The second column does that, with
the speed of the dose at each patient's own crossing. Version 1.17.1 added it; it changes little.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title  # noqa: E402
import _surgery as sg  # noqa: E402

SHIFTS = (0, 15, 30, 45, 60, 75, 90, 120, 150, 180)


def curve(rows, shifts=SHIFTS):
    """Median hysteresis and the share of patients above zero, for each reading delay."""
    out = []
    for s in shifts:
        h = sg.column(rows, f"H{s}")
        h = h[np.isfinite(h)]
        out.append((s, float(np.median(h)), float((h > 0).mean()), len(h)))
    return out


def both_earlier(rows, shifts=SHIFTS):
    """The same with the dose read earlier on both limbs, as a late monitor calls for. The dose on the way
    up is close to a straight line over these delays, so its speed there gives the reading."""
    up = sg.column(rows, "rate_up")
    h = np.array([sg.column(rows, f"H{s}") + 2 * up * s for s in shifts])
    gone = np.full(h.shape[1], np.nan)
    for j in range(h.shape[1]):
        for i in range(1, len(shifts)):
            if h[i - 1, j] > 0 >= h[i, j]:
                gone[j] = shifts[i - 1] + (shifts[i] - shifts[i - 1]) * h[i - 1, j] / (h[i - 1, j] - h[i, j])
                break
    return np.median(h, axis=1), (h > 0).mean(axis=1), gone


def main(quick=False):
    rows = sg.table("surgery_hysteresis")
    shifts = SHIFTS if not quick else (0, 30, 60, 90, 180)
    got = curve(rows, shifts)
    late, late_share, gone = both_earlier(rows, shifts)
    print(toy_title(__file__))
    print(f"  patients with both crossings and a modelled dose: {got[0][3]}")
    print("    going down means going under, coming up means waking")
    for (s, med, share, n), m2, s2 in zip(got, late, late_share):
        print(f"    dose read {s:3d} s earlier going down and later coming up:"
              f"  hysteresis {med:+5.2f} ug/mL, above zero in {share * 100:3.0f} % of {n};"
              f"  earlier both times {m2:+5.2f}, {s2 * 100:3.0f} %")
    zero = sg.column(rows, "shift_to_zero")
    zero = zero[np.isfinite(zero)]
    down = sg.column(rows, "rate_down")
    up = sg.column(rows, "rate_up")
    down, up = down[np.isfinite(down)], up[np.isfinite(up)]
    print(f"  delay that wipes the hysteresis out: median {np.median(zero):.0f} s"
          f" ({len(zero)} of {got[0][3]} patients; the rest need more than {max(shifts)} s)")
    print(f"  read earlier both times, as a late monitor calls for: median {np.nanmedian(gone):.0f} s"
          f" ({np.isfinite(gone).sum()} of {got[0][3]} patients)")
    print(f"  the dose moves {np.median(down) * 60:+.2f} ug/mL a minute going down"
          f" and {np.median(up) * 60:+.2f} coming up, a factor of {abs(np.median(down) / np.median(up)):.1f}")
    print("  so the whole of it is within the reading delay of a monitor that averages over tens of seconds:"
          " this test cannot tell a fold from a clock.")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    ax.plot([g[0] for g in got], [g[1] for g in got], "o-", color="#6a1b9a", lw=2, label="earlier going down, later coming up")
    ax.plot([g[0] for g in got], late, "s--", color="#ef6c00", lw=1.5, ms=4, label="earlier both times, as a late monitor needs")
    ax.axhline(0, color="k", lw=0.8)
    ax.axvline(float(np.median(zero)), color="#b71c1c", ls=":", lw=1.5,
               label=f"median delay that wipes it out, {np.median(zero):.0f} s")
    ax.set_xlabel("seconds the reading of the dose is moved")
    ax.set_ylabel("hysteresis, ug/mL")
    ax.set_title("A minute of clock is the whole effect", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    ax2.hist(zero, bins=12, color="#6a1b9a", alpha=0.8)
    ax2.set_xlabel("delay that wipes this patient's hysteresis out, s")
    ax2.set_ylabel("patients")
    ax2.set_title(f"Patient by patient (n {len(zero)})", fontsize=10)
    ax2.grid(axis="y", alpha=0.3)
    savefig(fig, __file__)
    return {"curve": got, "median_zero": float(np.median(zero))}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: hysteresis {result['curve'][0][1]:+.2f} ug/mL, gone at a reading delay of"
          f" {result['median_zero']:.0f} s")
```

Output of `python run_toys.py 97/03 -v`:

```text
Is the different dose going in and coming out a fold, or a clock?
  patients with both crossings and a modelled dose: 600
    going down means going under, coming up means waking
    dose read   0 s earlier going down and later coming up:  hysteresis +2.53 ug/mL, above zero in  96 % of 600;  earlier both times +2.53,  96 %
    dose read  15 s earlier going down and later coming up:  hysteresis +2.30 ug/mL, above zero in  95 % of 600;  earlier both times +2.27,  95 %
    dose read  30 s earlier going down and later coming up:  hysteresis +2.03 ug/mL, above zero in  91 % of 600;  earlier both times +1.97,  90 %
    dose read  45 s earlier going down and later coming up:  hysteresis +1.54 ug/mL, above zero in  80 % of 600;  earlier both times +1.43,  78 %
    dose read  60 s earlier going down and later coming up:  hysteresis +0.83 ug/mL, above zero in  64 % of 600;  earlier both times +0.68,  62 %
    dose read  75 s earlier going down and later coming up:  hysteresis +0.03 ug/mL, above zero in  51 % of 600;  earlier both times -0.08,  48 %
    dose read  90 s earlier going down and later coming up:  hysteresis -0.79 ug/mL, above zero in  42 % of 600;  earlier both times -0.88,  40 %
    dose read 120 s earlier going down and later coming up:  hysteresis -1.03 ug/mL, above zero in  31 % of 600;  earlier both times -1.21,  30 %
    dose read 150 s earlier going down and later coming up:  hysteresis -1.09 ug/mL, above zero in  23 % of 600;  earlier both times -1.33,  22 %
    dose read 180 s earlier going down and later coming up:  hysteresis -1.14 ug/mL, above zero in  20 % of 600;  earlier both times -1.43,  19 %
  delay that wipes the hysteresis out: median 67 s (455 of 600 patients; the rest need more than 180 s)
  read earlier both times, as a late monitor calls for: median 66 s (463 of 600 patients)
  the dose moves +0.37 ug/mL a minute going down and -0.05 coming up, a factor of 7.6
  so the whole of it is within the reading delay of a monitor that averages over tens of seconds: this test cannot tell a fold from a clock.
```

![is the different dose going in and coming out a fold, or a clock?](../figures/97_the_switch_in_surgery/03_the_hysteresis_and_the_clock.png)

*Limits:* The effect-site concentration is a model's output with the patient's own height, weight and age in it, not a measurement, and no brain concentration was measured. The reading delay that removes the hysteresis is inferred from the shape of the curve, not from the monitor's specification, which was not read. The column read earlier both times takes the dose on the way up as a straight line at each patient's own speed. Propofol carries the descent and a volatile agent usually carries the ascent, so the two limbs are not the same drug in most patients.

</details>

<details>
<summary><b>Level 4: <code>04_can_it_see_a_real_slowing.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - could this method have seen a slowing if one were there?
Status: [Proposed here], a check on the measure and not on the brain.

A miss is worth nothing unless the method could have found the thing. This puts made-up signals
through the rules of the fixed test, filter included: an awake stretch of 130 s, then the minute
before the crossing. In some of them the recovery really slows, a little at a time, as it would on
the way to a threshold. In others it slows at once, or not at all, or something else moves that
only looks like slowing. Each kind is run 200 times, and the kind where nothing happens 4,000 times,
because a share near a half needs that many to be known to a point.

Until version 1.17.1 this toy compared a steady 20 ms with a steady 60 ms, left the 1 to 45 Hz
filter out, and called that a slowing along the descent. The steady pair is kept as the second row. It
also gave 52 % as the share that reads higher when nothing slows. That was the luck of 200 runs: it is 50 %.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scipy.signal import lfilter  # noqa: E402
from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402

FS = 128
AWAKE_S, PRE_S = 130, 60
RUNS = 200
BATCHES = 20              # of 200 runs each, for the kind where nothing happens
SLOW, MARK = 0.020, 0.20    # seconds, and the pass mark fixed beforehand
MEASURED_SHARE = 285 / 504      # what the 504 real patients gave (toy 97.1)
MEASURED_CHANGE = 0.04


def fading(generator, runs, tau, fs=FS):
    """Signals with a recovery time and no rhythm (AR(1)), one row a run. tau is the time at every sample."""
    phi = np.exp(-1.0 / (tau * fs))
    if np.ptp(tau) == 0:                        # a steady time: the same rule, run by a compiled filter
        kick = generator.normal(size=(runs, len(tau))) * np.sqrt(1 - phi[0] ** 2)
        kick[:, 0] /= np.sqrt(1 - phi[0] ** 2)
        return lfilter([1.0], [1.0, -phi[0]], kick)
    kick = generator.normal(size=(len(tau), runs)) * np.sqrt(1 - phi ** 2)[:, None]
    x = np.zeros((len(tau), runs))
    x[0] = generator.normal(size=runs)
    for i in range(1, len(tau)):
        x[i] = phi[i] * x[i - 1] + kick[i]
    return x.T


def rhythm(generator, runs, hz, fade, fs=FS):
    """A rhythm kept going by chance kicks. hz is its pace and fade how long one beat of it lasts, at every sample."""
    step = np.exp(-1.0 / (fade * fs) + 2j * np.pi * hz / fs)
    size = np.sqrt((1 - np.abs(step) ** 2) / 2)[:, None]
    kick = (generator.normal(size=(len(hz), runs)) + 1j * generator.normal(size=(len(hz), runs))) * size
    z = np.zeros((len(hz), runs), complex)
    z[0] = (generator.normal(size=runs) + 1j * generator.normal(size=runs)) / np.sqrt(2)
    for i in range(1, len(hz)):
        z[i] = step[i] * z[i - 1] + kick[i]
    return z.real.T


def window_times(x, win=20.0, step=10.0, fs=FS, band=(1.0, 45.0)):
    """In each window, the lag in ms where the autocorrelation first falls to 1/e. One row a run."""
    w, s = int(win * fs), int(step * fs)
    out = []
    for i in range(0, x.shape[1] - w + 1, s):
        seg = x[:, i:i + w] - x[:, i:i + w].mean(axis=1, keepdims=True)
        if band:
            hz = np.fft.rfftfreq(w, 1 / fs)
            spec = np.fft.rfft(seg)
            spec[:, (hz < band[0]) | (hz > band[1])] = 0
            seg = np.fft.irfft(spec, w)
        ac = np.fft.irfft(np.abs(np.fft.rfft(seg, 2 * w)) ** 2, 2 * w)[:, :fs + 1]
        ac = ac / ac[:, :1]
        k = np.argmax(ac < np.exp(-1.0), axis=1)
        row = np.arange(len(ac))
        a, b = ac[row, k - 1], ac[row, k]
        out.append(np.where(k > 0, 1000.0 * (k - 1 + (a - np.exp(-1.0)) / np.maximum(a - b, 1e-12)) / fs, np.nan))
    return np.array(out).T


def ramp(first, last, fs=FS, seconds=PRE_S):
    return np.linspace(first, last, int(seconds * fs))


def even(value, seconds, fs=FS):
    return np.full(int(seconds * fs), float(value))


def own_law(fs=FS):
    """The study's own formula for a fold, over the last minute of a three-minute induction."""
    return SLOW * np.maximum(1 - ramp(2 / 3, 1, fs), 0.02) ** -0.5


def cases():
    """Name, the minute before the crossing, and the awake stretch, each as a maker of signals."""
    flat = lambda g, r: fading(g, r, even(SLOW, AWAKE_S))                                    # noqa: E731
    beat = lambda g, r: rhythm(g, r, even(10, AWAKE_S), even(0.1, AWAKE_S))                  # noqa: E731
    half = np.r_[even(SLOW, PRE_S / 2), even(0.060, PRE_S / 2)]
    noisy = lambda x, g: x + 0.5 * g.normal(size=x.shape)                                    # noqa: E731
    return [
        ("nothing slows, 20 ms throughout", lambda g, r: fading(g, r, even(SLOW, PRE_S)), flat),
        ("a steady 60 ms against a steady 20", lambda g, r: fading(g, r, even(0.060, PRE_S)), flat),
        ("slows bit by bit, 20 to 60 ms", lambda g, r: fading(g, r, ramp(SLOW, 0.060)), flat),
        ("slows bit by bit, 20 to 30 ms", lambda g, r: fading(g, r, ramp(SLOW, 0.030)), flat),
        ("slows bit by bit, 20 to 24 ms", lambda g, r: fading(g, r, ramp(SLOW, 0.024)), flat),
        ("jumps from 20 to 60 ms half way", lambda g, r: fading(g, r, half), flat),
        ("the study's own law for a fold", lambda g, r: fading(g, r, own_law()), flat),
        ("20 to 60 ms under added noise", lambda g, r: noisy(fading(g, r, ramp(SLOW, 0.060)), g),
         lambda g, r: noisy(flat(g, r), g)),
        ("FALSE ALARM: a rhythm drifts, 10 to 6 Hz", lambda g, r: rhythm(g, r, ramp(10, 6), even(0.1, PRE_S)), beat),
        ("BLIND: a 10 Hz rhythm lasts 3 times longer", lambda g, r: rhythm(g, r, even(10, PRE_S), ramp(0.1, 0.3)), beat),
    ]


def change(before, awake):
    """Each run's change from its awake median to its median in the minute before the crossing."""
    a, b = np.nanmedian(window_times(awake), axis=1), np.nanmedian(window_times(before), axis=1)
    return (b - a) / a


def main(quick=False):
    runs = RUNS if not quick else 30
    print(toy_title(__file__))
    print(f"  {runs} runs each ({runs * (1 if quick else BATCHES):,} of the first), 20 s windows, the 1 to 45 Hz filter and the medians of the fixed test")
    print("  the minute before the crossing                change   95 % of runs     reads higher   over the 20 % mark")
    got = {}
    for k, (name, before, awake) in enumerate(cases()):
        g = rng(9600 + k)
        d = np.concatenate([change(before(g, runs), awake(g, runs)) for _ in range(BATCHES if k == 0 and not quick else 1)])
        got[name] = d
        lo, hi = np.percentile(d, [2.5, 97.5])
        print(f"    {name:43s} {np.median(d) * 100:+5.0f} %  {lo * 100:+5.0f} to {hi * 100:+4.0f} %"
              f"      {np.mean(d > 0) * 100:3.0f} %            {np.mean(d > MARK) * 100:3.0f} %")
    names = list(got)
    flat, gradual = got[names[0]], got[names[2]]
    print(f"  real patients (toy 97.1): {MEASURED_CHANGE * 100:+.0f} %, reading higher in {MEASURED_SHARE * 100:.0f} %."
          f" With nothing slowing {np.mean(flat > 0) * 100:.0f} % read higher, give or take {50 / np.sqrt(len(flat)):.1f}")
    print("  so the miss rules out a steady climb by a half or more, in a signal with no rhythm. It doesn't rule out a smaller")
    print("  one, or one in how long a rhythm lasts, and a rhythm that drifts would have passed for slowing")
    print("  what the measure makes of a true time, steady for 20 s windows (ms):")
    for k, true in enumerate((0.010, 0.020, 0.040, 0.060, 0.100)):
        x = fading(rng(9640 + k), runs, even(true, 60))
        print(f"    true {true * 1000:3.0f}   read {np.nanmean(window_times(x, band=None)):5.1f} without the filter,"
              f" {np.nanmean(window_times(x)):5.1f} with it")
    print("  does the choice of window matter? 20 to 60 ms bit by bit, the same runs cut in other ways:")
    g = rng(9650)
    b, a = fading(g, runs, ramp(SLOW, 0.060)), fading(g, runs, even(SLOW, AWAKE_S))
    for win, step, word in ((10, 5, "10 s, half overlapping"), (20, 10, "20 s, half overlapping"), (20, 20, "20 s, no overlap"),
                            (30, 15, "30 s, half overlapping")):
        q = np.nanmedian(window_times(b, win, step), axis=1) / np.nanmedian(window_times(a, win, step), axis=1) - 1
        print(f"    {word:24s} {np.median(q) * 100:+4.0f} %, runs scatter by {np.std(q) * 100:.0f} points")
    fast = 512
    g = rng(9651)
    q = (np.nanmedian(window_times(fading(g, runs // 2, ramp(SLOW, 0.060, fast), fast), fs=fast), axis=1)
         / np.nanmedian(window_times(fading(g, runs // 2, even(SLOW, AWAKE_S, fast), fast), fs=fast), axis=1) - 1)
    print(f"    {'20 s at 512 samples a s':24s} {np.median(q) * 100:+4.0f} %, runs scatter by {np.std(q) * 100:.0f} points")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(12.5, 5.2), gridspec_kw={"width_ratios": (1.25, 1)})
    for y, name in enumerate(names):
        lo, mid, hi = np.percentile(got[name] * 100, [2.5, 50, 97.5])
        colour = "#455a64" if y == 0 else "#ef6c00" if y >= len(names) - 2 else "#b71c1c"
        ax.plot([lo, hi], [-y, -y], color=colour, lw=3, alpha=0.55)
        ax.plot(mid, -y, "o", color=colour, ms=7)
    ax.axvline(MEASURED_CHANGE * 100, color="#1565c0", lw=2, label="what the patients gave, +4 %")
    ax.axvline(MARK * 100, color="k", ls="--", lw=1, label="pass mark, +20 %")
    ax.set_yticks([-y for y in range(len(names))])
    ax.set_yticklabels(names, fontsize=8)
    ax.set_xlabel("change in the measure, % (dot: middle run; bar: 95 % of runs)")
    ax.set_title("What the fixed test makes of ten made-up brains", fontsize=10)
    ax.legend(fontsize=8, loc="lower right")
    ax.grid(axis="x", alpha=0.3)

    length = 180
    true = np.r_[even(SLOW, 60), ramp(SLOW, 0.060, seconds=length - 60)]
    when = np.arange(len(true)) / FS
    read = window_times(fading(rng(9660), runs, true))
    mid_s = 10 + 10 * np.arange(read.shape[1])
    lo, mid, hi = np.nanpercentile(read, [2.5, 50, 97.5], axis=0)
    ax2.plot(when, 1000 * true, color="k", lw=1.5, ls="--", label="true recovery time")
    ax2.fill_between(mid_s, lo, hi, color="#b71c1c", alpha=0.2, lw=0)
    ax2.plot(mid_s, mid, "o-", color="#b71c1c", ms=4, label="what the measure reads (95 % of runs)")
    ax2.set_xlabel("seconds")
    ax2.set_ylabel("ms")
    ax2.set_ylim(0, None)
    ax2.set_title("It follows a gradual slowing, and reads it low", fontsize=10)
    ax2.legend(fontsize=8, loc="upper left")
    ax2.grid(alpha=0.3)
    savefig(fig, __file__)
    return {"flat_share": float(np.mean(flat > 0)), "gradual": float(np.median(gradual)),
            "caught": float(np.mean(gradual > MARK)), "all": {n: float(np.median(v)) for n, v in got.items()}}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: a gradual threefold slowing shows as {result['gradual'] * 100:+.0f} % and is caught in"
          f" {result['caught'] * 100:.0f} % of runs; with nothing slowing {result['flat_share'] * 100:.0f} % read higher")
```

Output of `python run_toys.py 97/04 -v`:

```text
Could this method have seen a slowing if one were there?
  200 runs each (4,000 of the first), 20 s windows, the 1 to 45 Hz filter and the medians of the fixed test
  the minute before the crossing                change   95 % of runs     reads higher   over the 20 % mark
    nothing slows, 20 ms throughout                +0 %    -13 to  +14 %       50 %              0 %
    a steady 60 ms against a steady 20           +133 %   +104 to +161 %      100 %            100 %
    slows bit by bit, 20 to 60 ms                 +78 %    +53 to +107 %      100 %            100 %
    slows bit by bit, 20 to 30 ms                 +24 %    +10 to  +42 %      100 %             69 %
    slows bit by bit, 20 to 24 ms                 +11 %     -1 to  +28 %       97 %             13 %
    jumps from 20 to 60 ms half way               +56 %    +26 to  +93 %      100 %            100 %
    the study's own law for a fold               +105 %    +78 to +147 %      100 %            100 %
    20 to 60 ms under added noise                 +91 %    +54 to +124 %      100 %            100 %
    FALSE ALARM: a rhythm drifts, 10 to 6 Hz      +23 %    +18 to  +26 %      100 %             88 %
    BLIND: a 10 Hz rhythm lasts 3 times longer     +3 %     +2 to   +5 %      100 %              0 %
  real patients (toy 97.1): +4 %, reading higher in 57 %. With nothing slowing 50 % read higher, give or take 0.8
  so the miss rules out a steady climb by a half or more, in a signal with no rhythm. It doesn't rule out a smaller
  one, or one in how long a rhythm lasts, and a rhythm that drifts would have passed for slowing
  what the measure makes of a true time, steady for 20 s windows (ms):
    true  10   read  10.6 without the filter,  11.8 with it
    true  20   read  20.3 without the filter,  17.9 with it
    true  40   read  40.0 without the filter,  32.2 with it
    true  60   read  59.8 without the filter,  41.6 with it
    true 100   read  99.7 without the filter,  54.7 with it
  does the choice of window matter? 20 to 60 ms bit by bit, the same runs cut in other ways:
    10 s, half overlapping    +77 %, runs scatter by 14 points
    20 s, half overlapping    +77 %, runs scatter by 14 points
    20 s, no overlap          +77 %, runs scatter by 15 points
    30 s, half overlapping    +76 %, runs scatter by 13 points
    20 s at 512 samples a s   +76 %, runs scatter by 12 points
```

![could this method have seen a slowing if one were there?](../figures/97_the_switch_in_surgery/04_can_it_see_a_real_slowing.png)

*Limits:* The made-up signals hold one recovery time or one rhythm each, and a real EEG holds many of both at once. The sizes of the slowing, the drift and the added noise are chosen here. Real patients scatter far more than these runs, so the share of runs over the mark is not a share of patients.

</details>

<details>
<summary><b>Level 5: <code>05_what_it_would_take.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - what recording would actually settle whether the switch is a fold?
Status: [Proposed here], a design and not a result.

The surgeries cannot answer the study's question: the dose goes in over about three minutes and
comes out over about twenty seconds, so there is no slow ramp to fit an exponent to. This asks
what would be enough. A fold makes the relaxation time grow as the distance from threshold to the
power -1/2, a continuous switch as -1. With the scatter the real windows show, how long must the
ramp be, and how many people, before those two can be told apart?

The test that is priced: each person gives one fitted exponent, and a two-sided one-sample t-test asks
whether the group's mean differs from what the rival would give, at p below 0.025 (half of 0.05, since the
width of the hysteresis is tested beside it) with a 90 % chance of success. People differ, by an amount
nobody has measured, so the answer is a table and not a number. Until version 1.17.1 this toy gave one
number, (4 sd / gap) squared, which left out how people differ and named no test.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from scipy.stats import chi2, norm, t as student  # noqa: E402
from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402

WINDOW_S = 20.0
NOISE = 0.10          # what one window's reading wanders by, from toy 97.4
NEAREST = 0.02        # no window sits closer to threshold than this, in units of the threshold dose
TRIALS = 300
ALPHA, POWER = 0.025, 0.90
DROP_OUT = 0.20       # share of people whose recording can't be used, chosen here


def one_ramp(generator, minutes, z, known_threshold, noise=NOISE, drift=0.0):
    """Fit an exponent to one ramp. The dose climbs evenly in time, as a pump does, so the windows
    crowd far from the threshold and thin out near it. With the threshold unknown it is fitted too,
    which is the honest case: nothing in a recording marks the bifurcation's own dose."""
    n = max(4, int(minutes * 60.0 / WINDOW_S))
    dose = np.linspace(0.0, 1.0, n + 1)[1:]          # threshold dose is 1
    dist = np.maximum(1.0 - dose, NEAREST)
    tau = dist ** (-z) * np.exp(generator.normal(0.0, noise, n))
    if drift:
        tau = tau * np.exp(np.log(drift) * np.linspace(0.0, 1.0, n))
    if known_threshold:
        return -np.polyfit(np.log(dist), np.log(tau), 1)[0], n
    best, best_cost = np.nan, np.inf
    for guess in np.linspace(1.0, 1.6, 61):          # the threshold is somewhere past the last window
        d = np.maximum(guess - dose, NEAREST / 2)
        slope, intercept = np.polyfit(np.log(d), np.log(tau), 1)
        cost = float(np.sum((np.log(tau) - (slope * np.log(d) + intercept)) ** 2))
        if cost < best_cost:
            best, best_cost = -slope, cost
    return best, n


def spread(minutes, z, trials, known_threshold=False, noise=NOISE, drift=0.0):
    """Mean and scatter of the fitted exponent over many ramps."""
    vals = [one_ramp(rng(9700 + i), minutes, z, known_threshold, noise, drift)[0] for i in range(trials)]
    return float(np.mean(vals)), float(np.std(vals))


def power_of(n, sd, gap, two_groups=False):
    """Chance that a two-sided t-test finds a gap between means, with n people (in each group, if there are two)."""
    df = 2 * n - 2 if two_groups else n - 1
    shift = gap / sd * np.sqrt(n / 2 if two_groups else n)
    edge = student.ppf(1 - ALPHA / 2, df)
    spread = np.sqrt(chi2.ppf((np.arange(4000) + 0.5) / 4000, df) / df)      # how far the group's own scatter can be off
    return float(np.mean(norm.cdf(shift - edge * spread) + norm.cdf(-shift - edge * spread)))


def people_needed(sd_fit, sd_people, gap, two_groups=False):
    """Fewest people for that chance to reach POWER, when one person's fit scatters by sd_fit and people differ by sd_people."""
    sd = np.hypot(sd_fit, sd_people)
    n = 2
    while power_of(n, sd, gap, two_groups) < POWER:
        n += 1
    return n


def drawn_power(n, sd_fit, sd_people, gap, trials):
    """The same chance by drawing made-up groups, as a check on the formula."""
    g = rng(9790)
    x = gap + g.normal(0, sd_people, (trials, n)) + g.normal(0, sd_fit, (trials, n))
    score = x.mean(1) / (x.std(1, ddof=1) / np.sqrt(n))
    return float(np.mean(np.abs(score) > student.ppf(1 - ALPHA / 2, n - 1)))


def main(quick=False):
    trials = TRIALS if not quick else 60
    print(toy_title(__file__))
    print(f"  one window is {WINDOW_S:.0f} s and wanders by {NOISE * 100:.0f} %; the dose climbs evenly"
          f" in time and no window sits closer than {NEAREST:.2f} of the way to threshold")
    print("  with the threshold dose fitted as well, which is the honest case:")
    print("  ramp length        fitted exponent for a fold (0.50)   for a continuous switch (1.00)")
    rows = []
    for minutes in (3, 5, 10, 20, 40):
        m_fold, s_fold = spread(minutes, 0.5, trials)
        m_cont, s_cont = spread(minutes, 1.0, trials)
        n = max(4, int(minutes * 60.0 / WINDOW_S))
        rows.append((minutes, n, m_fold, s_fold, m_cont, s_cont))
        print(f"    {minutes:3d} min ({n:3d} windows)          {m_fold:.2f} +- {s_fold:.2f}"
              f"                        {m_cont:.2f} +- {s_cont:.2f}")
    best = rows[-1]
    short = rows[0]
    print(f"  scatter within one ramp is not the obstacle: {best[0]} minutes gives +- {best[3]:.2f} and even"
          f" {short[0]} minutes gives +- {short[3]:.2f}, against a gap of {best[4] - best[2]:.2f}, if nothing else moved")
    twenty = rows[3]
    gap, fit = twenty[4] - twenty[2], max(twenty[3], twenty[5])
    print(f"  how many people, for a {twenty[0]} minute ramp: t-test at p < {ALPHA}, {POWER:.0%} chance, gap {gap:.2f},"
          f" a fifth of the recordings lost")
    print("    people differ by   one group against the rival's value   two groups, each   formula and drawn chance")
    people = {}
    for differ in (0.0, 0.1, 0.2, 0.3, 0.5):
        one, two = people_needed(fit, differ, gap), people_needed(fit, differ, gap, two_groups=True)
        people[differ] = int(np.ceil(one / (1 - DROP_OUT)))
        print(f"    +- {differ:.1f}             {people[differ]:3d} ({one} usable)                       "
              f"{int(np.ceil(two / (1 - DROP_OUT))):3d} ({two} usable)        "
              f"{power_of(one, np.hypot(fit, differ), gap):.2f} and {drawn_power(one, fit, differ, gap, 20000 if not quick else 2000):.2f}")
    print("    nobody has measured how much people differ here, so no single number is right. Nor do more people")
    print("    help against a measure that drifts: every one of them would be wrong the same way")
    k_fold, k_sd = spread(20, 0.5, trials, known_threshold=True)
    print(f"  if a separate mark told you the threshold dose exactly, a 20 minute ramp gives"
          f" {k_fold:.2f} +- {k_sd:.2f} in one person, so scatter is not what stands in the way")
    print("  what does stand in the way, one person at a time: a measure that drifts with the spectrum rather than with the threshold")
    for drift in (2.0, 3.0, 5.0):
        d_fold, d_sd = spread(20, 0.5, trials, drift=drift)
        d_cont, _ = spread(20, 1.0, trials, drift=drift)
        print(f"    a measure that also rises {drift:.0f}-fold along the ramp for its own reasons:"
              f" a fold reads {d_fold:.2f} +- {d_sd:.2f}, a continuous switch {d_cont:.2f}"
              f"  ->  {'apart from each other, but both off' if abs(d_fold - d_cont) > 4 * d_sd else 'no longer told apart'}")
    drifted, _ = spread(20, 0.5, trials, drift=3.0)
    print(f"  so a threefold drift moves a fold's exponent from 0.50 to {drifted:.2f}, past the 1.00 of a continuous switch."
          f" The threefold is the rise in slow-wave power over")
    print("  an induction; the autocorrelation time itself moved far less before the crossing (toy 97.1), so this is a what-if")
    print("  two things the ramp also has to have, which the surgeries do not:")
    print("    a mark of consciousness that is not read off the same EEG (a squeeze of the hand to a command)")
    print("    a relaxation measured from a knock, not from the resting signal, since a resting"
          " autocorrelation can't tell a slow recovery from a slow rhythm (toy 97.2)")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    dist = np.linspace(0.60, NEAREST, 120)
    for z, colour, label in ((0.5, "#b71c1c", "a fold, exponent 0.50"), (1.0, "#1565c0", "continuous, exponent 1.00")):
        ax.plot(dist, dist ** (-z), color=colour, lw=2, label=label)
    ax.set_xlabel("distance from the threshold dose")
    ax.set_ylabel("relaxation time, threshold value = 1")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.invert_xaxis()
    ax.set_xticks([0.5, 0.2, 0.1, 0.05, 0.02])
    ax.set_xticklabels(["0.5", "0.2", "0.1", "0.05", "0.02"])
    ax.minorticks_off()
    ax.set_title("What the two answers look like", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3, which="both")

    mins = [r[0] for r in rows]
    ax2.errorbar(mins, [r[2] for r in rows], yerr=[r[3] for r in rows], fmt="o-", color="#b71c1c",
                 capsize=3, label="fold")
    ax2.errorbar(mins, [r[4] for r in rows], yerr=[r[5] for r in rows], fmt="o-", color="#1565c0",
                 capsize=3, label="continuous")
    ax2.axvspan(0, 3, color="#9e9e9e", alpha=0.25, label="what a surgery gives")
    ax2.set_xlabel("length of the dose ramp, minutes")
    ax2.set_ylabel("fitted exponent, one person")
    ax2.set_title("Scatter is not what keeps them apart, at any length", fontsize=10)
    ax2.legend(fontsize=8)
    ax2.grid(alpha=0.3)
    savefig(fig, __file__)
    return {"rows": rows, "people": people}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: if nothing drifts, a 20 minute ramp needs {result['people'][0.1]} people if they differ by 0.1 and"
          f" {result['people'][0.5]} if they differ by 0.5; if the measure drifts, no number of people is enough")
```

Output of `python run_toys.py 97/05 -v`:

```text
What recording would actually settle whether the switch is a fold?
  one window is 20 s and wanders by 10 %; the dose climbs evenly in time and no window sits closer than 0.02 of the way to threshold
  with the threshold dose fitted as well, which is the honest case:
  ramp length        fitted exponent for a fold (0.50)   for a continuous switch (1.00)
      3 min (  9 windows)          0.55 +- 0.08                        1.10 +- 0.08
      5 min ( 15 windows)          0.56 +- 0.07                        1.12 +- 0.07
     10 min ( 30 windows)          0.56 +- 0.05                        1.13 +- 0.05
     20 min ( 60 windows)          0.54 +- 0.05                        1.07 +- 0.09
     40 min (120 windows)          0.54 +- 0.04                        1.09 +- 0.04
  scatter within one ramp is not the obstacle: 40 minutes gives +- 0.04 and even 3 minutes gives +- 0.08, against a gap of 0.55, if nothing else moved
  how many people, for a 20 minute ramp: t-test at p < 0.025, 90% chance, gap 0.54, a fifth of the recordings lost
    people differ by   one group against the rival's value   two groups, each   formula and drawn chance
    +- 0.0               4 (3 usable)                         4 (3 usable)        0.94 and 0.94
    +- 0.1               5 (4 usable)                         5 (4 usable)        0.98 and 0.98
    +- 0.2               7 (5 usable)                         8 (6 usable)        0.92 and 0.92
    +- 0.3               9 (7 usable)                        13 (10 usable)        0.90 and 0.90
    +- 0.5              18 (14 usable)                        30 (24 usable)        0.91 and 0.91
    nobody has measured how much people differ here, so no single number is right. Nor do more people
    help against a measure that drifts: every one of them would be wrong the same way
  if a separate mark told you the threshold dose exactly, a 20 minute ramp gives 0.50 +- 0.01 in one person, so scatter is not what stands in the way
  what does stand in the way, one person at a time: a measure that drifts with the spectrum rather than with the threshold
    a measure that also rises 2-fold along the ramp for its own reasons: a fold reads 0.97 +- 0.06, a continuous switch 1.48  ->  apart from each other, but both off
    a measure that also rises 3-fold along the ramp for its own reasons: a fold reads 1.30 +- 0.08, a continuous switch 1.73  ->  apart from each other, but both off
    a measure that also rises 5-fold along the ramp for its own reasons: a fold reads 1.83 +- 0.13, a continuous switch 2.10  ->  no longer told apart
  so a threefold drift moves a fold's exponent from 0.50 to 1.30, past the 1.00 of a continuous switch. The threefold is the rise in slow-wave power over
  an induction; the autocorrelation time itself moved far less before the crossing (toy 97.1), so this is a what-if
  two things the ramp also has to have, which the surgeries do not:
    a mark of consciousness that is not read off the same EEG (a squeeze of the hand to a command)
    a relaxation measured from a knock, not from the resting signal, since a resting autocorrelation can't tell a slow recovery from a slow rhythm (toy 97.2)
```

![what recording would actually settle whether the switch is a fold?](../figures/97_the_switch_in_surgery/05_what_it_would_take.png)

*Limits:* A design, not a measurement. How much people differ, and the fifth of recordings lost, are chosen and not measured, and the count of people assumes that nothing drifts. The ramp is an exact power law with independent scatter on each window, which no brain will give; the drift term is a single smooth factor standing in for everything that moves with the drug. Nothing here says such an experiment is safe or has been approved.

</details>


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
