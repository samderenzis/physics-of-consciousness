"""Level 3 - the one carrier that reaches every dimension: gravity, up and down.
Status: [Established] (labels as in the README's label table).

If only gravity can leave the brane (toy 23.2), any traffic between a brain
and a higher-dimensional bulk has to go through gravity. This toy sizes that
channel in both directions with ordinary physics.

Upward (brain to bulk). Brain activity moves mass: blood volume in an active
region changes by a few millilitres. Take dM = 1 g moving over L = 5 cm at
frequency f. The Newtonian field change at distance r is about G dM L / r^3,
compared with a superconducting gravimeter's noise floor. The power radiated
as gravitational waves is P ~ (G / 5 c^5) (dM L^2 w^3)^2, converted into bits
per second at the Landauer cost k_B T ln 2 and into bits per age of the
universe. Extra dimensions add KK channels only for modes lighter than hbar w,
and at brain frequencies there are none (toy 23.2), so the bulk adds nothing
to this coherent signal.

Downward (bulk to brain). Gravity couples to mass, not charge, so a signal
arriving through gravity acts on an ion as an acceleration. The toy compares
the electric force of a membrane field on a sodium ion with the force of the
Earth's whole gravity on it, for two fields: the full resting field across
the membrane (70 mV across 5 nm, 1.4e7 V/m) and a deliberately small one
(1 mV across 10 nm, 1e5 V/m). Gravity is ten to thirteen orders of magnitude
too weak to move what neurons use to signal, unless the bulk source is
enormous or very close.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, G, C, KB, QE, U  # noqa: E402

DM = 1e-3          # kg moved by activity
L = 0.05           # m
T_BODY = 310.0
GRAV_NOISE = 1e-11  # m/s^2 in about one second, superconducting gravimeter (order of magnitude)
AGE = 4.35e17      # s
M_NA = 22.99 * U
E_FIELDS = (("resting membrane, 70 mV across 5 nm", 0.070 / 5e-9),
            ("small field, 1 mV across 10 nm", 1e-3 / 10e-9))   # V/m


def near_field(r, dm=DM, l=L):
    return G * dm * l / r**3


def gw_power(f, dm=DM, l=L):
    w = 2 * np.pi * f
    return G / (5 * C**5) * (dm * l**2 * w**3) ** 2


def main(quick=False):
    bit_cost = KB * T_BODY * np.log(2)
    print("Upward: a brain's moving blood as a gravitational source (dM = 1 g over 5 cm)")
    for r in (0.1, 1.0, 10.0):
        print(f"  field change at {r:5.1f} m: {near_field(r):.2e} m/s^2 "
              f"({near_field(r) / GRAV_NOISE:.1e} of a gravimeter's noise)")
    for f in (0.1, 10.0, 40.0):
        P = gw_power(f)
        rate = P / bit_cost
        print(f"  radiated at {f:5.1f} Hz: {P:.2e} W = {rate:.1e} bits/s = {rate * AGE:.1e} bits per age of universe")
    print("\nDownward: gravity versus the membrane field on a sodium ion")
    f_g = M_NA * 9.81
    for name, field in E_FIELDS:
        f_e = QE * field
        r_needed = np.sqrt(G * 5.97e24 / (9.81 * f_e / f_g))
        print(f"  {name} ({field:.1e} V/m): electric force {f_e:.2e} N, Earth's gravity {f_g:.2e} N, "
              f"ratio {f_e / f_g:.1e}; an Earth mass would have to sit {r_needed:.1f} m from the ion to match it")

    fig, ax = plt.subplots(1, 2, figsize=(10, 3.6))
    rr = np.logspace(-2, 2, 200)
    ax[0].loglog(rr, near_field(rr), label="field change from activity")
    ax[0].axhline(GRAV_NOISE, color="tab:red", ls="--", label="gravimeter noise")
    ax[0].set(xlabel="distance (m)", ylabel="m/s^2", title="Up: the brain's gravitational signal")
    ax[0].legend(fontsize=7)
    ff = np.logspace(-1, 3, 200)
    ax[1].loglog(ff, gw_power(ff) / bit_cost * AGE)
    ax[1].axhline(1, color="k", lw=0.6, ls="--")
    ax[1].set(xlabel="frequency (Hz)", ylabel="bits per age of universe", title="Gravitational-wave channel")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
