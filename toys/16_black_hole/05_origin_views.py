"""Level 5 - one fall, four families of origin view: what each says happens and when.
Status: [Proposed here] (labels as in the README's label table).

MIXED STATUS. The clocks are established physics; the mapping from each
origin view to an outcome is the analysis of this section (labelled
"proposed here" where it goes beyond the theories' own statements).
For a mind falling from rest far away into black holes from 10 to 1e11 Msun:
  * brain-based views (GNW, FEP, functionalism): experience lasts while the
    brain works. Smooth horizon: until the injurious tidal stage, 52 ms
    before the singularity (toy 02). Firewall (AMPS, old black hole):
    ends at the horizon.
  * information (all unitary views): Hawking temperature
        T = hbar c^3 / (8 pi G M k_B),
    evaporation t_ev = 8895 G^2 M^3 / (hbar c^4), Page's greybody result for
    photon and graviton emission (Page 1976, 2013), about 0.55 of the bare
    blackbody estimate 5120 pi G^2 M^3 / (hbar c^4); Page time
    0.5381 t_ev (entanglement-entropy turnover, Page 2013); scrambling time
        t* = (beta / 2 pi) ln S = 2 (r_s / c) ln S,   S = 4 pi G M^2 / (hbar c).
  * field views (CEMI): outside, the brain's field pattern decays by
    Price's law, multipole l falling like t^-(2l+3); the dipole drops by
    1e12 within about 250 r_s / c. Only total charge survives (no hair).
  * IIT: computed here for three 4-node networks: a recurrent majority net
    (a stand-in for a brain), a scrambler (each node the parity of the
    other three, as fast-mixing as possible) and a frozen copier. IIT
    gives the scrambler high Phi, so IIT cannot rule out that a horizon's
    dynamics are integrated; whether they are is an open question.
  * Bekenstein bound on the information in a brain (1.4 kg, radius 0.1 m):
        I <= 2 pi R E / (hbar c ln 2).
The toy prints a ledger for four black holes and plots experience time.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, G, HBAR, np, plt, savefig  # noqa: E402
from _phi import copy_of, majority_of, phi, xor_of  # noqa: E402

M_SUN = 1.98847e30
YEAR = 3.156e7
HOLES = {"10 Msun": 10, "Sgr A*": 4.3e6, "M87*": 6.5e9, "TON 618": 4e10}
TAU_INJURY = 2 / 3 / np.sqrt(30 * 9.80665 / 1.8)           # 52 ms, as toy 02's optimal strain gives


def ledger(m):
    M = m * M_SUN
    rs = 2 * G * M / C**2
    tau_in = 2 / 3 * rs / C
    exp_smooth = max(0.0, tau_in - TAU_INJURY) if (30 * 9.80665 / 1.8) > 2 * G * M / rs**3 else 0.0
    S = 4 * np.pi * G * M**2 / (HBAR * C)
    t_ev = 8895 * G**2 * M**3 / (HBAR * C**4)          # Page 2013, photons + gravitons
    return dict(rs=rs, tau_in=tau_in, exp_smooth=exp_smooth, S_bits=S / np.log(2),
                t_page=0.5381 * t_ev, t_scr=2 * rs / C * np.log(S), t_price=rs / C * 1e12 ** (1 / 5))


def main(quick=False):
    brain_bits = 2 * np.pi * 0.1 * 1.4 * C**2 / (HBAR * C * np.log(2))
    print(f"Bekenstein bound for a brain: {brain_bits:.2g} bits (actual stored content is far less)")
    print(f"{'hole':8s} {'smooth: inside':>15s} {'firewall':>9s} {'S (bits)':>10s} {'Page time':>11s} "
          f"{'scramble':>10s} {'field gone':>11s}")
    for name, m in HOLES.items():
        L = ledger(m)
        print(f"{name:8s} {L['exp_smooth']:13.3g} s {0:7d} s {L['S_bits']:10.2g} {L['t_page'] / YEAR:8.2g} yr "
              f"{L['t_scr']:8.3g} s {L['t_price']:9.3g} s")
    print("smooth horizon: a stellar-mass hole kills before the horizon (0 s inside); supermassive ones")
    print("allow seconds to days of ordinary experience inside. The tides are first felt about")
    print("0.29 s from the end and stop the brain about 0.05 to 0.06 s from it (toy 16.2).")

    nets = {
        "brain-like (recurrent majority)": [majority_of(1, 2, 3), majority_of(0, 2, 3),
                                            majority_of(0, 1, 3), majority_of(0, 1, 2)],
        "scrambler (parity of others)": [xor_of(1, 2, 3), xor_of(0, 2, 3), xor_of(0, 1, 3), xor_of(0, 1, 2)],
        "frozen (each node copies itself)": [copy_of(0), copy_of(1), copy_of(2), copy_of(3)],
    }
    phis = {}
    for name, gates in nets.items():
        val, _ = phi(gates, 4)
        phis[name] = val
        print(f"IIT toy Phi, {name:34s} {val:.3f} bits")

    ms = np.logspace(0, 11, 80 if quick else 300)
    L = [ledger(m) for m in ms]
    fig, ax = plt.subplots(1, 3, figsize=(16.2, 4))
    ax[0].loglog(ms, [max(x["exp_smooth"], 1e-6) for x in L], label="brain-based, smooth horizon")
    ax[0].loglog(ms, [x["tau_in"] for x in L], "k:", lw=0.8, label="horizon to singularity")
    ax[0].axhline(0.3, color="gray", ls="--", lw=0.8, label="one moment of access (0.3 s)")
    ax[0].set(xlabel="black hole mass (Msun)", ylabel="experience inside horizon (s)",
              title="Firewall views: zero for an old hole", ylim=(1e-5, 1e7))
    ax[0].legend(fontsize=7)
    ax[1].loglog(ms, [x["t_scr"] for x in L], label="scrambling time")
    ax[1].loglog(ms, [x["t_price"] for x in L], label="field structure gone (Price)")
    ax[1].loglog(ms, [x["t_page"] for x in L], label="Page time")
    ax[1].set(xlabel="black hole mass (Msun)", ylabel="far-observer time (s)",
              title="When information is mixed, hidden and returned")

    short = {"brain-like (recurrent majority)": "brain-like\n(recurrent majority)",
             "scrambler (parity of others)": "scrambler\n(parity of others)",
             "frozen (each node copies itself)": "frozen\n(each copies itself)"}
    keys = list(phis)
    ax[2].bar([short[k] for k in keys], [phis[k] for k in keys],
              color=["tab:blue", "tab:red", "0.7"], width=0.55)
    for x, k in enumerate(keys):
        ax[2].text(x, phis[k] + 0.04, f"{phis[k]:.2f}", ha="center", fontsize=9)
    ax[2].set(ylabel="toy Phi (bits)", title="IIT cannot call a scrambling horizon unconscious")
    ax[2].margins(y=0.18)
    ax[2].tick_params(axis="x", labelsize=7)
    ax[1].legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
