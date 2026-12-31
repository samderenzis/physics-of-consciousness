"""Level 2 - The one doorway: events added by coin tosses grow single gates that all of the past must pass.
Status: [Proposed here] The random orders and their gates are established mathematics; the tunnel reading is this study's play.

There is no space and no clock here, only "this came before that". Events arrive one
at a time and each earlier event is linked in by the toss of a coin (chance p). Such
orders are known to have endless "posts": single events that everything before leads
into and everything after comes out of (Alon and others 1994). The width of the world at an
event is the number of events that are neither before nor after it: its "elsewhere".
Put in: width is read as the area of a round passage, so the light is round by assumption.
Dull version: the same number of events scattered evenly in flat spacetime.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, quick_flag, rng  # noqa: E402
from _view import say, sky, strip, throat_film, verdict  # noqa: E402
from _weird import AQUA, BLUE, ORANGE, SOFT, faint_grid, finish  # noqa: E402


def elsewhere_grown(n, p, g):
    """Grow the order by coin tosses. Returns, for each event, how many are neither before nor after it."""
    past = [0] * n
    after = np.zeros(n, int)
    before = np.zeros(n, int)
    for j in range(n):
        got = 0
        for i in np.flatnonzero(g.random(j) < p)[::-1]:
            i = int(i)
            if not (got >> i) & 1:
                got |= past[i] | (1 << i)
        past[j] = got
        before[j] = got.bit_count()
    # events after i: count by scanning only a window, since far later events are always after
    for j in range(n):
        hi = min(n, j + 400)
        after[j] = sum((past[k] >> j) & 1 for k in range(j + 1, hi)) + (n - hi)
    return n - 1 - before - after


def elsewhere_flat(n, g, long_=40.0):
    """Events scattered in a flat strip of spacetime, wrapped round so it has no sides."""
    wide = 6.0
    t = np.sort(g.random(n)) * long_
    x = g.random(n) * wide
    out = np.zeros(n, int)
    for j in range(n):
        dx = np.abs(x - x[j])
        dx = np.minimum(dx, wide - dx)
        out[j] = np.sum(np.abs(t - t[j]) < dx) - 0
    return out


def euler(q):
    k = np.arange(1, 4000)
    return float(np.prod(1 - q ** k))


def path_film(U, gate, before, after, S):
    """Walk through a gate. U + 1 is read as the area of the way through."""
    i = np.arange(max(0, gate - before), min(len(U), gate + after))
    return throat_film(i.astype(float), np.sqrt(U[i] + 1.0), float(i[0]), float(gate), S)[0]


def main(quick=False):
    S = sky()
    g = rng(503)
    n, p = (1500, 0.35) if quick else (4000, 0.35)
    U = elsewhere_grown(n, p, g)
    core = np.arange(200, n - 400)
    gates = core[U[core] == 0]
    print(f"{n} events, each earlier one linked with chance {p}")
    print(f"  gates found: {len(gates)} in {len(core)} events; the theorem expects {euler(1 - p) ** 2 * len(core):.1f}")
    more = []
    for _ in range(2 if quick else 8):
        u = elsewhere_grown(1500, p, g)[200:1100]
        more.append(int(np.sum(u == 0)))
    print(f"  {len(more)} more runs of 900 events: {np.mean(more):.1f} gates on average, theorem {euler(1 - p) ** 2 * 900:.1f} "
          f"(gates come in clusters, so single runs vary: {min(more)} to {max(more)})")
    print(f"  usual width of the world (events elsewhere): middle {np.median(U[core]):.0f}, widest {U[core].max()}")
    F = elsewhere_flat(n, g)
    fc = np.arange(n // 10, n - n // 10)
    print(f"  dull, flat spacetime: middle {np.median(F[fc]):.0f}, narrowest {F[fc].min()}, gates {int(np.sum(F[fc] == 0))}")
    # the average shape round a gate
    span = np.arange(-40, 41)
    mean = np.mean([U[k + span] for k in gates], 0)
    print("  average width at 1, 3, 10 and 30 events from a gate: "
          + ", ".join(f"{(mean[40 - d] + mean[40 + d]) / 2:.1f}" for d in (1, 3, 10, 30)))
    films = [verdict(path_film(U, int(k), 60, 60, S), S) for k in gates]
    ok = sum(v["tunnel"] for v in films)
    gr = sum(v["grows"] for v in films)
    print(f"walking up to each gate from 60 events before: {ok} of {len(films)} look like a tunnel, {gr} grow")
    low = int(fc[np.argmin(F[fc])])
    print(say("dull: flat, up to its narrowest place", verdict(path_film(F, low, 60, 60, S), S)))
    pick = max(range(len(gates)), key=lambda i: (films[i]["grows"], films[i]["run"]))
    film = path_film(U, int(gates[pick]), 60, 60, S)
    print(say("the clearest gate", films[pick]))
    print("how rare is a gate? events between gates, by the theorem")
    for q in (0.5, 0.35, 0.25, 0.15, 0.1):
        print(f"  chance {q:4.2f}: one in {1 / euler(1 - q) ** 2:,.0f}")

    fig = plt.figure(figsize=(11, 9.6))
    gs = fig.add_gridspec(3, 4, height_ratios=[1, 1, 1])
    ax = fig.add_subplot(gs[0, :])
    a = int(gates[min(3, len(gates) - 1)]) - 60
    k = np.arange(max(0, a), min(n, a + 700))
    ax.fill_between(k, -(U[k] + 1) / 2, (U[k] + 1) / 2, color=AQUA, alpha=0.6, lw=0)
    for z in gates[(gates >= k[0]) & (gates <= k[-1])]:
        ax.axvline(z, color=ORANGE, lw=1.4)
    ax.set(xlabel="events, in the order they arrived", ylabel="width of the world", xlim=(k[0], k[-1]),
           title="Every orange line is a gate one event wide")
    ks = np.flatnonzero(films[pick]["ok"])
    strip([fig.add_subplot(gs[1, c]) for c in range(4)], film, S, [ks[0], ks[len(ks) // 2], ks[-1], 39],
          ["first", "later", "nearly there", "at the gate"])
    ax = fig.add_subplot(gs[2, :])
    ax.plot(span, mean, color=BLUE, label="grown by coin tosses, average round a gate")
    fm = np.mean([F[k + span] for k in g.choice(fc[50:-50], 200)], 0)
    ax.plot(span, fm * np.median(U[core]) / np.median(F), color=SOFT, label="flat spacetime, any place (scaled)")
    ax.set(xlabel="events before and after the gate", ylabel="width", title="The world funnels in, then opens again")
    ax.legend(loc="lower right")
    faint_grid(ax)
    finish(fig, __file__, "Grow a world by coin tosses and it makes gates one event wide. Everything must pass.", 60)


if __name__ == "__main__":
    main(quick=quick_flag())
