"""Day 32 homework: Sun & Abraham event studies vs the naive dynamic TWFE event study.

Run:  python learning/day32/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import warnings

import numpy as np
import diff_diff as dd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
print("Day 32 homework")

# Staggered rollout (cohorts 3, 5, 7; 30% never treated), effects grow with time since
# adoption, AND cohorts differ: cohort 3 (the earliest adopters) gets an extra +4.
d = dd.generate_staggered_data(n_units=300, n_periods=10, never_treated_frac=0.3,
                               treatment_effect=2.0, dynamic_effects=True,
                               effect_growth=0.5, seed=7)
extra = np.where((d["first_treat"] == 3) & (d["treated"] == 1), 4.0, 0.0)
d["outcome"] += extra
d["true_effect"] += extra
d["rel"] = np.where(d["first_treat"] > 0, d["period"] - d["first_treat"], np.nan)
truth = d[d["treated"] == 1].groupby("rel")["true_effect"].mean()


def naive_event_study(data):
    """The classic 'dynamic TWFE': unit FE + period FE + relative-time dummies (ref = -1)."""
    df = data.copy()
    names = {}
    for e in range(-7, 7):
        if e == -1:
            continue
        col = f"rel_{e + 10}"
        df[col] = (df["rel"] == e).astype(int)
        names[col] = e
    fit = smf.ols("outcome ~ " + " + ".join(names) + " + C(unit) + C(period)", data=df).fit()
    return {e: fit.params[c] for c, e in names.items()}


naive = naive_event_study(d)

# ---------------------------------------------------------------------------
# Part 1: fit Sun & Abraham
# ---------------------------------------------------------------------------
sa = None  # TODO: dd.SunAbraham().fit(d, outcome="outcome", unit="unit", time="period", first_treat="first_treat")
if sa is not None:
    sa_es = {e: v["effect"] for e, v in sa.event_study_effects.items()}
    print(f"   {'e':>3} {'naive TWFE':>11} {'Sun-Abraham':>12} {'truth':>7}")
    for e in (-5, -4, -3, -2, 0, 1, 2, 3, 4, 5):
        print(f"   {e:>3} {naive[e]:>11.2f} {sa_es.get(e, np.nan):>12.2f} {truth.get(e, 0.0):>7.2f}")

    # -----------------------------------------------------------------------
    # Part 2: pre-periods: real pre-trends are ZERO here (by construction)
    # -----------------------------------------------------------------------
    sa_pre_max = max(abs(sa_es[e]) for e in (-5, -4, -3, -2))
    naive_pre_max = None  # TODO: the same max |coefficient| over e in (-5, -4, -3, -2), but for `naive`
    if naive_pre_max is not None:
        print(f"   largest |pre-period coefficient|: naive {naive_pre_max:.2f} | Sun-Abraham {sa_pre_max:.2f}")
        print(f"[{'PASS' if naive_pre_max > 0.8 and sa_pre_max < 0.3 else 'FAIL'}] "
              "Part 2 the naive event study shows FAKE pre-trends; Sun-Abraham does not")
        # Q-A (answers.md): a stakeholder sees the naive plot and concludes "parallel trends
        # fail, the analysis is invalid". What's actually going on? (Hint: contamination
        # from other relative periods when effects differ across cohorts.)

    # -----------------------------------------------------------------------
    # Part 3: post-periods
    # -----------------------------------------------------------------------
    err_sa = abs(sa_es[5] - truth[5])
    err_naive = None  # TODO: abs(naive[5] - truth[5])
    if err_naive is not None:
        print(f"   error at e = 5: naive {err_naive:.2f} | Sun-Abraham {err_sa:.2f}")
        print(f"[{'PASS' if err_naive > 0.5 and err_sa < 0.3 else 'FAIL'}] Part 3 Sun-Abraham tracks the true dynamic path")

        cs = dd.CallawaySantAnna().fit(d, outcome="outcome", unit="unit", time="period", first_treat="first_treat")
        print(f"   overall ATT: Sun-Abraham {sa.att:.2f} | Callaway-Sant'Anna {cs.att:.2f} | truth {d.loc[d.treated == 1, 'true_effect'].mean():.2f}")
        print(f"[{'PASS' if abs(sa.att - cs.att) < 0.1 else 'FAIL'}] Part 3b SA and CS agree (robustness across estimators)")
