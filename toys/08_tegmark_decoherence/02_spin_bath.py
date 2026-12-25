"""Level 2 - how an environment eats coherence: a qubit in a spin bath.
Status: [Established] (labels as in the README's label table).

A central qubit couples to N environment spins through H = sum_k g_k sz (x) sz_k.
Starting from (|0> + |1>)/sqrt 2 and an unpolarised bath, the qubit's
coherence is exactly r(t) = prod_k cos(2 g_k t). For many spins this is
close to a Gaussian exp(-2 sum_k g_k^2 t^2): the more environment, the faster
the loss, and revivals become astronomically rare. This is the mechanism
behind every decoherence estimate for the brain.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(41)
    t = np.linspace(0, 20, 2000 if quick else 8000)
    fig, ax = plt.subplots(figsize=(7, 4))
    for N in [2, 10, 100]:
        g = gen.uniform(0.05, 0.15, size=N)
        r = np.prod(np.cos(2 * np.outer(t, g)), axis=1)
        gauss = np.exp(-2 * np.sum(g**2) * t**2)
        t_half = t[np.argmax(np.abs(r) < 0.5)]
        late = np.abs(r[t > 10]).max()
        print(f"N = {N:3d}: coherence halves at t = {t_half:5.2f}; largest |r| after t = 10: {late:.3f}")
        ax.plot(t, np.abs(r), label=f"N = {N}")
        ax.plot(t, gauss, "k:", lw=0.8)
    ax.set(xlabel="time (1/g units)", ylabel="|coherence|", title="Decoherence by a spin bath (dotted: Gaussian)")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
