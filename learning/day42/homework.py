"""Day 42 weekend project: a geo-lift case study (brand campaign in 4 markets, 36 holdout markets).

Run:  python learning/day42/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped. Then write Part 5 in answers.md.
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 42 weekend project: geo-lift case study")

# 40 markets (DMAs), 34 weeks. The brand campaign ran in 4 markets chosen by the business (the 4 BIGGEST),
# weeks 26-33. Market size varies a lot, and markets load differently on two national demand trends.
# True effect: +6% sign-ups in campaign markets during the campaign (log lift = log 1.06 = 0.0583).
# Spend: $60,000. Value of one sign-up: $120.
rng = np.random.default_rng(55)
M, W, START = 40, 34, 26
size = np.exp(rng.normal(0, 0.5, M))
size[:4] = np.sort(size)[-4:] * 1.6
F = np.cumsum(rng.normal(0, 1, (W, 2)), axis=0)
L = rng.uniform(0.2, 1.5, (M, 2))
L[:4] = np.array([1.3, 0.4]) + rng.normal(0, 0.05, (4, 2))
season = np.log(1 + 0.08 * np.sin(np.arange(W) / 52 * 2 * np.pi * 2))
log_base = np.log(100 * size)[None, :] + season[:, None] + 0.03 * F @ L.T + rng.normal(0, 0.02, (W, M))
geo = np.zeros(M, int)
geo[:4] = 1
log_y = log_base + np.log(1.06) * geo[None, :] * (np.arange(W) >= START)[:, None]
df = pd.DataFrame([(f"M{m:02d}", t, np.exp(log_y[t, m]), log_y[t, m], geo[m], int(t >= START))
                   for t in range(W) for m in range(M)],
                  columns=["market", "week", "signups", "log_signups", "geo_treated", "post"])
POST = list(range(START, W))
TRUE_LOG_LIFT = np.log(1.06)
SPEND, VALUE = 60_000, 120

# ---------------------------------------------------------------------------
# Part 1: why analyse LOG sign-ups?
# ---------------------------------------------------------------------------
pre = df[df["week"] < START]
size_ratio = None  # TODO: pre[pre.geo_treated == 1].signups.mean() / pre[pre.geo_treated == 0].signups.mean()
if size_ratio is not None:
    print(f"   campaign markets are {size_ratio:.1f}x the size of the average holdout market (pre-period)")
    print(f"[{'PASS' if size_ratio > 2 else 'FAIL'}] Part 1 big size differences: work in logs so a campaign lift is a % "
          "and market trends are comparable")
    # Q-A (answers.md): why does a +6% effect in a ~485-per-week market vs a ~140-per-week market argue for logs?

# ---------------------------------------------------------------------------
# Part 2: the naive DiD (wild cluster bootstrap) and its pre-period placebo
# ---------------------------------------------------------------------------
did = None  # TODO: dd.DifferenceInDifferences(cluster="market", inference="wild_bootstrap", seed=1).fit(df, outcome="log_signups", treatment="geo_treated", post="post")
if did is not None:
    fake = pre.copy()
    fake["post"] = (fake["week"] >= 18).astype(int)
    plac = dd.DifferenceInDifferences(cluster="market", inference="wild_bootstrap", seed=1).fit(
        fake, outcome="log_signups", treatment="geo_treated", post="post")
    print(f"   DiD log lift {did.att:+.4f} (p = {did.p_value:.3f}) | pre-period placebo {plac.att:+.4f} "
          f"(p = {plac.p_value:.2f}) | truth {TRUE_LOG_LIFT:+.4f}")
    ok = plac.p_value > 0.1 and abs(did.att - TRUE_LOG_LIFT) > 0.04
    print(f"[{'PASS' if ok else 'FAIL'}] Part 2 the placebo PASSES, yet DiD misses the 6% lift: "
          "big markets ride different national trends than the average holdout")
    # Q-B (answers.md): connect this to Day 27 (pre-trends power). What does "the placebo passed" NOT prove?

# ---------------------------------------------------------------------------
# Part 3: synthetic DiD (4 treated markets, block treatment) + diagnostics
# ---------------------------------------------------------------------------
sd = None  # TODO: dd.SyntheticDiD(seed=1).fit(df, outcome="log_signups", treatment="geo_treated", unit="market", time="week", post_periods=POST)
if sd is not None:
    itp = sd.in_time_placebo(fake_treatment_periods=[14, 18, 22])
    conc = sd.get_weight_concentration(top_k=3)
    print(f"   SDiD log lift {sd.att:+.4f} (SE {sd.se:.4f}) ~ {np.exp(sd.att) - 1:+.1%} | truth {np.exp(TRUE_LOG_LIFT) - 1:+.1%}")
    print(f"   in-time placebos: {dict(zip(itp.fake_treatment_period, itp.att.round(4)))} | "
          f"effective holdout markets {conc['effective_n']:.1f}")
    ok = abs(sd.att - TRUE_LOG_LIFT) < 2 * sd.se and itp["att"].abs().max() < 0.02
    print(f"[{'PASS' if ok else 'FAIL'}] Part 3 SDiD recovers the lift within its SE; fake launch dates show ~0")

    # -----------------------------------------------------------------------
    # Part 4: incrementality and iROAS (incremental return on ad spend), with an interval
    # -----------------------------------------------------------------------
    post_actual = df[(df.geo_treated == 1) & (df.post == 1)]["signups"].sum()

    def incremental(log_lift):
        """Incremental sign-ups = actual - counterfactual = actual * (1 - exp(-lift))."""
        return post_actual * (1 - np.exp(-log_lift))

    inc = None  # TODO: incremental(sd.att)
    if inc is not None:
        lo, hi = incremental(sd.att - 1.96 * sd.se), incremental(sd.att + 1.96 * sd.se)
        iroas = None  # TODO: inc * VALUE / SPEND
        if iroas is not None:
            print(f"   incremental sign-ups {inc:,.0f} (95% CI {lo:,.0f} to {hi:,.0f}) | "
                  f"iROAS {iroas:.2f} (CI {lo * VALUE / SPEND:.2f} to {hi * VALUE / SPEND:.2f})")
            ok = 1.3 < iroas < 2.1 and lo * VALUE / SPEND > 1.0
            print(f"[{'PASS' if ok else 'FAIL'}] Part 4 each $1 returned ~${iroas:.2f}; even the low end of the CI is > $1")

# ---------------------------------------------------------------------------
# Part 5 (answers.md): one-page readout for the CMO (Day 41 format)
# ---------------------------------------------------------------------------
# TL;DR (lift %, incremental sign-ups, iROAS with CI, decision) / design (4 biggest markets chosen by the
# business, 36 holdouts, 8 weeks) / why SDiD over DiD and SC / checks (placebo dates, weight spread) /
# threats (market selection, national spillover, novelty in 8 weeks, value-per-sign-up assumption) /
# recommendation + how to DESIGN the next test (Week 8: randomized market selection, power).
