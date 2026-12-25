"""Level 2 - asked "are you aware of X?", the agent answers from its schema, not from its attention.
Status: [Contested] (labels as in the README's label table).

The agent of toy 27.1 (with schema) is probed at random steps with an
object X at a random place. It reports "aware of X" when its schema puts
attention within 1 unit of X; it is truly attending to X when its actual
spotlight is within 1 unit. Because the report is generated from the model,
reports and attention come apart whenever the model is wrong, most often
just after a sudden capture the model has not yet registered. The confusion
table counts the four cases. "Attending but not aware" is the illusionist's
reading of attention without awareness; "aware but not attending" is a
predicted false report. Reports track the schema perfectly by construction;
the toy measures how often that differs from the truth.
"""
import os
import sys
import importlib.util

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

_spec = importlib.util.spec_from_file_location("ast1", os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                                                      "01_attention_schema_control.py"))
ast1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(ast1)


def main(quick=False):
    steps = 2000 if quick else 10000
    g = rng(2702)
    T, A, a_hat = ast1.run(steps, True, g)
    probes = g.integers(50, steps - 1, 1000 if quick else 5000)
    X = A[probes] + g.normal(0, 1.5, len(probes))
    attending = np.abs(A[probes] - X) < 1
    aware = np.abs(a_hat[probes] - X) < 1
    table = {("attending", "aware"): np.mean(attending & aware),
             ("attending", "not aware"): np.mean(attending & ~aware),
             ("not attending", "aware"): np.mean(~attending & aware),
             ("not attending", "not aware"): np.mean(~attending & ~aware)}
    for k, v in table.items():
        print(f"{k[0]:14s} & reports {k[1]:10s}: {100 * v:5.1f} % of probes")
    print(f"reports agree with the true state on {100 * np.mean(attending == aware):.1f} % of probes; "
          f"with the schema on 100 % (by construction)")
    err = np.abs(a_hat[probes] - A[probes])
    print(f"median schema error {np.median(err):.2f} units; 95th percentile {np.percentile(err, 95):.2f}")
    fig, ax = plt.subplots(figsize=(5.5, 4))
    M = np.array([[table[("attending", "aware")], table[("attending", "not aware")]],
                  [table[("not attending", "aware")], table[("not attending", "not aware")]]])
    im = ax.imshow(M, cmap="Blues")
    for i in range(2):
        for j in range(2):
            ax.text(j, i, f"{100 * M[i, j]:.1f} %", ha="center", va="center")
    ax.set_xticks([0, 1], ["reports aware", "reports not aware"])
    ax.set_yticks([0, 1], ["attending", "not attending"])
    ax.set_title("Reports come from the model of attention")
    fig.colorbar(im, ax=ax)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
