"""Compute the exploratory equations on the sampler page, so its numbers are not hand-typed.

Not a gate and not run by CI. Every equation here was written for this study rather than
taken from the literature, each one joins a quantity from one area to a quantity from
another, and each is checked for whether it reduces to something known in the right limit.
Run it with: python3 tools/sampler_equations.py
"""
import math

LAMBDA_CSL = 1e-16          # the collapse rate usually quoted, per second
CSL_BOUND = 5.2e-13         # the measured upper bound at r_C = 1e-7 m, per second
ALPHA_BAND = 4.0            # Hz, the width of the alpha rhythm
THOUGHT_RATE = 10.0         # bits a second, this study's own figure
MEASURED_RATE = 0.0178      # bits a trial, the record's measured rate
CUP_JOULES = 0.05           # the energy in a thrown cup, from section 38


def collapse_coupling(bound=CSL_BOUND, base=LAMBDA_CSL):
    """How large a consciousness-dependent term the collapse bound still allows."""
    return bound / base - 1


def required_snr(rate=THOUGHT_RATE, band=ALPHA_BAND):
    """Signal-to-noise a channel of this bandwidth needs to carry this rate."""
    return 2 ** (rate / band) - 1


def release_interval(steering_watts, store=CUP_JOULES):
    """Seconds of quiet between releases, if a store fills at this rate."""
    return store / steering_watts


def main():
    print("Sampler equations: exploratory, written here, each joining two areas")
    print()

    print("1. A collapse rate that depends on how integrated a system is")
    print("   lambda_eff = lambda_CSL (1 + kappa Phi / Phi_0)")
    print("   Phi is integrated information, Phi_0 a reference value, kappa the coupling.")
    print("   Limit check: at Phi = 0 it becomes the ordinary collapse rate, as it must.")
    k = collapse_coupling()
    print(f"   The measured bound of {CSL_BOUND:.1e} per second against the usual "
          f"{LAMBDA_CSL:.0e}")
    print(f"   leaves kappa at most {k:,.0f} at Phi = Phi_0, so the term is bounded rather")
    print("   than excluded, and a system with large Phi is where it would show first.")
    print()

    print("2. The channel a fully accurate telepathy would need, in Shannon's form")
    print("   C = B log2(1 + S/N) >= R")
    print("   B is the bandwidth available, S/N the signal against the noise it arrives in,")
    print("   R the rate a thought carries.")
    snr = required_snr()
    print(f"   With B = {ALPHA_BAND:.0f} Hz and R = {THOUGHT_RATE:.0f} bits a second, the "
          f"signal must stand {snr:.2f} times its noise,")
    print(f"   which is {10 * math.log10(snr):.1f} dB and not a faint signal at all.")
    low = required_snr(MEASURED_RATE)
    print(f"   The record's measured {MEASURED_RATE} bits a trial corresponds to {low:.2e},")
    print(f"   so claim and record differ by a factor of {snr / low:,.0f} in signal-to-noise.")
    print("   Limit check: as S/N goes to zero the capacity goes to zero, as it must.")
    print()

    print("3. The two-component account of awareness, as an equation")
    print("   M(t) = a C + b A(t), with C constant and A(t) varying by state")
    print("   M is whatever is measured, C the constant component, A the varying one.")
    print("   Then Var(M) = b^2 Var(A): all the variance in any measure comes from A.")
    print("   Limit check: at b = 0 the measure is flat and so tests nothing, which is why")
    print("   a usable measure of C must be insensitive to A, and that is the hard part.")
    print()

    print("4. Build and release, as a stick-slip equation")
    print("   dQ/dt = s, release when Q >= Q_c, then Q returns to zero")
    print("   s is the rate a store fills, Q_c what it holds before letting go.")
    for s in (5e-7, 5e-8, 5e-9):
        secs = release_interval(s)
        print(f"   at s = {s:.0e} W and Q_c = {CUP_JOULES} J: one release every "
              f"{secs:,.0f} s, which is {secs / 3600:.1f} hours")
    print("   Limit check: as s goes to zero the interval goes to infinity, as it must.")
    print("   The model predicts a quiet interval set by the ratio and a size distribution")
    print("   with many small releases and few large ones, both of which are measurable.")
    print()

    print("5. A ground that shows itself only through a coarse-graining that fails")
    print("   O_ours = T[G], with T a coarse-graining of a ground state G")
    print("   O_ours is what we can measure, T the map that throws detail away.")
    print("   Limit check: where T keeps everything, our physics is the ground's physics and")
    print("   the picture adds nothing, so the proposal lives or dies on naming the scale at")
    print("   which T starts losing something, which is the test section 33 asks of it.")


if __name__ == "__main__":
    main()
