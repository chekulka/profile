"""Day 40 homework: triple differences, continuous treatment (dose-response), spatial spillovers.

Run:  python learning/day40/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
print("Day 40 homework")

# ---------------------------------------------------------------------------
# Part 1: triple differences. Policy in state A (group=1) for ELIGIBLE accounts (partition=1),
# true effect 2.0. State A also had a region-wide shock after the policy date hitting everyone in A:
# we add +1.5, on top of about +0.9 that the generator already builds into the A x post cells.
# ---------------------------------------------------------------------------
d = dd.generate_ddd_data(n_per_cell=200, treatment_effect=2.0, seed=40)
d.loc[(d["group"] == 1) & (d["time"] == 1), "outcome"] += 1.5
m = d.groupby(["group", "partition", "time"])["outcome"].mean()   # m[group, partition, time]

did_eligible = (m[1, 1, 1] - m[1, 1, 0]) - (m[0, 1, 1] - m[0, 1, 0])
did_ineligible = None  # TODO: the same DiD for partition = 0
if did_ineligible is not None:
    ddd_hand = did_eligible - did_ineligible
    ddd = dd.TripleDifference(estimation_method="reg").fit(
        d, outcome="outcome", group="group", partition="partition", post="time")
    print(f"   DiD eligible {did_eligible:.2f} | DiD ineligible {did_ineligible:.2f} | "
          f"DDD by hand {ddd_hand:.3f} | diff-diff {ddd.att:.3f} (truth 2.0)")
    ok = abs(ddd_hand - ddd.att) < 1e-6 and abs(ddd.att - 2.0) < 0.4 and did_eligible > 3.2
    print(f"[{'PASS' if ok else 'FAIL'}] Part 1 the ineligible DiD measures the regional shock; DDD subtracts it")
    # Q-A (answers.md): state the ONE parallel-trends assumption DDD needs, in plain words.

# ---------------------------------------------------------------------------
# Part 2: continuous treatment. Units get different doses; true ATT(d) = 1 + 2 d.
# ---------------------------------------------------------------------------
c = dd.generate_continuous_did_data(n_units=600, n_periods=4, cohort_periods=[3], att_function="linear",
                                    att_slope=2.0, att_intercept=1.0, seed=40)
cd = None  # TODO: dd.ContinuousDiD().fit(c, outcome="outcome", unit="unit", time="period", first_treat="first_treat", dose="dose")
if cd is not None:
    curve = cd.dose_response_att.to_dataframe()

    def att_at(dose):
        return float(curve.iloc[(curve["dose"] - dose).abs().argsort().iloc[0]]["effect"])

    a1, a3 = att_at(1.0), att_at(3.0)
    print(f"   overall ATT {cd.att:.2f} | overall ACRT (slope) {cd.overall_acrt:.2f} | "
          f"ATT(d=1) {a1:.2f} (true 3) | ATT(d=3) {a3:.2f} (true 7)")
    ok = abs(cd.overall_acrt - 2.0) < 0.3 and abs(a1 - 3.0) < 0.6 and abs(a3 - 7.0) < 0.8
    print(f"[{'PASS' if ok else 'FAIL'}] Part 2 the dose-response curve and its slope are recovered")
    # Q-B (answers.md): the PM asks "should we triple everyone's dose?" What assumption does reading
    # the slope causally require, and why might high-dose units be different?

# ---------------------------------------------------------------------------
# Part 3: spatial spillovers. Treated units sit in a disc at the map centre. Untreated units within
# 1.5 distance units of a treated unit get a +1.0 spillover after treatment; the direct effect is 2.0.
# ---------------------------------------------------------------------------
rng = np.random.default_rng(40)
n = 400
x, yc = rng.uniform(0, 10, n), rng.uniform(0, 10, n)
treat = (np.hypot(x - 5, yc - 5) < 1.5).astype(int)
dist = np.array([0.0 if treat[i] else np.min(np.hypot(x[i] - x[treat == 1], yc[i] - yc[treat == 1]))
                 for i in range(n)])
rows = []
for i in range(n):
    a = rng.normal(0, 1)
    for t in range(6):
        post = t >= 3
        eff = 2.0 * treat[i] * post + (1.0 * post if (treat[i] == 0 and dist[i] < 1.5) else 0.0)
        rows.append((i, t, a + 0.3 * t + eff + rng.normal(0, 1), int(treat[i] and post), x[i], yc[i]))
s = pd.DataFrame(rows, columns=["unit", "time", "y", "D", "x", "yc"])

naive = smf.ols("y ~ D + C(unit) + C(time)", data=s).fit().params["D"]
share_exposed = None  # TODO: ((treat == 0) & (dist < 1.5)).sum() / (treat == 0).sum()
if share_exposed is not None:
    predicted = 2.0 - share_exposed * 1.0
    print(f"   naive TWFE {naive:.3f} | predicted 2.0 - share_exposed x 1.0 = {predicted:.3f} "
          f"(share exposed {share_exposed:.3f})")
    sp = None  # TODO: dd.SpilloverDiD(rings=[0, 1.5, 3.0], conley_coords=("yc", "x"), conley_metric="euclidean").fit(s, outcome="y", unit="unit", time="time", treatment="D")
    if sp is not None:
        rings = sp.spillover_effects["coef"]
        print(f"   SpilloverDiD: direct {sp.coefficients['ATT']:.2f} | ring [0,1.5) {rings.iloc[0]:+.2f} | "
              f"ring [1.5,3] {rings.iloc[1]:+.2f}")
        ok = (abs(naive - predicted) < 0.15 and abs(sp.coefficients["ATT"] - 2.0) < 0.25
              and abs(rings.iloc[0] - 1.0) < 0.3 and abs(rings.iloc[1]) < 0.25)
        print(f"[{'PASS' if ok else 'FAIL'}] Part 3 bias = share exposed x spillover; rings recover both effects")
        # Q-C (answers.md): in a Discord-style social feature, what's the "distance"? How would you
        # prevent this bias in a randomized experiment instead of modelling it afterwards?
