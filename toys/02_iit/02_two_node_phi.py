"""Level 2 - Phi for the simplest systems: two nodes, wired four ways.
Status: [Contested] (labels as in the README's label table).

Compares (a) two isolated self-loops, (b) a one-way link A -> B
(feed-forward), (c) a swap A <-> B (each copies the other), (d) two XORs.
Only the systems where each part's future depends on the other part get
Phi > 0; the feed-forward system gets Phi = 0, as IIT requires.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import quick_flag  # noqa: E402
from _phi import copy_of, phi, xor_of  # noqa: E402

SYSTEMS = {
    "isolated self-loops (A->A, B->B)": [copy_of(0), copy_of(1)],
    "feed-forward (A->A, A->B)": [copy_of(0), copy_of(0)],
    "swap (A<-B, B<-A)": [copy_of(1), copy_of(0)],
    "XOR pair (A=B, B=A xor B)": [copy_of(1), xor_of(0, 1)],
}


def main(quick=False):
    for name, gates in SYSTEMS.items():
        value, cut = phi(gates)
        print(f"{name:34s} Phi = {value:6.3f} bits   weakest cut {cut[0]} -> {cut[1]}")


if __name__ == "__main__":
    main(quick=quick_flag())
