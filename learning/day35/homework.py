"""Day 35 weekend project: one real staggered rollout (mpdta), five estimators, one reconciled answer.

Run:  python learning/day35/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped. Then write Part 5 in answers.md.
"""
import warnings

import numpy as np
import diff_diff as dd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
print("Day 35 weekend project: minimum wage and teen employment (mpdta)")

d = dd.load_mpdta()                      # countyreal, year 2003-2007, lemp (log teen emp), first_treat
d["treated"] = ((d["first_treat"] > 0) & (d["year"] >= d["first_treat"])).astype(int)
cols = dict(outcome="lemp", unit="countyreal", time="year", first_treat="first_treat")
print("   counties per wave:", d.groupby("first_treat")["countyreal"].nunique().to_dict(), "(0 = never treated)")

twfe = smf.ols("lemp ~ treated + C(countyreal) + C(year)", data=d).fit(
    cov_type="cluster", cov_kwds={"groups": d["countyreal"]})
print(f"   TWFE (naive): {twfe.params['treated']:.4f} (SE {twfe.bse['treated']:.4f})")

# ---------------------------------------------------------------------------
# Part 1: diagnose TWFE with Goodman-Bacon
# ---------------------------------------------------------------------------
bacon = None  # TODO: dd.BaconDecomposition().fit(d, outcome="lemp", unit="countyreal", time="year", first_treat="first_treat")
if bacon is not None:
    w = bacon.weight_by_type()
    clean = w["treated_vs_never"]
    print(f"   Bacon weights: {({k: round(v, 3) for k, v in w.items()})}")
    print(f"[{'PASS' if clean > 0.8 else 'FAIL'}] Part 1 most TWFE weight ({clean:.0%}) is on clean treated-vs-never "
          "comparisons, so expect TWFE to be close to the robust estimators here")

# ---------------------------------------------------------------------------
# Part 2: the robustness table (CS primary, SA, imputation)
# ---------------------------------------------------------------------------
cs = None   # TODO: dd.CallawaySantAnna().fit(d, **cols)          (never-treated controls, base year g-1)
sa = None   # TODO: dd.SunAbraham().fit(d, **cols)
imp = None  # TODO: dd.ImputationDiD().fit(d, **cols)
if cs is not None and sa is not None and imp is not None:
    print(f"   {'estimator':<28}{'ATT':>9}{'SE':>8}")
    for name, att, se in [("TWFE (naive)", twfe.params["treated"], twfe.bse["treated"]),
                          ("Callaway-Sant'Anna (primary)", cs.att, cs.se),
                          ("Sun-Abraham", sa.att, sa.se), ("Imputation (BJS)", imp.att, imp.se)]:
        print(f"   {name:<28}{att:>9.4f}{se:>8.4f}   (~{100 * (np.exp(att) - 1):+.1f}%)")
    es = cs.aggregate("event_study").to_dataframe().set_index("event_time")["att"]
    print("   CS event study:", es.round(4).to_dict())
    ok = abs(cs.att - (-0.0400)) < 0.001 and abs(sa.att - cs.att) < 1e-4 and abs(es[2] - (-0.1373)) < 0.001
    print(f"[{'PASS' if ok else 'FAIL'}] Part 2 CS matches the published R `did` output (-0.040; e=2: -0.137) and SA = CS")

    # -----------------------------------------------------------------------
    # Part 3: why is imputation MORE negative? Look at pre-periods on a common base.
    # -----------------------------------------------------------------------
    cs_u = None  # TODO: dd.CallawaySantAnna(base_period="universal").fit(d, **cols)
    if cs_u is not None:
        pre = cs_u.aggregate("event_study").to_dataframe().set_index("event_time")["att"]
        print(f"   universal-base pre-periods (vs e=-1): e=-3 {pre[-3]:+.4f}, e=-2 {pre[-2]:+.4f}")
        ok = pre[-3] > 0.015 and pre[-2] > 0.015 and imp.att < cs.att - 0.005
        print(f"[{'PASS' if ok else 'FAIL'}] Part 3 treated counties were drifting DOWN before treatment; imputation, "
              "which fits Y(0) on all pre-years, absorbs that drift into a more negative effect")
        # Q-A (answers.md): is the imputation-vs-CS gap noise, an estimand difference, or an assumption
        # difference? Which number would you headline, and what sensitivity analysis would you add?

# ---------------------------------------------------------------------------
# Part 4: stacked DiD, and reproducing it EXACTLY from CS by aligning the estimand
# ---------------------------------------------------------------------------
stk = None  # TODO: dd.StackedDiD(kappa_pre=1, kappa_post=1, control_group="never_treated").fit(d, **cols)
if stk is not None and cs is not None:
    kept = sorted(int(g) for g in stk.groups)
    num = den = 0.0
    for (g, t), v in cs.group_time_effects.items():
        in_window = None  # TODO: (g in kept) and (0 <= t - g <= 1)
        if in_window:
            num += v["effect"] * v["n_treated"]
            den += v["n_treated"]
    if den:
        cs_trim = num / den
        print(f"   stacked kept waves {kept}: stacked {stk.att:.4f} | CS on the same estimand {cs_trim:.4f} "
              f"| CS overall {cs.att:.4f}")
        ok = kept == [2004, 2006] and abs(stk.att - cs_trim) < 1e-4 and abs(stk.att - cs.att) > 0.005
        print(f"[{'PASS' if ok else 'FAIL'}] Part 4 align estimand + control group and stacked = CS exactly; "
              "the headline gap was purely the estimand")

# ---------------------------------------------------------------------------
# Part 5 (answers.md): one-page readout, Day 34 format
# ---------------------------------------------------------------------------
# TL;DR in % terms with CI · design (state minimum-wage increases, 3 waves) · validity (pre-periods,
# what they show) · robustness table · ONE reconciliation paragraph classifying each gap as
# estimand / control group / assumption / noise · threats (policy endogeneity, state-level shocks,
# spillovers to neighbouring counties, log outcome = % of a small base) · recommendation.
