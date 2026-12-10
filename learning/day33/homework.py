"""Day 33 homework: imputation (BJS), two-stage (Gardner) and stacked DiD, and why they disagree.

Run:  python learning/day33/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped. Part 4 takes a few seconds.
"""
import warnings

import numpy as np
import diff_diff as dd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
print("Day 33 homework")


def make_data(seed):
    """Staggered rollout (cohorts 3, 5, 7; 30% never treated), growing effects, cohort 3 gets +4."""
    d = dd.generate_staggered_data(n_units=300, n_periods=10, never_treated_frac=0.3,
                                   treatment_effect=2.0, dynamic_effects=True,
                                   effect_growth=0.5, seed=seed)
    extra = np.where((d["first_treat"] == 3) & (d["treated"] == 1), 4.0, 0.0)
    d["outcome"] += extra
    d["true_effect"] += extra
    d["rel"] = np.where(d["first_treat"] > 0, d["period"] - d["first_treat"], np.nan)
    return d


d = make_data(11)
truth = d.loc[d["treated"] == 1, "true_effect"].mean()
twfe = smf.ols("outcome ~ treated + C(unit) + C(period)", data=d).fit().params["treated"]
cols = dict(outcome="outcome", unit="unit", time="period", first_treat="first_treat")

# ---------------------------------------------------------------------------
# Part 1: imputation vs two-stage vs TWFE
# ---------------------------------------------------------------------------
imp = None  # TODO: dd.ImputationDiD().fit(d, **cols)
ts = None   # TODO: dd.TwoStageDiD().fit(d, **cols)
if imp is not None and ts is not None:
    print(f"   truth {truth:.2f} | TWFE {twfe:.2f} | imputation {imp.att:.3f} (SE {imp.se:.3f}) "
          f"| two-stage {ts.att:.3f} (SE {ts.se:.3f})")
    ok = abs(imp.att - ts.att) < 1e-6 and abs(imp.att - truth) < 0.15 and abs(twfe - truth) > 1.0
    print(f"[{'PASS' if ok else 'FAIL'}] Part 1 imputation = two-stage point estimate, near truth; TWFE is biased")
    # Q-A (answers.md): same point estimate, SEs differ ~5x. Why? Which would you report, and how
    # would you describe the choice in a readout?

# ---------------------------------------------------------------------------
# Part 2: imputation BY HAND
# ---------------------------------------------------------------------------
# Step 1: fit unit + period FE on UNTREATED observations only (d.treated == 0).
# Step 2: predict Y(0) for treated observations. Step 3: average Y - Y(0_hat).
untreated = d[d["treated"] == 0]
treated_obs = d[d["treated"] == 1].copy()
fe_model = None  # TODO: smf.ols("outcome ~ C(unit) + C(period)", data=untreated).fit()
if fe_model is not None:
    treated_obs["y0_hat"] = fe_model.predict(treated_obs)
    my_att = None  # TODO: (treated_obs["outcome"] - treated_obs["y0_hat"]).mean()
    if my_att is not None:
        ref = dd.ImputationDiD().fit(d, **cols).att
        print(f"   hand-rolled imputation {my_att:.6f} | diff-diff {ref:.6f}")
        print(f"[{'PASS' if abs(my_att - ref) < 1e-4 else 'FAIL'}] Part 2 your 3-step imputation matches diff-diff")

# ---------------------------------------------------------------------------
# Part 3: stacked DiD and its TRIMMED estimand
# ---------------------------------------------------------------------------
stk = None  # TODO: dd.StackedDiD(kappa_pre=2, kappa_post=3).fit(d, **cols)
if stk is not None:
    kept = sorted(int(g) for g in stk.groups)
    print(f"   cohorts kept in the stack: {kept} (all cohorts: 3, 5, 7)")
    # The stacked target: treated obs from the KEPT cohorts, event times 0..kappa_post only.
    stk_truth = None  # TODO: d.loc[(d.treated == 1) & d.first_treat.isin(kept) & (d.rel <= 3), "true_effect"].mean()
    if stk_truth is not None:
        print(f"   stacked ATT {stk.att:.2f} | its own (trimmed) truth {stk_truth:.2f} | full-sample truth {truth:.2f}")
        ok = kept == [3, 5] and abs(stk.att - stk_truth) < 0.2 and abs(stk.att - truth) > 0.3
        print(f"[{'PASS' if ok else 'FAIL'}] Part 3 stacked matches its trimmed estimand (cohort 7 dropped), not the full ATT")
        # Q-B (answers.md): why was cohort 7 dropped? A PM asks "why is the stacked number lower?"
        # Answer in 2 sentences without jargon.

# ---------------------------------------------------------------------------
# Part 4: efficiency, a mini Monte Carlo (imputation vs Callaway-Sant'Anna)
# ---------------------------------------------------------------------------
N_SIMS = 0  # TODO: set to 20
if N_SIMS:
    err_imp, err_cs = [], []
    for s in range(N_SIMS):
        ds = make_data(100 + s)
        t = ds.loc[ds["treated"] == 1, "true_effect"].mean()
        err_imp.append(dd.ImputationDiD().fit(ds, **cols).att - t)
        err_cs.append(dd.CallawaySantAnna().fit(ds, **cols).att - t)
    sd_imp, sd_cs = np.std(err_imp), np.std(err_cs)
    print(f"   SD of estimation error over {N_SIMS} datasets: imputation {sd_imp:.3f} | CS {sd_cs:.3f}")
    print(f"[{'PASS' if sd_imp < sd_cs and abs(np.mean(err_imp)) < 0.05 else 'FAIL'}] "
          "Part 4 imputation is unbiased AND more efficient here (uses all pre-periods)")
