"""Day 45 homework: survey-based DiD on a brand tracker (weights + clustering + two-stage aggregation).

Run:  python learning/day45/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped. Takes a few seconds.
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 45 homework")

# Monthly brand tracker: 20 regions x 8 waves x 150 respondents (repeated cross-sections).
# A campaign runs in regions 0-7 from wave 5: TRUE effect +5 pp aided awareness.
# Young adults are more aware (+20 pp) and the panel over-samples them; raking weights fix the age mix
# (population: 30% young). TWIST: from wave 5 the panel vendor recruited MORE young people in the
# campaign regions (+15 pp young share). Region effects and region x wave shocks make answers within a
# region correlated.
rng = np.random.default_rng(45)
R, T, n, START, TRUE = 20, 8, 150, 5, 0.05
CAMPAIGN = set(range(8))
POP_YOUNG = 0.30
region_fx = rng.normal(0, 0.06, R)
shock = rng.normal(0, 0.03, (R, T + 1))
trend = np.linspace(0, 0.04, T + 1)
rows = []
for r in range(R):
    base_young = rng.uniform(0.4, 0.65)
    for t in range(1, T + 1):
        sy = base_young + (0.15 if (r in CAMPAIGN and t >= START) else 0)
        young = rng.binomial(1, sy, n)
        p = 0.40 + 0.20 * young + region_fx[r] + shock[r, t] + trend[t] + (TRUE if (r in CAMPAIGN and t >= START) else 0)
        aware = rng.binomial(1, np.clip(p, 0.01, 0.99))
        w = np.where(young == 1, POP_YOUNG / sy, (1 - POP_YOUNG) / (1 - sy))
        rows += [(r, t, young[i], aware[i], w[i]) for i in range(n)]
df = pd.DataFrame(rows, columns=["region", "wave", "young", "aware", "w"])
df["camp"] = df["region"].isin(CAMPAIGN).astype(int)
df["post"] = (df["wave"] >= START).astype(int)
kw = dict(outcome="aware", treatment="camp", post="post")

# ---------------------------------------------------------------------------
# Part 1: the naive analysis (unweighted, iid SEs)
# ---------------------------------------------------------------------------
naive = dd.DifferenceInDifferences().fit(df, **kw)
print(f"   unweighted, iid SE:        {naive.att * 100:+.1f} pp (SE {naive.se * 100:.2f})")

# ---------------------------------------------------------------------------
# Part 2: add the weights (fixes the composition shift)
# ---------------------------------------------------------------------------
weighted = None  # TODO: dd.DifferenceInDifferences().fit(df, **kw, survey_design=dd.SurveyDesign(weights="w"))
if weighted is not None:
    print(f"   weighted, no clustering:   {weighted.att * 100:+.1f} pp (SE {weighted.se * 100:.2f})")
    ok = naive.att - TRUE > 0.02 and abs(weighted.att - TRUE) < 0.01
    print(f"[{'PASS' if ok else 'FAIL'}] Part 2 the unweighted DiD absorbs the panel's shift toward young respondents; "
          "weights remove it")
    # Q-A (answers.md): explain in 2 sentences why a recruitment change ONLY in campaign regions biases
    # the DiD, but a change in ALL regions would not.

    # -----------------------------------------------------------------------
    # Part 3: the full design: weights + PSU (cluster = region)
    # -----------------------------------------------------------------------
    design = None  # TODO: dd.DifferenceInDifferences().fit(df, **kw, survey_design=dd.SurveyDesign(weights="w", psu="region"))
    if design is not None:
        lo, hi = design.conf_int
        print(f"   weighted + PSU=region:     {design.att * 100:+.1f} pp (SE {design.se * 100:.2f}; "
              f"95% CI {lo * 100:+.1f} to {hi * 100:+.1f})")
        ok = design.se / weighted.se > 1.15 and design.se / naive.se > 1.3 and lo < TRUE < hi
        print(f"[{'PASS' if ok else 'FAIL'}] Part 3 answers within a region are correlated: honest SEs are "
              f"{design.se / naive.se:.1f}x the naive ones")

        # -------------------------------------------------------------------
        # Part 4: two-stage. Aggregate to a region x wave panel, then run DiD on the cell means.
        # -------------------------------------------------------------------
        panel, design2 = None, None
        # TODO: panel, design2 = dd.aggregate_survey(df, by=["region", "wave"], outcomes="aware", survey_design=dd.SurveyDesign(weights="w"))
        if panel is not None:
            panel["camp"] = panel["region"].isin(CAMPAIGN).astype(int)
            panel["post"] = (panel["wave"] >= START).astype(int)
            two = dd.DifferenceInDifferences().fit(panel, outcome="aware_mean", treatment="camp", post="post",
                                                   survey_design=design2)
            print(f"   two-stage (region x wave cells, {len(panel)} rows): {two.att * 100:+.1f} pp "
                  f"(SE {two.se * 100:.2f}) | returned design clusters on: {design2.psu}")
            ok = abs(two.att - design.att) < 0.003 and abs(two.se - design.se) < 0.003
            print(f"[{'PASS' if ok else 'FAIL'}] Part 4 the cell-level panel reproduces the microdata answer, "
                  "ready for CS / SA / SDiD")
            # Q-B (answers.md): why is the two-stage panel useful when the campaign is STAGGERED across
            # regions (Week 6 estimators) or when only a few regions are treated (Week 7)?
