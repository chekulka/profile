"""Day 26 homework: placebo and falsification tests with diff-diff.

Run:  python learning/day26/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import warnings

import numpy as np
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 26 homework")
PRE, POST = [0, 1, 2, 3], [4, 5, 6, 7]


def base_data():
    return dd.generate_did_data(n_units=60, n_periods=8, treatment_effect=2.0, treatment_period=4, seed=3)


# ---------------------------------------------------------------------------
# Part 1: the full placebo suite on clean data
# ---------------------------------------------------------------------------
clean = base_data()
suite = None  # TODO: dd.run_all_placebo_tests(clean, outcome="outcome", treatment="treated", time="period",
#                     unit="unit", pre_periods=PRE, post_periods=POST, n_permutations=300, seed=1, cluster="unit")
if suite is not None:
    for name, r in suite.items():
        print(f"   {name:<15} effect {r.placebo_effect:+.3f}  p = {r.p_value:.4f}")
    fake_ok = all(not suite[f"fake_timing_{p}"].is_significant for p in (1, 2, 3))
    perm_ok = suite["permutation"].p_value < 0.01
    loo = np.array(list(suite["leave_one_out"].leave_one_out_effects.values()))
    print(f"   leave-one-out ATT range: {loo.min():.2f} to {loo.max():.2f}")
    print(f"[{'PASS' if fake_ok else 'FAIL'}] Part 1a no fake effects in the pre-period")
    print(f"[{'PASS' if perm_ok else 'FAIL'}] Part 1b the real effect beats every random reassignment")
    print(f"[{'PASS' if loo.max() - loo.min() < 0.3 else 'FAIL'}] Part 1c no single unit drives the result")
    # Q-A (answers.md): the permutation p-value is 0.0033 = 1/301. Why can't it be
    # smaller with 300 permutations? What does the permutation test assume?

# ---------------------------------------------------------------------------
# Part 2: a pre-trend violation, and why clustering matters for placebo tests too
# ---------------------------------------------------------------------------
violated = base_data()
violated["outcome"] += 0.5 * violated["treated"] * violated["period"]

no_cluster = dd.placebo_timing_test(violated, outcome="outcome", treatment="treated", time="period",
                                    fake_treatment_period=2, post_periods=POST)
clustered = None  # TODO: same call, plus cluster="unit"
if clustered is not None:
    print(f"   fake treatment at period 2: effect {clustered.placebo_effect:+.2f} | "
          f"p without clustering {no_cluster.p_value:.3f} | p clustered by unit {clustered.p_value:.4f}")
    ok = (not no_cluster.is_significant) and clustered.is_significant
    print(f"[{'PASS' if ok else 'FAIL'}] Part 2 only the correctly clustered placebo catches the violation")
    # Q-B (answers.md): the unclustered test MISSED a real violation (it was too
    # conservative here, like Day 3's unclustered DiD). What's the general lesson for
    # running diagnostics?

# ---------------------------------------------------------------------------
# Part 3: leave-one-out finds an influential unit
# ---------------------------------------------------------------------------
outlier = base_data()
bad_unit = outlier.loc[outlier["treated"] == 1, "unit"].iloc[0]
outlier.loc[(outlier["unit"] == bad_unit) & (outlier["post"] == 1), "outcome"] += 60   # e.g. a data error
loo = dd.leave_one_out_test(outlier, outcome="outcome", treatment="treated", post="post", unit="unit")
effects = loo.leave_one_out_effects
most_influential = None  # TODO: the unit whose removal moves the ATT the most away from loo.original_effect
if most_influential is not None:
    shift = loo.original_effect - effects[most_influential]
    print(f"   full-sample ATT {loo.original_effect:.2f}; dropping unit {most_influential} moves it by {shift:+.2f}")
    print(f"[{'PASS' if most_influential == bad_unit else 'FAIL'}] Part 3 leave-one-out pinpoints the influential unit")
    # Q-C (answers.md): leave-one-out showed the VIOLATED data from Part 2 as "stable".
    # Why doesn't stability prove the estimate is unbiased?
