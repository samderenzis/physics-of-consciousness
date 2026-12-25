#!/usr/bin/env python3
"""Cross-check the toy Phi of toys/_phi.py against PyPhi (Open check 2).

  pip install pyphi        # PyPI release 1.2.0 implements IIT 3.0, not IIT 4.0
  python tools/pyphi_crosscheck.py [--max-nodes 4]

For each small network used in sections 2 and 16 it prints the toy Phi
(_phi.phi, noise eps = 0.01) beside PyPhi's big Phi for the same noisy
network, averaged over all 2^n current states (IIT 3.0 Phi depends on the
state; the toy measure is already an average over states), and the maximum
over states. The two measures are different quantities, so the comparison is
about ordering and about which networks get zero, not about equal numbers.

PyPhi 1.2.0 imports names that Python 3.10 moved to collections.abc; the shim
below restores them so the release runs on current Python.
"""
import argparse
import collections
import collections.abc
import os
import sys
import time

for _n in ("Iterable", "Mapping", "MutableMapping", "Sequence", "Callable", "Hashable", "Set"):
    if not hasattr(collections, _n):
        setattr(collections, _n, getattr(collections.abc, _n))
os.environ.setdefault("PYPHI_WELCOME_OFF", "yes")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "toys"))
import numpy as np  # noqa: E402
from _phi import copy_of, majority_of, node_probs, phi, xor_of  # noqa: E402

EPS = 0.01


def networks(max_nodes):
    nets = {
        "2: isolated self-loops": [copy_of(0), copy_of(1)],
        "2: feed-forward": [copy_of(0), copy_of(0)],
        "2: swap": [copy_of(1), copy_of(0)],
        "2: XOR pair": [copy_of(1), xor_of(0, 1)],
    }
    for n in (3, 4):
        if n > max_nodes:
            continue
        nets[f"{n}: feed-forward chain"] = [copy_of(0)] + [copy_of(i - 1) for i in range(1, n)]
        nets[f"{n}: copy ring"] = [copy_of((i - 1) % n) for i in range(n)]
        nets[f"{n}: XOR ring"] = [xor_of((i - 1) % n, (i + 1) % n) for i in range(n)]
        nets[f"{n}: all-to-all majority"] = [majority_of(*range(n)) for _ in range(n)]
    if max_nodes >= 4:
        nets["4: recurrent majority (16.5)"] = [majority_of(1, 2, 3), majority_of(0, 2, 3),
                                                majority_of(0, 1, 3), majority_of(0, 1, 2)]
        nets["4: parity scrambler (16.5)"] = [xor_of(1, 2, 3), xor_of(0, 2, 3), xor_of(0, 1, 3), xor_of(0, 1, 2)]
    return nets


def connectivity(gates, n):
    """cm[i, j] = 1 if node j's gate depends on node i."""
    states = np.arange(2**n)
    bits = (states[:, None] >> np.arange(n)) & 1
    cm = np.zeros((n, n), int)
    for j, g in enumerate(gates):
        out = np.array([g(b) for b in bits])
        for i in range(n):
            flipped = bits.copy(); flipped[:, i] ^= 1
            if np.any(out != np.array([g(b) for b in flipped])):
                cm[i, j] = 1
    return cm


def pyphi_phi(gates, n):
    import pyphi
    pyphi.config.PROGRESS_BARS = False
    pyphi.config.PARALLEL_CUT_EVALUATION = False
    pyphi.config.PARALLEL_CONCEPT_EVALUATION = False
    pyphi.config.PARALLEL_COMPLEX_EVALUATION = False
    pyphi.config.CACHE_REPERTOIRES = True
    tpm = node_probs(gates, n, EPS)            # state-by-node, little-endian, as PyPhi expects
    net = pyphi.Network(tpm, cm=connectivity(gates, n))
    vals = []
    for s in range(2**n):
        state = tuple(int(x) for x in (s >> np.arange(n)) & 1)
        vals.append(pyphi.compute.phi(pyphi.Subsystem(net, state, range(n))))
    return float(np.mean(vals)), float(np.max(vals))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--max-nodes", type=int, default=4)
    args = ap.parse_args()
    print(f"{'network':34s} {'toy Phi':>8s} {'PyPhi mean':>11s} {'PyPhi max':>10s} {'time':>6s}")
    for name, gates in networks(args.max_nodes).items():
        n = len(gates)
        t0 = time.time()
        toy = phi(gates, eps=EPS)[0]
        mean, mx = pyphi_phi(gates, n)
        print(f"{name:34s} {toy:8.3f} {mean:11.3f} {mx:10.3f} {time.time() - t0:5.1f}s", flush=True)


if __name__ == "__main__":
    main()
