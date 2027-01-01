"""Shared pieces of sections 94 and 95: an eye that looks through its own noise, and walkers whose steps are set by the noise.

The eye. An even glow of strength 1 reaches cells whose noise is much stronger. The best guess that can be made from them
is the glow times S / (1 + S), with S the signal-to-noise power (Wiener's filter). Averaging over the cells that serve one
square degree lowers the noise, and there are far more of those in the middle: their number falls as 1 / (E + 0.75)^2,
from the brain's map of sight (Horton & Hoyt 1991). So S = 1 is reached at one angle, the edge of the light, and
(edge + 0.75) is as many times larger as the noise is lower.
"""
from _common import np
from _view import FRAMES

HH = 0.75                     # degrees, where the map of sight stops growing toward the middle
START = 1.0                   # degrees, radius of the light at the start: chosen, the smallest the study's test counts
LOUD, FLAT = 50.0, 2.0        # microvolts: an ordinary recording (chosen from 20 to 100), and where one counts as silent
FALL = LOUD / FLAT            # how many times quieter the body gets


def edge_of(quieter, start=START):
    """Radius of the light, in degrees, once the noise is this many times lower than at the start."""
    return (start + HH) * np.asarray(quieter, float) - HH


def seen(theta, edge):
    """How much of the even glow is seen at each angle, 0 to 1. One half at the edge."""
    if edge <= -HH + 1e-9:
        return np.zeros_like(theta)
    return 1 / (1 + ((theta + HH) / (edge + HH)) ** 2)


def film(quieter, S, start=START, gen=None, looks=1):
    """What such an eye sees while its noise changes. With gen, the noise that is left over is drawn in, one draw a degree,
    averaged over this many looks."""
    out = []
    for q in np.atleast_1d(quieter):
        e = float(edge_of(q, start))
        w = seen(S["theta"], e)
        if gen is not None:                      # what is left of the noise after the best guess: greatest at the edge
            w = np.clip(w + np.sqrt(w * (1 - w) / looks) * gen.standard_normal(w.shape), 0, None)
        out.append(w * S["ok"])
    return np.array(out)


def fall_evenly(times=FALL, frames=FRAMES):
    """How many times quieter, frame by frame, when every step divides the noise by the same number."""
    return float(times) ** np.linspace(0, 1, frames)


def walkers(size_at, n, steps, gen, start=None, low=0.0, high=1.0):
    """Walkers whose next step is a random kick, as large as the noise where they stand (sand on a shaking plate)."""
    x = gen.uniform(low, high, n) if start is None else np.full(n, float(start))
    for _ in range(steps):
        x = x + size_at(x) * gen.standard_normal(n)
        for _ in range(4):                       # walls at both ends send them back
            x = np.where(x < low, 2 * low - x, x)
            x = np.where(x > high, 2 * high - x, x)
        x = np.clip(x, low, high)
    return x
