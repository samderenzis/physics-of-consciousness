"""Level 1 - what a place actually holds about a distant or past scene.
Status: [Established] (labels as in the README's label table).

ESTABLISHED PHYSICS (mechanism M4 of section 18: light-cone records).
Everything that can physically reach an event p lies in its past light
cone. Light from a scene that happened a time dt ago now sits on a shell of
radius c dt around it. A viewer at distance d receives photons from a lit
scene only when d = c dt, at the rate
    N = (P_vis / (h c / lambda)) * (A / (4 pi d^2))   photons per second,
where P_vis is the visible power the scene scatters and A the eye's pupil.
The toy computes:
  * photons a viewer's eye collects from a lit room (100 W of visible light)
    at the distances that ordinary vision, a wall, or a past event imply;
  * where the light of an event dt ago is now (it has left Earth after
    about 0.04 s, so no light from a past scene is anywhere on Earth);
  * how many bits a photon budget can carry at most (one per photon,
    a round figure chosen here, not a physical limit).
Conclusion: past scenes and scenes behind walls are not available to a
viewer through light at all; any accurate viewing would need a channel
beyond known physics, or records (memories, documents, traces).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, H, np, plt, savefig  # noqa: E402

LAM, P_VIS, PUPIL = 550e-9, 100.0, np.pi * (3.5e-3) ** 2
LY = 9.4607e15


def photons_per_s(d):
    return P_VIS / (H * C / LAM) * PUPIL / (4 * np.pi * d**2)


def main(quick=False):
    for label, d in (("across the room, 3 m", 3.0), ("next town, 30 km (line of sight)", 3e4),
                     ("Moon distance", 3.84e8), ("1 light-year (where light from a scene 1 yr ago is)", LY)):
        n = photons_per_s(d)
        print(f"{label:52s} {n:10.3g} photons/s into one pupil (max {n:.3g} bits/s)")
    print(f"light leaves Earth's diameter in {1.2742e7 / C * 1e3:.0f} ms; after that no light from a past scene is on Earth")
    print("behind a wall or across the planet (no line of sight): 0 photons; past events: 0 photons on Earth")
    for dt in (1.0, 3.156e7, 3.156e8):
        print(f"event {dt:9.3g} s ago: its light is now a shell {C * dt:9.3g} m out; a 1 m^2 detector on that "
              f"shell catches {photons_per_s(C * dt) / PUPIL:.3g} photons/s")
    d = np.logspace(0, 17, 200)
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.loglog(d, photons_per_s(d))
    ax.axhline(1, color="k", ls=":", lw=0.8)
    for x, lab in ((3, "room"), (3.84e8, "Moon"), (LY, "1 ly")):
        ax.axvline(x, color="gray", lw=0.6)
        ax.text(x, 1e20, lab, rotation=90, fontsize=8)
    ax.set(xlabel="distance from the lit scene (m)", ylabel="photons per second into a pupil",
           title="Light from a scene reaches a viewer only along the light cone")
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick="--quick" in sys.argv)
