"""Level 1 - a controller with an attention schema keeps attention on target better than one without.
Status: [Contested] (labels as in the README's label table).

Attention is a spotlight at position A on a line. Each step the controller
moves it by u toward a moving target T. The spotlight also drifts (noise of
sd 0.3) and is sometimes captured by sudden events (probability 0.03, jump
of sd 3). The controller sees the target, but its own spotlight only through
a read-out that is noisy and arrives a few steps late. Without a schema it
steers by that read-out. With a schema it keeps a simple internal model of
its own attention: a Kalman filter that corrects with the late read-out and
adds the commands issued since (an efference copy). This is the core claim of the attention schema
theory (Graziano 2013; Wilterson & Graziano 2021, who found the same benefit
in a deep-learning agent): a model of one's own attention helps control it.
The control benefit is standard engineering; that this model is what we
call awareness is the Contested part.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

Q, P_CAP, CAP_SD, GAIN = 0.3**2, 0.03, 3.0, 0.5


def run(steps, schema, g, readout_sd=1.0, delay=2):
    """Simulate one run. Returns target T, attention A and the controller's belief a_hat about A."""
    R_ = readout_sd**2
    T = np.cumsum(g.normal(0, 0.5, steps)) + 5 * np.sin(np.arange(steps) / 40)
    A, u, a_hat = np.zeros(steps), np.zeros(steps), np.zeros(steps)
    est, P = 0.0, 1.0                                      # schema: estimate of A[t - 1 - delay]
    for t in range(1, steps):
        j = t - 1 - delay
        y = (A[j] if j >= 0 else 0.0) + g.normal(0, readout_sd)   # late, noisy read-out
        if schema:
            K = P / (P + R_)
            est += K * (y - est)
            P *= 1 - K
            belief = est + u[max(j, 0):t - 1].sum()        # add the commands issued since
        else:
            belief = y
        a_hat[t - 1] = belief
        u[t - 1] = GAIN * (T[t - 1] - belief)
        jump = g.normal(0, CAP_SD) if g.random() < P_CAP else 0.0
        A[t] = A[t - 1] + u[t - 1] + g.normal(0, np.sqrt(Q)) + jump
        if schema:
            if j >= 0:
                est += u[j]                                  # predict from the command issued
            P += Q + P_CAP * CAP_SD**2
    return T, A, a_hat


def rms(T, A):
    with np.errstate(over="ignore", invalid="ignore"):
        return float(np.sqrt(np.mean((A[50:] - T[50:]) ** 2)))


def main(quick=False):
    steps = 1000 if quick else 5000
    for delay in [0, 1, 2, 3]:
        for sd in [0.5, 2.0]:
            e = []
            for schema in (False, True):
                T, A, _ = run(steps, schema, rng(2701), readout_sd=sd, delay=delay)
                err = rms(T, A)
                e.append("unstable" if not np.isfinite(err) or err > 100 else f"{err:.2f}")
            print(f"read-out delay {delay} steps, noise sd {sd}: tracking error without schema {e[0]}, "
                  f"with schema {e[1]}")
    T, A0, _ = run(400, False, rng(2711))
    _, A1, _ = run(400, True, rng(2711))
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(T, "k", lw=1.2, label="target")
    ax.plot(A0, color="tab:gray", lw=0.8, label="attention, no schema")
    ax.plot(A1, color="tab:blue", lw=0.8, label="attention, with schema")
    ax.set(xlabel="step", ylabel="position", title="Controlling attention with and without a model of it (delay 2)")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
