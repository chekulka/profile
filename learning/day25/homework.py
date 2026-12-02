"""Day 25 homework: DiD inference: clustering, few clusters, the wild bootstrap and covariates.

Run:  python learning/day25/homework.py   (about 30-60 seconds)
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd

warnings.filterwarnings("ignore")
rng = np.random.default_rng(25)
print("Day 25 homework")


def check(name, got, expected, tol):
    ok = got is not None and abs(float(got) - float(expected)) <= tol
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: got {got}, expected ~{expected}")
    return ok


def state_policy_data(n_states=20, n_treated=2, people=200, effect=0.0):
    """A state-level policy (2x2 DiD). Each state gets its own random shock each period,
    so people in the same state and period are correlated. TRUE effect = `effect`."""
    state = np.repeat(np.arange(n_states), people)
    treated = (state < n_treated).astype(int)
    frames = []
    for post in (0, 1):
        x = rng.normal(0, 1, len(state))                       # a pre-treatment covariate (e.g. age, prior spend)
        y = (rng.normal(0, 0.5, n_states)[state]               # state x period shock
             + 0.8 * x + rng.normal(0, 1, len(state)) + effect * treated * post)
        frames.append(pd.DataFrame(dict(state=state, treated=treated, post=post, x=x, y=y)))
    return pd.concat(frames, ignore_index=True)


def p_value(d, **est_kwargs):
    fit_kwargs = est_kwargs.pop("fit", {})
    est = dd.DifferenceInDifferences(**est_kwargs)
    return est.fit(d, outcome="y", treatment="treated", post="post", **fit_kwargs).p_value


# ---------------------------------------------------------------------------
# Part 1: false positive rates with 20 states but only 2 treated (true effect = 0)
# ---------------------------------------------------------------------------
R = 200
methods = {
    "individual HC1 (no clustering)": dict(),
    "cluster-robust CR1 by state": dict(cluster="state"),
    "wild cluster bootstrap": None,   # TODO: dict(cluster="state", inference="wild_bootstrap", n_bootstrap=199, seed=1)
}
if methods["wild cluster bootstrap"] is not None:
    rejections = {k: 0 for k in methods}
    for _ in range(R):
        d = state_policy_data()
        for name, kw in methods.items():
            rejections[name] += p_value(d, **dict(kw)) < 0.05
    fpr = {k: v / R for k, v in rejections.items()}
    for k, v in fpr.items():
        print(f"   {k:<32} FPR = {v:.3f}")
    print(f"[{'PASS' if fpr['individual HC1 (no clustering)'] > 0.5 else 'FAIL'}] "
          "Part 1a ignoring clustering is disastrous")
    print(f"[{'PASS' if fpr['cluster-robust CR1 by state'] > 0.1 else 'FAIL'}] "
          "Part 1b CR1 still over-rejects with only 2 treated clusters")
    print(f"[{'PASS' if fpr['wild cluster bootstrap'] <= 0.05 else 'FAIL'}] "
          "Part 1c the wild cluster bootstrap does not over-reject (here it is conservative)")
    # Q-A (answers.md): diff-diff's practitioner guide says: cluster-robust if >= 50
    # clusters, wild bootstrap if fewer. Why does the NUMBER OF TREATED clusters
    # matter as much as the total? What would you do with only 1 treated state? (Hint: week 7.)

# ---------------------------------------------------------------------------
# Part 2: covariates and fixed effects (with plenty of clusters: 60 states, 30 treated)
# ---------------------------------------------------------------------------
d = state_policy_data(n_states=60, n_treated=30, effect=0.3)
base = dd.DifferenceInDifferences(cluster="state").fit(d, outcome="y", treatment="treated", post="post")
with_x = None  # TODO: same, but pass covariates=["x"] to .fit(...)
with_fe = dd.DifferenceInDifferences(cluster="state").fit(
    d, outcome="y", treatment="treated", post="post", covariates=["x"], absorb=["state"])
if with_x is not None:
    print(f"   ATT (SE): no covariates {base.att:.3f} ({base.se:.3f}) | + x {with_x.att:.3f} ({with_x.se:.3f})"
          f" | + x + state FE {with_fe.att:.3f} ({with_fe.se:.3f})")
    print(f"[{'PASS' if abs(with_x.se / base.se - 1) < 0.05 else 'FAIL'}] "
          "Part 2a surprise: a strong individual-level covariate barely changes the SE")
    # Why? The SE is dominated by STATE x PERIOD shocks (the cluster-level noise). An
    # individual covariate removes individual noise, which averages out anyway with 200
    # people per state. To shrink this SE you need more clusters, or covariates that
    # explain the STATE-level shocks (e.g. pre-period state outcomes).
    check("Part 2b state fixed effects don't change the 2x2 ATT", with_fe.att, with_x.att, 0.02)
    # Q-B (answers.md): x here is a pre-treatment characteristic. Name one covariate you
    # must NOT add to a DiD (Day 13's bad-control rule), and explain why.
