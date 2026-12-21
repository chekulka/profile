"""Day 44 homework: brand funnel metrics and survey weighting (post-stratification, raking, Kish n_eff).

Run:  python learning/day44/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 44 homework")

# Population (adults): age 30/35/35%, region 50/50. True awareness depends on age (and a little on region).
POP_AGE = {"18-34": 0.30, "35-54": 0.35, "55+": 0.35}
POP_REGION = {"West": 0.5, "East": 0.5}
AWARE = {"18-34": 0.70, "35-54": 0.50, "55+": 0.35}
BUMP = {"West": 0.05, "East": -0.05}
TRUTH = sum(POP_AGE[a] * POP_REGION[r] * (AWARE[a] + BUMP[r]) for a in POP_AGE for r in POP_REGION)

# An online opt-in panel: over-samples the young (55/30/15%) and the West (60/40).
rng = np.random.default_rng(44)
n = 1500
age = rng.choice(list(POP_AGE), n, p=[0.55, 0.30, 0.15])
region = rng.choice(list(POP_REGION), n, p=[0.6, 0.4])
p_aware = np.array([AWARE[a] for a in age]) + np.array([BUMP[r] for r in region])
aware = rng.binomial(1, p_aware)
consider = aware * rng.binomial(1, 0.45, n)          # consideration asked of the aware
prefer = consider * rng.binomial(1, 0.50, n)
df = pd.DataFrame(dict(age=age, region=region, aware=aware, consider=consider, prefer=prefer, wave=1))
print(f"   population truth: awareness {TRUTH:.3f}")

# ---------------------------------------------------------------------------
# Part 1: the raw (unweighted) estimate
# ---------------------------------------------------------------------------
raw = df["aware"].mean()
print(f"   unweighted awareness {raw:.3f} (bias {raw - TRUTH:+.3f})")
print(f"[{'PASS' if raw - TRUTH > 0.06 else 'FAIL'}] Part 1 the panel over-represents the young, who are more aware")

# ---------------------------------------------------------------------------
# Part 2: post-stratification on age
# ---------------------------------------------------------------------------
sample_age = df["age"].value_counts(normalize=True)
df["w_ps"] = None  # TODO: df["age"].map(lambda a: POP_AGE[a] / sample_age[a])
if df["w_ps"].notna().all():
    ps = np.average(df["aware"], weights=df["w_ps"].astype(float))
    print(f"   post-stratified (age) awareness {ps:.3f}")
    print(f"[{'PASS' if abs(ps - TRUTH) < 0.03 else 'FAIL'}] Part 2 weighting on age removes most of the bias")

# ---------------------------------------------------------------------------
# Part 3: raking (iterative proportional fitting) on age AND region, by hand
# ---------------------------------------------------------------------------
w = np.ones(n)
raked_ok = False
for _ in range(50):
    for col, target in [("age", POP_AGE), ("region", POP_REGION)]:
        current = pd.Series(w).groupby(df[col].values).sum() / w.sum()   # weighted sample share per category
        factor = None  # TODO: df[col].map(lambda v: target[v] / current[v]).values
        if factor is None:
            break
        w = w * factor
        raked_ok = True
    if not raked_ok:
        break
if raked_ok:
    df["w_rake"] = w / w.mean()
    margins_ok = all(abs(df.loc[df[col] == k, "w_rake"].sum() / df["w_rake"].sum() - v) < 1e-6
                     for col, tgt in [("age", POP_AGE), ("region", POP_REGION)] for k, v in tgt.items())
    raked = np.average(df["aware"], weights=df["w_rake"])
    print(f"   raked awareness {raked:.3f} | weighted margins match the population: {margins_ok}")

    # -----------------------------------------------------------------------
    # Part 4: Kish effective sample size, and the design-based SE from diff-diff
    # -----------------------------------------------------------------------
    n_eff = None  # TODO: df["w_rake"].sum() ** 2 / (df["w_rake"] ** 2).sum()
    if n_eff is not None:
        kish_se = np.sqrt(raked * (1 - raked) / n_eff)
        naive_se = np.sqrt(raked * (1 - raked) / n)
        agg, _ = dd.aggregate_survey(df, by="wave", outcomes=["aware", "consider", "prefer"],
                                     survey_design=dd.SurveyDesign(weights="w_rake"))
        dd_se = float(agg["aware_se"].iloc[0])
        print(f"   n = {n} | n_eff = {n_eff:.0f} | deff = {n / n_eff:.2f} | SE naive {naive_se:.4f}, "
              f"Kish {kish_se:.4f}, diff-diff {dd_se:.4f}")
        ok = margins_ok and abs(raked - TRUTH) < 2 * kish_se and abs(kish_se - dd_se) < 1e-3 and n / n_eff > 1.2
        print(f"[{'PASS' if ok else 'FAIL'}] Part 3-4 raking matches both margins; weighting costs precision (deff > 1)")
        # Q-A (answers.md): leadership asks "we surveyed 1,500 people, why is the margin of error so wide?"
        # Answer in two sentences.

        # -------------------------------------------------------------------
        # Part 5: the weighted funnel
        # -------------------------------------------------------------------
        m = {k: float(agg[f"{k}_mean"].iloc[0]) for k in ("aware", "consider", "prefer")}
        conv_consider = None  # TODO: m["consider"] / m["aware"]
        conv_prefer = None    # TODO: m["prefer"] / m["consider"]
        if conv_consider is not None and conv_prefer is not None:
            print(f"   funnel (weighted): aware {m['aware']:.1%} -> consider {m['consider']:.1%} -> prefer "
                  f"{m['prefer']:.1%} | conversion: consider/aware {conv_consider:.0%}, prefer/consider {conv_prefer:.0%}")
            ok = abs(conv_consider - 0.45) < 0.05 and abs(conv_prefer - 0.50) < 0.07
            print(f"[{'PASS' if ok else 'FAIL'}] Part 5 conversion ratios show where the funnel leaks")
            # Q-B (answers.md): a campaign raises awareness 5 pp but consideration/awareness falls from 45% to
            # 40%. What happened, and what would you tell the brand team?
