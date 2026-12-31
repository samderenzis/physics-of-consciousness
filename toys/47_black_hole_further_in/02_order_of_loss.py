"""Level 2 - the order of loss: which parts of a mind finish last, and what never starts.
Status: [Proposed here] (labels as in the README's label table).

Section 16 fixes two deadlines that do not depend on the hole: tides are first
felt 286 ms before the end and first impair nerve tissue 61 ms before it. A
process that needs a time T to complete can complete for the last time only if
it starts at least T before the brain fails. So every faculty has a last start,
    t_last = T + tau_fail,
and slow faculties end first. Computed here:
  * the ladder of last starts, for the time constants the study already uses;
  * whether the tides can be consciously felt on each theory;
  * how far apart two brain regions can still complete a round trip,
    d = v (tau - tau_fail) / 2, and so how many separate patches are left;
  * section 16's own tunnel-framework row against toy 15.4's clock;
  * whether a mind could cram in endless experience before the end (the Zeno
    mind): total steps = integral of tau^-p, finite for every p < 1. Near the
    centre lengths go as a_radial ~ tau^(-1/3), a_sideways ~ tau^(2/3).
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import C, HBAR, np, plt, quick_flag, savefig  # noqa: E402

TAU_FELT = 2 / 3 / np.sqrt(9.80665 / 1.8)       # 1 g across a 1.8 m body, toy 16.2
TAU_FAIL = 0.0609                               # first impairment, toy 16.2 (range 0.044 to 0.092)
FACULTIES = [                                   # name, seconds needed, where the study takes it from
    ("throat passage (section 15)", 20.0, "toy 15.4"),
    ("throat opening (section 15)", 3.6, "toy 15.4"),
    ("global broadcast (section 5)", 0.300, "section 5"),
    ("feedback loop, first complete (section 26)", 0.135, "100 ms sweep + 35 ms, section 26"),
    ("one gamma cycle (section 1)", 0.025, "section 1"),
    ("one synapse", 0.001, "section 16"),
    ("brain's electric field settles (section 4)", 0.15 / C, "15 cm at light speed"),
]
BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"


def last_start(T, fail=TAU_FAIL):
    return T + fail


def reach(tau, v, fail=TAU_FAIL):
    """Largest separation (m) over which a there-and-back signal still completes."""
    return v * np.clip(tau - fail, 0, None) / 2


def patches(tau, v, area=0.2, fail=TAU_FAIL):
    """Separate patches of a 0.2 m^2 cortical sheet that can still each close a loop."""
    d = reach(tau, v, fail)
    with np.errstate(divide="ignore"):
        return np.maximum(1.0, area / np.maximum(d, 1e-9) ** 2)


def zeno_total(p, tau0, tau1):
    """Steps completed from tau0 to tau1 if the rate is (tau0/tau)^p steps per second."""
    if abs(p - 1) < 1e-12:
        return tau0 * np.log(tau0 / tau1)
    return tau0 ** p * (tau0 ** (1 - p) - tau1 ** (1 - p)) / (1 - p)


def main(quick=False):
    window = TAU_FELT - TAU_FAIL
    print(f"Tides first felt {TAU_FELT * 1e3:.0f} ms before the end, nerve tissue fails {TAU_FAIL * 1e3:.0f} ms before it:")
    print(f"  a window of {window * 1e3:.0f} ms, the same for every hole large enough to be entered awake")
    print("Last start of each faculty, before the singularity:")
    for name, T, src in FACULTIES:
        fits = window / T
        verdict = "never completes once the tides are felt" if fits < 1 else f"completes {fits:.3g} times in the window"
        print(f"  {name:45s} {last_start(T):9.4g} s   {verdict}   [{src}]")
    print("  So on broadcast theories the stretching is never consciously felt: the last complete")
    print(f"  moment has to begin {(last_start(0.3) - TAU_FELT) * 1e3:.0f} ms before there is anything to feel.")
    for fail in (0.044, 0.092):
        print(f"  with the failure time at {fail * 1e3:.0f} ms the window is {(TAU_FELT - fail) * 1e3:.0f} ms, still under 270 to 300 ms")
    print("  On loop theories (135 ms) one moment of it fits. That is a real disagreement between them.")

    print("\nSection 16 says the tunnel framework predicts a throat in the last 290 ms. Its own clock says no:")
    print(f"  the throat needs 3.6 s to open and 20.0 s to pass, {3.6 / TAU_FELT:.0f} and {20 / TAU_FELT:.0f} times the time there is.")
    print(f"  Even if tissue failure opened it at once, the viewpoint moves {0.5 * TAU_FAIL:.3f} of a throat radius in {TAU_FAIL * 1e3:.0f} ms.")

    print("\nHow far apart two regions can be and still answer each other (round trip)")
    # conduction velocities of Swadlow (1990), as section 5 uses them
    speeds = {"slowest class, 1.31 m/s": 1.31, "median efferent, 2.15 m/s": 2.15, "fast fibres, 12.9 m/s": 12.92}
    for name, v in speeds.items():
        print("  " + f"{name:28s}" + "  ".join(f"{t * 1e3:.0f} ms left: {reach(t, v) * 100:7.2f} cm" for t in (0.361, 0.286, 0.1, 0.07)))

    print("\nThe Zeno mind: could thought speed up without limit and never run out?")
    planck = 5.39e-44
    for name, p in (("light squeezed sideways", 2 / 3), ("energy stored in the shear, per horizon volume", -1.0),
                    ("the rate that would be needed", 1.0)):
        tot = zeno_total(p, 1.0, planck)
        print(f"  rate ~ tau^{-p:+.2f}  {name:46s} last second is worth {tot:.3g} seconds of thought")
    ops = 2 * 1.4 * C ** 2 * 28.2 / (np.pi * HBAR)
    print(f"  absolute ceiling for 1.4 kg over 28 s (Margolus-Levitin): {ops:.1e} steps, finite")
    print("  The best the collapse supplies is 2/3, short of 1, so the last second is worth 3 and not infinity.")
    print("  People falling 31 m judged it 36 % longer but resolved no more detail (Stetson et al. 2007).")

    fig, ax = plt.subplots(1, 3, figsize=(16.2, 4.8), gridspec_kw=dict(width_ratios=[1.35, 1, 1]))
    a = ax[0]
    for i, (name, T, _) in enumerate(FACULTIES):
        t0 = last_start(T)
        fits = T <= window
        a.plot([t0, TAU_FAIL], [i, i], color=BLUE if fits else ORANGE, lw=7, solid_capstyle="butt")
        a.text(45, i - 0.36, name, fontsize=8, va="center", ha="left")
    a.plot([TAU_FAIL] * 2, [5, 6], "|", color=BLUE, ms=9, mew=3)
    a.axvline(TAU_FELT, color="k", lw=1, ls="--")
    a.axvline(TAU_FAIL, color="k", lw=1)
    a.text(TAU_FELT * 1.06, -0.45, "tides first felt", fontsize=8, ha="right", va="center")
    a.text(TAU_FAIL * 0.93, -0.45, "nerves\nfail", fontsize=8, ha="left", va="center")
    a.set_xscale("log")
    a.set(xlim=(55, 0.03), ylim=(6.6, -0.95), yticks=[], xlabel="seconds left before the singularity",
          title="When each faculty must start its last full run\n(orange: before there are any tides to feel)")
    a.title.set_fontsize(10)
    b = ax[1]
    tt = np.linspace(TAU_FAIL + 1e-4, 0.4, 400)
    for (name, v), col in zip(speeds.items(), (BLUE, ORANGE, AQUA)):
        b.semilogy(tt * 1e3, patches(tt, v), color=col, lw=2, label=name)
    b.axvline(TAU_FELT * 1e3, color="k", lw=1, ls="--")
    b.invert_xaxis()
    b.set(xlabel="milliseconds left", ylabel="patches that can still answer themselves",
          title="One brain becomes many small loops", ylim=(0.8, 1e8))
    b.legend(fontsize=8, frameon=False, loc="upper center")
    d = ax[2]
    taus = np.logspace(0, -12, 200)
    for p, lab, col in ((1.0, "needed for endless thought", ORANGE), (2 / 3, "best the collapse supplies", BLUE),
                        (0.0, "ordinary clock", AQUA)):
        d.semilogx(taus, [zeno_total(p, 1.0, x) for x in taus], color=col, lw=2, label=lab)
    d.invert_xaxis()
    d.set(xlabel="seconds left", ylabel="seconds of thought completed", title="The Zeno mind fails: 3, not infinity", ylim=(0, 14))
    d.legend(fontsize=8, frameon=False)
    for q in ax:
        q.spines[["top", "right"]].set_visible(False)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
