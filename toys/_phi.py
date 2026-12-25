"""A small, transparent integrated-information measure used by the IIT and panpsychism toys.

This is NOT the full IIT 4.0 calculus (use the PyPhi package for that). It keeps
the two ideas that matter for intuition:
  * information: how much the system's next state depends on its current state;
  * integration: how much of that is lost when you cut the causal links
    from one part to another, using the cut that loses the least (the
    "minimum information partition").

Definitions
-----------
Each binary node i turns on with probability p_i(s) = eps + (1 - 2 eps) g_i(s),
where g_i is a logic gate of the current state s and eps is noise.
A directed cut A -> B replaces, for every node in B, its dependence on A by
an average over all states of A (A's signal to B becomes noise).
    phi(cut)  = mean over states s of  sum_i KL( Bern(p_i(s)) || Bern(p_i^cut(s)) )   [bits]
    MIP       = the directed cut minimising phi(cut) / min(|A|, |B|)
                (normalised as in Balduzzi & Tononi 2008, so tiny one-node cuts
                are not chosen just because they are small; exact ties are
                broken in favour of the most balanced cut)
    Phi       = phi(MIP)
A purely feed-forward system always has a cut with nothing to sever (the
backward direction), so Phi = 0, matching IIT's claim about feed-forward nets.
"""
import itertools

import numpy as np


def node_probs(gates, n, eps=0.01):
    """P[s, i] = probability node i is ON next, for every current state s."""
    states = np.arange(2**n)
    bits = (states[:, None] >> np.arange(n)) & 1
    P = np.empty((2**n, n))
    for i, g in enumerate(gates):
        P[:, i] = [g(b) for b in bits]
    return eps + (1 - 2 * eps) * P


def _kl_bern(p, q):
    return p * np.log2(p / q) + (1 - p) * np.log2((1 - p) / (1 - q))


def cut_probs(P, n, A, B):
    """Probabilities after severing every A -> B link.

    The averaging below marginalises over every bit outside B, so A has to be
    the whole of the rest of the system. A subsystem is handled by cutting the
    nodes outside it first and then passing them along with A, which is what
    `phi` and `phi_subsystem` do. The assertion keeps a partial A from being
    read as a cut it is not: that argument went unused until Dec 2026, so an
    `A` that named only part of the rest would have been silently ignored.
    """
    assert len(set(A) & set(B)) == 0, "A and B must not overlap"
    assert set(A) | set(B) == set(range(n)), (
        "A must be every node outside B, since the averaging marginalises over all of them")
    states = np.arange(2**n)
    mask_b = sum(1 << j for j in B)
    keys = states & mask_b          # nodes in B keep only B's own bits
    Q = P.copy()
    for i in B:
        sums = np.bincount(keys, weights=P[:, i], minlength=2**n)
        cnts = np.bincount(keys, minlength=2**n)
        Q[:, i] = sums[keys] / cnts[keys]
    return Q


def phi(gates, n=None, eps=0.01, nodes=None):
    """Return (Phi, best_cut) for the subsystem `nodes` (default: all nodes)."""
    n = len(gates) if n is None else n
    P = node_probs(gates, n, eps)
    nodes = list(range(n)) if nodes is None else list(nodes)
    outside = [x for x in range(n) if x not in nodes]
    if outside:                      # treat the rest of the system as random input
        P = cut_probs(P, n, outside, nodes)
    if len(nodes) < 2:
        return 0.0, None
    best, best_cut, best_val, best_bal = np.inf, None, 0.0, 0
    for r in range(1, len(nodes)):
        for A in itertools.combinations(nodes, r):
            B = tuple(x for x in nodes if x not in A)
            Q = cut_probs(P, n, tuple(A) + tuple(outside), B)
            val = _kl_bern(P[:, list(B)], Q[:, list(B)]).sum(axis=1).mean()
            score = val / min(len(A), len(B))
            balance = min(len(A), len(B))
            if score < best - 1e-9 or (abs(score - best) <= 1e-9 and balance > best_bal):
                best, best_val, best_cut, best_bal = score, val, (A, B), balance
    return max(0.0, float(best_val)), best_cut


def phi_subsystem(gates, subset, eps=0.01):
    """Phi of a subset, treating the other nodes as background noise.

    Nodes outside `subset` are cut from the subset in both directions, so the
    subset is evaluated as if the rest of the system were random input.
    """
    n = len(gates)
    outside = [x for x in range(n) if x not in subset]
    P = node_probs(gates, n, eps)
    if outside:
        P = cut_probs(P, n, outside, list(subset))
    sub = list(subset)
    if len(sub) < 2:
        return 0.0
    best, best_val, best_bal = np.inf, 0.0, 0
    for r in range(1, len(sub)):
        for A in itertools.combinations(sub, r):
            B = tuple(x for x in sub if x not in A)
            Q = cut_probs(P, n, tuple(A) + tuple(outside), B)
            val = _kl_bern(P[:, list(B)], Q[:, list(B)]).sum(axis=1).mean()
            score = val / min(len(A), len(B))
            balance = min(len(A), len(B))
            if score < best - 1e-9 or (abs(score - best) <= 1e-9 and balance > best_bal):
                best, best_val, best_bal = score, val, balance
    return max(0.0, float(best_val))


# --- a few standard gates -------------------------------------------------
def copy_of(j):
    return lambda b: b[j]


def xor_of(*js):
    return lambda b: int(sum(b[j] for j in js) % 2)


def and_of(*js):
    return lambda b: int(all(b[j] for j in js))


def or_of(*js):
    return lambda b: int(any(b[j] for j in js))


def majority_of(*js):
    return lambda b: int(sum(b[j] for j in js) * 2 > len(js))


def constant(v):
    return lambda b: v
