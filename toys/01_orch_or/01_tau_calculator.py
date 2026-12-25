"""Level 1 - the Penrose collapse time tau = hbar / E_G, and its inverse.
Status: [Speculative] (labels as in the README's label table).

Shows that the bigger the gravitational self-energy E_G of the difference
between two superposed mass distributions, the sooner the superposition
self-collapses. Inverting the rule gives the E_G needed for a 25 ms
(40 Hz gamma) "conscious moment", the number Orch OR is built around.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import HBAR, QE, quick_flag  # noqa: E402


def tau(e_g):
    """Penrose objective-reduction time in seconds for E_G in joules."""
    return HBAR / e_g


def main(quick=False):
    print("E_G (J)        tau (s)")
    for e_g in [1e-40, 1e-35, 1e-33, 1e-30, 1e-25, 1e-20]:
        print(f"{e_g:9.1e}   {tau(e_g):10.3e}")
    for label, t in [("gamma 40 Hz", 0.025), ("alpha 10 Hz", 0.1), ("1 ms", 1e-3)]:
        e_g = HBAR / t
        print(f"For tau = {t*1e3:6.1f} ms ({label}): E_G = {e_g:.3e} J = {e_g/QE:.3e} eV")


if __name__ == "__main__":
    main(quick=quick_flag())
