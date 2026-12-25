"""Level 5 - Fisher's Posner-molecule proposal: how many trials to see it?
Status: [Speculative] (labels as in the README's label table).

Fisher (2015) proposed that phosphorus nuclear spins inside Ca9(PO4)6
"Posner molecules" stay coherent for very long times (his estimate: up to
hours), so that two Posners formed together and carried to different
neurons could produce correlated calcium release. Later calculations
(Player & Hore 2018) found the needed coherence much harder to sustain. The
toy treats the release correlation as r(t) = r0 exp(-t / T2), where t is
the delay between formation and release and r0 the correlation at
formation, and computes how many paired trials are needed to detect r at
3 sigma (n ~ 9 / r^2), for T2 from 1 ms to 1 hour. This is how the claim
can be tested; no such correlation has been reported.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(85)
    r0, delay = 0.3, 1.0                       # correlation at formation; 1 s transport delay
    T2s = np.logspace(-3, np.log10(3600), 40)
    r = r0 * np.exp(-delay / T2s)
    with np.errstate(divide="ignore", over="ignore"):
        n_needed = np.where(r > 1e-12, 9 / np.maximum(r, 1e-300)**2, np.inf)
    for T2 in [1e-3, 0.1, 1.0, 10.0, 3600.0]:
        rr = r0 * np.exp(-delay / T2)
        print(f"T2 = {T2:8.3f} s: correlation after 1 s = {rr:.2e}; trials for 3 sigma ~ "
              + (f"{9/rr**2:.1e}" if rr > 1e-100 else "never"))
    # check the 9/r^2 rule by simulation for one case
    rr = r0 * np.exp(-delay / 10.0)
    n = int(9 / rr**2)
    z = []
    for _ in range(200 if quick else 2000):
        a = gen.normal(size=n)
        b = rr * a + np.sqrt(1 - rr**2) * gen.normal(size=n)
        z.append(np.corrcoef(a, b)[0, 1] * np.sqrt(n))
    print(f"simulated with T2 = 10 s and n = {n}: mean z = {np.mean(z):.2f} (target 3)")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ok = np.isfinite(n_needed) & (n_needed < 1e30)
    ax.loglog(T2s[ok], n_needed[ok])
    ax.set(xlabel="nuclear-spin coherence time T2 (s)", ylabel="paired trials for 3 sigma",
           title="Testing Posner entanglement")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
