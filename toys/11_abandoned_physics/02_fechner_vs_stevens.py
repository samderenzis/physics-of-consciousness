"""Level 2 - psychophysics: Fechner's logarithm versus Stevens' power law.
Status: [Established] (labels as in the README's label table).

Fechner (1860) wanted an exact science of the mind-matter relation and
derived sensation S = k ln(I / I0) from Weber's law. Stevens (1957) found
by magnitude estimation that S = k I^a, with exponents that differ by
modality (about 0.33 for brightness, 0.67 for loudness, 3.5 for electric
shock). The toy generates noisy magnitude estimates from power laws, fits
both models and compares the variance each explains. Stevens' law must win
here, because the data were made from it: what the toy shows is how badly a
logarithm misses such data, not that people follow a power law. Fechner's program
survives in psychophysics; his panpsychist "inner side" of physics did not
gain experimental support.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402


def main(quick=False):
    gen = rng(72)
    I = np.logspace(0, 3, 15)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    for (name, a), colour in zip([("brightness", 0.33), ("loudness", 0.67), ("electric shock", 3.5)],
                                 ["tab:blue", "tab:orange", "tab:green"]):
        Itest = I if a < 1 else np.linspace(1, 3, 15)
        S = Itest**a * np.exp(gen.normal(0, 0.1, size=len(Itest)))
        # Stevens fit: log S = log k + a log I
        A = np.vstack([np.ones_like(Itest), np.log(Itest)]).T
        c_st, *_ = np.linalg.lstsq(A, np.log(S), rcond=None)
        # Fechner fit: S = k log(I/I0) -> linear in log I
        c_fe, *_ = np.linalg.lstsq(A, S, rcond=None)

        def r2(pred):
            return 1 - np.sum((S - pred)**2) / np.sum((S - S.mean())**2)

        print(f"{name:15s}: fitted exponent {c_st[1]:.2f} (true {a}); variance explained "
              f"Stevens {r2(np.exp(A @ c_st)):.3f}, Fechner {r2(A @ c_fe):.3f}")
        ax.loglog(Itest, S, "o", color=colour, label=f"{name} data")
        ax.loglog(Itest, np.exp(A @ c_st), "-", lw=1.1, color=colour)
        fech = A @ c_fe
        pos = fech > 0
        ax.loglog(Itest[pos], fech[pos], "--", lw=1.1, color=colour)
        if not pos.all():
            print(f"{name:15s}: Fechner's fit goes non-positive below I = {Itest[~pos].max():.2f}, "
                  f"so {(~pos).sum()} of {len(Itest)} points are off a log axis")
    ax.set(xlabel="stimulus intensity", ylabel="estimated magnitude",
           title="Stevens' power law (solid) against Fechner's logarithm (dashed)")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
