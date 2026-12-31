"""Level 1 - Tegmark's (2000) estimate, and how it answers to temperature.
Status: [Established] for the published figures, [Proposed here] for the comparisons drawn from them.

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
    print(f"  at the low end of that spread the slope is {slope_lo:.1f}, which is why this"
          f" section's falsifier asks a decoherence channel for 13 or more")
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
