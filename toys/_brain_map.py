"""The brain's map of sight and the stripes on it, in one place: toys 14.1, 14.2, 17.4 and 40.5, and the pictures of every tunnel.

The map: A / (E + E2) mm of brain surface for each degree at E degrees from the middle of sight (Horton & Hoyt 1991).
The stripes: one published estimate, about 30 to 36 across the view and 2.4 to 3.2 mm each (Bressloff et al. 2002, page 476).
The paper names no study for that count, so it is an estimate and not a measurement. The middle of it is used here.
"""
from _common import np

A, E2 = 17.3, 0.75                  # mm, and degrees
STRIPE_MM = 2.67                    # one light stripe and one dark one, together
STRIPE_LEAST, STRIPE_MOST = 2.4, 3.2
K = 2 * np.pi * A / STRIPE_MM       # radians of stripe for each step of e in E + E2; also the number of rays
RAYS = round(K)


def along(e, rim=90.0):
    """Where e degrees lies on the map, counted from the rim of sight, in steps of e: 0 at the rim, below 0 inside it."""
    return np.log((np.asarray(e, float) + E2) / (rim + E2))


def millimetres(e0, e1):
    """Brain surface between two angles from the middle of sight."""
    return A * np.log((e1 + E2) / (e0 + E2))


def ring_ratio(width=STRIPE_MM):
    """How much larger each ring is than the last, once it is well out from the middle."""
    return float(np.exp(width / A))


def stripes(e, f, dot, across=K, around=0, phase=0.0):
    """The pattern to the eye, -1 to 1: across counts outward and around counts round the middle.

    dot is the width of one dot of the picture in degrees. A stripe narrower than a few dots can't be drawn, and
    would leave false patterns, so it is averaged away as an eye that can't part two lines averages them.
    """
    e = np.asarray(e, float)
    step = np.hypot(across / (e + E2), around / np.maximum(e, 1e-3)) * dot      # radians of stripe in one dot
    return np.cos(across * along(e) + around * f - phase) * np.exp(-(step / 1.9) ** 2)
