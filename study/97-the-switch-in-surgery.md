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
cases were read, 504 of them with a clean waking baseline. The marks were written down first (`data/section97_surgery/FIXED-RULES.md`, fingerprint fe0a8e6b199fd649), and the file is unchanged. Two faults in it were found afterwards and are recorded beside it rather than fixed in it (`data/section97_surgery/CORRECTIONS.md`): it named the wrong sign for one rival, and it read the share of patients against a half when a measure with nothing in it gives 52 %.

**The answer is no on the slowing, and no verdict on the rest.** In the minute before
consciousness goes, the autocorrelation time of the 1 to 45 Hz signal is 4 % longer than it is
awake, where the mark was 20 %, and it reads higher in 57 % of patients where made-up recordings
with nothing happening in them read higher in 52 %. The one test that did pass its mark, a peak
in the measure near the crossing, turns out on the same data to be the slow waves of anaesthesia
arriving, and it disappears when the slow waves are taken out. The different dose going in and
coming out is large and nearly universal, 2.5 ug/mL of propofol in 96 % of patients, and it is
also worthless as evidence: reading the dose 75 seconds earlier going in and 75 seconds later
coming out takes the median to +0.03 ug/mL and the share above zero to 51 %, a coin toss. Patient by
patient, 455 of the 600 are wiped out by a delay of under three minutes, at a median of 67 s. The monitor that marks the crossing is itself a trailing
average of tens of seconds.

The useful result is about the test rather than the brain. **On a resting signal the
autocorrelation time is not a relaxation time, it is a disguised frequency.** Across 3,096
windows it tracks the centre of the power with a rank correlation of -0.85, and it sits within a
factor of two of a quarter of that frequency's period over a four-and-a-half-fold range. So the
test as the study wrote it cannot separate a fold from a continuous switch while any anaesthetic
is moving the spectrum, which is the whole of the interval it asks to be measured over. Toy 97.5
puts a number on the damage: a measure that drifts threefold along the ramp for its own reasons,
which is what the slow-wave power does, turns a fold's exponent of 0.50 into 1.30, the answer a
continuous switch would give.

### Core formula

Near a threshold the relaxation time of a disturbance grows as a power of the distance from it:

$$\tau(d) = \tau_0\left|1 - \frac{d}{d_c}\right|^{-z}$$

with $d$ the dose, $d_c$ the threshold dose, $z = \tfrac12$ at a fold and $z = 1$ at a continuous
(supercritical) onset, as the [synthesis](synthesis.md#recurring-unexplained-structure) derives for the study's own models. The
hysteresis width is $H = d_c^{\text{down}} - d_c^{\text{up}}$, which a fold makes positive and a
continuous switch makes zero.

The measured quantity is the lag $\tau$ at which the autocorrelation of a 20 s window of the 1 to
45 Hz signal first falls to $1/e$. For a signal made of one rhythm of frequency $f$ that lag is a
quarter of a period, $\tau = 1/4f$, whatever the relaxation time is, which is the trap the
measurement falls into.

### What would have to be true

- Consciousness has to go at a threshold in the dose, not over a broad range of it.
- The dose the pump reports has to stand in for the quantity the brain's threshold is in.
- The resting signal has to carry the relaxation time of the thing that is near threshold.
- The moment consciousness goes has to be visible in something other than the signal being
  measured, or the test reads its own output.

### What stops it

- **The measure follows the spectrum.** Rank correlation -0.85 with the centre of the power and
  +0.94 with the share of power below 4 Hz (toy 97.2). Nothing that moves the spectrum can be
  read for a relaxation time this way.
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
- **Derived here.** **[P]** Made-up recordings with no slowing in them read higher in 52 % of 200
  runs, so 57 % is close to what nothing at all produces. The same method catches a genuine
  threefold slowing in 100 % of runs, at +193 % (toy 97.4).
- **Derived here.** **[P]** Aligned on the crossing, the measure is flat from 6 minutes before to
  1 minute before, rises 4 % at the crossing, and then **falls** to 0.46 of its waking value as
  anaesthesia deepens. A quantity that is supposed to diverge at a threshold instead halves past
  it (toy 97.1).
- **Derived here.** **[P]** Across 3,096 windows the measure tracks the centre of the power at
  Spearman -0.85 and the share below 4 Hz at +0.94, and stays within a factor of 1.9 of a quarter
  period while the time itself moves by a factor of 4.5 (toy 97.2).
- **Derived here.** **[P]** In 600 patients the modelled propofol concentration at the crossing is
  2.53 ug/mL higher going in than coming out, positive in 96 %. The dose moves 7.6 times faster
  going in than coming out, so a reading delay takes it away: at 75 s the difference is +0.03 ug/mL
  and positive in 51 %, a coin toss, and 455 of the 600 patients lose their own within three
  minutes, at a median of 67 s (toy 97.3).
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
autocorrelation time follows the spectrum, so the exponent it returns is set by the anaesthetic's
effect on the rhythms rather than by the kind of threshold.

**What it shares.** [Section 65](65-how-subtle-things-show.md#65-how-subtle-things-announce-themselves) missed the same sign in 12 people
and named slow waves as the likeliest reason; this confirms that in 504 and gives the reason a
number. [Section 5](05-global-workspace.md#5-global-neuronal-workspace-gnw) and [section 29](29-altered-states.md#29-altered-states-psychedelics-meditation-sleep-and-dreams) hold the fold
and the mouse asymmetry that recurring structure 1 rests on; neither is touched, because nothing
here measures what they measure. [Section 2](02-iit.md#2-integrated-information-theory-iit) records that readings which make
consciousness a change of phase meet this miss.

**Where it conflicts.** With any reading of the anaesthesia literature that takes a measured
hysteresis in the index-to-dose relation as evidence of a fold.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_the_fixed_test.py`](../toys/97_the_switch_in_surgery/01_the_fixed_test.py) | does the brain slow down as it goes under, in 1,460 real surgeries? |
| 2 | [`02_what_the_measure_tracks.py`](../toys/97_the_switch_in_surgery/02_what_the_measure_tracks.py) | is an autocorrelation time a relaxation time, or a disguised frequency? |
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

from _common import quick_flag, np, plt, savefig, toy_title  # noqa: E402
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
  SECOND TEST FIXED BEFOREHAND, the shape of a crossing
    largest autocorrelation time within 120 s of the crossing in 66 % of 1017 patients, against 28 % of the windows lying in that band
    the same on the 4 to 45 Hz measure: 48 %
    VERDICT: PASSED (pass mark 50 %)
    patients per bin: 163 to 504
    median over patients, awake = 1, from 6 minutes before the crossing to 5 after:
      -330 s 0.99  -270 s 0.98  -210 s 0.99  -150 s 0.99   -90 s 0.99   -30 s 1.04   +30 s 1.03   +90 s 0.60  +150 s 0.57  +210 s 0.50  +270 s 0.48  +330 s 0.46
```

![does the brain slow down as it goes under, in 1,460 real surgeries?](../figures/97_the_switch_in_surgery/01_the_fixed_test.png)

*Limits:* One forehead channel through a monitor's own filters, and the moment consciousness goes is taken from an index computed from that same signal, so the test is partly circular whatever it shows. The awake baseline is drawn from a longer stretch than the minute before the crossing, which biases the share rising upward by about two points (toy 97.4). Patients, not recordings, were split, but the 1,460 read are the earlier case numbers rather than a random draw.

</details>

<details>
<summary><b>Level 2: <code>02_what_the_measure_tracks.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - is an autocorrelation time a relaxation time, or a disguised frequency?
Status: [Proposed here] from the recordings, as a limit on the study's own test.

The study's test asks for "the autocorrelation time of cortical signals". On a signal that
carries a rhythm, the lag at which the autocorrelation first falls to 1/e is set by the period
of whatever rhythm holds the power, not by how fast a knock dies away. This checks that on
3,096 single windows from the surgeries, by putting the measured time beside a quarter of the
period of the centre of the power.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title  # noqa: E402
import _surgery as sg  # noqa: E402

QUINTILES = 5


def spearman(x, y):
    """Rank correlation, with no other library."""
    rx = np.argsort(np.argsort(x)).astype(float)
    ry = np.argsort(np.argsort(y)).astype(float)
    return float(np.corrcoef(rx, ry)[0, 1])


def by_frequency(centre, tau, parts=QUINTILES):
    """Median measured time in each band of centre frequency, with the quarter period beside it."""
    edges = np.quantile(centre, np.linspace(0, 1, parts + 1))
    out = []
    for i in range(parts):
        sel = (centre >= edges[i]) & (centre <= edges[i + 1])
        f0 = float(np.median(centre[sel]))
        out.append((f0, float(np.median(tau[sel])), 250.0 / f0, int(sel.sum())))
    return out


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
    table = by_frequency(centre, tau, QUINTILES if not quick else 3)
    print("  band of centre frequency, measured time, and a quarter of that period:")
    ratios = []
    for f0, med, quarter, n in table:
        ratios.append(med / quarter)
        print(f"    {f0:5.1f} Hz (n {n:5d}):  measured {med:6.1f} ms,  quarter period {quarter:6.1f} ms,"
              f"  ratio {med / quarter:4.2f}")
    span = max(r for r in ratios) / min(r for r in ratios)
    print(f"  the measured time stays within a factor of {span:.2f} of the quarter period across the range,"
          f" while the time itself changes by a factor of {table[0][1] / table[-1][1]:.1f}")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    step = 1 if not quick else 3
    ax.scatter(centre[::step], tau[::step], s=4, alpha=0.18, color="#90a4ae", label="one window")
    ax.plot([t[0] for t in table], [t[1] for t in table], "o-", color="#b71c1c", lw=2, label="median in each band")
    grid = np.linspace(max(2.5, centre.min()), min(14.0, centre.max()), 60)
    ax.plot(grid, 250.0 / grid, ls="--", color="#455a64", lw=1.5, label="a quarter of that period")
    ax.set_xlim(2.5, 14)
    ax.set_ylim(0, 160)
    ax.set_xlabel("centre of the 1 to 45 Hz power, Hz")
    ax.set_ylabel("autocorrelation time, ms")
    ax.set_title("The time is the period, not the relaxation", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    ax2.scatter(slow[::step], tau[::step], s=4, alpha=0.18, color="#2e7d32")
    ax2.set_xlabel("share of the power in 1 to 4 Hz")
    ax2.set_ylabel("autocorrelation time, ms")
    ax2.set_title(f"Slow waves alone move it (Spearman {spearman(tau, slow):+.2f})", fontsize=10)
    ax2.grid(alpha=0.3)
    savefig(fig, __file__)
    return {"rho_centre": spearman(tau, centre), "table": table, "span": span}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: the measure follows the spectrum (Spearman {result['rho_centre']:+.2f}),"
          f" within a factor of {result['span']:.2f} of a quarter period over {len(result['table'])} bands")
```

Output of `python run_toys.py 97/02 -v`:

```text
Is an autocorrelation time a relaxation time, or a disguised frequency?
  windows: 3096
  measured time against the centre of the power:  Spearman -0.850
  measured time against the share in 1 to 4 Hz:   Spearman +0.944
  measured time against the share in 8 to 14 Hz:  Spearman -0.788
  band of centre frequency, measured time, and a quarter of that period:
      4.0 Hz (n   622):  measured   89.9 ms,  quarter period   62.1 ms,  ratio 1.45
      5.6 Hz (n   621):  measured   70.2 ms,  quarter period   44.7 ms,  ratio 1.57
      6.9 Hz (n   620):  measured   36.4 ms,  quarter period   36.5 ms,  ratio 1.00
      8.2 Hz (n   619):  measured   25.7 ms,  quarter period   30.7 ms,  ratio 0.84
     10.3 Hz (n   620):  measured   19.9 ms,  quarter period   24.2 ms,  ratio 0.82
  the measured time stays within a factor of 1.91 of the quarter period across the range, while the time itself changes by a factor of 4.5
```

![is an autocorrelation time a relaxation time, or a disguised frequency?](../figures/97_the_switch_in_surgery/02_what_the_measure_tracks.png)

*Limits:* The centre of the power is a five-band weighted mean, not a spectral peak, and the windows are a one-in-eight sample. A quarter period is the right comparison only for a single rhythm; a signal with two rhythms is not described by either number. It shows what the measure follows, not that no relaxation time exists in the signal.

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


def main(quick=False):
    rows = sg.table("surgery_hysteresis")
    shifts = SHIFTS if not quick else (0, 30, 60, 90, 180)
    got = curve(rows, shifts)
    print(toy_title(__file__))
    print(f"  patients with both crossings and a modelled dose: {got[0][3]}")
    for s, med, share, n in got:
        print(f"    dose read {s:3d} s earlier going down and later coming up:"
              f"  hysteresis {med:+5.2f} ug/mL, above zero in {share * 100:3.0f} % of {n}")
    zero = sg.column(rows, "shift_to_zero")
    zero = zero[np.isfinite(zero)]
    down = sg.column(rows, "rate_down")
    up = sg.column(rows, "rate_up")
    down, up = down[np.isfinite(down)], up[np.isfinite(up)]
    print(f"  delay that wipes the hysteresis out: median {np.median(zero):.0f} s"
          f" ({len(zero)} of {got[0][3]} patients; the rest need more than {max(shifts)} s)")
    print(f"  the dose moves {np.median(down) * 60:+.2f} ug/mL a minute going down"
          f" and {np.median(up) * 60:+.2f} coming up, a factor of {abs(np.median(down) / np.median(up)):.1f}")
    print("  so the whole of it is within the reading delay of a monitor that averages over tens of seconds:"
          " this test cannot tell a fold from a clock.")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    ax.plot([g[0] for g in got], [g[1] for g in got], "o-", color="#6a1b9a", lw=2)
    ax.axhline(0, color="k", lw=0.8)
    ax.axvline(float(np.median(zero)), color="#b71c1c", ls=":", lw=1.5,
               label=f"median delay that wipes it out, {np.median(zero):.0f} s")
    ax.set_xlabel("seconds the dose is read earlier going down, later coming up")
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
    dose read   0 s earlier going down and later coming up:  hysteresis +2.53 ug/mL, above zero in  96 % of 600
    dose read  15 s earlier going down and later coming up:  hysteresis +2.30 ug/mL, above zero in  95 % of 600
    dose read  30 s earlier going down and later coming up:  hysteresis +2.03 ug/mL, above zero in  91 % of 600
    dose read  45 s earlier going down and later coming up:  hysteresis +1.54 ug/mL, above zero in  80 % of 600
    dose read  60 s earlier going down and later coming up:  hysteresis +0.83 ug/mL, above zero in  64 % of 600
    dose read  75 s earlier going down and later coming up:  hysteresis +0.03 ug/mL, above zero in  51 % of 600
    dose read  90 s earlier going down and later coming up:  hysteresis -0.79 ug/mL, above zero in  42 % of 600
    dose read 120 s earlier going down and later coming up:  hysteresis -1.03 ug/mL, above zero in  31 % of 600
    dose read 150 s earlier going down and later coming up:  hysteresis -1.09 ug/mL, above zero in  23 % of 600
    dose read 180 s earlier going down and later coming up:  hysteresis -1.14 ug/mL, above zero in  20 % of 600
  delay that wipes the hysteresis out: median 67 s (455 of 600 patients; the rest need more than 180 s)
  the dose moves +0.37 ug/mL a minute going down and -0.05 coming up, a factor of 7.6
  so the whole of it is within the reading delay of a monitor that averages over tens of seconds: this test cannot tell a fold from a clock.
```

![is the different dose going in and coming out a fold, or a clock?](../figures/97_the_switch_in_surgery/03_the_hysteresis_and_the_clock.png)

*Limits:* The effect-site concentration is a model's output with the patient's own height, weight and age in it, not a measurement, and no brain concentration was measured. The reading delay that removes the hysteresis is inferred from the shape of the curve, not from the monitor's specification, which was not read. Propofol carries the descent and a volatile agent usually carries the ascent, so the two limbs are not the same drug in most patients.

</details>

<details>
<summary><b>Level 4: <code>04_can_it_see_a_real_slowing.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - could this method have seen a slowing if one were there?
Status: [Proposed here], a check on the measure and not on the brain.

A miss is worth nothing unless the method could have found the thing. Two checks, both on made-up
series of the same length, window size and sampling rate as the recordings: one whose time
constant really does rise threefold along the descent, and one that is flat throughout. The first
has to be caught and the second has to be left alone. The flat ones also give the share of
patients who "rise" when nothing rises, which is the null the fixed test should have been read
against, and it is not a half.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402

FS = 128
AWAKE_S = 130.0
PRE_S = 60.0
RUNS = 200
MEASURED_SHARE = 0.565      # what the 504 real patients gave (toy 97.1)
MEASURED_CHANGE = 0.04


def series(generator, seconds, tau_start, tau_end=None):
    """An AR(1) series at 128 Hz whose time constant runs from one value to another."""
    n = int(seconds * FS)
    taus = np.full(n, tau_start) if tau_end is None else np.linspace(tau_start, tau_end, n)
    phi = np.exp(-1.0 / (taus * FS))
    noise = generator.normal(size=n)
    x = np.zeros(n)
    for i in range(1, n):
        x[i] = phi[i] * x[i - 1] + noise[i] * np.sqrt(1 - phi[i] ** 2)
    return x * 20.0


def tau_of(x, win=20.0, step=10.0, maxlag=128):
    """Median over windows of the lag where the autocorrelation first falls to 1/e, in ms."""
    w, s = int(win * FS), int(step * FS)
    out = []
    for i in range(0, len(x) - w + 1, s):
        seg = x[i:i + w] - x[i:i + w].mean()
        denom = (seg * seg).sum()
        if denom <= 0:
            continue
        size = 1 << int(np.ceil(np.log2(2 * len(seg))))
        spec = np.fft.rfft(seg, size)
        ac = np.fft.irfft(spec * np.conj(spec), size)[:maxlag + 1] / denom
        below = np.where(ac < np.exp(-1.0))[0]
        if not len(below) or below[0] == 0:
            continue
        k = below[0]
        a, b = ac[k - 1], ac[k]
        out.append(1000.0 * (k - 1 + (a - np.exp(-1.0)) / max(a - b, 1e-12)) / FS)
    return float(np.median(out)) if out else np.nan


def run(runs, rising):
    """Share of runs where the minute before 'the crossing' reads higher than the baseline."""
    shares, changes = [], []
    for i in range(runs):
        generator = rng(9600 + i + (0 if rising else 5000))
        awake = tau_of(series(generator, AWAKE_S, 0.020))
        pre = tau_of(series(generator, PRE_S, 0.060 if rising else 0.020))
        shares.append(pre > awake)
        changes.append((pre - awake) / awake)
    return float(np.mean(shares)), float(np.median(changes)), np.array(changes)


def main(quick=False):
    runs = RUNS if not quick else 30
    print(toy_title(__file__))
    up_share, up_change, up_all = run(runs, rising=True)
    flat_share, flat_change, flat_all = run(runs, rising=False)
    print(f"  {runs} runs each, 20 s windows, exactly the rules of the fixed test")
    print(f"    a real threefold slowing (20 -> 60 ms):  reads higher in {up_share * 100:3.0f} % of runs,"
          f" median change {up_change * 100:+5.0f} %")
    print(f"    nothing slowing at all (20 ms throughout): reads higher in {flat_share * 100:3.0f} % of runs,"
          f" median change {flat_change * 100:+5.0f} %")
    caught = up_share > 0.9 and up_change > 0.3
    quiet = abs(flat_change) < 0.05
    print(f"    the method {'can' if caught else 'CANNOT'} see a real slowing, and"
          f" {'leaves a flat series alone' if quiet else 'MOVES ON A FLAT SERIES'}")
    print("  what that makes of the measured result")
    print(f"    real patients: higher in {MEASURED_SHARE * 100:.0f} %, median change {MEASURED_CHANGE * 100:+.0f} %")
    print(f"    no-slowing null from these runs: {flat_share * 100:.0f} %, so the share says"
          f" {'something' if MEASURED_SHARE - flat_share > 0.1 else 'nothing much'};"
          f" the size is {up_change / max(MEASURED_CHANGE, 1e-9):.0f} times smaller than a threefold slowing")
    band = float(np.percentile(np.abs(flat_all), 95))
    print(f"    one patient's reading wanders by {band * 100:.0f} % either way with nothing happening,"
          f" which is why a patient count and not a single recording decides this")

    fig, (ax, ax2) = plt.subplots(1, 2, figsize=(11.5, 4.8))
    ax.hist(flat_all * 100, bins=24, alpha=0.75, color="#455a64", label="nothing slowing")
    ax.hist(up_all * 100, bins=24, alpha=0.75, color="#b71c1c", label="a real threefold slowing")
    ax.axvline(MEASURED_CHANGE * 100, color="#1565c0", lw=2, label="what the patients gave")
    ax.axvline(20, color="#b71c1c", ls="--", lw=1, label="pass mark")
    ax.set_xlabel("change in the measure, %")
    ax.set_ylabel("runs")
    ax.set_title("The patients sit on top of the no-slowing runs", fontsize=10)
    ax.legend(fontsize=8)
    ax.grid(alpha=0.3)

    generator = rng(4242)
    for label, colour, end in (("flat, 20 ms", "#455a64", None), ("rising to 60 ms", "#b71c1c", 0.060)):
        x = series(generator, 60.0, 0.020, end)
        ax2.plot(np.arange(len(x)) / FS, x, color=colour, lw=0.5, alpha=0.8, label=label)
    ax2.set_xlabel("seconds")
    ax2.set_ylabel("made-up signal, uV")
    ax2.set_title("What the two made-up series look like", fontsize=10)
    ax2.legend(fontsize=8)
    ax2.grid(alpha=0.3)
    savefig(fig, __file__)
    return {"caught": caught, "flat_share": flat_share, "rise_change": up_change}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: a real slowing shows as {result['rise_change'] * 100:+.0f} %,"
          f" and the no-slowing share is {result['flat_share'] * 100:.0f} %, not 50 %"
          f" ({'method fit for the test' if result['caught'] else 'method not fit'})")
```

Output of `python run_toys.py 97/04 -v`:

```text
Could this method have seen a slowing if one were there?
  200 runs each, 20 s windows, exactly the rules of the fixed test
    a real threefold slowing (20 -> 60 ms):  reads higher in 100 % of runs, median change  +193 %
    nothing slowing at all (20 ms throughout): reads higher in  52 % of runs, median change    +0 %
    the method can see a real slowing, and leaves a flat series alone
  what that makes of the measured result
    real patients: higher in 56 %, median change +4 %
    no-slowing null from these runs: 52 %, so the share says nothing much; the size is 48 times smaller than a threefold slowing
    one patient's reading wanders by 10 % either way with nothing happening, which is why a patient count and not a single recording decides this
```

![could this method have seen a slowing if one were there?](../figures/97_the_switch_in_surgery/04_can_it_see_a_real_slowing.png)

*Limits:* The made-up series are AR(1), the simplest thing that has a relaxation time and nothing else; a real EEG has rhythms, and the measure behaves differently on those (toy 97.2). The null share of 52 % is for the window counts of this test and no other.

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
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from _common import quick_flag, np, plt, savefig, toy_title, rng  # noqa: E402

WINDOW_S = 20.0
NOISE = 0.10          # what one window's reading wanders by, from toy 97.4
NEAREST = 0.02        # no window sits closer to threshold than this, in units of the threshold dose
TRIALS = 300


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


def people_needed(sd_one, gap=0.5, sigmas=4.0):
    """How many people to separate two exponents that differ by `gap`, at `sigmas` of confidence."""
    return int(np.ceil((sigmas * sd_one / gap) ** 2))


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
        need = people_needed(max(s_fold, s_cont))
        n = max(4, int(minutes * 60.0 / WINDOW_S))
        rows.append((minutes, n, m_fold, s_fold, m_cont, s_cont, need))
        print(f"    {minutes:3d} min ({n:3d} windows)          {m_fold:.2f} +- {s_fold:.2f}"
              f"                        {m_cont:.2f} +- {s_cont:.2f}")
    best = rows[-1]
    short = rows[0]
    print(f"  scatter alone is not the obstacle: {best[0]} minutes gives +- {best[3]:.2f} and even"
          f" {short[0]} minutes gives +- {short[3]:.2f}, so one person's ramp would separate 0.50 from 1.00"
          f" if nothing else moved")
    k_fold, k_sd = spread(20, 0.5, trials, known_threshold=True)
    print(f"  if a separate mark told you the threshold dose exactly, a 20 minute ramp gives"
          f" {k_fold:.2f} +- {k_sd:.2f} in one person, so scatter is not what stands in the way")
    print("  what does stand in the way: a measure that drifts with the spectrum rather than with the threshold")
    for drift in (2.0, 3.0, 5.0):
        d_fold, d_sd = spread(20, 0.5, trials, drift=drift)
        d_cont, _ = spread(20, 1.0, trials, drift=drift)
        print(f"    a measure that also rises {drift:.0f}-fold along the ramp for its own reasons:"
              f" a fold reads {d_fold:.2f} +- {d_sd:.2f}, a continuous switch {d_cont:.2f}"
              f"  ->  {'still separable' if abs(d_fold - d_cont) > 4 * d_sd else 'TOLD APART NO LONGER'}")
    drifted, _ = spread(20, 0.5, trials, drift=3.0)
    print(f"  the slow-wave power in these recordings rises about threefold over an induction, which on its own"
          f" moves a fold's exponent from 0.50 to {drifted:.2f}: the measure has to be cleaned first")
    print("  two things the ramp also has to have, which the surgeries do not:")
    print("    a mark of consciousness that is not read off the same EEG (a squeeze of the hand to a command)")
    print("    a relaxation measured from a knock, not from the resting signal, since a resting"
          " autocorrelation follows the spectrum (toy 97.2)")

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
    return {"rows": rows, "people_at_40_min": best[6]}


if __name__ == "__main__":
    result = main(quick=quick_flag())
    print(f"  verdict: a 40 minute ramp in {result['people_at_40_min']} people separates a fold from a"
          f" continuous switch; a 3 minute induction does not")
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
  scatter alone is not the obstacle: 40 minutes gives +- 0.04 and even 3 minutes gives +- 0.08, so one person's ramp would separate 0.50 from 1.00 if nothing else moved
  if a separate mark told you the threshold dose exactly, a 20 minute ramp gives 0.50 +- 0.01 in one person, so scatter is not what stands in the way
  what does stand in the way: a measure that drifts with the spectrum rather than with the threshold
    a measure that also rises 2-fold along the ramp for its own reasons: a fold reads 0.97 +- 0.06, a continuous switch 1.48  ->  still separable
    a measure that also rises 3-fold along the ramp for its own reasons: a fold reads 1.30 +- 0.08, a continuous switch 1.73  ->  still separable
    a measure that also rises 5-fold along the ramp for its own reasons: a fold reads 1.83 +- 0.13, a continuous switch 2.10  ->  TOLD APART NO LONGER
  the slow-wave power in these recordings rises about threefold over an induction, which on its own moves a fold's exponent from 0.50 to 1.30: the measure has to be cleaned first
  two things the ramp also has to have, which the surgeries do not:
    a mark of consciousness that is not read off the same EEG (a squeeze of the hand to a command)
    a relaxation measured from a knock, not from the resting signal, since a resting autocorrelation follows the spectrum (toy 97.2)
```

![what recording would actually settle whether the switch is a fold?](../figures/97_the_switch_in_surgery/05_what_it_would_take.png)

*Limits:* A design, not a measurement. The ramp is an exact power law with independent scatter on each window, which no brain will give; the drift term is a single smooth factor standing in for everything that moves with the drug. Nothing here says such an experiment is safe or has been approved.

</details>


### What would settle it

One experiment, and the recordings say what it has to have. A dose ramped over 20 minutes or more
and then ramped back, in the same people. The moment of unconsciousness marked by something
outside the EEG, such as a hand squeeze to a recorded command, so that the readout is not the
input. And a relaxation time measured from a knock, a brief stimulus, rather than from the
resting signal, because a resting autocorrelation follows the spectrum. Scatter is not the
obstacle: toy 97.5 shows a single such ramp would separate 0.50 from 1.00 if nothing else moved.
The obstacle is everything else that moves.
