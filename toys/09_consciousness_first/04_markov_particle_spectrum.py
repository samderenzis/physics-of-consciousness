"""Level 4 - Hoffman & Prakash's formal "particles" from periodic agent dynamics.
Status: [Speculative] (labels as in the README's label table).

Hoffman & Prakash (2014) propose that a conscious agent whose kernel is
periodic with period d could be identified, formally, with a particle with
momentum p = h / d and energy E = h c / d. This toy shows only the
mathematical part: a Markov chain that cycles through d states (with a
small probability s of staying put) has eigenvalues lambda_k close to
exp(2 pi i k / d), so its slowest oscillation has "frequency" 1/d, and the
stay probability damps it, like a line width. Whether this maps onto real
particle physics is untested; the identification is the authors' conjecture.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def cycle(d, s):
    return s * np.eye(d) + (1 - s) * np.roll(np.eye(d), 1, axis=1)


def main(quick=False):
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    th = np.linspace(0, 2 * np.pi, 200)
    ax[0].plot(np.cos(th), np.sin(th), "k:", lw=0.8)
    for d in [3, 5, 8]:
        lam = np.linalg.eigvals(cycle(d, 0.1))
        ax[0].plot(lam.real, lam.imag, "o", label=f"d = {d}")
    ax[0].set(aspect="equal", title="Eigenvalues of periodic agent kernels (s = 0.1)")
    ax[0].legend()
    ds = np.arange(2, 13)
    freqs, damp = [], []
    for d in ds:
        lam = np.linalg.eigvals(cycle(d, 0.1))
        k = np.argmin(np.abs(np.angle(lam) - 2 * np.pi / d))
        freqs.append(np.angle(lam[k]) / (2 * np.pi))
        damp.append(-np.log(np.abs(lam[k])))
    for d, fr, dm in zip(ds, freqs, damp):
        print(f"period d = {d:2d}: slowest oscillation frequency {fr:.4f} (1/d = {1/d:.4f}), damping {dm:.4f}")
    ax[1].plot(1 / ds, freqs, "o-")
    ax[1].plot([0, 0.5], [0, 0.5], "k:", lw=0.8)
    ax[1].set(xlabel="1 / d", ylabel="frequency of slowest mode", title="'E ~ 1/d' is a property of the chain")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
