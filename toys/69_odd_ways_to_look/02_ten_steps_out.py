"""Level 2 - Running the stories backwards: how many steps out, how many steps home?

Status: [Proposed here] The order is the order told. Whether it is the order lived can't be known.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from itertools import combinations
from _common import np, plt, quick_flag, rng, toy_title
from _weird import BLUE, ORANGE, SOFT, INK, finish
from _odd import open_lists
r = rng(9102)
accounts = open_lists("open_lists_accounts.txt") + open_lists("open_lists_accounts_new.txt")
STATION = {
    "leave": ("body.float", "body.out", "body.ceiling", "body.self"),
    "scene": ("body.scene", "body.hearstaff", "body.kin", "body.follow"), "dark": ("dark.",), "tunnel": ("tunnel.",),
    "light": ("light.",), "feel": ("feel.peace", "feel.calm", "feel.love", "feel.joy", "feel.safe", "feel.oneness"),
    "place": ("place.",), "being": ("being.",), "review": ("review.",), "know": ("know.",),
    "turn": tuple("ret." + w for w in "toldback nottime choice mission family border must debate notwant called".split()),
    "back": tuple("ret." + w for w in "pulled pushed reenter wake heavy reversed fade struggle".split())}
firsts = []
for _, row in accounts:
    f = {}
    for i, (m, _) in enumerate(row):
        for s, codes in STATION.items():
            if m.startswith(codes):
                f.setdefault(s, i)
    firsts.append(f)


def agree(order, shuffle=0):
    pairs = {(a, b): (sum(f[a] < f[b] for f in firsts if a in f and b in f), sum(a in f and b in f for f in firsts)) for a in order for b in order if a != b}
    share = lambda o: sum(pairs[p][0] for p in combinations(o, 2)) / sum(pairs[p][1] for p in combinations(o, 2))
    real = share(order)
    luck = np.mean([share(list(r.permutation(order))) >= real - 1e-9 for _ in range(shuffle)]) if shuffle else np.nan
    return real, luck


def main(quick=False):
    print(toy_title(__file__))
    plain = ["leave", "scene", "dark", "tunnel", "light", "place", "being", "turn", "back"]
    tries = {"there and back": plain, "birth": ["dark", "tunnel", "light", "being"], "fainting": ["tunnel", "dark", "leave", "place", "being", "back"],
             "falling asleep": ["light", "leave", "place", "being"], "a dying eye": ["light", "tunnel", "leave", "review", "place", "being"]}
    for name, order in tries.items():
        s, p = agree(order, 300 if quick else 2000)
        q, _ = agree([x for x in plain if x in order])
        print(f"{name:15s} forwards {100*s:.0f} % of pairs in order (luck {p:.3f}), backwards {100-100*s:.0f} %, plain story on the same steps {100*q:.0f} %")
    martial = {"leave": 1.75, "tunnel": 1.84, "feel": 2.46, "light": 2.52, "review": 3.24, "being": 3.52, "turn": 4.53, "back": 5.70}
    mine = {s: np.mean([sorted(f.values()).index(f[s]) + 1 for f in firsts if s in f]) for s in martial}
    from scipy.stats import kendalltau
    print("order against Martial 2017's 154 French accounts: Kendall tau %.2f, p %.3f" % kendalltau(list(martial.values()), list(mine.values())))
    out, home, passes = [], [], 0
    for _, row in accounts:
        ms = [m for m, _ in row]
        ends = [i for i, m in enumerate(ms) if m.startswith(STATION["back"])]
        if not ends:
            continue
        turns = [i for i, m in enumerate(ms) if m.startswith(STATION["turn"]) and i < ends[-1]]
        t = max(turns) if turns else ends[0] - 1
        out.append(t + 1)
        home.append(len(ms) - t - 1)
        passes += any(m.startswith(("tunnel", "dark", "light", "move", "place")) for m in ms[t + 1:])
    out, home = np.array(out), np.array(home)
    # the same count with the turn placed as EARLY as it can be: the first sign of turning, not the last
    eo, eh = [], []
    for _, row in accounts:
        ms = [m for m, _ in row]
        ends = [i for i, m in enumerate(ms) if m.startswith(STATION["back"])]
        if ends:
            first = min(i for i, m in enumerate(ms) if m.startswith(STATION["turn"] + STATION["back"]))
            eo.append(first)
            eh.append(len(ms) - first)
    print(f"turn placed as early as possible: {np.median(eo):.0f} steps out and {np.median(eh):.0f} from the first sign of turning to the end")
    print(f"{len(out)} accounts that tell the return: middle one has {np.median(out):.0f} steps out and {np.median(home):.0f} home; "
          f"{passes} pass a tunnel, dark, light or place again on the way home")
    o = np.argsort(-out, kind="stable")
    fig, ax = plt.subplots(figsize=(7.2, 6.6))
    y = np.arange(len(o))
    ax.hlines(y, -np.minimum(out[o], 32), 0, color=BLUE, lw=5)
    ax.hlines(y, 0.25, home[o] + .25, color=ORANGE, lw=5)
    ax.axvline(0, color=INK, lw=1)
    ax.set_xticks([-30, -20, -10, 0, 10], ["30", "20", "10", "0", "10"])
    ax.set_yticks([])
    ax.set_ylim(len(o) + .5, -4.5)
    ax.set_xlim(-33, 14)
    ax.text(-1, -2.4, "steps on the way out", ha="right", color=INK)
    ax.text(.8, -2.4, "steps home", ha="left", color=INK)
    ax.set_xlabel(f"Each line is one person ({len(o)} accounts)")
    ax.spines["left"].set_visible(False)
    finish(fig, __file__, "A long way out, a quick way home. Almost nobody travels back the way they came.")


if __name__ == "__main__":
    main(quick=quick_flag())
