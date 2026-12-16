"""Day 39 homework: synthetic difference-in-differences (Arkhangelsky et al. 2021).

Run:  python learning/day39/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped. Takes a few seconds.
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 39 homework")

# Same simulated "Prop 99" as Day 38: 1 treated state + 38 donors, 1970-2000, policy from 1989.
rng = np.random.default_rng(38)
J, years = 38, np.arange(1970, 2001)
T = len(years)
F = np.cumsum(rng.normal(0, 1, (T, 3)), axis=0)
L = rng.uniform(0.2, 1.5, (J, 3))
Y0 = 60 + F @ L.T * 3 + rng.normal(0, 1.5, (T, J)) + np.linspace(130, 80, T)[:, None]
w_true = np.zeros(J)
w_true[[3, 7, 12, 20]] = [0.4, 0.3, 0.2, 0.1]
effect = np.where(years >= 1989, -np.linspace(5, 25, T), 0.0)
y_ca_base = Y0 @ w_true + rng.normal(0, 1.0, T) + effect
truth = effect[years >= 1989].mean()
POST = list(range(1989, 2001))


def make_panel(level_shift=0.0):
    y_ca = y_ca_base + level_shift
    rows = [("California", y, y_ca[t]) for t, y in enumerate(years)]
    rows += [(f"S{j:02d}", y, Y0[t, j]) for t, y in enumerate(years) for j in range(J)]
    df = pd.DataFrame(rows, columns=["state", "year", "cigsale"])
    df["ca"] = (df["state"] == "California").astype(int)                      # UNIT-level: ever treated
    df["treated"] = ((df["state"] == "California") & (df["year"] >= 1989)).astype(int)  # unit x time
    return df


df = make_panel()
print(f"   true average effect 1989-2000: {truth:.2f}")

# ---------------------------------------------------------------------------
# Part 1: fit SDiD. NOTE: SyntheticDiD needs a BLOCK treatment indicator (constant within unit),
# i.e. the column "ca", with timing given by post_periods. Passing "treated" raises an error.
# ---------------------------------------------------------------------------
sd = None  # TODO: dd.SyntheticDiD(seed=1).fit(df, outcome="cigsale", treatment="ca", unit="state", time="year", post_periods=POST)
if sd is not None:
    print(f"   SDiD ATT {sd.att:.2f} (placebo SE {sd.se:.2f}, p = {sd.p_value:.3f})")
    print(f"[{'PASS' if abs(sd.att - truth) < 1.5 else 'FAIL'}] Part 1 SDiD recovers the effect")

    # -----------------------------------------------------------------------
    # Part 2: reproduce tau_hat BY HAND from the unit weights (omega) and time weights (lambda)
    # -----------------------------------------------------------------------
    omega = sd.get_unit_weights_df().set_index("unit")["weight"]      # sums to 1 over donors
    lam = sd.get_time_weights_df().set_index("period")["weight"]      # sums to 1 over pre-years
    wide = df.pivot(index="year", columns="state", values="cigsale")
    pre_years, post_years = lam.index, POST
    tr, co = wide["California"], wide[omega.index]

    tr_post = tr.loc[post_years].mean()
    tr_pre = None    # TODO: (tr.loc[pre_years] * lam).sum()               lambda-weighted pre average
    co_post = None   # TODO: (co.loc[post_years] @ omega).mean()            omega-weighted donors, post
    co_pre = None    # TODO: ((co.loc[pre_years] @ omega) * lam).sum()      omega- and lambda-weighted, pre
    if None not in (tr_pre, co_post, co_pre):
        tau_hand = (tr_post - tr_pre) - (co_post - co_pre)
        print(f"   by hand {tau_hand:.6f} | diff-diff {sd.att:.6f}")
        print(f"[{'PASS' if abs(tau_hand - sd.att) < 1e-6 else 'FAIL'}] Part 2 SDiD = a DiD on omega/lambda-weighted cells")

# ---------------------------------------------------------------------------
# Part 3: shift California +60 packs ABOVE every donor (outside the convex hull)
# ---------------------------------------------------------------------------
shifted = make_panel(level_shift=60.0)
sc_shift = None  # TODO: dd.SyntheticControl(v_method="inverse_variance", seed=1).fit(shifted, outcome="cigsale", treatment="treated", unit="state", time="year", treated_unit="California", post_periods=POST)
sd_shift = None  # TODO: dd.SyntheticDiD(seed=1).fit(shifted, outcome="cigsale", treatment="ca", unit="state", time="year", post_periods=POST)
if sc_shift is not None and sd_shift is not None:
    print(f"   +60 shift: SC {sc_shift.att:.2f} (pre-RMSPE {sc_shift.pre_rmspe:.1f}) | "
          f"SDiD {sd_shift.att:.2f} (level gap absorbed: {sd_shift.pre_treatment_level_gap:.1f}) | truth {truth:.2f}")
    ok = abs(sc_shift.att - truth) > 20 and sc_shift.pre_rmspe > 20 and abs(sd_shift.att - truth) < 1.5
    print(f"[{'PASS' if ok else 'FAIL'}] Part 3 SC breaks outside the convex hull; SDiD's unit FE absorbs the level")
    # Q-A (answers.md): a geo test's treated market is your LARGEST market. Which estimator, and why?

# ---------------------------------------------------------------------------
# Part 4: weight diagnostics
# ---------------------------------------------------------------------------
if sd is not None:
    lam = sd.get_time_weights_df().set_index("period")["weight"]
    omega = sd.get_unit_weights_df().set_index("unit")["weight"]
    last_two = None  # TODO: lam.loc[[1987, 1988]].sum()
    eff_donors = None  # TODO: 1 / (omega ** 2).sum()      (effective number of donors)
    if last_two is not None and eff_donors is not None:
        print(f"   time weight on 1987-88: {last_two:.2f} | max unit weight {omega.max():.3f} | "
              f"effective donors {eff_donors:.1f} of {J}")
        ok = last_two > 0.5 and eff_donors > 10
        print(f"[{'PASS' if ok else 'FAIL'}] Part 4 time weights favour the last pre-years; "
              "regularized unit weights spread across many donors")
        # Q-B (answers.md): Day 38's SC put about 25% on one donor; SDiD's max is about 6%. What's the
        # bias-variance trade-off, and which diagnostic would you show a skeptical reviewer?
