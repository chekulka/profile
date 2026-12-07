"""Day 30 homework: why two-way fixed effects (TWFE) fails with staggered rollouts.

Run:  python learning/day30/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import warnings

import diff_diff as dd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")
print("Day 30 homework")


def check(name, got, expected, tol):
    ok = got is not None and abs(float(got) - float(expected)) <= tol
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: got {got}, expected ~{expected}")
    return ok


def twfe(d):
    """The classic regression: y ~ treated + unit FE + period FE."""
    return smf.ols("outcome ~ treated + C(unit) + C(period)", data=d).fit().params["treated"]


# Staggered rollout: 300 units, 10 periods, cohorts first treated in periods 3, 5 and 7,
# and NO never-treated units (everyone eventually gets the feature).
def rollout(dynamic):
    return dd.generate_staggered_data(n_units=300, n_periods=10, never_treated_frac=0.0,
                                      treatment_effect=2.0, dynamic_effects=dynamic,
                                      effect_growth=0.5, seed=7)


# ---------------------------------------------------------------------------
# Part 1: constant effects: TWFE works
# ---------------------------------------------------------------------------
static = rollout(dynamic=False)
true_static = static.loc[static["treated"] == 1, "true_effect"].mean()
est_static = twfe(static)
print(f"   constant effect: truth {true_static:.2f} | TWFE {est_static:.2f}")
check("Part 1 TWFE is fine when effects are constant", est_static, true_static, 0.1)

# ---------------------------------------------------------------------------
# Part 2: effects that GROW over time since treatment: TWFE breaks
# ---------------------------------------------------------------------------
dyn = rollout(dynamic=True)
true_dyn = None  # TODO: mean of dyn["true_effect"] over treated observations (dyn["treated"] == 1)
if true_dyn is not None:
    est_dyn = twfe(dyn)
    print(f"   growing effects: truth {true_dyn:.2f} | TWFE {est_dyn:.2f}")
    print(f"[{'PASS' if est_dyn < 0.5 * true_dyn else 'FAIL'}] Part 2 TWFE recovers less than half the true effect")

    # -----------------------------------------------------------------------
    # Part 3: the Goodman-Bacon decomposition explains WHY
    # -----------------------------------------------------------------------
    bacon = None  # TODO: dd.BaconDecomposition().fit(dyn, outcome="outcome", unit="unit", time="period", first_treat="first_treat")
    if bacon is not None:
        w = bacon.weight_by_type()
        e = bacon.effect_by_type()
        print(f"   TWFE = {bacon.twfe_estimate:.3f}, built from:")
        for k in ("earlier_vs_later", "later_vs_earlier"):
            print(f"     {k:<17} weight {w[k]:.2f}  average 2x2 effect {e[k]:.2f}")
        forbidden_weight = None  # TODO: the weight on 'later_vs_earlier' (already-treated units used as controls)
        if forbidden_weight is not None:
            check("Part 3a nearly half the TWFE weight is on forbidden comparisons", forbidden_weight, 0.49, 0.03)
            rebuilt = w["earlier_vs_later"] * e["earlier_vs_later"] + w["later_vs_earlier"] * e["later_vs_earlier"]
            check("Part 3b TWFE = weighted average of the 2x2 comparisons", rebuilt, bacon.twfe_estimate, 0.02)
            # Q-A (answers.md): the 'later vs earlier' comparisons average only ~0.11, even
            # though every effect in the data is >= 2. Explain why using already-treated units
            # (whose effects keep GROWING) as controls drags the estimate down. Could it even
            # flip the sign? When?
