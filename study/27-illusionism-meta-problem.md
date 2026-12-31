## 27. Illusionism and the meta-problem

**Status: Contested** as philosophy, with testable parts. Illusionism is the main rival to taking the hard problem at face value: it says the problem is real as a fact about our judgements and empty as a fact about the world.

### Plain summary

Most theories in this study try to explain experience. Illusionism says the thing they try to explain, phenomenal consciousness in the strong sense of private, ineffable, intrinsic qualities, does not exist. What exists is a brain that represents its own states as having such qualities. Keith Frankish calls this the illusionist research programme (Frankish 2016); Daniel Dennett defended the view for decades (Dennett 1991). The illusion is not a mistake about something seen dimly; it is the content of an introspective model that is simplified for a purpose.

David Chalmers, who named the hard problem, gave the illusionist's question a neutral name: the **meta-problem** is why we judge that there is a hard problem, in his words "the problem of explaining why we think that there is a problem of consciousness", including why we say things like "it is hard to see how consciousness could be physical" (Chalmers 2018). That question is about behaviour and brain function, so it can be answered by ordinary science whatever one thinks of experience. Chalmers argues that any answer to the meta-problem will constrain answers to the hard problem; illusionists argue that once it is answered nothing is left over.

Michael Graziano's attention schema theory (AST), set out in section 10 (toy 10.2), is the most worked-out mechanism of this kind. The brain controls attention, a good controller needs a model of what it controls, and that model, a simplified sketch of "a subtle presence that grasps things", is what we report as awareness (Graziano 2013). Section 10 treats AST as a theory of awareness; this section treats it as an illusionist answer to the meta-problem, and its toys test the control claim and its consequences.

### Core formula

The toys model an attention schema as a Kalman filter over the controller's own attention $A_t$, read out late and noisily:

$$y_t=A_{t-1-\delta}+\varepsilon_t,\quad \varepsilon_t\sim N(0,R),\qquad \hat A_{t-1}=e_t+\sum_{k=t-1-\delta}^{t-2}u_k,\qquad u_{t-1}=G\,(T_{t-1}-\hat A_{t-1})$$

- $T_t$: the target; $u_t$: the attention command with gain $G=0.5$; $\delta$: read-out delay in steps; $R$: read-out noise; attention also drifts and is captured by sudden jumps.
- $e_t$: the schema's Kalman estimate of the delayed attention $A_{t-1-\delta}$, corrected by the read-out with gain $K=P/(P+R)$. The sum adds the commands issued since (an efference copy). Without a schema the controller steers by $y_t$ directly.
- After a sudden capture the schema's error falls by a factor $(1-K)$ per update, so a misreport of where one attends lasts a half-time of $\Delta t\,\ln2/(-\ln(1-K))$ (toy 27.4).

### Extrapolated properties

- **[C]** A model of one's own attention helps control when the read-out is late: in toy 27.1, with a delay of 2 steps the tracking error is 2.14 without a schema and 1.35 with one (read-out noise 0.5), 3.43 against 1.65 at noise 2; with a delay of 3 steps control without a schema is unstable, while with a schema the error is 1.48 and 1.76. With no delay the schema adds nothing (0.99 against 1.04).
- **[C]** Reports follow the model, not the attention: in toy 27.2, probes find the agent attending but reporting "not aware" on 14.9 % of probes and reporting "aware" while not attending on 9.2 %; reports match the true state on 75.9 %.
- **[S]** A compressed self-model reads as ineffable: in toy 27.3 the schema keeps 3 numbers of a 256-number attention state, rebuilds 51 % of its variance and carries about 26 bits against about 1821. A self-description generated from it says that something is there, where and how strongly, and nothing about what it is made of.

### Predictions and falsifiers

- **[P]** After a sudden capture of attention, people should misreport where they are attending for a short, calculable window: with drift 0.3 and read-out noise 2 (in the toy's units, an update every 10 ms) the half-time is 46 ms and 10 % error remains at 154 ms (toy 27.4). If reports of attention track its actual locus with no lag, the schema account is in trouble.
- **[C]** Disrupting the attention schema (by lesion or stimulation of the areas proposed to hold it) should impair control of attention and change reported awareness together; damage that removes reports of awareness while control of attention stays normal would count against AST.
- **[P]** If hard-problem intuitions come from a self-model every brain builds, they should appear in every culture and survive training; if they are learned, they should vary. Toy 27.5: with three cultures and two training levels, detecting a 10-point difference in endorsement needs 705 people per group (4230 in all) after correcting for 15 comparisons.

### Evidence for

- **Peer-reviewed.** **[C]** An artificial agent trained to control a spotlight of attention did so better when it was given an attention schema, and its performance fell when the schema was disabled (Wilterson & Graziano 2021, abstract read). This supports the control claim, not the claim about experience.
- **Replicated.** **[E]** People are poor at reporting the causes of their own behaviour and give confident reasons that do not match what moved them, which suggests introspective reports are generated rather than read off (Nisbett & Wilson 1977).
- **Peer-reviewed.** **[C]** Attention and reported awareness can be dissociated in the lab, as AST and higher-order theories predict (section 10; section 25's blindsight toys).

### Criticism

- The classic objection: an illusion is itself an experience, so illusionism presupposes what it denies. Illusionists answer that the "illusion" is a representation that misdescribes, and needs no phenomenal quality to exist; critics find this answer changes the subject.
- AST explains why we *say* we are aware; Graziano accepts that it does not explain experience in the strong sense and calls that the point (section 10). For anyone who takes experience as the one datum that cannot be doubted, this is giving up, not explaining.
- The control benefit is not specific to attention: any controller with delayed feedback benefits from a forward model (toy 27.1 shows this). AST needs evidence that the brain's model of attention is also the source of reports of awareness, which the control result does not give.

### Further in

**What this section left out.** That it can be made to give a number. If the mystery comes from reports that are poorer than the states they report, the size of the mystery is the size of the gap.

**Newer results.**
- **Peer-reviewed.** **[S]** Graziano (2026, *PNAS*, abstract read) widens the account from one inner sketch to five. A mind as it knows itself is a society of simplified models: of attention, of deciding, of emotion, of the body and of character. The paper adds that machines may already have some of these.
- **Preprint.** **[C]** Ji and colleagues (2023, arXiv:2302.06403 [preprint]) work out ineffability as information lost between a rich state and its report. They stop short of tying it to how puzzling the state seems. Toy 83.5 takes that step.

**Strongest case.** It is the only theory that explains, with nothing added, why *every* theory seems to leave something out.

**Worst problem.** The one everybody raises: seeming to feel pain is already feeling something. A second is less often raised. By its own measure the felt mystery of colour, pitch and pain should line up with how badly each is put into words, and nobody has checked.

**One term further.** Toy 83.5 sizes the puzzle and names the check. **[P]**

**Beside the author's picture.** The worst fit: five clashes. It denies the thing the author says is part of the fundamental. No re-reading helps.

### Constraint ledger

Against the [physics held fixed](../README.md#physics-held-fixed):

| Keeps | Bends | Cost of the bend |
|---|---|---|
| F1 to F6 | none | None. Illusionism removes rather than adds: no new physics and no new property. |

### In light of the others

**What only this view says.** There is no hard problem in the world, only a hard-problem *judgement* produced by a simplified self-model. It is the only view in the study that treats the explanatory gap as data to be explained by neuroscience rather than as a gap in physics.

**What it shares.** With higher-order theories (section 25) it treats awareness as the brain's model of its own states; with predictive processing (section 6) it treats experience as the content of a model; with section 10 it shares AST and the access side of the distinction. Its treatment of reports fits the psychology of section 20.

**Where it conflicts.** Directly with panpsychism (section 7), consciousness-first views (section 9) and hidden properties (section 24), all of which take phenomenal consciousness as the one thing that cannot be an illusion and build on it. With IIT (section 2), whose axioms start from experience as self-evident. With recurrent processing theory (section 26), which needs unreportable phenomenal content to exist.

**Added in version 1.10.0.** A trance can take the driver and leave the viewpoint, and some meditators report the reverse, which is what a model of oneself with separate entries would show if it lost one at a time (section 55). Section 54 builds such a model into a star, where it is what makes the star act as if it knew itself.

### Toys

| Level | File | What it shows |
|---|---|---|
| 1 | [`01_attention_schema_control.py`](../toys/27_illusionism_meta_problem/01_attention_schema_control.py) | a controller with an attention schema keeps attention on target better than one without. |
| 2 | [`02_reports_follow_schema.py`](../toys/27_illusionism_meta_problem/02_reports_follow_schema.py) | asked "are you aware of X?", the agent answers from its schema, not from its attention. |
| 3 | [`03_compression_ineffable.py`](../toys/27_illusionism_meta_problem/03_compression_ineffable.py) | why a compressed self-model reads as "ineffable": what the schema keeps and what it drops. |
| 4 | [`04_predicted_illusion.py`](../toys/27_illusionism_meta_problem/04_predicted_illusion.py) | a predicted dissociation: after a sudden capture, reports lag the real shift of attention. |
| 5 | [`05_meta_problem_survey_power.py`](../toys/27_illusionism_meta_problem/05_meta_problem_survey_power.py) | sample size for a cross-cultural survey of hard-problem intuitions. |

<details>
<summary><b>Level 1: <code>01_attention_schema_control.py</code></b> (code, output, figure)</summary>

```python
"""Level 1 - a controller with an attention schema keeps attention on target better than one without.
Status: [Contested] (labels as in the README's label table).

Attention is a spotlight at position A on a line. Each step the controller
moves it by u toward a moving target T. The spotlight also drifts (noise of
sd 0.3) and is sometimes captured by sudden events (probability 0.03, jump
of sd 3). The controller sees the target, but its own spotlight only through
a read-out that is noisy and arrives a few steps late. Without a schema it
steers by that read-out. With a schema it keeps a simple internal model of
its own attention: a Kalman filter that corrects with the late read-out and
adds the commands issued since (an efference copy). This is the core claim of the attention schema
theory (Graziano 2013; Wilterson & Graziano 2021, who found the same benefit
in a deep-learning agent): a model of one's own attention helps control it.
The control benefit is standard engineering; that this model is what we
call awareness is the Contested part.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

Q, P_CAP, CAP_SD, GAIN = 0.3**2, 0.03, 3.0, 0.5


def run(steps, schema, g, readout_sd=1.0, delay=2):
    """Simulate one run. Returns target T, attention A and the controller's belief a_hat about A."""
    R_ = readout_sd**2
    T = np.cumsum(g.normal(0, 0.5, steps)) + 5 * np.sin(np.arange(steps) / 40)
    A, u, a_hat = np.zeros(steps), np.zeros(steps), np.zeros(steps)
    est, P = 0.0, 1.0                                      # schema: estimate of A[t - 1 - delay]
    for t in range(1, steps):
        j = t - 1 - delay
        y = (A[j] if j >= 0 else 0.0) + g.normal(0, readout_sd)   # late, noisy read-out
        if schema:
            K = P / (P + R_)
            est += K * (y - est)
            P *= 1 - K
            belief = est + u[max(j, 0):t - 1].sum()        # add the commands issued since
        else:
            belief = y
        a_hat[t - 1] = belief
        u[t - 1] = GAIN * (T[t - 1] - belief)
        jump = g.normal(0, CAP_SD) if g.random() < P_CAP else 0.0
        A[t] = A[t - 1] + u[t - 1] + g.normal(0, np.sqrt(Q)) + jump
        if schema:
            if j >= 0:
                est += u[j]                                  # predict from the command issued
            P += Q + P_CAP * CAP_SD**2
    return T, A, a_hat


def rms(T, A):
    with np.errstate(over="ignore", invalid="ignore"):
        return float(np.sqrt(np.mean((A[50:] - T[50:]) ** 2)))


def main(quick=False):
    steps = 1000 if quick else 5000
    for delay in [0, 1, 2, 3]:
        for sd in [0.5, 2.0]:
            e = []
            for schema in (False, True):
                T, A, _ = run(steps, schema, rng(2701), readout_sd=sd, delay=delay)
                err = rms(T, A)
                e.append("unstable" if not np.isfinite(err) or err > 100 else f"{err:.2f}")
            print(f"read-out delay {delay} steps, noise sd {sd}: tracking error without schema {e[0]}, "
                  f"with schema {e[1]}")
    T, A0, _ = run(400, False, rng(2711))
    _, A1, _ = run(400, True, rng(2711))
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(T, "k", lw=1.2, label="target")
    ax.plot(A0, color="tab:gray", lw=0.8, label="attention, no schema")
    ax.plot(A1, color="tab:blue", lw=0.8, label="attention, with schema")
    ax.set(xlabel="step", ylabel="position", title="Controlling attention with and without a model of it (delay 2)")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 27/01 -v`:

```text
read-out delay 0 steps, noise sd 0.5: tracking error without schema 0.99, with schema 1.04
read-out delay 0 steps, noise sd 2.0: tracking error without schema 1.51, with schema 1.41
read-out delay 1 steps, noise sd 0.5: tracking error without schema 1.22, with schema 1.21
read-out delay 1 steps, noise sd 2.0: tracking error without schema 1.97, with schema 1.54
read-out delay 2 steps, noise sd 0.5: tracking error without schema 2.14, with schema 1.35
read-out delay 2 steps, noise sd 2.0: tracking error without schema 3.43, with schema 1.65
read-out delay 3 steps, noise sd 0.5: tracking error without schema unstable, with schema 1.48
read-out delay 3 steps, noise sd 2.0: tracking error without schema unstable, with schema 1.76
```

![a controller with an attention schema keeps attention on target better than one without](../figures/27_illusionism_meta_problem/01_attention_schema_control.png)

*Limits:* One-dimensional attention with a chosen delay, noise and capture rate; the control benefit is generic to delayed feedback, not specific to attention.

</details>

<details>
<summary><b>Level 2: <code>02_reports_follow_schema.py</code></b> (code, output, figure)</summary>

```python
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
```

Output of `python run_toys.py 27/02 -v`:

```text
attending      & reports aware     :  34.3 % of probes
attending      & reports not aware :  14.9 % of probes
not attending  & reports aware     :   9.2 % of probes
not attending  & reports not aware :  41.5 % of probes
reports agree with the true state on 75.9 % of probes; with the schema on 100 % (by construction)
median schema error 0.51 units; 95th percentile 2.06
```

![asked "are you aware of X?", the agent answers from its schema, not from its attention](../figures/27_illusionism_meta_problem/02_reports_follow_schema.png)

*Limits:* Awareness reports defined as the schema within 1 unit of the probe; the threshold is a choice.

</details>

<details>
<summary><b>Level 3: <code>03_compression_ineffable.py</code></b> (code, output, figure)</summary>

```python
"""Level 3 - why a compressed self-model reads as "ineffable": what the schema keeps and what it drops.
Status: [Speculative] (labels as in the README's label table).

The real attention state is high-dimensional: here a gain for each of 64
locations x 4 feature channels (256 numbers), a bump of attention plus
structured fluctuations. The attention schema keeps three numbers: where,
how wide, how strong. The toy measures how much of the state's variance
the schema can rebuild and how many bits each description carries (Gaussian
estimates at a resolution of 1 % of each variable's spread). The schema
describes a located, graded presence with no parts and no mechanism. If
reports are generated from it, the system will describe something that
is there and indescribable in detail: the illusionist's account of why
experience seems ineffable (Frankish 2016; Graziano 2013). That this is the
source of the intuition is Speculative.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

N_LOC, N_FEAT = 64, 4


def states(n, g):
    x = np.arange(N_LOC)
    centre = g.uniform(8, 56, n)
    width = g.uniform(2, 8, n)
    amp = g.uniform(0.5, 1.5, n)
    bump = amp[:, None] * np.exp(-0.5 * ((x[None, :] - centre[:, None]) / width[:, None]) ** 2)
    feat_w = g.dirichlet(np.ones(N_FEAT), n)                       # which features are boosted
    S = bump[:, :, None] * feat_w[:, None, :] * N_FEAT
    S += 0.1 * g.normal(size=S.shape)                                # local fluctuations
    return S.reshape(n, -1), np.column_stack([centre, width, amp])


def gaussian_bits(Z, res=0.01):
    """Differential-entropy estimate of a Gaussian fit, in bits, at resolution res x sd per variable."""
    Z = (Z - Z.mean(0)) / Z.std(0)
    C = np.cov(Z.T) + 1e-9 * np.eye(Z.shape[1])
    sign, logdet = np.linalg.slogdet(2 * np.pi * np.e * C)
    return 0.5 * logdet / np.log(2) - Z.shape[1] * np.log2(res)


def main(quick=False):
    g = rng(2703)
    n = 2000 if quick else 8000
    S, schema = states(n, g)
    # rebuild the state from the schema alone (bump with even feature weights)
    x = np.arange(N_LOC)
    c, w, a = schema.T
    rebuilt = (a[:, None] * np.exp(-0.5 * ((x[None, :] - c[:, None]) / w[:, None]) ** 2))[:, :, None].repeat(N_FEAT, 2)
    rebuilt = rebuilt.reshape(n, -1)
    r2 = 1 - np.sum((S - rebuilt) ** 2) / np.sum((S - S.mean(0)) ** 2)
    print(f"state: {S.shape[1]} numbers; schema: {schema.shape[1]} numbers")
    print(f"variance of the full state rebuilt from the schema: {100 * r2:.0f} %")
    print(f"information (Gaussian estimate, 1 % resolution): state about {gaussian_bits(S):.0f} bits, "
          f"schema about {gaussian_bits(schema):.0f} bits")
    print("The schema has no variables for features, neurons or gains: a self-description built from it "
          "can say 'there is something, there, this strong' and nothing about what it is made of.")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(9, 3.5))
    a1.imshow(S[0].reshape(N_LOC, N_FEAT).T, aspect="auto", cmap="viridis")
    a1.set(title="actual attention state (64 x 4)", xlabel="location", ylabel="feature")
    a2.plot(x, rebuilt[0].reshape(N_LOC, N_FEAT)[:, 0], label="schema: where, how wide, how strong")
    a2.plot(x, S[0].reshape(N_LOC, N_FEAT).mean(1), alpha=0.7, label="state, averaged over features")
    a2.set(title="what the schema keeps", xlabel="location")
    a2.legend(fontsize=7)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 27/03 -v`:

```text
state: 256 numbers; schema: 3 numbers
variance of the full state rebuilt from the schema: 51 %
information (Gaussian estimate, 1 % resolution): state about 1821 bits, schema about 26 bits
The schema has no variables for features, neurons or gains: a self-description built from it can say 'there is something, there, this strong' and nothing about what it is made of.
```

![why a compressed self-model reads as "ineffable": what the schema keeps and what it drops](../figures/27_illusionism_meta_problem/03_compression_ineffable.png)

*Limits:* Attention state built from a bump plus low-rank structure; bit counts are Gaussian estimates at a chosen resolution.

</details>

<details>
<summary><b>Level 4: <code>04_predicted_illusion.py</code></b> (code, output, figure)</summary>

```python
"""Level 4 - a predicted dissociation: after a sudden capture, reports lag the real shift of attention.
Status: [Proposed here] (labels as in the README's label table).

If reports of where one's attention is come from a schema that is updated by
a noisy read-out (Kalman gain K at steady state), then after attention is
captured abruptly by an unexpected event, the schema, and so the report,
stays partly at the old place and catches up geometrically: the remaining
error falls by a factor (1 - K) per update. With an update every 10 ms
(an assumption), the half-time of the illusion is 10 ms x ln 2 / -ln(1 - K).
The toy computes K from the drift and read-out noise and gives the
predicted window during which people should misreport where they attend:
a quantitative, testable consequence of the attention schema theory that
pure first-order accounts do not make.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402

STEP_MS = 10.0


def steady_gain(q, r):
    p = (q + np.sqrt(q * q + 4 * q * r)) / 2          # steady-state prior variance
    return p / (p + r)


def main(quick=False):
    g = rng(2704)
    print("drift sd  read-out sd  Kalman gain K  half-time of misreport  time to 10 % error")
    for q_sd in [0.3, 0.6]:
        for r_sd in [0.5, 1.0, 2.0, 4.0]:
            K = steady_gain(q_sd**2, r_sd**2)
            half = STEP_MS * np.log(2) / -np.log(1 - K)
            ten = STEP_MS * np.log(10) / -np.log(1 - K)
            print(f"{q_sd:8.1f}  {r_sd:11.1f}  {K:13.3f}  {half:18.0f} ms  {ten:16.0f} ms")
    # simulate one capture with q = 0.3, r = 2
    K = steady_gain(0.09, 4.0)
    steps = 60
    A = np.where(np.arange(steps) >= 10, 5.0, 0.0)
    est = np.zeros(steps)
    reps = 200 if quick else 2000
    ests = np.zeros((reps, steps))
    for k in range(reps):
        e = 0.0
        for t in range(steps):
            e = e + K * (A[t] + g.normal(0, 2.0) - e)
            ests[k, t] = e
    est = ests.mean(0)
    print(f"simulated (drift 0.3, read-out 2): schema reaches half the jump {STEP_MS * (np.argmax(est > 2.5) - 10):.0f} ms "
          f"after the capture")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    t = (np.arange(steps) - 10) * STEP_MS
    ax.plot(t, A, "k", label="actual attention")
    ax.plot(t, est, "tab:blue", label="schema (mean over runs) = report")
    ax.fill_between(t, est, A, where=A > est, color="tab:orange", alpha=0.3, label="predicted misreport")
    ax.set(xlabel="time from capture (ms)", ylabel="position", title="Reports lag a sudden shift of attention")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 27/04 -v`:

```text
drift sd  read-out sd  Kalman gain K  half-time of misreport  time to 10 % error
     0.3          0.5          0.446                  12 ms                39 ms
     0.3          1.0          0.258                  23 ms                77 ms
     0.3          2.0          0.139                  46 ms               154 ms
     0.3          4.0          0.072                  92 ms               307 ms
     0.6          0.5          0.679                   6 ms                20 ms
     0.6          1.0          0.446                  12 ms                39 ms
     0.6          2.0          0.258                  23 ms                77 ms
     0.6          4.0          0.139                  46 ms               154 ms
simulated (drift 0.3, read-out 2): schema reaches half the jump 40 ms after the capture
```

![a predicted dissociation: after a sudden capture, reports lag the real shift of attention](../figures/27_illusionism_meta_problem/04_predicted_illusion.png)

*Limits:* Assumes one schema update every 10 ms; the half-times scale with that assumption.

</details>

<details>
<summary><b>Level 5: <code>05_meta_problem_survey_power.py</code></b> (code, output, figure)</summary>

```python
"""Level 5 - sample size for a cross-cultural survey of hard-problem intuitions.
Status: [Proposed here] (labels as in the README's label table).

Chalmers' meta-problem asks why people judge that experience is hard to
explain. If the judgement comes from a self-model every human brain builds,
it should be found across cultures and training; if it is learned, it should
vary. A survey: several cultures x two training levels (no philosophy;
graduate philosophy or neuroscience), each person answering whether
"explaining the brain fully would still leave out what it is like" is true.
The toy gives the number of people per group for 80 % power (two-sided,
alpha 0.05) to detect a difference in endorsement of 5, 10 or 15 points
around a base rate of 60 % (an assumption), with a Bonferroni correction for
all pairwise comparisons among the groups, and checks one cell by Monte Carlo.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _common import np, plt, savefig, quick_flag, rng  # noqa: E402
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from _sdt import norm_ppf  # noqa: E402


def n_per_group(p1, p2, alpha=0.05, power=0.8):
    za, zb = norm_ppf(1 - alpha / 2), norm_ppf(power)
    pbar = (p1 + p2) / 2
    num = (za * np.sqrt(2 * pbar * (1 - pbar)) + zb * np.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2
    return int(np.ceil(num / (p1 - p2) ** 2))


def main(quick=False):
    base = 0.60
    for cultures in [3, 5]:
        groups = 2 * cultures
        pairs = groups * (groups - 1) // 2
        alpha = 0.05 / pairs
        row = [f"{cultures} cultures x 2 training levels ({pairs} comparisons):"]
        for diff in [0.05, 0.10, 0.15]:
            n = n_per_group(base, base - diff, alpha)
            row.append(f"{int(diff * 100)} points -> {n} per group ({n * groups} total)")
        print("  ".join(row))
    g = rng(2705)
    n = n_per_group(0.6, 0.5, 0.05 / 15)
    reps = 1000 if quick else 10000
    a = g.binomial(n, 0.6, reps) / n
    b = g.binomial(n, 0.5, reps) / n
    p = (a + b) / 2
    z = (a - b) / np.sqrt(2 * p * (1 - p) / n)
    print(f"Monte Carlo, 10 points, 6 groups: n = {n} per group gives power {np.mean(np.abs(z) > norm_ppf(1 - 0.05 / 30)):.2f}")
    fig, ax = plt.subplots(figsize=(6.5, 4))
    diffs = np.linspace(0.04, 0.2, 40)
    for cultures in [3, 5]:
        groups = 2 * cultures
        alpha = 0.05 / (groups * (groups - 1) // 2)
        ax.plot(diffs * 100, [n_per_group(0.6, 0.6 - d, alpha) for d in diffs], label=f"{cultures} cultures")
    ax.set(yscale="log", xlabel="difference in endorsement (points)", ylabel="people per group",
           title="Is the hard-problem intuition universal? Survey size")
    ax.legend(fontsize=8)
    savefig(fig, __file__)


if __name__ == "__main__":
    main(quick=quick_flag())
```

Output of `python run_toys.py 27/05 -v`:

```text
3 cultures x 2 training levels (15 comparisons):  5 points -> 2788 per group (16728 total)  10 points -> 705 per group (4230 total)  15 points -> 315 per group (1890 total)
5 cultures x 2 training levels (45 comparisons):  5 points -> 3289 per group (32890 total)  10 points -> 832 per group (8320 total)  15 points -> 372 per group (3720 total)
Monte Carlo, 10 points, 6 groups: n = 705 per group gives power 0.81
```

![sample size for a cross-cultural survey of hard-problem intuitions](../figures/27_illusionism_meta_problem/05_meta_problem_survey_power.png)

*Limits:* Base endorsement rate of 60 % assumed; Bonferroni correction over all pairwise comparisons.

</details>
