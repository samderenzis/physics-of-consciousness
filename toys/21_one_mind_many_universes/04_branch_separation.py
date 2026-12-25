"""Level 4 - how separate are two Everett branches during one moment of experience?
Status: [Established] (labels as in the README's label table).

For one experience to integrate contents from two branches, the branches must
still be able to interfere: their overlap |<E1|E2>| must not have decayed.
Decoherence makes the overlap fall as exp(-t / tau_dec). With Tegmark's
estimates for brain states (section 8), tau_dec = 1e-20 to 1e-13 s, and with
a 25 ms moment (section 1) or a 0.3 s access time (section 5), the toy prints
log10 of the overlap left. The numbers say that branches are separate long
before any neural process could combine them, so a single stream spanning
branches could not be built from physical integration; it would have to come
from the source itself, the reading section 21 calls "one source, separate
streams" or "one stream received whole", and only the first is consistent
with linear quantum mechanics (Polchinski 1991: a nonlinearity that let
branches talk would also allow faster-than-light signalling).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

TAUS = {"1e-20 s (ions)": 1e-20, "1e-13 s (microtubule, Tegmark)": 1e-13,
        "1e-4 s (Hagan et al. upper)": 1e-4}
MOMENTS = {"one gamma moment, 25 ms": 0.025, "conscious access, 0.3 s": 0.3}


def main(quick=False):
    print(f"{'decoherence time':32s} " + " ".join(f"{m:>28s}" for m in MOMENTS))
    for name, tau in TAUS.items():
        vals = [-(t / tau) / np.log(10) for t in MOMENTS.values()]
        print(f"{name:32s} " + " ".join(f"{'log10 overlap = ' + format(v, '.3g'):>28s}" for v in vals))
    fig, ax = plt.subplots(figsize=(6.5, 4))
    t = np.logspace(-22, 0, 400)
    for name, tau in TAUS.items():
        ax.loglog(t, np.clip(t / tau / np.log(10), 1e-6, None), label=name)
    for name, tm in MOMENTS.items():
        ax.axvline(tm, color="k", lw=0.6, ls="--")
    ax.axhline(1, color="grey", lw=0.6)
    ax.set(xlabel="time (s)", ylabel="-log10 (branch overlap)",
           title="Branches separate long before a moment ends")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
