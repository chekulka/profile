"""Day 38 homework: synthetic control (Abadie, Diamond & Hainmueller), from scratch and with diff-diff.

Run:  python learning/day38/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped. Parts 1-4 use simulated data with a
KNOWN effect; Part 5 (unchecked) uses the real Prop 99 data and needs internet.
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd
from scipy.optimize import minimize

warnings.filterwarnings("ignore")
print("Day 38 homework")

# Simulated "Prop 99": 1 treated state + 38 donors, 1970-2000, policy from 1989.
# Untreated outcomes follow a 3-factor model; "California" is really 0.4*S03 + 0.3*S07 + 0.2*S12 + 0.1*S20
# (+ noise) and its true effect ramps from -5 to -25 packs per capita.
rng = np.random.default_rng(38)
J, years = 38, np.arange(1970, 2001)
T = len(years)
F = np.cumsum(rng.normal(0, 1, (T, 3)), axis=0)
L = rng.uniform(0.2, 1.5, (J, 3))
Y0 = 60 + F @ L.T * 3 + rng.normal(0, 1.5, (T, J)) + np.linspace(130, 80, T)[:, None]
w_true = np.zeros(J)
w_true[[3, 7, 12, 20]] = [0.4, 0.3, 0.2, 0.1]
effect = np.where(years >= 1989, -np.linspace(5, 25, T), 0.0)
y_ca = Y0 @ w_true + rng.normal(0, 1.0, T) + effect
rows = [("California", y, y_ca[t], int(y >= 1989)) for t, y in enumerate(years)]
rows += [(f"S{j:02d}", y, Y0[t, j], 0) for t, y in enumerate(years) for j in range(J)]
df = pd.DataFrame(rows, columns=["state", "year", "cigsale", "treated"])
truth = effect[years >= 1989].mean()
POST = list(range(1989, 2001))
print(f"   true average effect 1989-2000: {truth:.2f} packs per capita")

# ---------------------------------------------------------------------------
# Part 1: synthetic control with diff-diff
# ---------------------------------------------------------------------------
sc = None  # TODO: dd.SyntheticControl(v_method="inverse_variance", seed=1).fit(df, outcome="cigsale", treatment="treated", unit="state", time="year", treated_unit="California", post_periods=POST)
if sc is not None:
    top = sorted(sc.donor_weights.items(), key=lambda kv: -kv[1])[:5]
    print(f"   SC ATT {sc.att:.2f} | pre-period RMSPE {sc.pre_rmspe:.2f} | top donors {[(k, round(v, 2)) for k, v in top]}")
    ok = abs(sc.att - truth) < 1.5 and sc.pre_rmspe < 1.5
    print(f"[{'PASS' if ok else 'FAIL'}] Part 1 SC recovers the effect with a tight pre-period fit")

# ---------------------------------------------------------------------------
# Part 2: synthetic control BY HAND (constrained least squares on pre-period outcomes)
# ---------------------------------------------------------------------------
wide = df.pivot(index="year", columns="state", values="cigsale")
pre = wide.index < 1989
X = wide.drop(columns="California")   # donors (T x J)
y = wide["California"]


def pre_mse(w):
    return ((y[pre] - X[pre] @ w) ** 2).mean()


w_hat = None
# TODO: minimize pre_mse over w with bounds 0 <= w_j <= 1 and the constraint sum(w) = 1, e.g.
#   res = minimize(pre_mse, np.ones(J) / J, method="SLSQP", bounds=[(0, 1)] * J,
#                  constraints=[{"type": "eq", "fun": lambda w: w.sum() - 1}])
#   w_hat = res.x
if w_hat is not None:
    gap = y[~pre] - X[~pre] @ w_hat
    print(f"   hand-rolled SC ATT {gap.mean():.2f} | pre RMSPE {np.sqrt(pre_mse(w_hat)):.2f} | "
          f"donors with weight > 0.05: {list(X.columns[w_hat > 0.05])}")
    ok = abs(gap.mean() - truth) < 1.5 and abs(w_hat.sum() - 1) < 1e-6 and w_hat.min() > -1e-8
    print(f"[{'PASS' if ok else 'FAIL'}] Part 2 your 5-line synthetic control works (convex, sparse weights)")

# ---------------------------------------------------------------------------
# Part 3: in-space placebo inference
# ---------------------------------------------------------------------------
if sc is not None:
    placebos = None  # TODO: sc.in_space_placebo()
    if placebos is not None:
        ranked = placebos.sort_values("rmspe_ratio", ascending=False).reset_index(drop=True)
        rank = int(ranked.index[ranked["unit"] == "California"][0]) + 1
        p_floor = None  # TODO: 1 / (number of donors + 1), i.e. 1 / (J + 1)
        if p_floor is not None:
            print(f"   California's post/pre RMSPE ratio ranks #{rank} of {len(ranked)} | "
                  f"placebo p = {sc.placebo_p_value:.3f} (floor {p_floor:.3f})")
            ok = rank == 1 and abs(sc.placebo_p_value - p_floor) < 1e-9
            print(f"[{'PASS' if ok else 'FAIL'}] Part 3 California is the most extreme unit: p hits the 1/(J+1) floor")
            # Q-A (answers.md): why use the RMSPE RATIO, not the raw post-period gap? And what does
            # the p-value floor imply if you only had 9 donor markets in a geo test?

# ---------------------------------------------------------------------------
# Part 4: why not plain DiD against the donor average?
# ---------------------------------------------------------------------------
did = None  # TODO: (y[~pre].mean() - y[pre].mean()) - (X[~pre].mean(axis=1).mean() - X[pre].mean(axis=1).mean())
if did is not None and sc is not None:
    print(f"   naive DiD vs donor average {did:.2f} | SC {sc.att:.2f} | truth {truth:.2f}")
    ok = abs(did - truth) > 2 * abs(sc.att - truth)
    print(f"[{'PASS' if ok else 'FAIL'}] Part 4 the donor average is a poor twin; SC's weighted twin is much closer")
    # Q-B (answers.md): in one sentence, when would plain DiD be fine here, and when is SC essential?

# ---------------------------------------------------------------------------
# Part 5 (unchecked, needs internet): the real Prop 99 data
# ---------------------------------------------------------------------------
RUN_REAL = False  # TODO (optional): set True
if RUN_REAL:
    p99 = dd.load_prop99()   # columns: state, year, lcigsale (log packs per capita), treated, ...
    print("   data source:", p99.attrs.get("source", "unknown"), "(if it says synthetic fallback, the download failed)")
    real = dd.SyntheticControl(v_method="inverse_variance", seed=1).fit(
        p99, outcome="lcigsale", treatment="treated", unit="state", time="year",
        treated_unit="California", post_periods=list(range(1989, 2001)))
    real.print_summary()
    # Compare with ADH (2010): by 2000, sales about 26 packs lower than synthetic California; placebo p = 1/39.
    # Note: here the outcome is in LOGS, so the ATT is an approximate proportional change.
