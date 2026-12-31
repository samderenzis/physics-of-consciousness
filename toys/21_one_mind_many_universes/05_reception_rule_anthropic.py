"""Level 5 - does the reception rule change what a multiverse predicts?
Status: [Proposed here] (labels as in the README's label table).

Weinberg used observer selection to set an upper limit on the cosmological constant
(section 19). This toy repeats the logic with a simple model and asks what
changes if one consciousness is received by universes under different rules.

Model (illustrative, all parameters placeholders): Lambda, in units of the
observed value, is uniform on [0, Lambda_max] across universes. The fraction
of matter that collapses into galaxies before Lambda stops growth is
f = erfc(nu / sqrt 2) with nu = nu1 * Lambda^(1/3), and nu1 is set so that
observer-weighted selection gives P(Lambda <= observed) = 0.10, in the range
Martel, Shapiro and Weinberg (1998) found. Rules:

  A  reception in proportion to the number of receivers (observers): the
     usual anthropic weighting;
  B  one reception per universe that has at least one receiver, whatever
     their number (taking "one consciousness per universe" literally);
  C  reception in proportion to the square root of the number of receivers.

Rule B spreads the weight over universes with very few galaxies, so a value
as small as ours becomes improbable. The reception rule is therefore not
idle: in principle it changes a prediction that has been checked.
"""
import os
import sys
from math import erfc, sqrt

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

N_TOTAL = 1e20       # receivers in a universe like ours if every galaxy formed (placeholder)
LMAX = 1e4


def frac(L, nu1):
    return np.array([erfc(nu1 * l ** (1 / 3) / sqrt(2)) for l in np.atleast_1d(L)])


def p_small(weights, L, obs=1.0):
    w = weights / np.trapezoid(weights, L)
    m = L <= obs
    return float(np.trapezoid(w[m], L[m]))


def calibrate(L):
    lo, hi = 0.01, 5.0
    for _ in range(60):
        mid = 0.5 * (lo + hi)
        if p_small(frac(L, mid), L) < 0.10:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def main(quick=False):
    L = np.concatenate([np.linspace(0, 10, 4001 if not quick else 801)[:-1],
                        np.logspace(1, np.log10(LMAX), 4000 if not quick else 800)])
    nu1 = calibrate(L)
    f = frac(L, nu1)
    rules = {"A  per receiver (anthropic)": f,
             "B  once per universe with a receiver": (f * N_TOTAL >= 1).astype(float),
             "C  square root of receivers": np.sqrt(f)}
    print(f"calibrated nu1 = {nu1:.3f} (placeholder model)")
    for name, w in rules.items():
        print(f"{name:40s} P(Lambda <= observed) = {p_small(w, L):.2e}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for name, w in rules.items():
        ax.semilogx(L[1:], np.cumsum(w[1:] * np.diff(L)) / np.sum(w[1:] * np.diff(L)), label=name)
    ax.axvline(1, color="k", lw=0.6, ls="--")
    ax.set(xlabel="Lambda / observed value", ylabel="cumulative probability",
           title="The reception rule shifts the predicted constant")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
