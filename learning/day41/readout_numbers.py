"""Day 41 helper: the numbers for today's two readouts. No TODOs; run it and use the output.

Run:  python learning/day41/readout_numbers.py
Scenario A (few treated units): a brand campaign ran in ONE region (Pacific NW) from week 40 of 52.
Scenario B (sensitivity): the Day 37 Honest DiD results on minimum wage and teen employment (mpdta).
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd

warnings.filterwarnings("ignore")

# ---------------- Scenario A: one treated region, 30 donor regions, 52 weeks ----------------
rng = np.random.default_rng(41)
J, W, START = 30, 52, 40
F = np.cumsum(rng.normal(0, 1, (W, 2)), axis=0)
L = rng.uniform(0.3, 1.2, (J, 2))
season = 8 * np.sin(np.arange(W) / 52 * 2 * np.pi)
Y0 = 200 + season[:, None] + F @ L.T * 4 + rng.normal(0, 3, (W, J))       # weekly sign-ups per 100k adults
w = np.zeros(J)
w[[2, 5, 11, 19, 23]] = [0.3, 0.25, 0.2, 0.15, 0.1]
lift = np.where(np.arange(W) >= START, 12.0, 0.0)
y_pnw = Y0 @ w + 35 + rng.normal(0, 2.5, W) + lift                        # PNW runs ~35 above donors
rows = [("Pacific NW", t, y_pnw[t]) for t in range(W)] + [(f"R{j:02d}", t, Y0[t, j]) for t in range(W) for j in range(J)]
df = pd.DataFrame(rows, columns=["region", "week", "signups"])
df["campaign_region"] = (df["region"] == "Pacific NW").astype(int)
df["treated"] = ((df["region"] == "Pacific NW") & (df["week"] >= START)).astype(int)
POST = list(range(START, W))

base = df.loc[(df.region == "Pacific NW") & (df.week < START), "signups"].mean()
sd = dd.SyntheticDiD(seed=1).fit(df, outcome="signups", treatment="campaign_region", unit="region",
                                 time="week", post_periods=POST)
sc = dd.SyntheticControl(v_method="inverse_variance", seed=1).fit(
    df, outcome="signups", treatment="treated", unit="region", time="week",
    treated_unit="Pacific NW", post_periods=POST)
sc.in_space_placebo()
itp = sd.in_time_placebo(fake_treatment_periods=[28, 32, 36])
conc = sd.get_weight_concentration(top_k=3)

print("SCENARIO A: brand campaign in ONE region (Pacific NW), weeks 40-51 (12 weeks)")
print(f"   Pacific NW pre-campaign baseline: {base:.1f} sign-ups / 100k adults / week")
print(f"   Synthetic DiD (primary): {sd.att:+.1f} per week (placebo SE {sd.se:.1f}; 95% CI "
      f"{sd.att - 1.96 * sd.se:+.1f} to {sd.att + 1.96 * sd.se:+.1f}) = {sd.att / base:+.1%} of baseline")
print(f"   Synthetic control: {sc.att:+.1f} | pre-period RMSPE {sc.pre_rmspe:.1f} (Pacific NW sits ~35 above every donor)")
print(f"   SC in-space placebo p = {sc.placebo_p_value:.3f} (floor 1/{J + 1} = {1 / (J + 1):.3f})")
print("   SDiD in-time placebos (fake launch weeks, should be ~0):")
print(itp.round(2).to_string(index=False))
print(f"   SDiD weight concentration: {conc}")

# ---------------- Scenario B: Honest DiD sensitivity (Day 37, mpdta) ----------------
d = dd.load_mpdta()
cs = dd.CallawaySantAnna(base_period="universal").fit(d, outcome="lemp", unit="countyreal", time="year",
                                                       first_treat="first_treat")
es = cs.aggregate("event_study")
h = dd.HonestDiD(method="relative_magnitude")
grid = h.sensitivity_analysis(es, M_grid=[0, 0.25, 0.5, 0.75, 1.0]).to_dataframe()
print("\nSCENARIO B: minimum wage -> teen employment, Honest DiD (relative magnitudes), 4-year average effect")
print(grid[["M", "ci_lb", "ci_ub", "is_significant"]].round(3).to_string(index=False))
print(f"   breakdown value M_bar = {h.breakdown_value(es):.2f}")
on_impact = dd.compute_honest_did(es, method="relative_magnitude", M=1.0, l_vec=np.array([1, 0, 0, 0]))
print(f"   on-impact (year 0 only) robust CI at M=1: [{on_impact.ci_lb:.3f}, {on_impact.ci_ub:.3f}]")
