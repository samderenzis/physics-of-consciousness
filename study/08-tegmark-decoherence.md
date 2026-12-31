## 8. Tegmark: decoherence numbers and consciousness as a state of matter

**Status: Established** for the decoherence estimates (their order of magnitude is widely accepted; the exact prefactors are debated); **Speculative** for the proposed principles of "perceptronium".

### Plain summary

Max Tegmark did two things. In 2000 he estimated how fast quantum superpositions in the brain would decohere by bumping into their surroundings, and found times of about $10^{-13}$ to $10^{-20}$ s, far shorter than the 1 to 100 ms of neural dynamics (Tegmark 2000). That is the strongest physical objection to quantum-brain theories (sections 1 and 3). In 2015 he proposed treating consciousness as a state of matter, "perceptronium", that must meet several principles at once: store lots of information, process it, be independent enough of its surroundings, and be integrated (Tegmark 2015). He showed that integration and independence pull in opposite directions, and that how a system is split into "self" and "world" is itself a choice that physics does not make for us (the factorization problem).

### Core formula

For a neuron in a superposition of firing and not firing, the $N$ displaced ions are scattered by other ions; Tegmark's estimate (Tegmark 2000, arXiv:quant-ph/9907009, his eq. 10) is

$$\tau_{\text{dec}}\approx\frac{\sqrt{m\,(k_BT)^3}}{N\,g^2\,q^4\,n}$$

- $m$: mass of the scattering ion; $k_B T$: thermal energy; $N$: number of ions in superposition.
- $g=1/(4\pi\varepsilon_0)$: Coulomb constant; $q$: elementary charge; $n$: density of nearby ions.

With Tegmark's numbers (sodium ions, 310 K, $N=10^6$, $n=0.0002\,n_{\mathrm{H_2O}}$ with his rounded water density $n_{\mathrm{H_2O}}\approx10^{29}\,\text{m}^{-3}$, so $n\approx2\times10^{25}\,\text{m}^{-3}$) the toy gets $5\times10^{-20}$ s (toy 8.1). The true water density, $3.3\times10^{28}\,\text{m}^{-3}$, would give $n\approx6.7\times10^{24}\,\text{m}^{-3}$ and about $1.5\times10^{-19}$ s, which changes nothing below. Tegmark quotes about $10^{-20}$ s, and about $10^{-13}$ s for a microtubule kink, against $10^{-3}$ to $10^{-1}$ s (1 to 100 ms) for neural dynamics. Any superposition is fragile once its spatial separation $\Delta x$ exceeds the thermal wavelength $\lambda_{\text{th}}=\hbar/\sqrt{2mk_BT}$; beyond that the decoherence rate saturates at the total scattering rate (toy 8.3, water molecules at 4, 77 and 310 K). That saturated rate is an input rather than a result: toy 8.3 is given $10^{13}$ collisions per second as an order-of-magnitude figure for liquid water, so the $10^{-13}$ s it reports at 1 nm is $1/\gamma$ by construction and matches Tegmark's microtubule figure because that is the number that went in. It checks the saturation picture, not that figure.

The formula also fixes how the estimate answers to temperature. At fixed ion density the only temperature in it is $k_BT$, so $\tau_{\text{dec}}\propto T^{3/2}$: the Coulomb cross-section falls as $(k_BT)^{-2}$ while the thermal speed rises as $\sqrt{k_BT}$, and cooling therefore *shortens* this coherence time (toy 8.1, **Derived here**). That matters for section 31, where cooling is one of the measured cutoffs on consciousness.

### Extrapolated properties

- **[E]** Brains are classical at the level of neurons, so if consciousness depends on quantum states they must be specially protected; weakly coupled nuclear spins are the best candidates (section 12). Toy 8.2 shows the general mechanism: a qubit coupled to more environment spins loses coherence faster, with a Gaussian decay whose rate grows with the summed coupling.
- **[C]** No decoherence channel in warm tissue answers to temperature steeply enough to be what cooling switches off. Tegmark's own channel gives $d\ln\tau/d\ln T=+3/2$, and a channel limited by the thermal occupation of any mode below about 6 THz gives $-1$, so the two commonest kinds pull opposite ways and both by an exponent of order one. Cooling from 37 to 17.8 °C, the measured temperature of electrocerebral silence, changes either coherence time by a factor of 1.1 while cerebral oxygen consumption falls 9.0-fold (toy 8.1, **Derived here**; the temperatures and the $Q_{10}$ values are section 31's measurements).
- **[C]** What cooling does answer to is chemistry. A rate with a measured $Q_{10}$ is an Arrhenius rate $\propto e^{-E_a/k_BT}$ whose own log-log slope in temperature is $E_a/k_BT$. The three published $Q_{10}$ values for cerebral oxygen consumption give $E_a=0.54$, 0.64 and 1.12 eV and slopes of 22.2, 24.5 and 44.3, that is 15 to 30 times the steepest decoherence slope above (toy 8.1, **Derived here**). Those three ratios use the central $Q_{10}$ values. Only the 13 to 7 °C value is published with a spread, $Q_{10}=2.19\pm0.59$, and carried through it gives $E_a=0.32$ to 0.71 eV and slopes of 13.3 to 28.9, so that interval's ratio runs 8.9 to 19.3 rather than sitting at 14.8; the 4.53 for 27 to 14 °C is quoted without an uncertainty. Taking every interval and that spread together the ratio runs 9 to 30: an order of magnitude or more in each one, but not the uniform 15 to 30 the central values alone suggest. A $Q_{10}$ reported over an interval fixes $E_a/k_B=\ln Q_{10}\,T_\text{low}T_\text{high}/10$ from its endpoints. Every decoherence slope here is the slope of an energy of order $k_BT$ itself, 0.027 eV; these are the energies of bond rearrangement.
- **[S]** A conscious system needs to be integrated but also partly independent of its surroundings; stronger coupling to the outside first lowers independence (toy 8.4: autonomy 1.00 to 0.79).
- **[S]** Which subsystem counts as "the observer" depends on how one factorises the total Hilbert space. Natural splits minimise the interaction between parts (toy 8.5: the natural split has a cross-coupling of 0.05 against a random median of 0.78).

### Predictions and falsifiers

- **[E]** Any claimed quantum effect relevant to consciousness must show coherence times near neural timescales in warm tissue. Measuring such times directly would refute the objection. **Sized here:** the gap is this section's own central figure and the falsifier had not stated it. Tegmark's $10^{-13}$ to $10^{-20}$ s against 1 to 100 ms of neural dynamics is 10 orders of magnitude at the most favourable reading of both and 19 at the least, so a measurement refutes the objection only if it closes at least 10 (**Derived here**).
- **[C]** Photosynthesis and bird navigation are the two places where quantum effects in warm biology have been claimed to matter (section 12). If either turns out to rely on coherence lasting far longer than a decoherence estimate for its own environment gives, the method behind the estimates needs revising, not only their inputs.
- **[C]** The temperature argument above is falsified by either of two measurements: a decoherence channel in tissue whose coherence time has an effective exponent of 13 or more in temperature, which is the shallowest the measured $Q_{10}$ values allow once the one published uncertainty is carried through, or a demonstration that the step a given quantum proposal needs in order to prepare or read its state has an activation energy well below the 0.3 to 1.1 eV those same values imply on that reading. Both thresholds stood higher, at 20 and at 0.6 to 1.2 eV, until v1.8.2: each floor came from the central $Q_{10}$ values alone, and the 0.6 was already wrong there, since the lowest of the three central energies is 0.54 eV. A proposal can also answer it rather than refute it, by conceding that cooling kills the chemistry that serves the coherent state rather than the coherence; that answer costs it the claim that the quantum step is where consciousness lives, since the temperature data then bear only on the classical machinery.
- **[S]** The perceptronium principles predict that systems lacking any one of them (for example, a highly integrated but memory-less system) are not conscious; this is not yet testable.

### Evidence for

- **Textbook.** **[E]** The decoherence estimates are standard physics and agree with experiment for comparable systems.
- **Replicated.** **[E]** The best-studied claim of long-lived coherence in warm biology shrank when re-measured. Quantum beating in a photosynthetic protein, first reported at 77 K, was read as long-lived electronic coherence (Engel et al. 2007); photon-echo spectra of the same protein at room temperature in water showed electronic coherence decaying in about 60 fs (Duan et al. 2017). That is about the same as the microtubule estimate here and far longer than the neuron one, and it supports the general picture that warm, wet systems lose electronic coherence within femtoseconds to picoseconds.
- **Peer-reviewed.** **[C]** Hagan, Hameroff and Tuszynski (2002) argued for longer times ($10^{-5}$ to $10^{-4}$ s) by changing assumptions about the superposition separation, charge versus dipole sources, the dielectric constant, Debye screening and ordered water; the debate is about inputs, not the physics.

### Criticism

- Tegmark's estimate assumes a memoryless (Markovian) environment. A 2026 single-author preprint argues that a bath with a correlation time $\tau_c$ gives quadratic short-time decay and a decoherence time growing like $\sqrt{\tau_c}$; for neuronal cytoplasm ($\tau_c\sim10^{-14}$ to $10^{-13}$ s) this changes nothing, while for microtubules it depends on a memory time nobody has measured (Dewan 2026, arXiv:2601.07689 [preprint]). Treat as a preprint needing checking.
- Defenders of Orch OR argue Tegmark modelled the wrong superposition (a whole soliton rather than electrons or nuclear spins).
- The perceptronium principles are proposals without a derivation of which principles are necessary.

### Constraint ledger

Against the [physics held fixed](../README.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6. This section supplies F4. | none | None. The decoherence estimates are the physics that sections 1 and 3 must answer. |

### In light of the others

**What only this view says.** Hard numbers: brain superpositions decohere in $10^{-13}$ to $10^{-20}$ s, against 1 to 100 ms for neural dynamics, so the brain is classical where it matters. It is also the only section that states the factorization problem: why the world splits into a subject and the rest at all.

**What it shares.** The integration principle with IIT (section 2). The factorization problem is section 3's observer split, and the boundary of section 6's blanket (see "Recurring unexplained structure"). Section 12's protected quantum biology (radical pairs, nuclear spins) is the search for exceptions.

**What the measured cutoffs add.** Section 31 reports four physical quantities with measured cutoffs on consciousness. Temperature is the one that bears directly on this section, because a coherence time has a temperature dependence of its own and it can be compared with the measured one. The comparison runs against the quantum sections twice over: the exponents differ by roughly an order of magnitude or more, 9 to 30 once the one published $Q_{10}$ uncertainty is carried through, and the sign of the decoherence effect depends on which channel dominates, so a quantum proposal cannot say which way cooling should push it without first naming its channel and that channel's exponent. Asking for that number is a concrete demand this section can make of sections 1, 3 and 12. The brain's energy budget makes the same case from the other side. From the measured oxygen cost of a spike, one spike with its synaptic consequences is about $2\times10^{10}$ times $k_BT$ (section 19, toy 19.4), so the signals this section argues are classical are not merely above thermal noise but ten orders of magnitude above it. A proposal that puts the work in a quantum degree of freedom is therefore asking the brain to read something $10^{10}$ times fainter than what it is built to carry, which is a second, independent reason the read-out step is the hard part.

**Where it conflicts.** Section 1: the main objection to Orch OR, disputed by Hagan, Hameroff and Tuszynski's longer estimates. Section 3: decoherence removes the need for a conscious collapse. Section 12: Fisher's nuclear spins could escape the estimate, and Player and Hore's bound shows the question is still open.

**Added in version 1.10.0.** Section 56 notes the one way out that has a number on it. A state behind an energy gap lives longer as it is cooled, the reverse of the $T^{3/2}$ rule above, and a gap of 1.09 eV would give 25 ms at body heat. No tissue is known to have one.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_ion_decoherence_time.py`](../toys/08_tegmark_decoherence/01_ion_decoherence_time.py) | Tegmark's (2000) estimate, and how it answers to temperature. |
| 2 | [`02_spin_bath.py`](../toys/08_tegmark_decoherence/02_spin_bath.py) | how an environment eats coherence: a qubit in a spin bath. |
| 3 | [`03_scattering_vs_separation.py`](../toys/08_tegmark_decoherence/03_scattering_vs_separation.py) | decoherence rate versus superposition size and temperature. |
| 4 | [`04_integration_vs_independence.py`](../toys/08_tegmark_decoherence/04_integration_vs_independence.py) | Tegmark's (2015) tension: a conscious system must be integrated yet independent. |
| 5 | [`05_factorization_problem.py`](../toys/08_tegmark_decoherence/05_factorization_problem.py) | the quantum factorization problem (Tegmark 2015). |

<details>
<summary><b>Level 1: <code>01_ion_decoherence_time.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - Tegmark's (2000) estimate, and how it answers to temperature.
Status: [Established] for the published figures, [Conjecture] for the comparisons drawn from them.

A neuron that is "firing" and "not firing" at once differs in where about
N ~ 1e6 Na+ ions are. Collisions with other ions in the warm, wet brain
destroy the superposition in roughly
    tau ~ sqrt(m (k T)^3) / (N g^2 q_e^4 n),   g = 1 / (4 pi eps0),
with m the ion mass, T body temperature and n the density of scattering ions
(Tegmark 2000, Phys Rev E 61:4194). The toy evaluates it and compares it with
the 1e-3 to 1e-1 s on which neural computation runs.

It then asks a question the estimate is rarely put to. Cooling the brain
abolishes consciousness at temperatures that have been measured (section 31).
If consciousness rested on a coherent state, cooling should act on that
state's coherence time. So how steeply does a coherence time answer to
temperature, and how steeply does brain function answer to it?

Two decoherence channels bracket the possibilities, and they pull opposite
ways. Tegmark's own channel is Coulomb scattering off thermal ions: the
cross-section falls as (kT)^-2 while the speed rises as sqrt(kT), so
tau ~ T^(3/2) and cooling shortens coherence. A channel limited instead by
the thermal occupation of a mode, n_bar = 1/(exp(hbar w / kT) - 1), has
n_bar ~ kT / (hbar w) for every frequency below about 6 THz, so tau ~ 1/T and
cooling lengthens coherence. Either way the exponent is of order one.

Brain function answers far more steeply. Michenfelder & Milde measured the
temperature coefficient of cerebral oxygen consumption in dogs: Q10 = 2.23
from 37 to 27 C and 4.53 from 27 to 14 C (1991), and 2.19 +/- 0.59 from 13 to
7 C once the EEG was silent (1992). A rate with a Q10 is an Arrhenius rate,
exp(-Ea / kT), and its own log-log slope in temperature is Ea / kT. The toy
converts each measured Q10 into that activation energy and that slope and
sets them beside 3/2 and -1.

The 1992 value is the only one of the three published with an uncertainty,
and the toy carries that +/- 0.59 through to a range in Ea, in slope and in
the ratio, because the central value alone overstates how firmly the
comparison holds.

DERIVED HERE: the two exponents, the activation energies, the Arrhenius
slopes and every ratio below. The inputs are Tegmark's formula as the study
quotes it and the three published Q10 values.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, KB, QE, EPS0, MP  # noqa: E402

KB_EV = 8.617333262e-5           # eV / K, CODATA
T_BODY = 310.0  # K, body temperature, the shared value
T_SILENT = 290.95                # 17.8 C, electrocerebral silence (Stecker 2001)
# (Q10, low C, high C) as measured, with the interval each one covers
Q10_MEASURED = [
    ("37 to 27 C, awake range", 2.23, 27.0, 37.0),
    ("27 to 14 C, shutting down", 4.53, 14.0, 27.0),
    ("13 to 7 C, EEG already silent", 2.19, 7.0, 13.0),
]
Q10_SIGMA = 0.59                 # the 1992 interval is the only one published with an uncertainty


def tau(N=1e6, T=310.0, m=23 * MP, n=0.0002 * 1e23 * 1e6):
    g = 1 / (4 * np.pi * EPS0)
    return np.sqrt(m * (KB * T)**3) / (N * g**2 * QE**4 * n)


def tau_exponent(T=T_BODY, h=1e-4):
    """d ln tau / d ln T for the formula above, by finite difference."""
    lo, hi = T * (1 - h), T * (1 + h)
    return (np.log(tau(T=hi)) - np.log(tau(T=lo))) / (np.log(hi) - np.log(lo))


def occupation_exponent(T=T_BODY, freq_hz=1e9, h=1e-4):
    """d ln tau / d ln T when tau goes as 1 / n_bar for a mode of freq_hz."""
    def tau_occ(t):
        x = 2 * np.pi * freq_hz * 1.054571817e-34 / (KB * t)
        return np.expm1(x)
    lo, hi = T * (1 - h), T * (1 + h)
    return (np.log(tau_occ(hi)) - np.log(tau_occ(lo))) / (np.log(hi) - np.log(lo))


def arrhenius(q10, t_low_c, t_high_c):
    """Activation energy (eV) and log-log slope for a Q10 measured over an interval.

    A Q10 reported from T_low to T_high says the rate ratio across that interval is
    Q10 ** ((T_high - T_low) / 10), and for an Arrhenius rate that gives
    Ea / k = ln(Q10) T_low T_high / 10 exactly, from the measured endpoints.
    Until v1.3.0 this used T_mid (T_mid + 10) instead, a forward 10 K step starting
    at the interval's midpoint, which overstates Ea by about 3.3 per cent. The slope
    is still reported at the midpoint, where it represents the measured range.
    """
    t_low = min(t_low_c, t_high_c) + 273.15
    t_high = max(t_low_c, t_high_c) + 273.15
    t_mid = 0.5 * (t_low + t_high)
    ea_over_k = np.log(q10) * t_low * t_high / 10.0
    return ea_over_k * KB_EV, ea_over_k / t_mid, t_mid


def metabolic_drop(t_hi=37.0, t_lo=17.8):
    """Factor by which cerebral oxygen consumption falls from t_hi to t_lo."""
    factor = 1.0
    for _, q10, lo_c, hi_c in Q10_MEASURED[:2]:
        span = min(t_hi, hi_c) - max(t_lo, lo_c)
        if span > 0:
            factor *= q10 ** (span / 10.0)
    return factor


def main(quick=False):
    t0 = tau()
    print(f"tau (N=1e6 Na+ ions, 310 K) = {t0:.1e} s")
    print(f"neural dynamics: 1e-3 to 1e-1 s -> decoherence is ~{1e-3 / t0:.0e} times faster")

    n_coulomb = tau_exponent()
    n_occ = occupation_exponent()
    assert abs(n_coulomb - 1.5) < 1e-6, n_coulomb
    assert abs(n_occ + 1.0) < 1e-3, n_occ
    print("\nhow steeply a coherence time answers to temperature")
    print(f"  Coulomb scattering (Tegmark's own channel): d ln tau / d ln T = {n_coulomb:+.3f}")
    print(f"  thermal occupation of a 1 GHz mode:         d ln tau / d ln T = {n_occ:+.3f}")
    cool = tau(T=T_SILENT) / tau(T=T_BODY)
    print(f"  37 C -> 17.8 C: Coulomb tau falls to {cool:.3f} of its value"
          f" ({100 * (1 - cool):.0f} % change)")
    print(f"              an occupation-limited tau rises by"
          f" {100 * (T_BODY / T_SILENT - 1):.0f} %")

    print("\nhow steeply brain function answers to it (Michenfelder & Milde 1991, 1992)")
    slopes = []
    for name, q10, lo_c, hi_c in Q10_MEASURED:
        ea, slope, t_mid = arrhenius(q10, lo_c, hi_c)
        slopes.append((name, q10, ea, slope))
        print(f"  Q10 = {q10:.2f} ({name}): Ea = {ea:.2f} eV,"
              f" d ln rate / d ln T = {slope:.1f} at {t_mid - 273.15:.1f} C")
    steepest = max(s for _, _, _, s in slopes)
    shallowest = min(s for _, _, _, s in slopes)
    print(f"  so function's slope is {shallowest / n_coulomb:.0f} to"
          f" {steepest / n_coulomb:.0f} times the steepest decoherence slope")

    _, q10_s, lo_s, hi_s = Q10_MEASURED[2]
    ea_lo, slope_lo, _ = arrhenius(q10_s - Q10_SIGMA, lo_s, hi_s)
    ea_hi, slope_hi, _ = arrhenius(q10_s + Q10_SIGMA, lo_s, hi_s)
    ratio_central = [s for _, _, _, s in slopes][2] / n_coulomb
    print(f"  those three ratios use the central Q10 values. Only the {hi_s:.0f} to {lo_s:.0f} C"
          f" value is published with a spread, Q10 = {q10_s:.2f} +/- {Q10_SIGMA:.2f}:")
    print(f"    Ea = {ea_lo:.2f} to {ea_hi:.2f} eV, slope = {slope_lo:.1f} to {slope_hi:.1f},"
          f" ratio = {slope_lo / n_coulomb:.1f} to {slope_hi / n_coulomb:.1f}"
          f" against {ratio_central:.1f} at the central value")
    eas_all = [e for _, _, e, _ in slopes] + [ea_lo, ea_hi]
    ratios_all = [s / n_coulomb for _, _, _, s in slopes] + [slope_lo / n_coulomb,
                                                             slope_hi / n_coulomb]
    print(f"  across every interval and that spread: ratio {min(ratios_all):.0f} to"
          f" {max(ratios_all):.0f}, Ea {min(eas_all):.2f} to {max(eas_all):.2f} eV")
    print(f"  at the low end of that spread the slope is {slope_lo:.1f}, below the 20 this"
          f" section's falsifier asked a decoherence channel to reach")
    drop = metabolic_drop()
    print(f"  37 C -> 17.8 C: cerebral oxygen consumption falls {drop:.1f}-fold"
          f" (to {100 / drop:.0f} % of normal)")
    print(f"  against a factor of {max(1 / cool, T_BODY / T_SILENT):.2f} in either coherence time")
    print("  kT itself is", f"{KB_EV * T_BODY:.3f} eV, so every decoherence slope here")
    print("  is the slope of an energy of order kT, and function's is not.")

    fig, (ax, bx) = plt.subplots(1, 2, figsize=(10.5, 4))
    Ns = np.logspace(0, 8, 50)
    for T in (4.0, 77.0, 310.0):
        ax.loglog(Ns, tau(N=Ns, T=T), label=f"T = {T:.0f} K")
    ax.axhspan(1e-3, 1e-1, color="g", alpha=0.2, label="neural timescales")
    ax.set(xlabel="ions displaced N", ylabel="decoherence time (s)",
           title="Tegmark's ion estimate")
    ax.legend(fontsize=8)

    temps_c = np.linspace(7.0, 37.0, 200 if not quick else 40)
    temps_k = temps_c + 273.15
    ax_tau = tau(T=temps_k) / tau(T=T_BODY)
    bx.semilogy(temps_c, ax_tau, label=r"coherence, Coulomb ($T^{3/2}$)")
    bx.semilogy(temps_c, T_BODY / temps_k, "--", label=r"coherence, occupation ($1/T$)")
    rate = np.ones_like(temps_k)
    for i, t_c in enumerate(temps_c):
        rate[i] = 1.0 / metabolic_drop(t_hi=37.0, t_lo=t_c) if t_c < 37.0 else 1.0
    bx.semilogy(temps_c, rate, "k", lw=2, label="measured cerebral metabolism")
    bx.axvline(17.8, color="r", ls=":", label="electrocerebral silence")
    bx.set(xlabel="temperature (C)", ylabel="value relative to 37 C",
           title="what cooling actually changes")
    bx.legend(fontsize=8, loc="lower right")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 08/01 -v`:

```text
tau (N=1e6 Na+ ions, 310 K) = 5.2e-20 s
neural dynamics: 1e-3 to 1e-1 s -> decoherence is ~2e+16 times faster

how steeply a coherence time answers to temperature
  Coulomb scattering (Tegmark's own channel): d ln tau / d ln T = +1.500
  thermal occupation of a 1 GHz mode:         d ln tau / d ln T = -1.000
  37 C -> 17.8 C: Coulomb tau falls to 0.909 of its value (9 % change)
              an occupation-limited tau rises by 7 %

how steeply brain function answers to it (Michenfelder & Milde 1991, 1992)
  Q10 = 2.23 (37 to 27 C, awake range): Ea = 0.64 eV, d ln rate / d ln T = 24.5 at 32.0 C
  Q10 = 4.53 (27 to 14 C, shutting down): Ea = 1.12 eV, d ln rate / d ln T = 44.3 at 20.5 C
  Q10 = 2.19 (13 to 7 C, EEG already silent): Ea = 0.54 eV, d ln rate / d ln T = 22.2 at 10.0 C
  so function's slope is 15 to 30 times the steepest decoherence slope
  those three ratios use the central Q10 values. Only the 13 to 7 C value is published with a spread, Q10 = 2.19 +/- 0.59:
    Ea = 0.32 to 0.71 eV, slope = 13.3 to 28.9, ratio = 8.9 to 19.3 against 14.8 at the central value
  across every interval and that spread: ratio 9 to 30, Ea 0.32 to 1.12 eV
  at the low end of that spread the slope is 13.3, below the 20 this section's falsifier asked a decoherence channel to reach
  37 C -> 17.8 C: cerebral oxygen consumption falls 9.0-fold (to 11 % of normal)
  against a factor of 1.10 in either coherence time
  kT itself is 0.027 eV, so every decoherence slope here
  is the slope of an energy of order kT, and function's is not.
```

![Tegmark's (2000) estimate, and how it answers to temperature](../figures/08_tegmark_decoherence/01_ion_decoherence_time.png)

*Limits:* Order-of-magnitude estimate from Tegmark (2000); the critique by Hagan et al. is discussed in the text, not modelled. The temperature comparison holds the ion density and the number of displaced ions fixed, which ignores the 0.2 % that water's density changes over this range, and it treats two channels as bracketing the possibilities, which no measurement in tissue establishes. The three Q10 values come from dogs and from oxygen consumption, not from a human conscious state. The spectral-exponent figures come from two abstracts, one of which does not say over which band the exponent was fitted, so the toy states that comparison per decade of frequency rather than per band; the relaxation reading of an exponent near 2 is a reading, not a measurement, since neither paper's abstract reports a knee.

</details>

<details>
<summary><b>Level 2: <code>02_spin_bath.py</code></b> (code, output, figure)</summary>

```python
"""Level 2 - how an environment eats coherence: a qubit in a spin bath.
Status: [Established] (labels as in the README's label table).

A central qubit couples to N environment spins through H = sum_k g_k sz (x) sz_k.
Starting from (|0> + |1>)/sqrt 2 and an unpolarised bath, the qubit's
coherence is exactly r(t) = prod_k cos(2 g_k t). For many spins this is
close to a Gaussian exp(-2 sum_k g_k^2 t^2): the more environment, the faster
the loss, and revivals become astronomically rare. This is the mechanism
behind every decoherence estimate for the brain.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(41)
    t = np.linspace(0, 20, 2000 if quick else 8000)
    fig, ax = plt.subplots(figsize=(7, 4))
    for N in [2, 10, 100]:
        g = gen.uniform(0.05, 0.15, size=N)
        r = np.prod(np.cos(2 * np.outer(t, g)), axis=1)
        gauss = np.exp(-2 * np.sum(g**2) * t**2)
        t_half = t[np.argmax(np.abs(r) < 0.5)]
        late = np.abs(r[t > 10]).max()
        print(f"N = {N:3d}: coherence halves at t = {t_half:5.2f}; largest |r| after t = 10: {late:.3f}")
        ax.plot(t, np.abs(r), label=f"N = {N}")
        ax.plot(t, gauss, "k:", lw=0.8)
    ax.set(xlabel="time (1/g units)", ylabel="|coherence|", title="Decoherence by a spin bath (dotted: Gaussian)")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 08/02 -v`:

```text
N =   2: coherence halves at t =  2.88; largest |r| after t = 10: 0.955
N =  10: coherence halves at t =  1.66; largest |r| after t = 10: 0.048
N = 100: coherence halves at t =  0.55; largest |r| after t = 10: 0.000
```

![how an environment eats coherence: a qubit in a spin bath](../figures/08_tegmark_decoherence/02_spin_bath.png)

*Limits:* Random couplings with pure dephasing only; no brain-like environment.

</details>

<details>
<summary><b>Level 3: <code>03_scattering_vs_separation.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - decoherence rate versus superposition size and temperature.
Status: [Established] (labels as in the README's label table).

For a particle scattered by a thermal environment, the decoherence rate for
two positions a distance dx apart grows as (dx / lambda_th)^2 for small dx
and saturates at the total scattering rate gamma for dx >> lambda_th, where
    lambda_th = hbar / sqrt(2 m k T)
is the thermal de Broglie wavelength of the environment particles (Joos &
Zeh 1985; Schlosshauer 2007). The toy plots tau = 1/rate for water
molecules at 4, 77 and 310 K and marks the ~1 nm to 25 nm separations relevant
to tubulin and microtubules.

The saturated rate is an input, not a result. gamma = 1e13 per second is an
order-of-magnitude figure for collisions in liquid water, so the 1e-13 s this
toy reports at 1 nm is 1/gamma by construction, and it agrees with Tegmark's
1e-13 s for a microtubule kink because that is the number that went in. It
checks the saturation picture, not that figure. The 4 K and 77 K curves are
not liquid-water temperatures either; they show only how the rate scales with
lambda_th.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, HBAR, KB, U  # noqa: E402


def rate(dx, T, gamma, m=18 * U):
    lam = HBAR / np.sqrt(2 * m * KB * T)
    return gamma * np.minimum((dx / lam)**2, 1.0), lam


def main(quick=False):
    dx = np.logspace(-13, -6, 300)
    gamma0 = 1e13                     # collisions per second in liquid water at 310 K (order of magnitude)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for T in [4.0, 77.0, 310.0]:
        gamma = gamma0 * np.sqrt(T / 310.0)
        r, lam = rate(dx, T, gamma)
        ax.loglog(dx, 1 / r, label=f"T = {T:.0f} K (lambda_th = {lam*1e12:.0f} pm)")
        print(f"T = {T:5.0f} K: lambda_th = {lam*1e12:6.1f} pm; tau at 1 nm = {1/rate(1e-9, T, gamma)[0]:.1e} s, "
              f"at 0.1 pm = {1/rate(1e-13, T, gamma)[0]:.1e} s")
    lam310 = HBAR / np.sqrt(2 * 18 * U * KB * 310.0)
    print(f"at 310 K a 1 nm separation is {1e-9 / lam310:.0f} times lambda_th, so the rate has")
    print(f"saturated and tau = 1 / gamma = {1 / gamma0:.0e} s exactly. gamma = {gamma0:.0e} per second")
    print("is an order-of-magnitude input, so agreement with Tegmark's 1e-13 s for a microtubule")
    print("kink is by construction: this checks the saturation picture, not that figure.")
    ax.axvspan(1e-9, 2.5e-8, color="orange", alpha=0.2, label="tubulin to microtubule scale")
    ax.set(xlabel="superposition separation dx (m)", ylabel="decoherence time (s)", title="Scattering decoherence")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 08/03 -v`:

```text
T =     4 K: lambda_th =   58.0 pm; tau at 1 nm = 8.8e-13 s, at 0.1 pm = 3.0e-07 s
T =    77 K: lambda_th =   13.2 pm; tau at 1 nm = 2.0e-13 s, at 0.1 pm = 3.5e-09 s
T =   310 K: lambda_th =    6.6 pm; tau at 1 nm = 1.0e-13 s, at 0.1 pm = 4.3e-10 s
at 310 K a 1 nm separation is 152 times lambda_th, so the rate has
saturated and tau = 1 / gamma = 1e-13 s exactly. gamma = 1e+13 per second
is an order-of-magnitude input, so agreement with Tegmark's 1e-13 s for a microtubule
kink is by construction: this checks the saturation picture, not that figure.
```

![decoherence rate versus superposition size and temperature](../figures/08_tegmark_decoherence/03_scattering_vs_separation.png)

*Limits:* Standard scattering-decoherence formulas with illustrative parameters.

</details>

<details>
<summary><b>Level 4: <code>04_integration_vs_independence.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - Tegmark's (2015) tension: a conscious system must be integrated yet independent.
Status: [Speculative] (labels as in the README's label table).

Two linear-Gaussian units x_A, x_B evolve as x_{t+1} = W x_t + noise, with
W = [[a, c], [c, a]]. For each coupling c the toy computes, from the exact
stationary covariance:
  * integration  I(A; B), the mutual information between the parts (bits);
  * autonomy     I(A_{t+1}; A_t) / I(A_{t+1}; A_t, B_t), the share of A's
                 predictability that comes from A itself.
Coupling raises integration and lowers autonomy (near the stability edge
autonomy creeps back up only because A and B become nearly one variable,
so A's past already carries B's). Tegmark's "integration" and
"independence" principles pull in opposite directions; a conscious system
must sit at a compromise.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def stationary_cov(W, Q, iters=4000):
    S = Q.copy()
    for _ in range(iters):
        S = W @ S @ W.T + Q
    return S


def gauss_mi(S, ia, ib):
    def ld(idx):
        return np.linalg.slogdet(S[np.ix_(idx, idx)])[1]
    return 0.5 * (ld(ia) + ld(ib) - ld(ia + ib)) / np.log(2)


def measures(c, a=0.5):
    W = np.array([[a, c], [c, a]])
    Q = np.eye(2)
    S = stationary_cov(W, Q)
    # joint covariance of (A_{t+1}, A_t, B_t)
    C_next_now = W @ S                       # Cov(x_{t+1}, x_t)
    S_next = W @ S @ W.T + Q
    J = np.zeros((3, 3))
    J[0, 0] = S_next[0, 0]
    J[0, 1:] = C_next_now[0]
    J[1:, 0] = C_next_now[0]
    J[1:, 1:] = S
    integ = gauss_mi(S, [0], [1])
    own = gauss_mi(J, [0], [1])
    total = gauss_mi(J, [0], [1, 2])
    return integ, own / total


def main(quick=False):
    cs = np.linspace(0, 0.49, 10 if quick else 40)
    I, A = zip(*[measures(c) for c in cs])
    for c, i, a in list(zip(cs, I, A))[:: max(1, len(cs) // 8)]:
        print(f"coupling c = {c:.2f}: integration I(A;B) = {i:.3f} bits, autonomy = {a:.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(I, A, "o-")
    ax.set(xlabel="integration I(A;B) (bits)", ylabel="autonomy of A", title="Integration versus independence")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 08/04 -v`:

```text
coupling c = 0.00: integration I(A;B) = 0.000 bits, autonomy = 1.00
coupling c = 0.06: integration I(A;B) = 0.005 bits, autonomy = 0.98
coupling c = 0.13: integration I(A;B) = 0.021 bits, autonomy = 0.94
coupling c = 0.19: integration I(A;B) = 0.052 bits, autonomy = 0.88
coupling c = 0.25: integration I(A;B) = 0.104 bits, autonomy = 0.83
coupling c = 0.31: integration I(A;B) = 0.191 bits, autonomy = 0.80
coupling c = 0.38: integration I(A;B) = 0.350 bits, autonomy = 0.79
coupling c = 0.44: integration I(A;B) = 0.706 bits, autonomy = 0.81
```

![Tegmark's (2015) tension: a conscious system must be integrated yet independent](../figures/08_tegmark_decoherence/04_integration_vs_independence.png)

*Limits:* Two linear-Gaussian units; the measures are mutual-information quantities, not IIT's Phi.

</details>

<details>
<summary><b>Level 5: <code>05_factorization_problem.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - the quantum factorization problem (Tegmark 2015).
Status: [Speculative] (labels as in the README's label table).

Given only a Hamiltonian on a 4-dimensional Hilbert space, how do we know it
describes two subsystems? The toy builds H = H_A (x) I + I (x) H_B + eps V
(weak interaction) and measures, for any choice of tensor-product split,
    interaction share = ||H - (local part)|| / ||H - trace part||,
where the local part is the projection onto operators of the form
X (x) I + I (x) Y. Re-splitting the same H with random unitaries U makes the
interaction share large; only special splits make the parts nearly
independent. Tegmark's question is why the world (and observers) come
factorised this way; this toy shows the question is real.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

PAULI = [np.eye(2), np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1])]


def interaction_share(H):
    coeffs = np.array([[np.trace(np.kron(P, Q) @ H).real / 4 for Q in PAULI] for P in PAULI])
    local = np.sum(coeffs[1:, 0]**2) + np.sum(coeffs[0, 1:]**2)
    inter = np.sum(coeffs[1:, 1:]**2)
    return np.sqrt(inter / (local + inter))


def haar(gen, d=4):
    Z = (gen.normal(size=(d, d)) + 1j * gen.normal(size=(d, d))) / np.sqrt(2)
    Q, R = np.linalg.qr(Z)
    return Q * (np.diag(R) / np.abs(np.diag(R)))


def main(quick=False):
    gen = rng(45)
    HA = np.diag([0.0, 1.0])
    HB = np.diag([0.0, 1.7])
    V = np.kron(PAULI[1], PAULI[1])
    eps = 0.05
    H = np.kron(HA, np.eye(2)) + np.kron(np.eye(2), HB) + eps * V
    base = interaction_share(H)
    shares = []
    for _ in range(500 if quick else 5000):
        U = haar(gen)
        shares.append(interaction_share(U.conj().T @ H @ U))
    shares = np.array(shares)
    print(f"interaction share in the natural split: {base:.3f}")
    print(f"random re-splits: median {np.median(shares):.3f}, min {shares.min():.3f}, "
          f"fraction below 0.1: {np.mean(shares < 0.1):.4f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.hist(shares, bins=50)
    ax.axvline(base, color="r", label="natural split")
    ax.set(xlabel="interaction share", ylabel="count", title="Same Hamiltonian, different subsystem splits")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 08/05 -v`:

```text
interaction share in the natural split: 0.051
random re-splits: median 0.781, min 0.269, fraction below 0.1: 0.0000
```

![the quantum factorization problem (Tegmark 2015)](../figures/08_tegmark_decoherence/05_factorization_problem.png)

*Limits:* One 4-dimensional Hilbert space; the factorization problem is illustrated, not solved.

</details>
