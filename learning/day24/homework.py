"""Day 24 homework: parallel trends with diff-diff: what pre-tests can and can't tell you.

Run:  python learning/day24/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import warnings

import numpy as np
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 24 homework")
PRE = [0, 1, 2, 3]          # periods 0-3 are pre-treatment; treatment starts in period 4 (of 0-7)
TRUE_ATT = 2.0


def check(name, got, expected, tol):
    ok = got is not None and abs(float(got) - float(expected)) <= tol
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: got {got}, expected ~{expected}")
    return ok


def make(n_units, extra_trend, seed):
    """DiD panel; treated units get an EXTRA linear trend (violating parallel trends if > 0)."""
    d = dd.generate_did_data(n_units=n_units, n_periods=8, treatment_effect=TRUE_ATT,
                             treatment_period=4, seed=seed)
    d["outcome"] = d["outcome"] + extra_trend * d["treated"] * d["period"]
    return d


def did(d):
    return dd.DifferenceInDifferences(cluster="unit").fit(d, outcome="outcome", treatment="treated", post="post")


# ---------------------------------------------------------------------------
# Part 1: parallel trends hold
# ---------------------------------------------------------------------------
good = make(200, 0.0, seed=1)
pt_good = None  # TODO: dd.check_parallel_trends(good, outcome="outcome", time="period", treatment_group="treated", pre_periods=PRE)
if pt_good is not None:
    res = did(good)
    print(f"   pre-trend difference {pt_good['trend_difference']:.3f} (p={pt_good['p_value']:.2f}) | ATT {res.att:.2f}")
    print(f"[{'PASS' if pt_good['parallel_trends_plausible'] else 'FAIL'}] Part 1a pre-trends look parallel")
    check("Part 1b DiD recovers the true effect", res.att, TRUE_ATT, 0.25)

# ---------------------------------------------------------------------------
# Part 2: treated units are on a steeper trajectory (+0.4 per period)
# ---------------------------------------------------------------------------
bad = make(200, 0.4, seed=1)
pt_bad = dd.check_parallel_trends(bad, outcome="outcome", time="period", treatment_group="treated", pre_periods=PRE)
res_bad = did(bad)
print(f"   pre-trend difference {pt_bad['trend_difference']:.3f} (p={pt_bad['p_value']:.4f}) | ATT {res_bad.att:.2f}")
print(f"[{'PASS' if not pt_bad['parallel_trends_plausible'] else 'FAIL'}] Part 2a the pre-test flags the violation")

# The 2x2 DiD compares the mean of post periods (4..7) with the mean of pre periods (0..3).
# A differential trend of 0.4/period therefore adds a bias of 0.4 * (mean post period - mean pre period).
expected_bias = None  # TODO: 0.4 * (np.mean([4, 5, 6, 7]) - np.mean(PRE))
if expected_bias is not None:
    check("Part 2b the bias matches 0.4 x (5.5 - 1.5)", res_bad.att - TRUE_ATT, expected_bias, 0.25)
    # Q-A (answers.md): the estimate is about 3.6 instead of 2.0. Write the sentence you
    # would put in a readout, and name two diff-diff tools you'd use next (hint: Honest
    # DiD in week 7, and covariates or a better control group).

# ---------------------------------------------------------------------------
# Part 3: "no significant pre-trend" is NOT proof: low power with 20 units
# ---------------------------------------------------------------------------
# A real violation of +0.2/period (bias = 0.8, i.e. 40% of the true effect).
R = 200
passed = equivalent = 0
for s in range(R):
    d = make(20, 0.2, seed=1000 + s)
    r = dd.check_parallel_trends(d, outcome="outcome", time="period", treatment_group="treated", pre_periods=PRE)
    e = None  # TODO: dd.equivalence_test_trends(d, outcome="outcome", time="period", treatment_group="treated", unit="unit", pre_periods=PRE)
    if e is None:
        passed = None
        break
    passed += r["parallel_trends_plausible"]
    equivalent += e["equivalent"]
if passed is not None:
    print(f"   with a REAL violation: simple pre-test says 'plausible' {passed/R:.0%} of the time; "
          f"equivalence test certifies parallel {equivalent/R:.0%}")
    print(f"[{'PASS' if passed / R > 0.8 and equivalent / R < 0.5 else 'FAIL'}] "
          "Part 3 a non-significant pre-test misses a real violation; TOST is more cautious")
    # Q-B (answers.md): why is "we failed to reject parallel pre-trends" weak evidence?
    # Why does an equivalence test (TOST) flip the burden of proof? Its default margin
    # here is 0.5 x the pooled SD. Is that margin meaningful for YOUR effect size?
