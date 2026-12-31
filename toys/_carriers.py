"""Constants and formulas shared by the toys of sections 22 and 62.

Section 62 was split out of section 22 in version 1.11.0. The skin depth, the brain's
power budget and the conversion from power to field are used on both sides of the split,
so they live here once and cannot drift apart.
"""
from _common import np, C, KB  # noqa: E402

MU0 = 4e-7 * np.pi
SIGMA_CU = 5.8e7                # S/m
T_BODY = 310.0
P_BRAIN = 20.0                  # W, the whole brain's metabolic power
L_EARTH = 1.2742e7              # m, Earth's diameter
HBAR_EVS = 6.582119569e-16      # eV s, reduced Planck constant
PLANCK_EVS = 2.0 * np.pi * HBAR_EVS   # eV s, from the reduced constant above
G_NEWTON = 6.67430e-11          # m^3 kg^-1 s^-2
ETA0 = 376.730313412            # ohm, the impedance of free space
CORTEX_FIELD = 1.0              # mV/mm, measured gradient that changes spiking (section 4)
BANDS = {"alpha 10 Hz": 10.0, "gamma 40 Hz": 40.0, "radio 1 MHz": 1e6,
         "microwave 1 GHz": 1e9, "light 500 THz": 5e14}


def skin_depth(f, sigma=SIGMA_CU):
    """Depth at which a field of frequency f has fallen by e in a conductor."""
    return np.sqrt(2 / (2 * np.pi * f * MU0 * sigma))


def compton_range(mass_eV):
    """Range (m) of a force carried by a particle of this rest energy: hbar / (m c)."""
    if mass_eV <= 0.0:
        return np.inf
    return HBAR_EVS * C / mass_eV


def field_from_density(s):
    """Plane-wave electric field for a power density, in mV/mm (= V/m)."""
    return np.sqrt(2.0 * ETA0 * s)


def bit_cost():
    """Landauer's price of erasing one bit at body temperature, in joules."""
    return KB * T_BODY * np.log(2.0)
