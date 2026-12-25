"""Level 4 - a predicted dissociation: after a sudden capture, reports lag the real shift of attention.
Status: [Proposed here] (labels as in the README's label table).

If reports of where one's attention is come from a schema that is updated by
a noisy read-out (Kalman gain K at steady state), then after attention is
captured abruptly by an unexpected event, the schema, and so the report,
stays partly at the old place and catches up geometrically: the remaining
error falls by a factor (1 - K) per update. With an update every 10 ms
(an assumption), the half-time of the illusion is 10 ms x ln 2 / -ln(1 - K).
The toy computes K from the drift and read-out noise and gives the
predicted window during which people should misreport where they attend:
a quantitative, testable consequence of the attention schema theory that
pure first-order accounts do not make.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

STEP_MS = 10.0


def steady_gain(q, r):
    p = (q + np.sqrt(q * q + 4 * q * r)) / 2          # steady-state prior variance
    return p / (p + r)


def main(quick=False):
    g = rng(2704)
    print("drift sd  read-out sd  Kalman gain K  half-time of misreport  time to 10 % error")
    for q_sd in [0.3, 0.6]:
        for r_sd in [0.5, 1.0, 2.0, 4.0]:
            K = steady_gain(q_sd**2, r_sd**2)
            half = STEP_MS * np.log(2) / -np.log(1 - K)
            ten = STEP_MS * np.log(10) / -np.log(1 - K)
            print(f"{q_sd:8.1f}  {r_sd:11.1f}  {K:13.3f}  {half:18.0f} ms  {ten:16.0f} ms")
    # simulate one capture with q = 0.3, r = 2
    K = steady_gain(0.09, 4.0)
    steps = 60
    A = np.where(np.arange(steps) >= 10, 5.0, 0.0)
    est = np.zeros(steps)
    reps = 200 if quick else 2000
    ests = np.zeros((reps, steps))
    for k in range(reps):
        e = 0.0
        for t in range(steps):
            e = e + K * (A[t] + g.normal(0, 2.0) - e)
            ests[k, t] = e
    est = ests.mean(0)
    print(f"simulated (drift 0.3, read-out 2): schema reaches half the jump {STEP_MS * (np.argmax(est > 2.5) - 10):.0f} ms "
          f"after the capture")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    t = (np.arange(steps) - 10) * STEP_MS
    ax.plot(t, A, "k", label="actual attention")
    ax.plot(t, est, "tab:blue", label="schema (mean over runs) = report")
    ax.fill_between(t, est, A, where=A > est, color="tab:orange", alpha=0.3, label="predicted misreport")
    ax.set(xlabel="time from capture (ms)", ylabel="position", title="Reports lag a sudden shift of attention")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
