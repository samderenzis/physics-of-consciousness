"""Level 5 - the echo: order that is hidden and not lost.
Status: [Proposed here] (labels as in the README's label table).

Many rhythms of slightly different speed, started together, drift apart until nothing is left to see.
The order is still there, in who is ahead of whom. A second kick turns it round, and the sum comes back
by itself after the same wait again. This is how hospital scanners work, and it holds for any crowd of
rhythms (Ott and others 2008). The last lines are what two real brains did.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402
from _cross_tools import BLUE, INK, MUTED, ORANGE, clean  # noqa: E402

LISTENERS = (("first listener", 0.217), ("second listener", 0.083))  # from data/section64_tests/echo_result.txt


def kick(theta, d):
    """A push of size d that moves every rhythm towards phase zero."""
    return theta - d * np.sin(theta)


def crowd(n, wait, spread, blur, d1=0.9, d2=0.9, steps=400, seed=905):
    """Size of the summed rhythm over 2.8 waits, kicked at 0 and at one wait."""
    g = rng(seed)
    w, th = g.normal(0, spread, n), g.uniform(0, 2 * np.pi, n)
    dt = 2.8 * wait / steps
    th = kick(th, d1)
    out, done = [], False
    for k in range(steps):
        t = k * dt
        if not done and t >= wait:
            th, done = kick(th, d2), True
        out.append((t / wait, abs(np.exp(1j * th).mean())))
        th = th + w * dt + np.sqrt(2 * blur * dt) * g.normal(size=n)
    return np.array(out)


def main(quick=False):
    print(toy_title(__file__), "\n")
    n = 20000 if quick else 200000
    r = crowd(n, wait=1.0, spread=9.0, blur=0.0)
    before = r[(r[:, 0] > 0.6) & (r[:, 0] < 0.95), 1].mean()
    late = r[(r[:, 0] > 1.6) & (r[:, 0] < 2.4)]
    k = late[:, 1].argmax()
    print(f"  Right after the first kick the crowd shows {r[0, 1]:.3f}.")
    print(f"  Just before the second kick the crowd shows {before:.3f}: it looks dead.")
    print(f"  It comes back to {late[k, 1]:.3f} at {late[k, 0]:.2f} waits, with nobody kicking it.")
    for blur in (0.1, 0.3, 1.0):
        q = crowd(n, 1.0, 9.0, blur)
        s = q[(q[:, 0] > 1.8) & (q[:, 0] < 2.2), 1].max()
        print(f"  with true loss {blur:.1f} per wait the echo is {s:.3f}")
    print("\n  Looked for in two people listening to tones (magnetic recordings, bar fixed first: p below 0.05 in both):")
    for name, p in LISTENERS:
        print(f"  {name}: p = {p}")
    print("  Missed. An echo a tenth the size of a normal tone response would have been caught.\n")
    if quick:
        return
    fig, ax = plt.subplots(figsize=(9.2, 4.4))
    ax.plot(r[:, 0], r[:, 1], color=BLUE, lw=2.4)
    for x, s in ((0, "first kick"), (1, "second kick")):
        ax.axvline(x, color=ORANGE, lw=1.6)
        ax.text(x + 0.03, r[:, 1].max() * 1.06, s, fontsize=9.5, color=INK)
    ax.text(2.0, late[k, 1] + 0.03, "nobody kicked here", ha="center", fontsize=9.5, color=INK)
    ax.text(0.6, 0.05, "looks dead", ha="center", fontsize=9.5, color=MUTED)
    ax.set_ylim(0, r[:, 1].max() * 1.18)
    clean(ax, "time, in waits", "size of the summed rhythm", "A model crowd of rhythms (two real listeners showed no such echo)")
    fig.suptitle("What looks lost may only be out of step", fontsize=12)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
