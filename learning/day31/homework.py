"""Day 31 homework: Callaway & Sant'Anna (2021) with diff-diff: staggered DiD done right.

Run:  python learning/day31/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import warnings

import diff_diff as dd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
print("Day 31 homework")


def check(name, got, expected, tol):
    ok = got is not None and abs(float(got) - float(expected)) <= tol
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: got {got}, expected ~{expected}")
    return ok


# Staggered rollout: cohorts first treated in periods 3, 5, 7; 30% never treated.
# Effects GROW with time since adoption (+1 per period after the first).
d = dd.generate_staggered_data(n_units=300, n_periods=10, never_treated_frac=0.3,
                               treatment_effect=2.0, dynamic_effects=True,
                               effect_growth=0.5, seed=7)
truth = d.loc[d["treated"] == 1, "true_effect"].mean()
twfe = smf.ols("outcome ~ treated + C(unit) + C(period)", data=d).fit().params["treated"]
print(f"   truth (average effect over treated unit-periods) = {truth:.2f} | TWFE = {twfe:.2f}")

# ---------------------------------------------------------------------------
# Part 1: Callaway-Sant'Anna with never-treated controls
# ---------------------------------------------------------------------------
cs = None  # TODO: dd.CallawaySantAnna().fit(d, outcome="outcome", unit="unit", time="period", first_treat="first_treat")
if cs is not None:
    print(f"   CS overall ATT = {cs.att:.2f} (SE {cs.se:.3f})")
    check("Part 1a CS recovers the truth", cs.att, truth, 0.15)
    print(f"[{'PASS' if abs(twfe - truth) > 3 * abs(cs.att - truth) else 'FAIL'}] Part 1b CS beats TWFE by a wide margin")

    # -----------------------------------------------------------------------
    # Part 2: event-study aggregation: effects by time since adoption
    # -----------------------------------------------------------------------
    es = cs.aggregate("event_study").to_dataframe()
    print(es[["event_time", "att", "se"]].to_string(index=False))
    att_e0 = None  # TODO: the att at event_time == 0 (es.loc[es.event_time == 0, "att"].iloc[0])
    att_e3 = es.loc[es["event_time"] == 3, "att"].iloc[0]
    if att_e0 is not None:
        check("Part 2a effect on impact (e = 0) is about 2", att_e0, 2.0, 0.2)
        check("Part 2b it grows by about 1 per period (e = 3 is about 5)", att_e3, 5.0, 0.25)
        pre = es[es["event_time"] < 0]
        print(f"[{'PASS' if (pre['att'].abs() < 0.4).all() else 'FAIL'}] Part 2c pre-period coefficients are near zero")
        # Q-A (answers.md): the PRODUCT insight here is that effects grow. What would you
        # tell the PM about (1) launch evaluation windows and (2) forecasting impact?

    # -----------------------------------------------------------------------
    # Part 3: group (cohort) aggregation, and not-yet-treated controls
    # -----------------------------------------------------------------------
    grp = cs.aggregate("group").to_dataframe()
    print(grp[["label", "att", "se"]].to_string(index=False))
    print(f"[{'PASS' if grp['att'].is_monotonic_decreasing else 'FAIL'}] "
          "Part 3a earlier cohorts show larger average effects (longer exposure)")
    cs_nyt = None  # TODO: same as cs, but CallawaySantAnna(control_group="not_yet_treated")
    if cs_nyt is not None:
        check("Part 3b not-yet-treated controls give the same answer here", cs_nyt.att, cs.att, 0.1)
        # Q-B (answers.md): when would never-treated vs not-yet-treated controls DIFFER?
        # Which assumption does each rely on? What if there are no never-treated units?
