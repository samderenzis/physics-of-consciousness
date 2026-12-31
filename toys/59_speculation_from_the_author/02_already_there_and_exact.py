"""Level 2 - something that emerges, was there already, and never varies: three pieces of ordinary physics.
Status: [Speculative].

The physics of every block is established. Reading any of it as mind and matter is not.

Block 1, it emerges here and nothing was added. In the hot early universe there were four
massless force fields and four Higgs components, and no photon. As the universe cooled past the
electroweak crossover the same pieces regrouped, and light as we know it is one of the results.

Block 2, what sharing a root gives. One state is written with a matter side and an inner side.
Read off either side alone, the list of weights is the same, with no signal between them. Stir
one side and the other does not notice: matching for free, and no messages.

Block 3, emergent and exact. Electrons on a small sheet with dirt (the Qi-Wu-Zhang model): the
energy gap differs in every sheet, while the winding of the whole sheet, a Bott index, stays the
same whole number until it goes altogether. In real sheets this number sets a resistance that
came out the same in two materials to 8.6 parts in 100 billion (Janssen et al. 2011). Block 4
prices the test in people: how many, each measured twice, would show that a level is the same.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import left_over, np, plt, quick_flag, rng, savefig, toy_title  # noqa: E402

G2 = 0.652          # weak coupling at the Z mass
G1 = 0.357          # hypercharge coupling at the Z mass
VEV = 246.22        # GeV, today
T_CROSS = 159.6     # GeV, D'Onofrio & Rummukainen 2016


def neutral_masses(vev):
    """Masses in GeV and make-up of the two neutral force fields at Higgs value vev."""
    m2 = 0.25 * vev**2 * np.array([[G2 * G2, -G2 * G1], [-G2 * G1, G1 * G1]])
    values, vectors = np.linalg.eigh(m2)
    return np.sqrt(np.clip(values, 0, None)), vectors


def vev_at(temperature):
    """Simplest cooling curve: v falls to zero at the crossover. The real one is smooth over 5 GeV."""
    return VEV * np.sqrt(np.clip(1 - (temperature / T_CROSS) ** 2, 0, None))


def regrouping_block():
    """Count the moving parts before and after, and print what the photon is made of."""
    before = {"four massless force fields": 4 * 2, "Higgs components": 4}
    after = {"photon": 2, "W+ and W-": 2 * 3, "Z": 3, "Higgs particle": 1}
    print("Moving parts, hot universe:  ", before, "total", sum(before.values()))
    print("Moving parts, universe today:", after, "total", sum(after.values()))
    masses, vectors = neutral_masses(VEV)
    photon = vectors[:, 0] ** 2
    print(f"  photon: mass {'zero' if masses[0] < 1e-5 else f'{masses[0]:.1e} GeV'}, {100 * photon[1]:.0f} % hypercharge field and "
          f"{100 * photon[0]:.0f} % third weak field")
    print(f"  Z: mass {masses[1]:.1f} GeV; W: mass {0.5 * G2 * VEV:.1f} GeV")
    print("  Nothing was added. The photon exists as a separate thing only in the cold universe,")
    print("  and it is made wholly of what was there before.\n")
    return sum(before.values()) - sum(after.values())


def two_readings_block(size_matter, size_inner, generator):
    """One root state, two sides: equal lists of weights, and no message between them."""
    root = generator.normal(size=(size_matter, size_inner)) + 1j * generator.normal(size=(size_matter, size_inner))
    root /= np.linalg.norm(root)
    matter = root @ root.conj().T
    inner = root.T @ root.conj()
    w_matter = np.sort(np.linalg.eigvalsh(matter))[::-1]
    w_inner = np.sort(np.linalg.eigvalsh(inner))[::-1]
    n = min(size_matter, size_inner)
    gap = float(np.max(np.abs(w_matter[:n] - w_inner[:n])))
    q, _ = np.linalg.qr(generator.normal(size=(size_matter, size_matter))
                        + 1j * generator.normal(size=(size_matter, size_matter)))
    changed = q @ root
    noticed = float(np.max(np.abs(changed.T @ changed.conj() - inner)))
    moved = float(np.max(np.abs(changed @ changed.conj().T - matter)))
    print(f"One root with a {size_matter}-way matter side and a {size_inner}-way inner side:")
    print(f"  largest weights, matter side: {np.round(w_matter[:4], 4)}")
    print(f"  largest weights, inner side:  {np.round(w_inner[:4], 4)}")
    print(f"  largest difference between the two lists: {left_over(gap)}")
    print(f"  the matter side can hold at most {n} non-zero weights, however large it is")
    print(f"  now stir the matter side: it changes by up to {moved:.3f}, the inner side: {left_over(noticed)}")
    print("  Matching without contact, and no message.\n")
    return w_matter, w_inner


SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]], complex)
SZ = np.array([[1, 0], [0, -1]], complex)


def hamiltonian(side, mass, dirt, generator):
    """Qi-Wu-Zhang model on a side x side torus with random on-site energies up to dirt/2."""
    n = side * side
    h = np.zeros((2 * n, 2 * n), complex)
    hop_x = (SZ - 1j * SX) / 2
    hop_y = (SZ - 1j * SY) / 2
    noise = dirt * (generator.random(n) - 0.5)
    for x in range(side):
        for y in range(side):
            i = x * side + y
            h[2 * i:2 * i + 2, 2 * i:2 * i + 2] = mass * SZ + noise[i] * np.eye(2)
            for j, hop in ((((x + 1) % side) * side + y, hop_x), (x * side + (y + 1) % side, hop_y)):
                h[2 * j:2 * j + 2, 2 * i:2 * i + 2] += hop
                h[2 * i:2 * i + 2, 2 * j:2 * j + 2] += hop.conj().T
    return h


def winding_and_gap(side, mass, dirt, generator):
    """Bott index of the lower half of the levels, and the energy gap above them."""
    n = side * side
    levels, states = np.linalg.eigh(hamiltonian(side, mass, dirt, generator))
    low = states[:, :n]
    xs = np.repeat(np.repeat(np.arange(side), side), 2)
    ys = np.repeat(np.tile(np.arange(side), side), 2)
    u = low.conj().T @ (np.exp(2j * np.pi * xs / side)[:, None] * low)
    v = low.conj().T @ (np.exp(2j * np.pi * ys / side)[:, None] * low)
    loop = v @ u @ v.conj().T @ u.conj().T
    index = np.sum(np.angle(np.linalg.eigvals(loop))) / (2 * np.pi)
    return index, levels[n] - levels[n - 1]


def dirt_block(side, sheets, dirts):
    """Winding and gap over many random sheets at each amount of dirt."""
    rows = []
    print(f"{sheets} sheets of {side} by {side} sites at each amount of dirt:\n")
    print("  dirt   gap, mean   gap, spread   winding -1 or 1 in   other")
    for k, dirt in enumerate(dirts):
        got = [winding_and_gap(side, 1.0, dirt, rng(100 + 37 * k + s)) for s in range(sheets)]
        wind = np.array([g[0] for g in got])
        gaps = np.array([g[1] for g in got])
        kept = float(np.mean(np.abs(np.abs(wind) - 1) < 1e-6))
        rows.append((dirt, gaps.mean(), gaps.std(), kept))
        print(f"  {dirt:<7.1f}{gaps.mean():<12.3f}{gaps.std():<14.3f}{100 * kept:<21.0f}{100 * (1 - kept):.0f} %")
    print("  The gap is different in every sheet. The winding is a whole number, the same in")
    print("  every sheet while it lasts, and it does not fade: a sheet has all of it or none.\n")
    return np.array(rows)


def people_needed(limit, error, power_draws, generator):
    """People measured twice, needed to put a one-sided 95 % ceiling below limit when the true spread is 0.

    Between-person variance is estimated by the covariance of the two measurements.
    """
    for people in (20, 30, 45, 70, 100, 150, 220, 330, 500, 750, 1100, 1700, 2500, 4000, 6000):
        a = generator.normal(0, error, (power_draws, people))
        b = generator.normal(0, error, (power_draws, people))
        cov = np.sum((a - a.mean(1, keepdims=True)) * (b - b.mean(1, keepdims=True)), 1) / (people - 1)
        ceiling = cov + 1.645 * np.sqrt((error**4 + 2 * error**2 * limit**2 + 2 * limit**4) / (people - 1))
        if np.mean(ceiling < limit**2) >= 0.8:
            return people
    return None


def sameness_block(draws):
    """Price of showing that a level is the same in everyone."""
    print("People needed, each measured twice, to show the true spread is below a limit")
    print("(80 % power, 95 % ceiling, spread and error as % of the level):\n")
    print("  measurement error   spread below 10 %   below 5 %   below 3 %")
    table = {}
    for error in (5, 10, 15):
        row = [people_needed(limit, error, draws, rng(9000 + error + limit)) for limit in (10, 5, 3)]
        table[error] = row
        print(f"  {error:<20}{str(row[0]):<20}{str(row[1]):<12}{row[2]}")
    print("\n  Ordinary brain measures vary between people by far more than that, so a level")
    print("  that did not would stand out.\n")
    return table


def main(quick=False):
    print(toy_title(__file__))
    print()
    left_over = regrouping_block()
    print(f"Parts gained or lost in the regrouping: {left_over}\n")
    w_matter, w_inner = two_readings_block(24, 8, rng(1))
    side, sheets = (8, 6) if quick else (12, 40)
    dirts = (0.0, 2.0, 6.0) if quick else (0.0, 1.0, 2.0, 3.0, 4.0, 5.0, 6.0, 8.0, 10.0)
    rows = dirt_block(side, sheets, dirts)
    table = sameness_block(200 if quick else 2000)
    print(f"Cheapest useful version: {table[10][1]} people at 10 % error for a 5 % limit.\n")
    if quick:
        return
    temps = np.linspace(0, 200, 400)
    z_mass = [neutral_masses(vev_at(t))[0][1] for t in temps]
    ph_mass = [neutral_masses(vev_at(t))[0][0] for t in temps]
    fig, axes = plt.subplots(1, 3, figsize=(15.5, 4.4))
    axes[0].plot(temps, z_mass, label="Z", color="#b5482a")
    axes[0].plot(temps, 0.5 * G2 * vev_at(temps), label="W", color="#d9a441")
    cold = temps < T_CROSS
    axes[0].plot(temps[cold], np.array(ph_mass)[cold], label="photon", color="#2a6f97", lw=2.5)
    axes[0].plot(temps[~cold], np.zeros((~cold).sum()), label="four massless fields, no photon", color="k", lw=2.5, ls=":")
    axes[0].axvspan(157, 162, color="grey", alpha=0.3, label="crossover")
    axes[0].invert_xaxis()
    axes[0].set_xlabel("temperature of the universe, GeV (time runs right)")
    axes[0].set_ylabel("mass, GeV")
    axes[0].set_title("Light appears as its own thing, from old parts")
    axes[0].legend(fontsize=8)
    idx = np.arange(8)
    axes[1].bar(idx - 0.2, w_matter[:8], width=0.4, label="read from the matter side", color="#2a6f97")
    axes[1].bar(idx + 0.2, w_inner[:8], width=0.4, label="read from the inner side", color="#b5482a")
    axes[1].set_xlabel("which weight")
    axes[1].set_ylabel("size")
    axes[1].set_title("One root, two readings, one list")
    axes[1].legend(fontsize=8)
    ax = axes[2]
    ax.errorbar(rows[:, 0], rows[:, 1] / rows[0, 1], rows[:, 2] / rows[0, 1], fmt="o-", capsize=3,
                color="#b5482a", label="energy gap: fades, and differs sheet to sheet")
    ax.plot(rows[:, 0], rows[:, 3], "s-", color="#2a6f97", label="share of sheets with the exact winding")
    ax.set_xlabel("amount of dirt")
    ax.set_ylabel("share of the clean value")
    ax.set_title("Emergent, and yet exactly the same until it goes")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
