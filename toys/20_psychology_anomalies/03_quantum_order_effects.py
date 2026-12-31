"""Level 3 - question order and the conjunction fallacy in quantum probability.
Status: [Contested] (labels as in the README's label table).

ESTABLISHED MATHEMATICS, contested as psychology (Busemeyer & Bruza 2012;
Pothos & Busemeyer 2013; Wang, Solloway, Shiffrin & Busemeyer 2014, PNAS
111, 9431). A belief is a unit vector psi; a yes/no question is a
projector. Answering A then B has probability ||P_B P_A psi||^2, which
need not equal ||P_A P_B psi||^2 when the projectors do not commute: an
order effect. Any such model obeys the QUANTUM QUESTION (QQ) EQUALITY
    p(A yes, B no) + p(A no, B yes) = p(B yes, A no) + p(B no, A yes),
a parameter-free prediction. Wang et al. (2014) tested it on 70 national
surveys (651 to 3006 respondents each) and two lab experiments and
found it held.
The toy
  * checks the QQ equality for random states and projectors in 2 to 5
    dimensions (it always holds);
  * runs a classical model with an order effect (answering one question
    shifts the yes-rate of the other, by amounts that differ by question
    and by answer) and shows it breaks the equality, so QQ separates the
    two kinds of model (a perfectly symmetric shift happens to obey it);
  * reproduces the conjunction fallacy: judging "feminist, then bank
    teller" more likely than "bank teller" alone.
Nothing here needs a quantum brain: the same mathematics describes any
system where asking a question changes the state being asked about.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, savefig, rng  # noqa: E402


def projector(v):
    v = v / np.linalg.norm(v)
    return np.outer(v, v.conj())


def seq_prob(psi, P1, P2):
    return float(np.linalg.norm(P2 @ P1 @ psi) ** 2)


def qq_quantum(g, dim):
    psi = g.normal(size=dim) + 1j * g.normal(size=dim)
    psi /= np.linalg.norm(psi)
    # random rank-1 or rank-2 projectors
    def rproj():
        r = 1 if dim < 3 else int(g.integers(1, dim))
        M = np.linalg.qr(g.normal(size=(dim, dim)) + 1j * g.normal(size=(dim, dim)))[0][:, :r]
        return M @ M.conj().T
    A, B = rproj(), rproj()
    I = np.eye(dim)
    An, Bn = I - A, I - B
    lhs = seq_prob(psi, A, Bn) + seq_prob(psi, An, B)
    rhs = seq_prob(psi, B, An) + seq_prob(psi, Bn, A)
    order = seq_prob(psi, A, B) - seq_prob(psi, B, A)
    return lhs - rhs, order


def qq_classical(g):
    """Classical: base rates pa, pb; answering one question shifts the other's yes-rate,
    by +u after a yes and -v after a no, with shifts that differ by question (consistency pressure)."""
    pa, pb = g.uniform(0.2, 0.8, 2)
    uA, vA, uB, vB = g.uniform(0, 0.2, 4)          # shift applied to the OTHER question after A or B
    cl = lambda x: min(1.0, max(0.0, x))           # noqa: E731
    p_AyBn = pa * (1 - cl(pb + uA))
    p_AnBy = (1 - pa) * cl(pb - vA)
    p_ByAn = pb * (1 - cl(pa + uB))
    p_BnAy = (1 - pb) * cl(pa - vB)
    order = pa * cl(pb + uA) - pb * cl(pa + uB)
    return (p_AyBn + p_AnBy) - (p_ByAn + p_BnAy), order


def main(quick=False):
    g = rng(2014)
    n = 2000 if quick else 20000
    print("QQ equality, quantum models (random states and projectors):")
    for dim in (2, 3, 5):
        res = np.array([qq_quantum(g, dim) for _ in range(n // 4)])
        print(f"  dimension {dim}: max |QQ deviation| {left_over(np.abs(res[:, 0]).max())}; "
              f"mean |order effect| {np.abs(res[:, 1]).mean():.3f}")
    cl = np.array([qq_classical(g) for _ in range(n)])
    print(f"classical consistency-shift model: mean |QQ deviation| {np.abs(cl[:, 0]).mean():.3f}, "
          f"mean |order effect| {np.abs(cl[:, 1]).mean():.3f}")
    # conjunction fallacy in 2D
    th_bank, th_fem, th_psi = np.radians(0), np.radians(55), np.radians(90 + 10)
    e = lambda t: np.array([np.cos(t), np.sin(t)])   # noqa: E731
    psi = e(th_psi)
    Pb, Pf = projector(e(th_bank)), projector(e(th_fem))
    p_bank = seq_prob(psi, np.eye(2), Pb)
    p_fem = seq_prob(psi, np.eye(2), Pf)
    p_fem_then_bank = seq_prob(psi, Pf, Pb)
    print(f"conjunction fallacy: P(feminist) = {p_fem:.3f}, P(bank teller) = {p_bank:.3f}, "
          f"P(feminist, then bank teller) = {p_fem_then_bank:.3f}")
    print("the sequential judgement exceeds the single one, as people's answers do; classical")
    print("probability forbids it (P(A and B) <= P(B))")
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    res = np.array([qq_quantum(g, 3) for _ in range(2000)])
    ax[0].scatter(res[:, 1], res[:, 0], s=4, label="quantum")
    ax[0].scatter(cl[:2000, 1], cl[:2000, 0], s=4, label="classical consistency shifts")
    ax[0].axhline(0, color="k", lw=0.8)
    ax[0].set(xlabel="order effect", ylabel="QQ deviation", title="Order effects with and without QQ")
    ax[0].legend()
    for t, lab in ((th_bank, "bank teller"), (th_fem, "feminist"), (th_psi, "belief about Linda")):
        ax[1].arrow(0, 0, np.cos(t), np.sin(t), head_width=0.04, length_includes_head=True)
        ax[1].text(1.05 * np.cos(t), 1.05 * np.sin(t), lab, fontsize=8)
    ax[1].set(xlim=(-1.3, 1.3), ylim=(-0.3, 1.3), aspect="equal", title="Linda in two dimensions")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
