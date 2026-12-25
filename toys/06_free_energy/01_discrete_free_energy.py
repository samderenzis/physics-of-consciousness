"""Level 1 - variational free energy on a three-state world.
Status: [Established] (labels as in the README's label table).

Hidden state s in {rain, cloud, sun}; observation o = "wet grass". For any
belief q(s), F(q) = sum_s q(s) [ln q(s) - ln p(o, s)]. The toy checks the two
facts the free-energy principle rests on:
  * F(q) >= -ln p(o) (surprise) for every q, and
  * the minimum is reached exactly at the Bayesian posterior q = p(s | o).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, rng, savefig, quick_flag  # noqa: E402

PRIOR = np.array([0.2, 0.3, 0.5])        # rain, cloud, sun
LIK = np.array([0.9, 0.3, 0.05])         # p(wet | s)


def F(q):
    joint = PRIOR * LIK
    q = np.clip(q, 1e-12, 1)
    return np.sum(q * (np.log(q) - np.log(joint)))


def main(quick=False):
    gen = rng(21)
    surprise = -np.log(np.sum(PRIOR * LIK))
    post = PRIOR * LIK / np.sum(PRIOR * LIK)
    qs = gen.dirichlet(np.ones(3), size=2000 if quick else 20000)
    Fs = np.array([F(q) for q in qs])
    print(f"surprise -ln p(o)        = {surprise:.4f}")
    print(f"min F over random beliefs = {Fs.min():.4f}  (never below surprise: {bool(Fs.min() >= surprise - 1e-12)})")
    print(f"F at exact posterior      = {F(post):.4f}")
    print("posterior p(s|o)          = " + ", ".join(f"{v:.3f}" for v in post))
    dist = np.linalg.norm(qs - post, axis=1)
    fig, ax = plt.subplots(figsize=(6.5, 4))
    ax.plot(dist, Fs, ".", ms=1, alpha=0.4)
    ax.axhline(surprise, color="r", label="surprise  -ln p(o)")
    ax.set(xlabel="distance of q from the posterior", ylabel="free energy F(q)", title="F is an upper bound on surprise")
    ax.legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
