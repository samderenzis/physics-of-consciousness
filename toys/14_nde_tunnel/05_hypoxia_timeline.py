"""Level 5 - a timeline of tunnel vision, tunnel imagery and loss of consciousness after the heart stops (illustrative model).
Status: [Contested] (labels as in the README's label table).

After cardiac arrest, brain oxygen falls roughly exponentially (time constant
of several seconds). Three thresholds are modelled, each tied to an
observation:
  * the visual field narrows from the periphery first, as in pilots'
    G-induced grey-out (peripheral retina and cortex fail at a higher
    oxygen level);
  * inhibitory interneurons fail before excitatory cells, so cortical
    excitability r rises past 0 and patterned activity (tunnel imagery)
    becomes possible (see toy 3);
  * global loss of consciousness at a lower level still.
With CPR, oxygen partly recovers and the sequence can run backwards. The
toy prints when each threshold is crossed for three arrest scenarios. All
time constants and thresholds are placeholders to be fitted to data such
as AWARE II's EEG recordings (Parnia et al. 2023); the ordering, not the
seconds, is the prediction.

Measured times that sit nearby are printed beside them. When 104 healthy people
pressed on an eye until its blood stopped, side vision went after 5.0 s and all
sight after 8.7 s, and sight was whole again 2.7 s after the blood came back.
After high g in a centrifuge, awareness took 5.3 s to come back (Whinnery &
Forster 2015, abstract read). An eye without blood is not a stopped heart, so the
stand-ins are left as they are.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag  # noqa: E402

TH_PERIPH, TH_DISINHIB, TH_LOC = 0.75, 0.6, 0.4    # fractions of normal oxygen
EYE_SIDES, EYE_ALL, EYE_BACK = 5.04, 8.73, 2.74    # s, one eye with its blood stopped (Whinnery & Forster 2015)
AWARE_BACK = 5.29                                  # s, awareness after high g, from the same paper


def measured_beside(t):
    """The measured times, and what fade time would give them with this toy's own first threshold."""
    ours = crossing(t, oxygen(t), TH_PERIPH)
    print(f"measured, one eye with its blood stopped: side vision gone at {EYE_SIDES:.1f} s, all sight at {EYE_ALL:.1f} s, "
          f"sight whole again {EYE_BACK:.1f} s after the blood returns")
    print(f"    the stand-in has side vision going at {ours:.1f} s; to go at {EYE_SIDES:.1f} s its fade time would have to be "
          f"{-EYE_SIDES / np.log(TH_PERIPH):.0f} s and not 7")
    print(f"    after high g awareness came back at {AWARE_BACK:.1f} s, {AWARE_BACK - EYE_BACK:.1f} s later than an eye's sight does")


def oxygen(t, tau=7.0, cpr_at=None, cpr_level=0.55, tau_cpr=10.0):
    """Exponential fall; with CPR, relaxation toward a partial level cpr_level."""
    o = np.exp(-t / tau)
    if cpr_at is not None:
        oc = np.exp(-cpr_at / tau)
        o = np.where(t > cpr_at, cpr_level + (oc - cpr_level) * np.exp(-(t - cpr_at) / tau_cpr), o)
    return np.clip(o, 0, 1)


def field_radius(o, rmax=90.0):
    """Visual-field radius still working: the periphery drops out as oxygen falls."""
    return rmax * np.clip((o - TH_LOC) / (1 - TH_LOC), 0, 1)**1.5


def crossing(t, o, th):
    idx = np.argmax(o < th)
    return t[idx] if o[idx] < th else None


def recovery(t, o, th):
    below = o < th
    if not below.any():
        return None
    first = np.argmax(below)
    back = np.argmax(~below[first:])
    return t[first + back] if back > 0 else None


def main(quick=False):
    t = np.linspace(0, 60, 1201 if quick else 6001)
    scenarios = {"no CPR": None, "CPR at 5 s": 5.0, "CPR at 12 s": 12.0}
    fig, ax = plt.subplots(1, 2, figsize=(11, 4))
    for name, cpr in scenarios.items():
        o = oxygen(t, cpr_at=cpr)
        marks = {k: crossing(t, o, th) for k, th in
                 [("peripheral loss", TH_PERIPH), ("disinhibition (tunnel imagery possible)", TH_DISINHIB),
                  ("loss of consciousness", TH_LOC)]}
        print(f"{name}: " + "; ".join(f"{k} at {v:.1f} s" if v is not None else f"{k}: never" for k, v in marks.items()))
        back = recovery(t, o, TH_LOC)
        if back is not None:
            print(f"    oxygen climbs back above the consciousness threshold at {back:.1f} s (awareness during CPR possible)")
        ax[0].plot(t, o, label=name)
        ax[1].plot(t, field_radius(o), label=name)
    measured_beside(t)
    ax[1].plot([EYE_SIDES, EYE_ALL], [90, 0], "k^", ms=7, label="measured in one eye:\nsides go, all goes")
    ax[1].legend()
    for th in (TH_PERIPH, TH_DISINHIB, TH_LOC):
        ax[0].axhline(th, color="k", lw=0.5, ls=":")
    ax[0].set(xlabel="time after arrest (s)", ylabel="brain oxygen (fraction)", title="Oxygen and thresholds")
    ax[1].set(xlabel="time after arrest (s)", ylabel="working visual field radius (deg)", title="Tunnel vision")
    ax[0].legend()
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
