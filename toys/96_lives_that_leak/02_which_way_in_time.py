"""Level 2 - Why only the dead? A shared thing lets the living in first.
Status: [Proposed here] Swings that pass their motion on and lose it with time are established. That a life leaves a mark in a shared thing is this study's play.

MEASURED. Of more than 2,000 children's cases on file, 37 are of someone who died after the child was born (Greyson 2021). The middle time
between the two lives runs from 4 months among the Haida to 141 in the United States (Stevenson 1986, through the Psi Encyclopedia).
BORROWED. Swings that touch one another through the places they hang from, with loss.
STRETCHED. A life is a swing with its own tone, hung on a shared ring for 60 years. When it ends, what it was stays and fades. Each life's share is
kept under its own label, so the program never says who leaks into whom. Dull twin: a mark that is gone within weeks.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from scipy.linalg import expm  # noqa: E402
from _common import np, plt, quick_flag, rng, toy_title  # noqa: E402
from _weird import BLUE, INK, ORANGE, SOFT, faint_grid, finish  # noqa: E402

LIFE, PLACES, EVERY, STEP, STRONG = 60.0, 24, 2.5, 0.5, 0.25
GAPS = {"Haida": 4, "Druze": 8, "India": 12, "Sri Lanka": 16, "Burma": 21, "Igbo": 34, "United States": 141}     # months, middle case


def timeless(reach, offset, lives=700):
    """Lives all present at once, touching more the nearer their dates. Whose life does each strong leak come from?"""
    r = rng(offset)
    born = np.sort(r.uniform(0, lives * EVERY, lives))
    table = np.exp(-abs(born[:, None] - born[None]) / reach)
    np.fill_diagonal(table, r.uniform(-1, 1, lives) * 100 * reach / EVERY)
    v = np.linalg.eigh(table)[1] ** 2
    p = v @ v.T
    np.fill_diagonal(p, 0)
    mid = (born > 300) & (born < born[-1] - 300)
    s = np.flatnonzero(mid & (p.sum(1) >= STRONG))
    return born[s] - born[p[s].argmax(1)]


def marks(width, fade, offset, lives, open_for=None):
    """One history of lives on a ring. Returns, for each life counted, its table of shares: over all its years, before 7, and after 30."""
    r = rng(offset)
    born = np.round(np.cumsum(r.exponential(EVERY, lives)) / STEP) * STEP
    place, tone = r.integers(0, PLACES, lives), r.uniform(-width / 2, width / 2, lives)
    ground, loss = r.uniform(-width / 2, width / 2, PLACES), (0.5 / fade if fade else 0.0)
    here, wave, nxt, t, last = np.zeros(0, int), np.zeros((PLACES, lives), complex), 0, born[0], None
    total = np.zeros((3, lives, lives))
    at = np.arange(PLACES)
    while t < born[-1]:
        new = []
        while nxt < lives and born[nxt] <= t:
            new.append(nxt)
            nxt += 1
        if new:
            row = np.zeros((len(new), lives), complex)
            row[range(len(new)), new] = 1
            wave, here = np.vstack([wave, row]), np.r_[here, new].astype(int)
        age = t - born[here]
        keep = age < LIFE + 5 * fade
        wave, here, age = np.vstack([wave[:PLACES], wave[PLACES:][keep]]), here[keep], age[keep]
        over = age >= LIFE
        touch = over | (age < (open_for or LIFE))
        now = (tuple(here), tuple(over), tuple(touch))
        if now != last:
            last, n, q = now, PLACES + len(here), PLACES + np.arange(len(here))
            table = np.zeros((n, n), complex)
            table[np.arange(n), np.arange(n)] = np.r_[ground - 1j * loss, tone[here] - 1j * loss * over]
            table[at, (at + 1) % PLACES] = table[(at + 1) % PLACES, at] = 1
            table[q, place[here]] = table[place[here], q] = touch
            step = expm(-1j * table * STEP)
        wave = step @ wave
        live = np.flatnonzero(~over)
        e = abs(wave[PLACES + live]) ** 2
        e /= e.sum(1, keepdims=True)
        for k, want in enumerate((age[live] >= 0, age[live] < 7, age[live] >= 30)):
            total[k, here[live[want]]] += e[want]
        t += STEP
    count = np.flatnonzero((born < born[-1] - LIFE) & (born > born[0] + 2 * LIFE))
    out = []
    for p in total:
        p = p[count] / p[count].sum(1, keepdims=True)
        p[np.arange(len(count)), count] = 0
        out.append(p)
    return born, count, out


def histories(width, fade, offset, runs, lives=260, open_for=None):
    """Several histories put together: foreign share, top donor's share, born how much earlier, share under 7, share after 30, share from ended lives."""
    got = []
    for k in range(runs):
        born, count, (p, young, old) = marks(width, fade, offset + k, lives, open_for)
        ended = born[count][:, None] - born[None] >= LIFE
        got.append((p.sum(1), p.max(1), born[count] - born[p.argmax(1)], young.sum(1), old.sum(1), (p * ended).sum(1)))
    return [np.concatenate(x) for x in zip(*got)]


def kinds(ahead):
    """Share of donors whose life was over, was going on, or had not begun when this one began."""
    return [float((ahead >= LIFE).mean()), float(((ahead < LIFE) & (ahead >= 0)).mean()), float((ahead < 0).mean())]


def main(quick=False):
    print(toy_title(__file__))
    runs, lives = (1, 200) if quick else (4, 260)
    say = lambda k: f"over {100 * k[0]:3.0f} %, under way {100 * k[1]:3.0f} %, not yet begun {100 * k[2]:3.0f} %"  # noqa: E731
    bars = {}
    print("whose life is the strong leak from, at the moment the new life begins?")
    for reach in (10, 100):
        a = np.concatenate([timeless(reach, 9910 + k) for k in range(2 if quick else 8)])
        print(f"  all lives at once, touching within about {reach:3d} years: {say(kinds(a))}   ({len(a)} leaks)")
        bars[f"all at once,\nreach {reach} years"] = kinds(a)
    cases = [(20, 0.1, None), (20, 10, None), (20, 50, None), (20, 50, 5), (20, 0, None)] if not quick else [(20, 0.1, None), (20, 10, None)]
    for width, fade, open_for in cases:
        f, top, ahead, young, old, ended = histories(width, fade, 9920, runs, lives, open_for)
        s = f >= STRONG
        name = (f"mark fades in {fade:g} years" if fade else "the ring itself never forgets") + (f", open only to age {open_for}" if open_for else "")
        print(f"  {name}: {say(kinds(ahead[s]))}   ({s.sum()} of {len(s)} lives, one donor gives half in {100 * (top[s] >= f[s] / 2).mean():.0f} %)")
        print(f"      share from ended lives {100 * ended.mean():.2f} %. Foreign share before age 7: {100 * young.mean():.1f} %, after 30: {100 * old.mean():.1f} %")
        if fade > 1:
            bars[f"mark, {fade} years" + (f",\nopen to age {open_for}" if open_for else "")] = kinds(ahead[s])
    print(f"on file: {37} of more than 2,000 died after the child was born, under {100 * 37 / 2000:.1f} %")

    print("\nsum: what would it take? Ended lives leave marks that fade in T years, and the living are open for the first w years only.")
    fade = 15 / 12 / np.log(2)
    print(f"  half the gaps are under 15 months, so T is about {fade:.1f} years")
    for w in (5, 1, 0.1):
        print(f"  open for {w:g} years: {100 * 2 * w / (2 * w + fade):.0f} % of donors would be other living children")
    share = 37 / 2000
    print(f"  to keep that under {100 * share:.1f} %, a life could be open for only {365 * share / (1 - share) * fade / 2:.0f} days")
    print(f"  a check: if 20 cases passed a fair test and none was of a living person, the living would be under {100 * (1 - 0.05 ** (1 / 20)):.0f} % of donors")
    lo, hi = min(GAPS.values()), max(GAPS.values())
    print(f"one clock? Middle gaps from {lo} to {hi} months, {hi / lo:.0f} times apart. The mark allowed 3")

    fig, ax = plt.subplots(1, 2, figsize=(13.5, 6.4), gridspec_kw={"width_ratios": [1.35, 1]})
    left = np.zeros(len(bars))
    y = np.arange(len(bars))[::-1]
    for k, (col, word) in enumerate(((ORANGE, "over"), (BLUE, "under way"), ("#b9c7d6", "not yet begun"))):
        v = 100 * np.array([b[k] for b in bars.values()])
        ax[0].barh(y, v, left=left, color=col, label=word, height=0.62)
        left = left + v
    ax[0].barh([-1], [98.15], color=ORANGE, height=0.62)
    ax[0].barh([-1], [1.85], left=98.15, color=BLUE, height=0.62)
    ax[0].set_yticks(list(y) + [-1], list(bars) + ["children's cases\non file"])
    ax[0].axhline(-0.5, color=SOFT, lw=1)
    ax[0].set(xlim=(0, 100), xlabel="whose life it was, when the new life began (%)", title="The toys leak from the living. The cases don't")
    ax[0].legend(ncol=3, loc="upper center", bbox_to_anchor=(0.45, -0.13))
    names = list(GAPS)
    ax[1].barh(range(len(names))[::-1], [GAPS[n] for n in names], color=ORANGE, height=0.62)
    for i, n in enumerate(names):
        ax[1].text(GAPS[n] + 2, len(names) - 1 - i, GAPS[n], va="center", color=INK)
    ax[1].set_yticks(range(len(names))[::-1], names)
    ax[1].set(xlabel="middle gap between the two lives (months)", xlim=(0, 160), title="And no one clock fits the gaps")
    faint_grid(ax[1], "x")
    finish(fig, __file__, "If lives can leak, the living should leak into each other first", 84)


if __name__ == "__main__":
    main(quick=quick_flag())
