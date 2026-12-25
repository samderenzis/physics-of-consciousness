"""Level 1 - why synchrony matters for a field theory: N versus sqrt(N).
Status: [Established] (labels as in the README's label table).

Adds the oscillating fields of N neurons. With random phases the summed
amplitude grows like sqrt(N); with aligned phases it grows like N. For
N = 1e6 that is a thousandfold difference, which is why CEMI ties conscious
content to synchronous firing rather than to firing rate.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(9)
    ns = np.unique(np.logspace(0, 4 if quick else 5, 20).astype(int))
    trials = 10 if quick else 30
    rand_amp = [np.sqrt(np.mean([abs(np.exp(1j * gen.uniform(0, 2 * np.pi, n)).sum())**2
                                 for _ in range(trials)])) for n in ns]   # RMS over trials
    sync_amp = ns.astype(float)
    for n, r in list(zip(ns, rand_amp))[::4]:
        print(f"N = {n:7d}: synchronous {n:9.0f}   random phases {r:9.1f}   sqrt(N) = {np.sqrt(n):8.1f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.loglog(ns, sync_amp, "o-", label="synchronous: ~N")
    ax.loglog(ns, rand_amp, "s", label="random phase: ~sqrt(N)")
    ax.loglog(ns, np.sqrt(ns), "k:", label="sqrt(N)")
    ax.set(xlabel="neurons N", ylabel="summed field amplitude", title="Synchrony and field strength")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
