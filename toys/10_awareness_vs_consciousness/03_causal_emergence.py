"""Level 3 - causal emergence (Hoel, Albantakis & Tononi 2013).
Status: [Contested] (labels as in the README's label table).

Effective information EI = I(X_t ; X_{t+1}) when X_t is set uniformly at
random (an intervention distribution). For an 8-state micro system where
states 0-6 jump to any of 0-6 at random and state 7 stays put, micro EI is
low because most transitions are noisy. Grouping {0..6} -> A and {7} -> B
gives a deterministic, non-degenerate 2-state macro system with EI = 1 bit,
more than the micro level. Hoel argues the macro level then carries more
causal power, one formal route to the idea that awareness can be a
higher-level property without being "strongly" emergent.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def EI(T):
    n = T.shape[0]
    effect = T.mean(0)
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.nansum(T / n * np.log2(T / effect))


def micro(noise_to_7=0.0):
    T = np.zeros((8, 8))
    T[:7, :7] = (1 - noise_to_7) / 7
    T[:7, 7] = noise_to_7
    T[7, 7] = 1.0
    return T


def coarse(T, groups):
    k = len(groups)
    M = np.zeros((k, k))
    for a, ga in enumerate(groups):
        for b, gb in enumerate(groups):
            M[a, b] = T[np.ix_(ga, gb)].sum(1).mean()
    return M


def main(quick=False):
    groups = [list(range(7)), [7]]
    ns = np.linspace(0, 0.5, 6 if quick else 26)
    mic, mac = [], []
    for n in ns:
        T = micro(n)
        mic.append(EI(T))
        mac.append(EI(coarse(T, groups)))
    for n, a, b in list(zip(ns, mic, mac))[:: max(1, len(ns) // 6)]:
        print(f"leak to state 7 = {n:.2f}: EI micro = {a:.3f} bits, EI macro = {b:.3f} bits, "
              f"causal emergence = {b - a:+.3f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(ns, mic, "o-", label="micro (8 states)")
    ax.plot(ns, mac, "s-", label="macro (2 states)")
    ax.set(xlabel="noise: probability 0-6 jumps to 7", ylabel="effective information (bits)",
           title="Causal emergence")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
