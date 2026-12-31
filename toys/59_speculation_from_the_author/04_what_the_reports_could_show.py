"""Level 4 - what psychic and near-death reports could show, and the price of finding out.
Status: [Contested].

The counts are published. The designs and their prices are Proposed here.

The author supposes that people who seem to read the past, present or future may be perceiving
a level where spacetime does not matter. That predicts the same accuracy for all three. Block 1
lays out the record, block 2 prices the test that would tell, and block 3 counts the address:
if every event is equally present, something has to pick out one.

The author also supposes that near-death experiences may offer real data. Block 4 follows the
losses in two hospital studies from cardiac arrest to witness, and prices a hidden-picture
test. Block 5 says what a run of misses rules out. Block 6 takes the author's own doubt, a real
tunnel or simply a barrier: a thing that is really there should turn up at about the same rate
in people with different pictures in their heads.
"""
import os
import sys
from math import comb

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, savefig, toy_title  # noqa: E402

Z_ALPHA = 2.576     # one-sided 0.005
Z_POWER = 0.842     # 80 %
EXISTING = (0.37, 0.19, 0.54, 22)   # effect, low, high, studies
LATER = (0.30, 0.13, 0.47, 17)
IN_ADVANCE = (("Kekecs et al. 2023", 37836, 0.4989), ("Walleczek et al. 2025, study 1", 37836, 0.4948),
              ("Walleczek et al. 2025, study 2", 127000, 0.4965), ("Walleczek et al. 2025, study 3", 217800, 0.5007))


def record_block():
    """The meta-analysis and the preregistered tests, side by side."""
    se = [(r[2] - r[1]) / (2 * 1.96) for r in (EXISTING, LATER)]
    gap = EXISTING[0] - LATER[0]
    se_gap = float(np.hypot(*se))
    print("Remote viewing, 36 studies, none registered in advance (effect sizes):")
    print(f"  target already existed: {EXISTING[0]:.2f} ({EXISTING[1]:.2f} to {EXISTING[2]:.2f}), {EXISTING[3]} results")
    print(f"  target chosen later:    {LATER[0]:.2f} ({LATER[1]:.2f} to {LATER[2]:.2f}), {LATER[3]} results")
    print(f"  difference {gap:.2f}, give or take {1.96 * se_gap:.2f}: equal, but so roughly that the future")
    print(f"  could be anything from {gap + 1.96 * se_gap:.2f} worse to {1.96 * se_gap - gap:.2f} better\n")
    print("Guessing a future random event, registered in advance (chance is 50 %):")
    hits = trials = 0
    for name, n, rate in IN_ADVANCE:
        hits += n * rate
        trials += n
        print(f"  {name:<33}{n:>8,} trials   {100 * rate:.2f} %")
    pooled = hits / trials
    err = 0.5 / np.sqrt(trials)
    top = pooled + 1.96 * err
    print(f"  together {trials:,} trials at {100 * pooled:.2f} %, so any gain is under {100 * max(top - 0.5, 0):.2f} points\n")
    return pooled, err


def trials_for_drop(rate, chance, share):
    """Trials per arm to tell rate from chance + share*(rate-chance) in two equal arms."""
    other = chance + share * (rate - chance)
    spread = np.sqrt(rate * (1 - rate) + other * (1 - other))
    return int(np.ceil(((Z_ALPHA + Z_POWER) * spread / (rate - other)) ** 2))


def price_block():
    """Trials per arm, for four hit rates in a one-in-four task."""
    print("Trials in each arm (existing target, later target), one-in-four task, to tell")
    print("'the same for the future' from 'chance for the future':\n")
    print("  hit rate on existing targets   trials per arm   to see a drop of half")
    out = {}
    for rate in (0.28, 0.32, 0.38, 0.45):
        out[rate] = (trials_for_drop(rate, 0.25, 0.0), trials_for_drop(rate, 0.25, 0.5))
        print(f"  {100 * rate:<31.0f}{out[rate][0]:<17,}{out[rate][1]:,}")
    print("\n  If existing targets are not hit above chance in the first place, nothing is learned")
    print("  about time. That arm has to work before the other means anything.\n")
    return out


def address_block():
    """Bits needed to name one event, against bits a session is claimed to deliver."""
    earth_patches = 5.1e14 / 100          # Earth's surface in 10 m squares
    cases = (("one second in the last 24 hours, one 10 m patch of Earth", 86400 * earth_patches),
             ("one minute in a lifetime, one patch of Earth", 80 * 525960 * earth_patches),
             ("one minute in all history and the next 5,000 years", 10000 * 525960 * earth_patches),
             ("one second since the Big Bang, one patch of Earth", 4.35e17 * earth_patches))
    p, k = 0.32, 4
    per_trial = np.log2(k) + p * np.log2(p) + (1 - p) * np.log2((1 - p) / (k - 1))
    print("Address needed to pick out one event if all are equally present:\n")
    bits = []
    for name, count in cases:
        b = float(np.log2(count))
        bits.append(b)
        print(f"  {name:<58}{b:5.0f} bits")
    print(f"\n  A 32 % hit rate in a one-in-four task delivers {per_trial:.3f} bits a trial. If the address had")
    print(f"  to come through the same way, the second row would take {bits[1] / per_trial:,.0f} trials.")
    print("  So the choosing cannot be done by the perceiving. It has to be done by something else:")
    print("  a question, a person, a link already there.\n")
    return bits, per_trial


ARRESTS_2 = 567      # AWARE II, Parnia et al. 2023
SURVIVED_2 = 53
INTERVIEWED_2 = 28
RECALLED_2 = 6
ARRESTS_1 = 2060     # AWARE, Parnia et al. 2014
DEEP_INTERVIEWS_1 = 101
SAW_OR_HEARD_1 = 2
JAPAN = 22           # Tachibana's interviews, in the 2014 Japanese and Western comparison
JAPAN_TUNNEL, JAPAN_BORDER = 1, 12
DUTCH, DUTCH_TUNNEL = 62, 19               # van Lommel et al. 2001
CHINA, CHINA_TUNNEL = 23, 6                # Xue et al. 2026, online sample, caves counted as tunnels
BELGIAN, BELGIAN_BORDER = 140, 86          # Charland-Verville et al. 2014, 61 %
SAFE, SAFE_BORDER = 50, 31                 # same study, no danger to life, 62 %


def tail(n, k, p):
    """Chance of k or more hits in n tries at chance p."""
    return float(sum(comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k, n + 1)))


def losses_block():
    """From arrests to witnesses."""
    print("AWARE II: ", f"{ARRESTS_2} arrests, {SURVIVED_2} survived, {INTERVIEWED_2} interviewed, "
          f"{RECALLED_2} with a full near-death recall, 0 named the picture")
    print("AWARE:    ", f"{ARRESTS_1:,} arrests, {DEEP_INTERVIEWS_1} interviewed in depth, "
          f"{SAW_OR_HEARD_1} recalled seeing or hearing real events")
    witnesses = SAW_OR_HEARD_1 / DEEP_INTERVIEWS_1
    per_arrest = INTERVIEWED_2 / ARRESTS_2 * witnesses
    print(f"  interviews per arrest: {100 * INTERVIEWED_2 / ARRESTS_2:.1f} %; "
          f"witnesses per interview: {100 * witnesses:.1f} %")
    print(f"  so about one witness in {1 / per_arrest:,.0f} arrests\n")
    return per_arrest


def smallest_test(see, guess):
    """Fewest witnesses, and hits needed, for luck below 0.001 and 90 % power when a share `see` truly see."""
    truth = see + (1 - see) * guess
    for n in range(1, 400):
        for k in range(1, n + 1):
            if tail(n, k, guess) < 0.001:
                if tail(n, k, truth) >= 0.9:
                    return n, k
                break
    return None, None


def design_block(per_arrest):
    """Witnesses and arrests needed at three true rates of seeing."""
    guess = 1 / 100
    print("Target drawn at random from 100, luck held below 1 in 1,000, 90 % chance of success:\n")
    print("  share who truly see it   witnesses   hits needed   arrests")
    rows = []
    for see in (0.9, 0.5, 0.2, 0.1):
        n, k = smallest_test(see, guess)
        rows.append((see, n, k, n / per_arrest))
        print(f"  {100 * see:<25.0f}{n:<12}{k:<14}{n / per_arrest:,.0f}")
    print("\n  Witnesses, not technology, are what is short. Two right answers from different people")
    print(f"  would already be luck only {tail(4, 2, guess):.5f} of the time among 4.\n")
    return rows


def ruled_out_block():
    """What no hit so far says, if a witness count is granted."""
    print("What a run of misses rules out (95 %):\n")
    print("  witnesses with no hit   share who see is below")
    for n in (1, 2, 6, 15, 30):
        print(f"  {n:<24}{100 * (1 - 0.05 ** (1 / n)):.0f} %")
    print("\n  AWARE II's 6 people with full recall did not all describe the room, so even the third")
    print("  row is generous. The studies so far have ruled out very little, for or against.\n")


def exact_test(a, n, b, m):
    """Fisher's exact test, two-sided: chance of a split this uneven if the rates are equal."""
    k = a + b
    odds = [comb(n, i) * comb(m, k - i) / comb(n + m, k) for i in range(max(0, k - m), min(n, k) + 1)]
    seen = comb(n, a) * comb(m, b) / comb(n + m, k)
    return float(sum(p for p in odds if p <= seen * (1 + 1e-9)))


def tunnel_or_barrier_block():
    """Does the tunnel, or the border, hold steady between cultures and between dangers?"""
    print("Tunnel or barrier? The same feature in different people:\n")
    rows = (("tunnel", "Japan", JAPAN_TUNNEL, JAPAN, "Netherlands", DUTCH_TUNNEL, DUTCH),
            ("tunnel", "China", CHINA_TUNNEL, CHINA, "Netherlands", DUTCH_TUNNEL, DUTCH),
            ("border", "Japan", JAPAN_BORDER, JAPAN, "Belgium", BELGIAN_BORDER, BELGIAN),
            ("border", "no danger", SAFE_BORDER, SAFE, "near death", BELGIAN_BORDER, BELGIAN))
    out = []
    for what, one, a, n, two, b, m in rows:
        p = exact_test(a, n, b, m)
        out.append((what, one, a / n, two, b / m, p))
        print(f"  {what}: {one} {a} of {n} ({100 * a / n:.0f} %), {two} {b} of {m} ({100 * b / m:.0f} %); "
              f"a gap this wide by luck {p:.2f}")
    print("\n  The tunnel is rare in one small Japanese sample and not in a Chinese one, and the border")
    print("  holds steady. That leans a little to a barrier. But the border is just as common in people")
    print("  who were in no danger, so it is not a sign of death being near. The groups were asked in")
    print("  different ways, and the Chinese sample chose itself online.\n")
    return out


def main(quick=False):
    print(toy_title(__file__))
    print()
    pooled, err = record_block()
    prices = price_block()
    bits, per_trial = address_block()
    print(f"In one line: {prices[0.32][0]:,} trials an arm settles it at 32 %, pooled future guessing stands at "
          f"{100 * pooled:.2f} %, and an address costs {bits[0]:.0f} bits or more against {per_trial:.3f} a trial.\n")
    per_arrest = losses_block()
    rows = design_block(per_arrest)
    ruled_out_block()
    compared = tunnel_or_barrier_block()
    if quick:
        return
    fig, axes = plt.subplots(2, 2, figsize=(11, 8.6))
    axes = axes.ravel()
    for y, (r, name) in enumerate(((LATER, "chosen later"), (EXISTING, "already existed"))):
        axes[0].errorbar(r[0], y, xerr=[[r[0] - r[1]], [r[2] - r[0]]], fmt="o", capsize=4, color="#2a6f97")
        axes[0].text(0.02, y + 0.12, name, fontsize=9)
    axes[0].axvline(0, color="grey", ls="--")
    axes[0].set_ylim(-0.5, 1.6)
    axes[0].set_yticks([])
    axes[0].set_xlabel("effect size (0 is chance)")
    axes[0].set_title("Remote viewing, not registered in advance", fontsize=10)
    for y, (name, n, rate) in enumerate(IN_ADVANCE):
        axes[1].errorbar(100 * rate, y, xerr=100 * 1.96 * 0.5 / np.sqrt(n), fmt="o", capsize=4, color="#b5482a")
        axes[1].text(50.75, y - 0.05, f"{n:,}", fontsize=8)
    axes[1].errorbar(100 * pooled, 4, xerr=196 * err, fmt="D", capsize=4, color="k")
    axes[1].text(50.75, 3.95, "all", fontsize=8)
    axes[1].axvline(50, color="grey", ls="--")
    axes[1].set_xlim(48.8, 51.4)
    axes[1].set_yticks([])
    axes[1].set_xlabel("% right about a future random event (50 is chance)")
    axes[1].set_title("Registered in advance", fontsize=10)
    x = np.arange(len(compared))
    axes[2].bar(x - 0.2, [100 * c[2] for c in compared], width=0.4, color="#d9a441")
    axes[2].bar(x + 0.2, [100 * c[4] for c in compared], width=0.4, color="#2a6f97")
    for i, c in enumerate(compared):
        axes[2].text(i - 0.2, 100 * c[2] + 1, c[1], ha="center", fontsize=8)
        axes[2].text(i + 0.2, 100 * c[4] + 1, c[3], ha="center", fontsize=8)
    axes[2].set_xticks(x, [c[0] for c in compared])
    axes[2].set_ylim(0, 80)
    axes[2].set_ylabel("% who report it")
    axes[2].set_title("The tunnel is unclear, the border holds steady", fontsize=10)
    axes[3].bar([f"{100 * r[0]:.0f} %" for r in rows], [r[3] for r in rows], color="#b5482a")
    for i, r in enumerate(rows):
        axes[3].text(i, r[3], f"{r[1]} people", ha="center", va="bottom", fontsize=8)
    axes[3].set_yscale("log")
    axes[3].set_ylim(1000, max(r[3] for r in rows) * 2)
    axes[3].axhline(ARRESTS_1, color="grey", ls="--")
    axes[3].text(-0.38, ARRESTS_1 * 0.6, "largest study\nso far", fontsize=7, color="white")
    axes[3].set_xlabel("share of witnesses who truly see the target")
    axes[3].set_ylabel("cardiac arrests needed")
    axes[3].set_title("The price of a fair test", fontsize=10)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
