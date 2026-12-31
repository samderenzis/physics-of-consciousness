"""Level 1 - where the record of an event is, by distance and by age.
Status: [Established] for the light cone and the photon arithmetic.

Knowing a past or distant event "as if witnessing it" has to read something.
This toy sorts the targets by what there is to read, using nothing but the
light cone and the inverse square law.

An event at distance d, a time t ago, falls into one of three cases.

    t > d/c   the light has already swept past us. Only local traces are left,
              and the light itself is now on a shell of radius c(t - d/c).
    t = d/c   the light is arriving now. This is ordinary seeing.
    t < d/c   the event is outside our past light cone. Nothing from it has
              reached us at all, and its light arrives in d/c - t.

The third case includes every "distant present" target, because t = 0 and
d > 0 always puts the event outside the cone. That is the same wall section 22
runs into, met from the other side: there the question was whether a message
could cross it, here whether a scene could be read across it.

For the first case the toy also asks what would be left to intercept if one
could reach the light. A source of power P spreads over a sphere, so the
photon flux through an aperture A at radius R is

    n = P A / (4 pi R^2 E_photon).

Section 18's toy 18.1 does this for a scene one year old. The point here is
how fast the number falls: the flux goes as 1/t^2, so a scene a hundred years
old is ten thousand times fainter again, and the waiting time for a single
photon goes as t^2.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, C, H  # noqa: E402

LY = 9.4607e15          # metre, light year
AU = 1.495979e11        # metre
YEAR = 3.15576e7        # second, Julian year
P_SCENE = 100.0         # watt of visible light, as in toy 18.1
E_PHOTON = 2.0 * 1.602177e-19   # joule, a 2 eV visible photon
PUPIL = np.pi * (3.5e-3) ** 2   # square metre, a 7 mm pupil

# name, distance (m), age (s)
TARGETS = [
    ("a sealed room next door, 10 years ago", 10.0, 10 * YEAR),
    ("a battle 2000 years ago, 1000 km away", 1.0e6, 2000 * YEAR),
    ("the far side of the Earth, 1 second ago", 1.27e7, 1.0),
    ("the Moon, 1 second ago", 3.844e8, 1.0),
    ("Mars, about 1.5 AU from Earth, now", 1.5 * AU, 0.0),
    ("Proxima Centauri b, 2 years ago", 4.246 * LY, 2 * YEAR),
    ("Proxima Centauri b, 10 years ago", 4.246 * LY, 10 * YEAR),
]


def case_of(d, t):
    """Which of the three cases a target falls into, and the margin in seconds."""
    light_time = d / C
    if t > light_time:
        return "light gone", t - light_time
    if np.isclose(t, light_time, rtol=1e-12, atol=0.0):
        return "arriving now", 0.0
    return "outside the cone", light_time - t


def photons_per_second(age_s, power=P_SCENE, aperture=PUPIL):
    """Photons an aperture collects from the shell where light of that age now sits."""
    R = C * age_s
    if R <= 0:
        return np.inf
    return power * aperture / (4.0 * np.pi * R ** 2 * E_PHOTON)


MOON_DIST = 3.844e8     # metre, mean Earth-Moon distance
DETAIL = 0.01           # metre, the detail a scene would have to resolve to be a scene
RAYLEIGH = 1.22         # the first zero of the Airy pattern, in units of lambda / D


def shell_radius(age_s):
    """Where the light that carried the view of an event this old now is."""
    return C * age_s


def aperture_for_one_photon(age_s, power=P_SCENE, rate=1.0):
    """Collecting area (m^2) that would gather `rate` photons a second from that shell.

    This is photons_per_second inverted. It is the kindest possible reading of
    interception: one photon a second is not an image, it is a detection.
    """
    R = shell_radius(age_s)
    return 4.0 * np.pi * R ** 2 * E_PHOTON * rate / power


def baseline_for_detail(age_s, detail=DETAIL):
    """Aperture or interferometric baseline (m) needed to resolve `detail` at that shell.

    Rayleigh's criterion, with the wavelength taken from the toy's own photon energy.
    Faintness can be answered with area; this cannot, because it is set by the
    ratio of the wavelength to the angle subtended, and the angle is what distance
    destroys.
    """
    wavelength = H * C / E_PHOTON
    return RAYLEIGH * wavelength * shell_radius(age_s) / detail


def interception_block():
    print("\nWhat intercepting the escaped light would actually take")
    print(f"{'age of the scene':20s} {'shell radius':>14s} {'area for 1 photon/s':>21s}"
          f" {'baseline for 1 cm':>19s} {'in Earth-Moon':>14s}")
    for label, age in (("1 second", 1.0), ("1 hour", 3600.0), ("1 day", 86400.0),
                       ("1 year", YEAR)):
        R = shell_radius(age)
        A = aperture_for_one_photon(age)
        D = baseline_for_detail(age)
        print(f"{label:20s} {R / AU:11.4g} AU {A / 1e6:18.4g} km2 {D:16.4g} m"
              f" {D / MOON_DIST:14.4g}")
    # the three checks that make this a wall rather than a cost
    day = 86400.0
    assert abs(shell_radius(day) / AU - 173.1) < 0.5, "yesterday's view is 173 AU out"
    assert aperture_for_one_photon(day) > 1e7, "and a single photon asks for over 10 km2"
    assert baseline_for_detail(day) > 100 * MOON_DIST / 100, "the baseline is astronomical too"
    quadrupled = aperture_for_one_photon(2 * day) / aperture_for_one_photon(day)
    assert abs(quadrupled - 4.0) < 1e-9, "the area goes as the square of the age"
    assert abs(baseline_for_detail(2 * day) / baseline_for_detail(day) - 2.0) < 1e-9, (
        "and the baseline only linearly, so resolution is the slower problem of the two")
    print("\nThe numbers are large, and they are not the reason this route fails. The shell recedes")
    print("at exactly c, so nothing can overtake it: a detector has to be standing at the radius when")
    print("the shell goes by. Where it has to stand is fixed by which past moment is wanted, so the")
    print("route needs a detector pre-positioned by someone who already knew which moment would be")
    print("asked for. That is the wall. The area and the baseline above are what would be left to pay")
    print("after it had been climbed, and they grow as the square and the first power of the age.")


def pretty_time(s):
    if s < 1e-3:
        return f"{s * 1e6:.1f} us"
    if s < 1.0:
        return f"{s * 1e3:.1f} ms"
    if s < 90.0:
        return f"{s:.2f} s"
    if s < 7200.0:
        return f"{s / 60:.1f} min"
    if s < 3 * YEAR:
        return f"{s / 86400:.2f} days"
    if s < 1e4 * YEAR:
        return f"{s / YEAR:.2f} years"
    return f"{s / YEAR:.3g} years"


def main(quick=False):
    print("Where the record is, target by target")
    print("  target                                      distance      age        case"
          "               margin")
    rows = []
    for name, d, t in TARGETS:
        case, margin = case_of(d, t)
        rows.append((name, d, t, case, margin))
        dist = f"{d / LY:.3f} ly" if d > 0.01 * LY else f"{d:.3g} m"
        age = pretty_time(t) if t > 0 else "now"
        print(f"  {name:42s} {dist:>12s} {age:>10s}  {case:17s} {pretty_time(margin):>10s}")

    gone = [r for r in rows if r[3] == "light gone"]
    outside = [r for r in rows if r[3] == "outside the cone"]
    assert gone and outside, "the table must show both cases"
    print(f"\n{len(gone)} of these have had their light sweep past, {len(outside)} are still"
          " outside the past light cone.")
    print("Note the Moon row: an event there one second ago is not in our past at all yet.")
    print("The light cone cares about distance, not about whether the target is 'now'.")

    print("\nIf the escaped light could be reached, what would be there to collect")
    print("  age of the scene        shell radius        photons into a 7 mm pupil"
          "      one photon every")
    ages = [43e-3, 1.0, 86400.0, YEAR, 100 * YEAR, 2000 * YEAR]
    labels = ["43 ms (Earth's own light horizon)", "1 second", "1 day", "1 year",
              "100 years", "2000 years"]
    flux = []
    for age, label in zip(ages, labels):
        n = photons_per_second(age)
        flux.append(n)
        wait = 1.0 / n
        print(f"  {label:36s} {C * age / LY:9.3g} ly   {n:12.3g}"
              f"   {pretty_time(wait):>18s}")

    ratio = flux[labels.index("1 year")] / flux[labels.index("100 years")]
    print(f"\nThe flux falls as the square of the age: a century-old scene is"
          f" {ratio:.0f} times")
    print("fainter than a year-old one, which is the factor 100^2 exactly.")
    assert abs(ratio - 1.0e4) / 1.0e4 < 1e-6, "the inverse square law must give 10^4"

    one_year = flux[labels.index("1 year")]
    print(f"\nFor a 100 W scene one year old the pupil collects {one_year:.2g} photons per"
          " second,")
    print("which agrees with toy 18.1. The waiting time for a single photon is the")
    print(f"reciprocal: {1.0 / one_year / YEAR:.3g} years for the one-year-old scene, and")
    print(f"{1.0 / flux[labels.index('100 years')] / YEAR:.3g} years for the century-old one.")
    print("So the escaped light is not a record anyone could read, even standing on it.")

    interception_block()

    print("\nWhat this settles. Reading a past event from its own light is ruled out by a")
    print("principle after all, and the arithmetic is the lesser half of it: the shell recedes")
    print("at c and cannot be overtaken, so interception needs a detector already standing")
    print("where the light will pass, placed by someone who knew in advance which moment")
    print("would be wanted. An earlier draft of this toy called the route an arithmetic")
    print("problem rather than a principled one, which understated it. Reading")
    print("it from a local trace is ordinary physics, and toy 32.2 asks how long such a")
    print("trace lasts. Reading an event outside the past light cone is the case that")
    print("needs new physics, and it is the same wall as section 22's.")

    fig, ax = plt.subplots(figsize=(7.6, 5.0))
    tt = np.logspace(-9, 4, 400) * YEAR
    ax.loglog(tt / YEAR, C * tt / LY, 'k-', lw=1.5, label="light of an event this old")
    for name, d, t, case, margin in rows:
        if t <= 0:
            continue
        colour = "tab:red" if case == "outside the cone" else "tab:blue"
        ax.plot(t / YEAR, d / LY, 'o', color=colour, ms=7)
    ax.set_xlabel("age of the event (years)")
    ax.set_ylabel("distance to the event (light years)")
    ax.set_title("Above the line: outside our past light cone. Below: the light has passed.")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(loc="upper left", fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
