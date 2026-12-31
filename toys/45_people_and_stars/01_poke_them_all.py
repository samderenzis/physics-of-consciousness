"""Level 1 - poke one spot: who responds as a whole?
Status: [Proposed here]. One run each at the default settings; no model here has an experience.

Five simple bodies of 48 linked parts get the same poke: three neighbouring parts pushed at
once, five times harder than their own normal flicker. A part counts as responding when its
average over many runs stands out from its own unpoked noise by more than 3 standard errors,
three steps in a row. "Notices as a whole" is used here in the outside sense only: the share
of the body that answers. The star-like body is a ball of coupled oscillators with the sound
speed rising inward and the Sun's measured weak mode coupling (Kumar et al. 1994); the
person-like one is a small recurrent network, and asleep it is the same network with a raised
threshold (toys/_people_stars.py).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig  # noqa: E402
from _people_stars import WARM, make, patch_near, run  # noqa: E402

TITLES = dict(person="Person-like", asleep="Person-like, asleep", star="Star-like", bell="Bell", storm="Storm")
STEPS = 200


def answer(name, trials):
    """Size of every part's answer, in standard errors, nearest the poke first."""
    m = make(name)
    parts = patch_near(m, 5, 3)
    base = run(m, name, WARM + STEPS, trials, 0)
    push = 5 * base[:, WARM:].std() if name != "storm" else 5 * 0.29      # storm: spread of its own charge
    hit = run(make(name), name, WARM + STEPS, trials, 0, [(WARM, parts, push)])[:, WARM:]
    calm = run(make(name), name, WARM + STEPS, trials, 500)[:, WARM:]
    z = np.abs(hit.mean(0) - calm.mean(0)) / (np.sqrt((hit.var(0) + calm.var(0)) / trials) + 1e-12)
    return z.T[np.argsort(np.linalg.norm(m.p - m.p[5], axis=1))]


def main(quick=False):
    trials = 20 if quick else 60
    fig, ax = plt.subplots(1, 5, figsize=(14, 4.6))
    print("  body                    parts that answered   still answering in the last quarter")
    for a, (name, title) in zip(ax, TITLES.items()):
        z = answer(name, trials)
        on = z > 3
        held = on[:, :-2] & on[:, 1:-1] & on[:, 2:]
        late = held[:, -STEPS // 4:].mean(0).max()
        print(f"  {title:22s}  {held.any(1).sum():3d} of 48              {'yes' if late >= 0.1 else 'no'}")
        a.imshow(z, aspect="auto", origin="lower", cmap="Blues", vmin=1.5, vmax=9, interpolation="nearest")
        a.set_title(title, fontsize=11)
        a.set_yticks([])
        a.set_xticks([0, 100, 200])
    ax[0].set_ylabel("48 parts, near to far")
    ax[2].set_xlabel("steps after the poke (dark: that part clearly changed)")
    print("  A star notices as a whole in this sense. So does a bell.")
    fig.suptitle("[Proposed here] Poke one spot: the star and the bell answer with all of themselves", fontsize=11.5, x=0.01, ha="left")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
