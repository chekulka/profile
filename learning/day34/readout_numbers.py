"""Day 34 helper: the numbers (and the plot) for today's staggered-rollout readout. No TODOs.

Run:  python learning/day34/readout_numbers.py
Writes learning/day34/event_study.png
"""
import os
import warnings

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import diff_diff as dd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))

# Scenario: "Activity Highlights" launched to 400 community servers in 3 waves (weeks 3, 5, 7)
# out of 10 weeks; 25% of servers never got it (held back for capacity reasons, chosen at random).
# Outcome: weekly messages per active member. Wave 1 = early-access servers (power users).
d = dd.generate_staggered_data(n_units=400, n_periods=10, never_treated_frac=0.25,
                               treatment_effect=1.5, dynamic_effects=True,
                               effect_growth=0.3, seed=34)
extra = np.where((d["first_treat"] == 3) & (d["treated"] == 1), 2.5, 0.0)
d["outcome"] = d["outcome"] + extra + 40.0          # baseline ~40 messages/member/week
cols = dict(outcome="outcome", unit="unit", time="period", first_treat="first_treat")

base = d.loc[d["period"] < d.loc[d["first_treat"] > 0, "first_treat"].min(), "outcome"].mean()
print(f"Baseline (all servers, pre-launch weeks 0-2): {base:.1f} messages/member/week")
print(f"Servers: {d.unit.nunique()} | waves: " +
      ", ".join(f"week {int(g)}: {int(n)}" for g, n in d.groupby('first_treat').unit.nunique().items() if g > 0) +
      f" | never treated: {d.loc[d.first_treat == 0, 'unit'].nunique()}")

# 1) Estimator robustness table
tw = smf.ols("outcome ~ treated + C(unit) + C(period)", data=d).fit(
    cov_type="cluster", cov_kwds={"groups": d["unit"]})
cs = dd.CallawaySantAnna(control_group="not_yet_treated").fit(d, **cols)
sa = dd.SunAbraham().fit(d, **cols)
im = dd.ImputationDiD().fit(d, **cols)
print("\nEstimator robustness table (overall ATT, messages/member/week)")
print(f"   {'estimator':<34}{'ATT':>7}{'95% CI':>18}")
rows = [("TWFE (naive, NOT robust)", tw.params["treated"], tw.conf_int().loc["treated"].tolist()),
        ("Callaway-Sant'Anna (primary)", cs.att, list(cs.conf_int)),
        ("Sun-Abraham", sa.att, list(sa.conf_int)),
        ("Imputation (BJS)", im.att, list(im.conf_int))]
for name, att, ci in rows:
    print(f"   {name:<34}{att:>7.2f}   [{ci[0]:>5.2f}, {ci[1]:>5.2f}]   ({att / base:+.1%} of baseline)")

# 2) Event study (CS, the primary estimator)
es_res = cs.aggregate("event_study")
es = es_res.to_dataframe()
print("\nCS event study (weeks relative to launch)")
print(es[["event_time", "att", "conf_int_lower", "conf_int_upper"]].round(2).to_string(index=False))

# 3) Heterogeneity by wave
grp = cs.aggregate("group").to_dataframe()
print("\nCS effect by launch wave")
print(grp[["label", "att", "conf_int_lower", "conf_int_upper"]].rename(columns={"label": "wave (launch week)"}).round(2).to_string(index=False))

ax = dd.plot_event_study(es_res, title="Activity Highlights: effect on messages per member, by week since launch",
                         ylabel="Change in messages/member/week", xlabel="Weeks relative to launch",
                         show=False)
fig = ax.get_figure() if hasattr(ax, "get_figure") else plt.gcf()
fig.savefig(os.path.join(HERE, "event_study.png"), dpi=150, bbox_inches="tight")
print(f"\nSaved plot: {os.path.join(HERE, 'event_study.png')}")
