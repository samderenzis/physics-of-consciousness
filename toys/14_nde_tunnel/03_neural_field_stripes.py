"""Level 3 - disinhibition makes the cortex form stripes on its own.
Status: [Contested] (labels as in the README's label table).

Pattern formation in a sheet of excitatory/inhibitory neurons (Ermentrout &
Cowan 1979) is captured by the Swift-Hohenberg equation, the standard
normal form near the instability,
    du/dt = r u - (q0^2 + Laplacian)^2 u - u^3,
where r measures how far excitation exceeds inhibition. For r < 0 noise
dies away; for r > 0 stripes with wavelength 2 pi / q0 grow. Hypoxia is
thought to silence inhibitory interneurons first, pushing r up. The toy
integrates the equation on a periodic cortical patch (spectral method),
reports the settled pattern amplitude (RMS) and wavelength versus r, against
the steady-state stripe value sqrt(2 r / 3), and maps the final pattern into
the visual field with the log-polar map. The equation has no preferred
direction, so whether the stripes are seen as rings, rays or spirals is left to
chance; with this seed they come out as rays, not as a tunnel. Near onset the pattern settles
slowly (relaxation time about 1/(2r)), so the run is long enough for r = 0.05
to settle; a value that has not settled is printed as transient.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def swift_hohenberg(r, gen, n=64, L=8 * np.pi, q0=1.0, steps=1500, dt=0.1):
    """Integrate to time steps * dt; return (u, RMS amplitude, wavelength, settled).

    The field is kept real at every step: otherwise round-off in the imaginary
    part grows at rate r with nothing to stop it. "settled" means the RMS
    amplitude changed by less than 0.5 % over the last fifth of the run.
    """
    k = 2 * np.pi * np.fft.fftfreq(n, d=L / n)
    KX, KY = np.meshgrid(k, k)
    K2 = KX**2 + KY**2
    lin = r - (q0**2 - K2)**2
    u = 0.01 * gen.normal(size=(n, n))
    check = int(0.8 * steps)
    amp_check = None
    for s in range(steps):
        uh = (np.fft.fft2(u) + dt * np.fft.fft2(-u**3)) / (1 - dt * lin)
        u = np.real(np.fft.ifft2(uh))
        if s == check:
            amp_check = np.sqrt(np.mean(u**2))
    amp = np.sqrt(np.mean(u**2))
    settled = amp_check is not None and abs(amp - amp_check) <= 0.005 * max(amp, 1e-12)
    P = np.abs(np.fft.fft2(u))**2
    P[0, 0] = 0
    i = np.unravel_index(np.argmax(P), P.shape)
    q = np.hypot(KX[i], KY[i])
    return u, amp, (2 * np.pi / q if q > 0 else np.inf), settled


def to_visual_field(u, n_out=300):
    n = u.shape[0]
    xs = np.linspace(-1, 1, n_out)
    X, Y = np.meshgrid(xs, xs)
    r = np.maximum(np.hypot(X, Y), 1e-3)
    cx = (np.log(r) - np.log(1e-3)) / (-np.log(1e-3)) * (n - 1)
    cy = (np.arctan2(Y, X) + np.pi) / (2 * np.pi) * (n - 1)
    img = u[cy.astype(int) % n, cx.astype(int) % n]
    img[np.hypot(X, Y) > 1] = np.nan
    return img


def main(quick=False):
    gen = rng(103)
    rs = [-0.2, -0.05, 0.05, 0.2, 0.4]
    # the relaxation time near onset is about 1/(2r), and growth from small noise
    # takes several times longer, so r = 0.05 needs t of about 600 to settle
    steps = 2000 if quick else 8000
    keep = None
    for r in rs:
        u, amp, wl, settled = swift_hohenberg(r, gen, steps=steps if r > 0 else 1000)
        theory = f", steady-state stripe RMS sqrt(2r/3) = {np.sqrt(2 * r / 3):.3f}" if r > 0 else ""
        state = ("decays to zero" if r < 0 else "settled" if settled
                 else "NOT settled (transient value)")
        print(f"excitability r = {r:+.2f}: pattern amplitude {amp:.3f} ({state}), wavelength {wl:.2f} "
              f"(2 pi / q0 = {2*np.pi:.2f}){theory}")
        if r == 0.2:
            keep = u
    fig, ax = plt.subplots(1, 2, figsize=(10, 4.5))
    ax[0].imshow(keep, cmap="gray")
    ax[0].set(title="cortex, r = 0.2", xticks=[], yticks=[])
    ax[1].imshow(to_visual_field(keep), cmap="gray", extent=[-1, 1, -1, 1])
    ax[1].set(title="same pattern seen in the visual field", xticks=[], yticks=[])
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
