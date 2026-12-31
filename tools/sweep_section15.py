"""Sensitivity sweeps for the placeholder parameters of section 15.

The toys of section 15 use b0 = 1, kappa_c = 0.6, l = 1 and v = 0.5 or 1 as
placeholders. This script varies each one over a wide range and checks which
predictions are shapes that hold for every value and which depend on the
value chosen:

  * onset time of the throat after arrest, as kappa_c varies;
  * peak looming rate of the light (deg/s), as v and b0 vary;
  * time stretch over the passage and at the throat, as l and b0 vary.

The coupling curve is the illustrative oxygen curve of toy 15.4,
kappa(t) = exp(-t / 7 s), and loss of consciousness is taken at 6.4 s as in
toy 14.5. Run from the repository root:

    python tools/sweep_section15.py          # prints a summary, writes the figure
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "toys"))
from _common import np, plt, FIG_DIR  # noqa: E402

TAU_O2 = 7.0      # s, oxygen decay of toy 15.4
T_LOC = 6.4       # s, loss of consciousness in toy 14.5


def passage(b0=1.0, kappa_c=0.6, ell=1.0, v=0.5, dt=0.002, tmax=80.0):
    """Toy 15.4 with free parameters: onset, clock and subjective passage time, peak stretch."""
    t = np.arange(0, tmax, dt)
    kappa = np.exp(-t / TAU_O2)
    b = b0 * np.sqrt(np.clip(1 - kappa / kappa_c, 0, None))
    if not (b > 0).any():
        return np.nan, np.nan, np.nan, np.nan
    onset = t[np.argmax(b > 0)]
    rho = np.where(t >= onset, -5 + v * (t - onset), -5)
    R2 = rho**2 + b**2
    N = np.where(t >= onset, R2 / (R2 + ell**2), 1.0)
    mask = (t >= onset) & (rho <= 5)
    clock = mask.sum() * dt
    subjective = np.sum(dt / N[mask])
    return onset, clock, subjective, 1 / N[mask].min()


def peak_looming_opening(b0, kappa_c=0.6, v=0.5, dt=0.002, tmax=80.0):
    """Peak looming when the throat opens as kappa falls, against the frozen cap v/b0.

    Added 25 December 2026. The frozen result below holds b fixed, which the
    framework does not: b grows while the viewpoint approaches, so the rate
    carries a second term and its peak is set by the radius at passage.
    """
    t = np.arange(0, tmax, dt)
    kappa = np.exp(-t / TAU_O2)
    b = b0 * np.sqrt(np.clip(1 - kappa / kappa_c, 0, None))
    if not (b > 0).any():
        return np.nan, np.nan
    onset = t[np.argmax(b > 0)]
    rho = np.where(t >= onset, -5 + v * (t - onset), -5)
    alpha = np.arctan2(b, np.maximum(-rho, 0.0))
    rate = np.gradient(alpha, t)
    # The opening itself diverges (b_dot goes as 1/sqrt(t - onset)), so a peak taken
    # over the whole approach is a property of the grid. Only the settled rate, after
    # the throat has opened, is a physical cap, and it is a cap at v / b(passage).
    settled = (t > onset + 0.5) & (rho < 0)
    if not settled.any():
        return np.nan, np.nan
    b_pass = b[np.argmin(np.abs(rho))]
    return rate[settled].max() / (v / b0), rate[settled].max() / (v / b_pass)


def peak_looming(v, b):
    """Peak of d alpha / dt over an approach at speed v to a throat of radius b (toy 15.3), deg/s."""
    rho = np.linspace(-50 * b, 0, 20001)
    alpha = np.arcsin(b / np.sqrt(rho**2 + b**2))
    rate = np.gradient(alpha, rho) * v
    return np.degrees(rate.max())


def main():
    kc = np.linspace(0.2, 0.95, 16)
    onset = np.array([passage(kappa_c=k)[0] for k in kc])
    kc_loc = np.exp(-T_LOC / TAU_O2)
    print("1. Onset of the throat after arrest, as kappa_c varies (b0 = l = 1, v = 0.5)")
    for k, o in zip(kc[::3], onset[::3]):
        print(f"   kappa_c = {k:.2f}: onset {o:4.1f} s ({'before' if o < T_LOC else 'after'} loss of consciousness)")
    print(f"   onset = {TAU_O2:.0f} s x ln(1/kappa_c); it comes before loss of consciousness only if kappa_c > {kc_loc:.2f}")

    vs = np.array([0.25, 0.5, 1.0, 2.0, 4.0])
    b0s = np.array([0.25, 0.5, 1.0, 2.0, 4.0])
    loom = np.array([[peak_looming(v, b) for b in b0s] for v in vs])
    ratio = loom / np.degrees(vs[:, None] / b0s[None, :])
    print("2. Peak looming rate, as v and b vary")
    print(f"   peak / (v / b) ranges {ratio.min():.4f} to {ratio.max():.4f} over v, b in 0.25..4: "
          "the cap v / b holds for every value; its size in deg/s scales as v / b")

    print("2b. The same, once the throat is allowed to open as P3 says it does")
    print("    At the moment of opening there is no cap: b = b0 sqrt(1 - kappa/kappa_c)")
    print("    makes b_dot diverge, so the rate does too, and any peak over the whole")
    print("    approach is set by the time step. These are the settled rates, measured")
    print("    after the first half second, which are the physical ones.")
    print("    b0     settled / (v / b0)   settled / (v / b at passage)")
    for b0 in b0s:
        frozen, at_pass = peak_looming_opening(b0)
        print(f"    {b0:5.2f}   {frozen:18.2f}   {at_pass:28.2f}")
    print("    so the quotable cap is v / b(passage) and not v / b0, and even that holds")
    print("    only after the opening: for b0 = 4 the throat is still growing during the")
    print("    approach and the settled rate runs above it (corrected 25 December 2026)")

    ells = np.array([0.25, 0.5, 1.0, 2.0, 4.0])
    stretch = np.array([[passage(b0=b, ell=e)[2] / passage(b0=b, ell=e)[1] for e in ells] for b in b0s])
    peak = np.array([[passage(b0=b, ell=e)[3] for e in ells] for b in b0s])
    print("3. Subjective / clock time over the passage, as b0 (rows) and l (columns) vary")
    print("   b0 \\ l   " + "  ".join(f"{e:5.2f}" for e in ells))
    for b, row in zip(b0s, stretch):
        print(f"   {b:5.2f}    " + "  ".join(f"{x:5.2f}" for x in row))
    print(f"   always above 1 (min {stretch.min():.2f}, max {stretch.max():.1f}); "
          f"peak stretch at the throat ranges x{peak.min():.1f} to x{peak.max():.0f}")

    fig, ax = plt.subplots(1, 3, figsize=(14, 4))
    ax[0].plot(kc, onset, "o-")
    ax[0].axhline(T_LOC, color="k", ls=":", lw=0.8, label="loss of consciousness (toy 14.5)")
    ax[0].axvline(0.6, color="grey", ls="--", lw=0.8, label="placeholder kappa_c = 0.6")
    ax[0].set(xlabel="kappa_c", ylabel="onset after arrest (s)", title="Onset depends on kappa_c")
    ax[0].legend(fontsize=8)
    for v, row in zip(vs, loom):
        ax[1].loglog(b0s, row, "o-", label=f"v = {v}")
    ax[1].set(xlabel="throat radius b", ylabel="peak looming rate (deg/s)", title="With the throat held fixed, looming is capped at v / b")
    ax[1].legend(fontsize=8)
    im = ax[2].imshow(stretch, origin="lower", cmap="viridis",
                      extent=[-0.5, len(ells) - 0.5, -0.5, len(b0s) - 0.5])
    ax[2].set_xticks(range(len(ells)), [f"{e:g}" for e in ells])
    ax[2].set_yticks(range(len(b0s)), [f"{b:g}" for b in b0s])
    ax[2].set(xlabel="l", ylabel="b0", title="Subjective / clock time (always > 1)")
    fig.colorbar(im, ax=ax[2])
    fig.text(0.01, 0.01, "limits: placeholder oxygen curve; parameters not fitted to any data", fontsize=8)
    fig.tight_layout(rect=(0, 0.04, 1, 1))
    out = os.path.join(FIG_DIR, "15_tunnel_framework", "sensitivity_sweeps.png")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    fig.savefig(out, dpi=110)
    print(f"figure: {os.path.relpath(out, ROOT)}")


if __name__ == "__main__":
    main()
