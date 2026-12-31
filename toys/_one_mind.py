"""One small made-up mind, and what each main theory would say about it.

Parts: a drive from the brainstem, a sensory area and a higher area that feed each other, a workspace that
catches or doesn't, a watcher that tags signals as real, and a voice. Each state changes a few settings.
The verdicts read the run, not the name of the state. Used by toys 02 and 03 of one_mind_many_judges.
"""
import numpy as np

# drive, picture strength, picture length (s), imagery, feedback, access, watcher, voice, tubules free, runs one-way
STATES = {
    "seen clearly":        dict(),
    "flash, then masked":  dict(length=0.03, feedback=0.15),
    "seen, not attended":  dict(access=0.15),
    "dream":               dict(picture=0.0, imagery=0.9, drive=0.9, voice=0),
    "dreamless sleep":     dict(picture=0.0, drive=0.45, feedback=0.3, access=0.2, voice=0),
    "deep anaesthesia":    dict(drive=0.05, feedback=0.1, access=0.1, voice=0, tubules=0),
    "blindsight":          dict(picture=0.25, feedback=0.1, access=0.5),
    "front removed":       dict(access=0.0, watcher=0),
    "cortex removed":      dict(picture=0.0, feedback=0.0, access=0.0, watcher=0, cortex=0),
    "quiet, empty mind":   dict(picture=0.0),
    "locked in":           dict(voice=0),
    "one-way copy":        dict(oneway=1, tubules=0, body=0),
}
ABOUT_THE_PICTURE = ("flash, then masked", "seen, not attended", "blindsight")   # here the question is whether the picture is felt
ONLY_WHETHER_AWAKE = ("Orch OR", "Affect", "Panpsychism", "Consciousness first")  # theories with no say on which contents are felt
BASE = dict(drive=1.0, picture=1.0, length=0.5, imagery=0.0, feedback=1.0, access=1.0, watcher=1, voice=1, tubules=1,
            oneway=0, cortex=1, body=1)
JUDGES = ["Orch OR", "IIT", "Workspace", "Free energy", "Recurrent", "Higher order", "Illusionism", "Affect", "Panpsychism",
          "Consciousness first"]


def soft(x, width):
    return 1 / (1 + np.exp(-np.clip(x / width, -60, 60)))


def run(dt=0.001, seconds=0.6, **kw):
    """Follow one moment. Returns late sensory, higher and workspace activity, the tag and the report."""
    p = {**BASE, **kw}
    s = h = w = 0.0
    late = []
    for i in range(int(seconds / dt)):
        see = p["picture"] * (i * dt < p["length"])
        s += dt / 0.02 * (-s + p["cortex"] * p["drive"] * np.tanh(see + 0.9 * p["feedback"] * h))
        h += dt / 0.03 * (-h + p["cortex"] * p["drive"] * np.tanh(1.1 * s + p["imagery"]))
        w += dt / 0.02 * (-w + p["cortex"] * p["drive"] * soft(w + 0.8 * p["access"] * h - 0.75, 0.08))
        if i * dt > 0.2:
            late.append((s, h, w))
    s, h, w = np.mean(late, 0)
    tag = p["watcher"] * soft(s - 0.35, 0.05) * (p["drive"] > 0.2)
    if p["imagery"]:
        tag = p["watcher"] * soft(h - 0.5, 0.05)     # with the senses shut the watcher goes by the inner picture
    return p, s, h, w, tag, bool(w > 0.5 and p["voice"])


def held_together(p):
    """How much worse the next step is foretold when a set of areas is cut in two, in bits, at its cheapest cut.

    Linear and Gaussian: the parts' leftover uncertainty less the whole's (stochastic interaction). The set that
    holds together best counts, as the theory's exclusion rule has it.
    """
    if p["oneway"]:
        return 0.0          # a copy with no way back always has a direction with nothing to cut
    g = p["drive"] * p["cortex"] * 0.8
    a = g * np.array([[0.2, 0.7 * p["feedback"], 0.0], [0.8, 0.2, 0.3 * p["access"]], [0.0, 0.6 * p["access"], 0.6]])
    cov = np.eye(3)
    for _ in range(300):
        cov = a @ cov @ a.T + 0.1 * np.eye(3)

    def unsure(i):
        c, k = cov[np.ix_(i, i)], (a @ cov)[np.ix_(i, i)]
        return 0.5 * np.log2(np.linalg.det(c - k @ np.linalg.solve(c, k.T)))
    best = 0.0
    for group in ([0, 1], [1, 2], [0, 1, 2]):
        whole = unsure(group)
        best = max(best, min(unsure([i]) + unsure([j for j in group if j != i]) - whole for i in group))
    return best


def verdicts(name):
    """Each theory's answer, 0 to 1, and whether the mind could say so.

    The question is whether anything is felt, except in the three states about a picture. 0.5 means no say.
    """
    p, s, h, w, tag, says = run(**STATES[name])
    unit = held_together({**BASE})
    loop = s if not p["oneway"] else 0.0
    loop *= p["feedback"] > 0.12
    out = {
        "Orch OR": p["tubules"] * soft(p["drive"] - 0.7, 0.05),
        "IIT": min(1.0, held_together(p) / (0.5 * unit)),
        "Workspace": soft(w - 0.5, 0.05),
        "Free energy": soft(h * p["access"] * p["drive"] - 0.3, 0.05),
        "Recurrent": soft(loop - 0.35, 0.05),
        "Higher order": tag,
        "Illusionism": tag * soft(w - 0.5, 0.05),
        "Affect": p["body"] * soft(p["drive"] - 0.6, 0.05),
        "Panpsychism": 1.0,
        "Consciousness first": 1.0,
    }
    if name in ABOUT_THE_PICTURE:
        out["IIT"] *= soft(s - 0.35, 0.05)
        out.update({j: 0.5 for j in ONLY_WHETHER_AWAKE})      # no say
    return out, says
