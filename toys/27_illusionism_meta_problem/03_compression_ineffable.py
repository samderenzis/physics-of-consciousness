"""Level 3 - why a compressed self-model reads as "ineffable": what the schema keeps and what it drops.
Status: [Speculative] (labels as in the README's label table).

The real attention state is high-dimensional: here a gain for each of 64
locations x 4 feature channels (256 numbers), a bump of attention plus
structured fluctuations. The attention schema keeps three numbers: where,
how wide, how strong. The toy measures how much of the state's variance
the schema can rebuild and how many bits each description carries (Gaussian
estimates at a resolution of 1 % of each variable's spread). The schema
describes a located, graded presence with no parts and no mechanism. If
reports are generated from it, the system will describe something that
is there and indescribable in detail: the illusionist's account of why
experience seems ineffable (Frankish 2016; Graziano 2013). That this is the
source of the intuition is Speculative.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

N_LOC, N_FEAT = 64, 4


def states(n, g):
    x = np.arange(N_LOC)
    centre = g.uniform(8, 56, n)
    width = g.uniform(2, 8, n)
    amp = g.uniform(0.5, 1.5, n)
    bump = amp[:, None] * np.exp(-0.5 * ((x[None, :] - centre[:, None]) / width[:, None]) ** 2)
    feat_w = g.dirichlet(np.ones(N_FEAT), n)                       # which features are boosted
    S = bump[:, :, None] * feat_w[:, None, :] * N_FEAT
    S += 0.1 * g.normal(size=S.shape)                                # local fluctuations
    return S.reshape(n, -1), np.column_stack([centre, width, amp])


def gaussian_bits(Z, res=0.01):
    """Differential-entropy estimate of a Gaussian fit, in bits, at resolution res x sd per variable."""
    Z = (Z - Z.mean(0)) / Z.std(0)
    C = np.cov(Z.T) + 1e-9 * np.eye(Z.shape[1])
    sign, logdet = np.linalg.slogdet(2 * np.pi * np.e * C)
    return 0.5 * logdet / np.log(2) - Z.shape[1] * np.log2(res)


def main(quick=False):
    g = rng(2703)
    n = 2000 if quick else 8000
    S, schema = states(n, g)
    # rebuild the state from the schema alone (bump with even feature weights)
    x = np.arange(N_LOC)
    c, w, a = schema.T
    rebuilt = (a[:, None] * np.exp(-0.5 * ((x[None, :] - c[:, None]) / w[:, None]) ** 2))[:, :, None].repeat(N_FEAT, 2)
    rebuilt = rebuilt.reshape(n, -1)
    r2 = 1 - np.sum((S - rebuilt) ** 2) / np.sum((S - S.mean(0)) ** 2)
    print(f"state: {S.shape[1]} numbers; schema: {schema.shape[1]} numbers")
    print(f"variance of the full state rebuilt from the schema: {100 * r2:.0f} %")
    print(f"information (Gaussian estimate, 1 % resolution): state about {gaussian_bits(S):.0f} bits, "
          f"schema about {gaussian_bits(schema):.0f} bits")
    print("The schema has no variables for features, neurons or gains: a self-description built from it "
          "can say 'there is something, there, this strong' and nothing about what it is made of.")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.5))
    a1.imshow(S[0].reshape(N_LOC, N_FEAT).T, aspect="auto", cmap="viridis")
    a1.set(title="actual attention state (64 x 4)", xlabel="location", ylabel="feature")
    a2.plot(x, rebuilt[0].reshape(N_LOC, N_FEAT)[:, 0], label="schema: where, how wide, how strong")
    a2.plot(x, S[0].reshape(N_LOC, N_FEAT).mean(1), alpha=0.7, label="state, averaged over features")
    a2.set(title="what the schema keeps", xlabel="location")
    a2.legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
