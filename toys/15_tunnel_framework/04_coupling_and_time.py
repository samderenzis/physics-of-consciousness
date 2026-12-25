"""Level 4 - opening the throat as brain coupling fails, and subjective time.
Status: [Proposed here] (labels as in the README's label table).

PROPOSED FRAMEWORK, postulates P2, P3 and P6:
  * the brain couples experience to its local region with strength kappa;
  * below a critical kappa_c the throat opens, with radius
        b(kappa) = b0 sqrt( max(0, 1 - kappa / kappa_c) )
    (the generic form near a continuous transition);
  * subjective time runs at rate 1 / N(rho) relative to clock time, with
        N(rho) = R^2 / (R^2 + l^2),  R^2 = rho^2 + b^2,
    so time stretches near the throat (reports of "timelessness").
kappa(t) is taken from the oxygen curve of toy 14/05 (kappa = oxygen
fraction), so the onset is tied to physiology. The toy prints onset time,
throat size and clock versus subjective duration of the passage. The
parameters b0, kappa_c and l are free and must be fitted; the shapes are
the prediction.

It also prices what the opening throat does to the looming cap of toy 15.3,
which is a correction of 25 December 2026. That cap, v / b, was derived with
the throat radius held fixed. Here b is growing while the viewpoint approaches,
so the angular radius alpha = atan2(b, -rho) has a second term,

    d alpha / dt = (b rho_dot - rho b_dot) / (rho^2 + b^2),

and the b_dot part is missing from the frozen result. The peak rate over an
approach is then set by the radius at the moment of passage rather than by b0,
and since b has not finished growing it can exceed v / b0 severalfold. The cap
is still a cap, but it is a cap at v / b(passage), which the framework does not
choose freely: it follows from kappa(t). The toy prints the ratio.

Two further conflicts belong with it and are recorded rather than resolved.
The units note calls v a speed in throat radii per second of EXPERIENCED time,
while this toy advances rho with CLOCK time; the two differ by the same factor
1/N that the section reports as time stretch, and running the passage the other
way changes the clock duration by about a fifth. And the square-root opening is
called the generic form near a continuous transition, which is mean-field
behaviour and not universal.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def main(quick=False):
    b0, kappa_c, ell, v = 1.0, 0.6, 1.0, 0.5
    dt = 0.01 if quick else 0.002
    t = np.arange(0, 40, dt)
    kappa = np.exp(-t / 7.0)
    b = b0 * np.sqrt(np.clip(1 - kappa / kappa_c, 0, None))
    onset = t[np.argmax(b > 0)]
    print(f"throat opens when kappa < {kappa_c}: at t = {onset:.1f} s after arrest; b reaches "
          f"{b[np.argmin(abs(t - 10))]:.2f} by 10 s and {b[-1]:.2f} by 40 s")
    rho = np.where(t >= onset, -5 + v * (t - onset), -5)
    R2 = rho**2 + b**2
    N = np.where(t >= onset, R2 / (R2 + ell**2), 1.0)
    subj = np.cumsum(dt / N)
    passage = (t >= onset) & (rho <= 5)
    clock = passage.sum() * dt
    subjective = np.sum(dt / N[passage])
    print(f"passage from rho = -5 to +5: clock time {clock:.1f} s, subjective time {subjective:.1f} s "
          f"(x{subjective/clock:.1f})")
    print(f"peak time stretch at the throat: x{1 / N[passage].min():.1f}")

    alpha = np.arctan2(b, np.maximum(-rho, 0.0))
    rate = np.gradient(alpha, t)
    approach = (t > onset + 1e-9) & (rho < 0)
    settled = approach & (t > onset + 0.5)
    b_pass = b[np.argmin(np.abs(rho))]
    rho_dot = np.gradient(rho, t)
    b_dot = np.gradient(b, t)
    check = (b * rho_dot - rho * b_dot) / (rho ** 2 + b ** 2)
    worst = float(np.abs(check[settled] - rate[settled]).max())
    assert worst < 1e-3, worst

    print("looming, with the throat opening as P3 says it does:")
    print("  the frozen calculation of toy 15.3 gives d alpha / dt = v b / (rho^2 + b^2),")
    print(f"  capped at v / b. Here b is growing too, so the rate is")
    print("    (b rho_dot - rho b_dot) / (rho^2 + b^2),")
    print(f"  which matches the numerical derivative to {worst:.1e} rad/s once the opening")
    print("  transient is past.")
    print("  AT THE OPENING THERE IS NO CAP AT ALL. P3 opens the throat as")
    print("  b = b0 sqrt(1 - kappa/kappa_c), so at the moment it opens b_dot diverges like")
    print("  1/sqrt(t - t_onset), and with rho still far away the rate goes with it. The")
    print("  peak measured over the whole approach is therefore set by the time step and")
    print("  not by the physics, and no figure for it is printed here for that reason:")
    print("  halving the step raises it every time, which is what a divergence looks like")
    print("  on a grid. What the framework predicts at onset is a flash, not a cap.")
    print(f"  After the first half second the rate is capped, and the cap is v / b at")
    print(f"  passage ({np.degrees(v / b_pass):.1f} deg/s here), not v / b0 "
          f"({np.degrees(v / b0):.1f} deg/s): the ratio is "
          f"{rate[settled].max() / (v / b_pass):.2f}.")
    print("  Both halves are corrections of 25 December 2026. Toy 15.3's cap was derived")
    print("  with b held fixed and the section quoted it as a prediction of the coupled")
    print("  model, which it is not.")

    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    ax[0].plot(t, kappa, label="coupling kappa")
    ax[0].plot(t, b, label="throat radius b")
    ax[0].axhline(kappa_c, color="k", ls=":", lw=0.8)
    ax[0].set(xlabel="time after arrest (s)", title="Throat opens below kappa_c")
    ax[0].legend()
    ax[1].plot(t, subj, label="subjective time")
    ax[1].plot(t, t, "k:", label="clock time")
    ax[1].set(xlabel="clock time (s)", ylabel="subjective time (s)", title="Time stretches near the throat")
    ax[1].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
