"""Level 4 - energy flow through stars, galaxies, bodies and brains, against conscious level.
Status: [Established] (labels as in the README's label table).

ESTABLISHED THERMODYNAMICS (dissipative structures, Prigogine; free-energy
rate density, Chaisson 2001; dissipation-driven adaptation, England 2013,
arXiv:1209.1179). Ordered structures that persist far from equilibrium do
so by passing energy through. Chaisson's measure is
    Phi_m = (power through the system) / (its mass)   [erg s^-1 g^-1],
and England's bound for a driven system going from state I to state II,
    ln[ pi(I->II) / pi(II->I) ] <= beta * <Q> + Delta s_int,
says that how irreversibly a structure is made is limited by the heat it
sheds. This is a real shared mechanism: galaxies, stars, cells and brains
are all dissipative structures in the same thermodynamic sense.
The toy computes Phi_m from power and mass for a galaxy, the Sun, a
human body and a human brain (and quotes Chaisson's values for two
systems that need his own bookkeeping), and then asks whether conscious
level tracks dissipation in the one system where both can be measured:
the brain's glucose use across states (PET values: Maquet et al. 1990 for
sleep, Alkire et al. 1995 for propofol; the vegetative-state value follows
the 40 to 50 % of normal reviewed by Laureys et al. 2004, and the seizure
value is a rough guess with no source).

DERIVED HERE (third block). The same budget sets how far the brain runs
above the thermodynamic floor for handling information. Attwell &
Laughlin (2001) state that one extra action potential per cortical neuron
per second raises oxygen consumption by 145 mL O2 per 100 g of grey
matter per hour. Oxidising glucose yields about 478 kJ per mole of O2
(2870 kJ per mole of glucose over six moles of O2), so that rate fixes
the energy of one spike once a neuron density is assumed. Against it
stands Landauer's quantum, k_B T ln2 = 0.0185 eV at 37 C. The ratio is
the answer to a question the study keeps meeting: is the brain anywhere
near a thermodynamic limit on computation? It is not, by about ten orders
of magnitude, and the same ratio says thermal noise cannot flip a spike.
This weakens no argument that uses the bound as a floor (sections 13, 19
and 22 use it to say a record costs something, which stands); it rules
out claims that the brain is thermodynamically or quantum-limited.
The 145 mL figure is the whole cost of one more spike per second,
including the postsynaptic effects of glutamate, which are 34 % of the
grey-matter budget in the same paper. So this number is larger than the
figure usually quoted for the axonal spike alone, about 3e-11 J from
that paper's count of ATP molecules, by a factor of a few. Both are ten
orders of magnitude above the floor, which is all the argument needs.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import KB, np, plt, savefig  # noqa: E402

LSUN, MSUN = 3.828e26, 1.989e30
O2_PER_SPIKE_RATE = 145.0        # mL O2 / 100 g grey matter / h per 1 spike/neuron/s (Attwell & Laughlin 2001)
MOLAR_VOLUME = 22414.0           # mL per mol, ideal gas at STP
J_PER_MOL_O2 = 4.78e5            # J per mol O2 oxidising glucose
NEURONS_PER_G = (5.0e7, 1.0e8)   # rodent grey matter, assumed range
T_BODY = 310.0  # K, body temperature, the shared value
P_BRAIN = 20.0                   # W, as in the ladder above
W_PER_KG_TO_CGS = 1e4                                   # 1 W/kg = 1e7 erg/s / 1e3 g


def ladder():
    rows = [
        ("Milky Way (stellar light / stellar mass)", 2.5e10 * LSUN, 6e10 * MSUN, "computed"),
        ("Sun", LSUN, MSUN, "computed"),
        ("Earth's climate system", None, None, "Chaisson: about 75"),
        ("plants (photosynthesis)", None, None, "Chaisson: about 900"),
        ("human body at rest", 100.0, 70.0, "computed"),
        ("human brain", 20.0, 1.35, "computed"),
    ]
    quoted = {"Earth's climate system": 75.0, "plants (photosynthesis)": 900.0}
    out = []
    for name, P, m, how in rows:
        val = quoted[name] if P is None else P / m * W_PER_KG_TO_CGS
        out.append((name, val, how, P))
    return out


def energy_per_spike(neurons_per_g):
    """Joules per action potential, from the measured oxygen cost of one spike per second."""
    ml_per_g_per_s = O2_PER_SPIKE_RATE / 100.0 / 3600.0
    j_per_g_per_s = ml_per_g_per_s / MOLAR_VOLUME * J_PER_MOL_O2
    return j_per_g_per_s / neurons_per_g


def landauer(T=T_BODY):
    """Minimum energy to erase one bit."""
    return KB * T * np.log(2.0)


def floor_block():
    lo, hi = (energy_per_spike(n) for n in sorted(NEURONS_PER_G, reverse=True))
    eL = landauer()
    print()
    print("how far above the thermodynamic floor the brain runs (DERIVED HERE):")
    print(f"  one spike and its synaptic consequences cost {lo:.2e} to {hi:.2e} J "
          f"(for {NEURONS_PER_G[1]:.0e} down to {NEURONS_PER_G[0]:.0e} neurons per gram)")
    print(f"  erasing one bit costs k_B T ln2 = {eL:.2e} J = {eL / 1.602176634e-19:.4f} eV at 37 C")
    print(f"  so one spike is {lo / eL:.1e} to {hi / eL:.1e} times the cost of one bit erasure")
    print(f"  the brain's {P_BRAIN:.0f} W would pay for {P_BRAIN / eL:.1e} erasures per second at the floor, "
          f"against {P_BRAIN / hi:.1e} spikes per second at the measured cost")
    print(f"  and one spike is {lo / (KB * T_BODY):.1e} to {hi / (KB * T_BODY):.1e} times k_B T, so thermal noise cannot flip one")
    print("  the floor is real but nowhere near binding: a brain is not a thermodynamically limited computer,")
    print("  and nothing here changes the use of the bound as a floor in sections 13, 19 and 22")
    assert abs(energy_per_spike(2.0e8) / energy_per_spike(1.0e8) - 0.5) < 1e-12
    assert abs(landauer() / (KB * T_BODY) - np.log(2.0)) < 1e-12
    return lo, hi, eL


def main(quick=False):
    rows = ladder()
    print(f"{'system':42s} {'Phi_m (erg/s/g)':>16s}  {'total power (W)':>16s}  source")
    for name, val, how, P in rows:
        print(f"{name:42s} {val:16.3g}  {('%.3g' % P) if P else '':>16s}  {how}")
    sun = [r for r in rows if r[0] == "Sun"][0]
    brain = [r for r in rows if r[0] == "human brain"][0]
    print(f"per gram the brain sheds {brain[1] / sun[1]:.1e} times more than the Sun; in total the Sun sheds "
          f"{sun[3] / brain[3]:.1e} times more")
    states = [("awake", 1.00, 1), ("REM sleep (dreaming)", 1.04, 1), ("deep (N3) sleep", 0.56, 0),
              ("propofol anaesthesia", 0.45, 0), ("vegetative state", 0.50, 0),
              ("generalised seizure", 1.50, 0), ("brain death", 0.0, 0)]
    print("brain glucose use relative to awake (sleep and propofol from PET studies; vegetative state and seizure rough) and whether experience is reported:")
    for s, f, c in states:
        print(f"  {s:24s} {f:4.2f}  {'experience reported' if c else 'usually none reported'}")
    f = np.array([s[1] for s in states])
    c = np.array([s[2] for s in states])
    thr = np.linspace(0, 1.6, 161)
    acc = [max(np.mean((f >= t) == c), np.mean((f < t) == c)) for t in thr]
    print(f"best single metabolic threshold classifies {max(acc):.0%} of these states; the seizure is the")
    print("standing counterexample: more dissipation, no experience. Dissipation is needed, not sufficient.")
    lo, hi, eL = floor_block()
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    names = [r[0] for r in rows]
    ax[0].barh(range(len(rows)), [np.log10(r[1]) for r in rows])
    ax[0].set(yticks=range(len(rows)), yticklabels=names, xlabel="log10 Phi_m (erg/s/g)",
              title="Free-energy rate density")
    ax[1].scatter(f, c, s=60)
    for s, x, y in states:
        ax[1].annotate(s, (x, y), fontsize=7, rotation=30)
    ax[1].set(xlabel="glucose use relative to awake", yticks=[0, 1], yticklabels=["no", "yes"],
              title="Conscious level and dissipation")
    fig.tight_layout()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
