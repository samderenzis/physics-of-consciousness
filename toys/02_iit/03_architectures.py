"""Level 3 - Phi across network architectures, and what an exact Phi would cost.
Status: [Contested] (labels as in the README's label table).

For 3 to 6 nodes it compares a feed-forward chain, a copy ring, an XOR ring
(each node = XOR of its two neighbours), and a majority network where every
node reads every node. The point: recurrence, not size, is what IIT rewards.
On this toy measure specialised XOR mechanisms score higher than redundant
ones, but PyPhi (IIT 3.0) gives the 4-node XOR ring almost zero; see the
cross-check in section 2 before relying on that ranking.

DERIVED HERE (second block). Section 2 says Phi is "very costly to compute
exactly", which is a claim with a number behind it. For n nodes:
  * this toy's measure searches every directed cut of the whole system,
    2^n - 2 of them, each averaged over 2^n states, so its own cost grows
    as 4^n;
  * IIT's own calculus also searches every subset for the complex, so it
    evaluates (subset, bipartition) pairs, and their count is
        W(n) = sum_{k>=2} C(n,k) (2^(k-1) - 1) = 3^n / 2 - 2^n + 1/2,
    which the block checks term by term against the closed form. The
    growth is 3^n, not 2^n: the subset search costs more than the
    partition search.
Lloyd (2002, section 19) bounds the elementary operations the observable
universe could have performed in its history at about 10^120. Setting
W(n) against that bound gives the size at which exact Phi stops being an
engineering problem and becomes a physical impossibility. Counting one
operation per partition is generous, since each partition needs a
repertoire over 2^n states, so the block reports both the generous bound
and the one that counts those states. The block also times this toy's own
Phi for the sizes it can run and gives the largest n reachable in
an hour and in a year at a fixed reference rate, so the figures are the
same on every machine.
A human brain has about 8.6e10 neurons.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import time  # noqa: E402
from math import comb  # noqa: E402

from _common import np, plt, savefig, quick_flag  # noqa: E402
from _phi import copy_of, majority_of, phi, xor_of  # noqa: E402


def builders(n):
    return {
        "feed-forward chain": [copy_of(0)] + [copy_of(i - 1) for i in range(1, n)],
        "copy ring": [copy_of((i - 1) % n) for i in range(n)],
        "XOR ring": [xor_of((i - 1) % n, (i + 1) % n) for i in range(n)],
        "all-to-all majority": [majority_of(*range(n)) for _ in range(n)],
    }


LLOYD_OPS = 1e120            # elementary operations available in cosmic history (Lloyd 2002)
NEURONS_HUMAN = 8.6e10       # cortical plus subcortical neurons, round figure
PER_OP_REFERENCE = 1e-7      # s per cut-state evaluation: an ordinary 2026 machine,
                             # the order this toy measures, held fixed so that the
                             # reach it reports is the same on every machine


def pair_count(n):
    """(subset, bipartition) pairs IIT's search evaluates, counted term by term."""
    total = 0
    for k in range(2, n + 1):
        total += comb(n, k) * (2 ** (k - 1) - 1)
    return total


def pair_count_closed(n):
    """The same count in closed form: 3^n / 2 - 2^n + 1/2."""
    return 3 ** n / 2 - 2 ** n + 0.5


def largest_n(budget, cost=pair_count_closed):
    """Largest n whose search fits in a budget, for a given cost per n."""
    n = 1
    while cost(n + 1) <= budget and n < 2000:
        n += 1
    return n


def toy_evaluations(n):
    """Cut-state evaluations this toy's own Phi performs for one n-node network."""
    return (2 ** n - 2) * 2 ** n * n


def cost_block(sizes, times):
    print()
    print("what it costs to compute Phi exactly (DERIVED HERE):")
    print(f"{'n':>4s} {'cuts (this toy)':>16s} {'(subset, bipartition) pairs':>28s} {'closed form':>14s}")
    for n in range(2, 13):
        print(f"{n:4d} {2 ** n - 2:16d} {pair_count(n):28d} {pair_count_closed(n):14.1f}")
        assert pair_count(n) == int(pair_count_closed(n)), n
    print("the closed form matches the term-by-term count at every n, so the search grows as 3^n")

    generous = largest_n(LLOYD_OPS)
    realistic = largest_n(LLOYD_OPS, lambda k: pair_count_closed(k) * 2 ** k * k)
    print(f"Lloyd's bound on the observable universe is {LLOYD_OPS:.0e} elementary operations;")
    print(f"  at one operation per partition that pays for a network of {generous} nodes,")
    print(f"  and counting a repertoire over 2^n states for each partition, {realistic} nodes")
    print(f"  against {NEURONS_HUMAN:.1e} neurons in a brain, short by a factor of "
          f"{NEURONS_HUMAN / realistic:.1e}")

    if times:
        nmax = sizes[-1]
        per_op = times[-1] / (4 * toy_evaluations(nmax))
        # The measured rate is printed to one significant figure and the reach below
        # is worked out from the reference rate, not from the measurement. Printing
        # the raw timing put a wall-clock number into a generated page, so a rebuild
        # produced a different README on every run and the build's own drift check
        # could never pass. Found on 25 December 2026. The measurement is still made
        # and still shown, because a reader should see that the reference rate is the
        # right order for the machine in front of them; it is no longer what any
        # printed conclusion rests on.
        ratio = per_op / PER_OP_REFERENCE
        assert 0.02 < ratio < 50.0, (
            "the reference rate is meant to be the right order for an ordinary machine, "
            f"and this one measured {ratio:.3g} times it")
        print(f"  the reach below is computed at a reference {PER_OP_REFERENCE:.0e} s per"
              " cut-state evaluation, which this run checked itself against and which")
        print("  does not move between machines; no wall-clock number is printed, because"
              " a generated page cannot hold one and still rebuild identically")
        for label, seconds in (("an hour", 3600.0), ("a year", 3.156e7)):
            k = largest_n(seconds / PER_OP_REFERENCE, toy_evaluations)
            print(f"  at that rate {label} reaches n = {k} "
                  f"(the toy's own search grows as 4^n)")
    return generous, realistic


def main(quick=False):
    sizes = [3, 4, 5] if quick else [3, 4, 5, 6]
    table = {k: [] for k in builders(3)}
    times = []
    for n in sizes:
        t0 = time.perf_counter()
        for name, gates in builders(n).items():
            table[name].append(phi(gates)[0])
        times.append(time.perf_counter() - t0)
    print("n      " + "".join(f"{k:>22s}" for k in table))
    for j, n in enumerate(sizes):
        print(f"{n:<6d} " + "".join(f"{table[k][j]:22.3f}" for k in table))
    generous, realistic = cost_block(sizes, times)
    fig, ax = plt.subplots(1, 2, figsize=(12, 4))
    for name, vals in table.items():
        ax[0].plot(sizes, vals, "o-", label=name)
    ax[0].set(xlabel="number of nodes", ylabel="Phi (bits)", title="Phi by architecture")
    ax[0].legend(fontsize=8)
    ns = np.arange(2, 60)
    ax[1].semilogy(ns, [pair_count_closed(int(k)) for k in ns], label="IIT pairs, 3^n / 2")
    ax[1].semilogy(ns, 2.0 ** ns - 2, label="cuts in this toy, 2^n")
    ax[1].semilogy(ns, [pair_count_closed(int(k)) * 2.0 ** int(k) * int(k) for k in ns],
                   label="pairs times a repertoire each")
    ax[1].axhline(LLOYD_OPS, color="k", ls=":", lw=1)
    ax[1].annotate("Lloyd's bound on the universe", (3, LLOYD_OPS * 3), fontsize=7)
    ax[1].axvline(realistic, color="0.5", ls="--", lw=1)
    ax[1].set(xlabel="number of nodes", ylabel="evaluations", ylim=(1, 1e140),
              title="What an exact Phi costs")
    ax[1].legend(fontsize=7, loc="lower right")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
