"""Level 1 - entropy and mutual information, the raw material of Phi.
Status: [Established] (labels as in the README's label table).

Two binary variables X, Y agree with probability (1 + c) / 2. The toy prints
H(X), H(Y), H(X, Y) and I(X; Y) = H(X) + H(Y) - H(X, Y) as the correlation c
goes from 0 (independent) to 1 (identical). IIT builds on exactly these
quantities, then asks how much of the information is lost under a cut.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402


def entropy(p):
    p = np.asarray(p, dtype=float)
    p = p[p > 0]
    return float(-(p * np.log2(p)).sum())


def main(quick=False):
    cs = np.linspace(0, 1, 11)
    mis, hxs, hys, hxys = [], [], [], []
    print("  c    H(X)  H(Y)  H(X,Y)  I(X;Y)")
    for c in cs:
        agree = (1 + c) / 2
        joint = np.array([[agree / 2, (1 - agree) / 2], [(1 - agree) / 2, agree / 2]])
        hx, hy, hxy = entropy(joint.sum(1)), entropy(joint.sum(0)), entropy(joint.ravel())
        mis.append(hx + hy - hxy)
        hxs.append(hx); hys.append(hy); hxys.append(hxy)
        print(f"{c:4.1f}  {hx:5.2f} {hy:5.2f} {hxy:6.2f}  {mis[-1]:6.3f}")
    fig, ax = plt.subplots(figsize=(6, 3.5))
    ax.plot(cs, hxys, "s-", color="tab:gray", lw=1.1, label="H(X, Y) joint")
    assert np.allclose(hxs, hys), "the marginals are equal by construction"
    ax.plot(cs, hxs, "^-", color="tab:green", lw=1.1, label="H(X) = H(Y), each 1 bit")
    ax.plot(cs, mis, "o-", color="tab:blue", lw=1.6, label="I(X;Y) = H(X) + H(Y) - H(X,Y)")
    ax.set(xlabel="correlation c", ylabel="bits", ylim=(-0.05, 2.2),
           title="Entropy and mutual information of two coins")
    ax.legend(fontsize=7, loc="lower left", bbox_to_anchor=(0.02, 0.50))
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
