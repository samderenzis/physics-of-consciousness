"""Level 2 - a timeless state seen from a reference: Page-Wootters conditioning.
Status: [Established] (labels as in the README's label table).

ESTABLISHED FORMALISM (Page & Wootters 1983), used for mechanism M1 of
section 18 (PROPOSED HERE as a model of located viewing).
A global state of clock C and system S that does not change at all,
    |Psi> = (1/sqrt N) sum_t |t>_C (x) U^t |psi_0>_S ,
contains the whole history at once. Conditioning on one clock reading,
    |psi(t)> = <t|_C |Psi> * sqrt(N),
recovers the ordinary state "at time t": time appears only relative to a
reference. Conditioning on a FUZZY reference (a spread of readings with
width sigma) instead gives a mixed state, a blur of moments.
The toy builds |Psi> for a precessing qubit with N clock readings, checks
that sharp conditioning reproduces Schrodinger evolution exactly, and
measures how the fidelity of the recovered state with the true state at
t0 falls as the reference gets vaguer. The analogue for viewing: a
timeless store yields a located, witness-like scene only when it is read
relative to a sharp reference (a place, a time, a viewpoint).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig  # noqa: E402


def main(quick=False):
    N = 64 if quick else 256
    w = 2 * np.pi / 32                               # precession per clock tick
    U = np.array([[np.exp(-1j * w / 2), 0], [0, np.exp(1j * w / 2)]])
    psi0 = np.array([1, 1]) / np.sqrt(2)
    hist = [psi0]
    for _ in range(N - 1):
        hist.append(U @ hist[-1])
    Psi = np.array(hist) / np.sqrt(N)               # amplitudes <t|Psi>, shape (N, 2)
    # 1) the global state is unchanged by one clock tick combined with one step of U
    inv = np.abs(np.vdot(Psi[1:], (U @ Psi[:-1].T).T)) / np.vdot(Psi[1:], Psi[1:]).real
    print(f"global state invariant under (clock tick x U): overlap {inv:.6f}")
    # 2) sharp conditioning reproduces evolution
    err = max(np.linalg.norm(Psi[t] * np.sqrt(N) - np.linalg.matrix_power(U, t) @ psi0) for t in range(0, N, 7))
    # This residual is floating-point roundoff and nothing else, so its value depends on
    # the machine's BLAS: 3.4e-15 here and 9.5e-16 on CI, which drifted the generated page
    # and failed the build on 25 December 2026. What the toy demonstrates is that sharp
    # conditioning reproduces the evolution to machine precision, so it asserts that and
    # prints the bound rather than a number no two machines agree on.
    assert err < 1e-12, f"sharp conditioning should reproduce evolution exactly; got {err:.1e}"
    print("sharp conditioning reproduces Schrodinger evolution: max error < 1e-12")
    # 3) fuzzy reference
    t0 = N // 2
    sigmas = np.array([0.0, 1, 2, 4, 8, 16, 32])
    fid = []
    for s in sigmas:
        wts = np.exp(-0.5 * ((np.arange(N) - t0) / max(s, 1e-9)) ** 2) if s > 0 else (np.arange(N) == t0) * 1.0
        wts /= wts.sum()
        rho = sum(p * np.outer(Psi[t], Psi[t].conj()) * N for t, p in enumerate(wts) if p > 1e-15)
        true = Psi[t0] * np.sqrt(N)
        fid.append(np.real(true.conj() @ rho @ true))
    for s, f in zip(sigmas, fid):
        print(f"reference width {s:4.0f} ticks (period 32): fidelity with the true moment {f:.3f}")
    print("a sharp reference gives one located moment; a vague one gives a blur that tends to 0.5, the")
    print("average over all moments: nothing perspectival survives without a reference.")
    fig, ax = plt.subplots(figsize=(6, 4))
    ax.plot(sigmas, fid, "o-")
    ax.axhline(0.5, color="k", ls=":", lw=0.8)
    ax.set(xlabel="reference width (clock ticks)", ylabel="fidelity with the true moment",
           title="Located view needs a sharp reference")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
