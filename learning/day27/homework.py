"""Day 27 homework: pre-trends power (Roth 2022) with diff-diff: what could your pre-test even see?

Run:  python learning/day27/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import warnings

import numpy as np
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 27 homework")
POST = [4, 5, 6, 7]          # treatment starts in period 4; reference period = 3 (the last pre-period)
TRUE_ATT = 2.0


def check(name, got, expected, tol):
    ok = got is not None and abs(float(got) - float(expected)) <= tol
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: got {got}, expected ~{expected}")
    return ok


def event_study(n_units):
    d = dd.generate_did_data(n_units=n_units, n_periods=8, treatment_effect=TRUE_ATT,
                             treatment_period=4, seed=5)
    return dd.TwoWayFixedEffects().fit(d, outcome="outcome", treatment="treated", time="period",
                                       unit="unit", event_study=True, post_periods=POST)


# ---------------------------------------------------------------------------
# Part 1: a small panel (40 units)
# ---------------------------------------------------------------------------
es_small = event_study(40)
pt_small = None  # TODO: dd.compute_pretrends_power(es_small, M=0.3)   (linear violation, slope 0.3 per period)
if pt_small is not None:
    mdv = pt_small.mdv
    print(f"   40 units: minimum detectable violation (80% power) = {mdv:.3f} per period")
    print(f"   power to detect slopes 0.15 / 0.30 / 0.50: "
          f"{pt_small.power_at(0.15):.2f} / {pt_small.power_at(0.3):.2f} / {pt_small.power_at(0.5):.2f}")
    check("Part 1a MDV for 40 units", mdv, 0.30, 0.03)

    # A linear violation of slope M biases event-time e (e = 1..4 after period 3) by M * e,
    # so the average post-period bias is M * mean([1, 2, 3, 4]) = 2.5 * M.
    bias_at_mdv = None  # TODO: 2.5 * mdv
    if bias_at_mdv is not None:
        print(f"   a violation your pre-test would MISS 20% of the time biases the ATT by {bias_at_mdv:.2f} "
              f"({bias_at_mdv / TRUE_ATT:.0%} of the true effect)")
        check("Part 1b bias from an MDV-sized violation", bias_at_mdv / TRUE_ATT, 0.37, 0.05)

        # -------------------------------------------------------------------
        # Part 2: ten times more units
        # -------------------------------------------------------------------
        pt_big = dd.compute_pretrends_power(event_study(400), M=0.3)
        bias_big = 2.5 * pt_big.mdv
        print(f"   400 units: MDV = {pt_big.mdv:.3f}, bias at MDV = {bias_big:.2f} ({bias_big / TRUE_ATT:.0%} of the effect)")
        print(f"[{'PASS' if pt_big.mdv < mdv / 2 else 'FAIL'}] Part 2 more units, a far more informative pre-test")
        # Q-A (answers.md): write the sentence you'd put in a readout for the 40-unit
        # study: "Our pre-trend test could only detect violations as large as ..., which
        # would bias the estimate by up to ..." Why is this more honest than
        # "no significant pre-trends"?

# ---------------------------------------------------------------------------
# Part 3: look at the event study itself
# ---------------------------------------------------------------------------
df = es_small.to_dataframe()
print(df[["event_time", "att", "se", "is_reference"]].to_string(index=False))
n_pre_coeffs = None  # TODO: number of rows in df whose event_time is < 3 (the estimated pre-period coefficients)
if n_pre_coeffs is not None:
    check("Part 3 three pre-period coefficients (periods 0, 1, 2; period 3 is the reference)", n_pre_coeffs, 3, 0)
    # Q-B (answers.md): the pre-period coefficients here are noisy (around 0.6 to 1.1 with
    # 40 units). How do Parts 1-2 change how much you trust "they look flat-ish"?
