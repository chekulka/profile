"""Weekend project (Week 5): a complete 2x2 DiD on real data, following diff-diff's 8-step workflow.

Data: Card & Krueger (1994). New Jersey raised its minimum wage in April 1992
(from $4.25 to $5.05); neighboring eastern Pennsylvania did not. Fast-food stores
were surveyed before (Feb 1992) and after (Nov 1992). Outcome: full-time-equivalent
(FTE) employment per store.

Run:  python learning/day28/homework.py
Fill in every TODO, then write the readout (Part 9) in answers.md.
"""
import warnings

import pandas as pd
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Weekend project: Card & Krueger, the 8-step way\n")
ck = dd.load_card_krueger()


def to_long(pre_col, post_col):
    a = ck.assign(post=0, y=ck[pre_col])
    b = ck.assign(post=1, y=ck[post_col])
    return pd.concat([a, b])[["store_id", "state", "chain", "treated", "post", "y"]].dropna(subset=["y"])


def did(data, **fit_kwargs):
    return dd.DifferenceInDifferences(cluster="store_id").fit(
        data, outcome="y", treatment="treated", post="post", **fit_kwargs)


emp = to_long("emp_pre", "emp_post")

# STEP 1 - Target parameter (write in answers.md): the ATT of NJ's minimum-wage increase
#          on FTE employment in NJ fast-food stores, Feb -> Nov 1992.
# STEP 2 - Assumptions (write in answers.md): parallel trends NJ vs PA, no anticipation,
#          no spillovers across the border (SUTVA), and stable store composition.

# STEP 3 - Parallel trends: with ONE pre-period, no pre-trend test is possible.
n_pre_periods = None  # TODO: number of distinct pre-treatment survey waves in this data (an integer)
if n_pre_periods is not None:
    print(f"STEP 3: pre-periods available = {n_pre_periods} -> no pre-trend test; argue PT from design instead")

# "First stage": did the policy actually change wages? (if not, there is nothing to evaluate)
wage = to_long("wage_pre", "wage_post")
first_stage = None  # TODO: did(wage)
if first_stage is not None:
    print(f"First stage: starting wage DiD = +${first_stage.att:.2f} (SE {first_stage.se:.2f})")
    print(f"[{'PASS' if 0.4 < first_stage.att < 0.6 else 'FAIL'}] the policy really raised NJ wages relative to PA")

# STEP 4-5 - Estimator and estimate (2x2 DiD, cluster by store; print the cluster count first)
print(f"\nSTEP 5: clusters (stores) = {emp['store_id'].nunique()}")
main = None  # TODO: did(emp)
if main is not None:
    lo, hi = main.conf_int
    print(f"Main estimate: ATT = {main.att:+.2f} FTE (95% CI {lo:+.2f} to {hi:+.2f}, p = {main.p_value:.3f})")
    print(f"[{'PASS' if abs(main.att - 2.75) < 0.05 else 'FAIL'}] matches the classic ~+2.75 FTE result")

    # STEP 6 - Sensitivity: balanced panel (stores observed in BOTH waves)
    balanced = emp.groupby("store_id").filter(lambda g: len(g) == 2)
    bal = did(balanced)
    print(f"\nSTEP 6: balanced panel ({balanced['store_id'].nunique()} stores) ATT = {bal.att:+.2f}")

    # STEP 7 - Heterogeneity by chain
    print("\nSTEP 7: by chain")
    for chain, g in emp.groupby("chain"):
        r = did(g)
        print(f"   {chain:<7} ATT {r.att:+.2f} (SE {r.se:.2f}, n stores {g['store_id'].nunique()})")

    # STEP 8 - Robustness: chain fixed effects
    fe = None  # TODO: did(emp, fixed_effects=["chain"])
    if fe is not None:
        print(f"\nSTEP 8: with chain fixed effects ATT = {fe.att:+.2f} (SE {fe.se:.2f})")
        print(f"[{'PASS' if abs(fe.att - main.att) < 0.2 else 'FAIL'}] the result is robust to chain FE")

# ---------------------------------------------------------------------------
# PART 9 (answers.md): your one-page readout, Day 5 format, PLUS a "threats" section:
#   - Clustering: treatment varies at the STATE level, and there are only 2 states. What
#     does that imply for the SEs we computed by store (Day 25)? How confident can we be?
#   - Why the chain results differ (KFC negative?) and whether that is noise (look at SEs)
#   - What Card & Krueger's critics (Neumark & Wascher) argued about the data
#   - What design would be more convincing today (more states, staggered adoption -> week 6)
