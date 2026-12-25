"""Level 5 - Wheeler-Feynman absorber theory and Cramer's transactions.
Status: [Speculative] (labels as in the README's label table).

Wheeler and Feynman (1945) let each charge emit half retarded and half
advanced radiation. In a perfectly absorbing universe the absorbers' response
supplies the missing half, and the identity
    (R + A)/2 + (R - A)/2 = R
recovers ordinary retarded radiation with no net signal into the past. The
toy builds R and A for a 1D wave on a spacetime grid and checks the
identity numerically (the algebra is trivial; the physics is the claim
that a perfect absorber responds with exactly (R - A)/2). Cramer's transactional interpretation (1986) reuses the
picture: an "offer" psi and a "confirmation" psi* meet, and transactions
form with probability |psi|^2; the toy samples transactions and checks they
reproduce the Born rule. Neither theory makes predictions that differ from
standard physics, which is why both are interpretations rather than rivals.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def pulse(u, w=0.3):
    return np.exp(-u**2 / (2 * w**2))


def main(quick=False):
    gen = rng(75)
    x = np.linspace(-10, 10, 401)
    t = np.linspace(-8, 8, 321)
    Xg, Tg = np.meshgrid(x, t)
    # source at x = 0 active around t = 0; retarded fills t > |x|, advanced t < -|x|
    R = np.where(Tg >= 0, pulse(Tg - np.abs(Xg)), 0.0)
    A = np.where(Tg <= 0, pulse(Tg + np.abs(Xg)), 0.0)
    emitted = 0.5 * (R + A)                 # time-symmetric source field
    absorber = 0.5 * (R - A)                # response of a perfect absorber
    total = emitted + absorber
    err = np.abs(total - R).max()
    before = np.abs(total[t < -1]).max()
    # Both are identities that hold exactly, so these numbers are floating-point roundoff
    # and nothing else, and roundoff differs between machines. Toy 18.2 drifted a built
    # page on CI for precisely that on 25 December 2026, so this states the bound it is
    # really demonstrating and asserts it, instead of printing a machine's own noise.
    assert err < 1e-12, f"the half-sum identity should hold exactly; got {err:.2e}"
    assert before < 1e-12, f"no field should precede the source; got {before:.2e}"
    print("max |(R+A)/2 + (R-A)/2 - R| on the grid < 1e-12; field before the source < 1e-12")
    # transactional sampling: offer amplitudes psi_k to 4 absorbers
    psi = np.array([0.6, 0.5j, 0.4, -0.48])
    psi /= np.linalg.norm(psi)
    strength = np.real(psi * np.conj(psi))        # offer x confirmation
    n = 2000 if quick else 50000
    picks = gen.choice(4, size=n, p=strength / strength.sum())
    freq = np.bincount(picks, minlength=4) / n
    for k in range(4):
        print(f"absorber {k}: |psi|^2 = {strength[k]:.3f}, transaction frequency = {freq[k]:.3f}")
    fig, ax = plt.subplots(1, 3, figsize=(13, 4), sharey=True)
    for a, F, ttl in zip(ax, [emitted, absorber, total], ["time-symmetric emission", "absorber response", "sum = retarded"]):
        a.imshow(F, extent=[x[0], x[-1], t[0], t[-1]], origin="lower", aspect="auto", cmap="RdBu_r", vmin=-1, vmax=1)
        a.set(xlabel="x", title=ttl)
    ax[0].set_ylabel("t")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
