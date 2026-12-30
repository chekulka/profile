"""Day 53 homework: calibrating an MMM with lift tests (diff-diff -> Meridian / PyMC-Marketing, and by hand).

Run:  python learning/day53/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import numpy as np
import diff_diff as dd

print("Day 53 homework")

# ---------------------------------------------------------------------------
# Part 1: turn the Day 49 geo-lift result into a Meridian ROI prior
# Day 49: ~1,025 incremental sign-ups x $120 = $123,000 incremental revenue on $80,000 spend,
# iROAS 95% CI 1.30-1.78  ->  SE of iROAS = (1.78 - 1.30) / (2 x 1.96); SE of revenue = that x spend.
# ---------------------------------------------------------------------------
INC_REV, SPEND = 1025 * 120, 80_000
se_roas = (1.78 - 1.30) / (2 * 1.96)
prior = None  # TODO: dd.to_meridian_roi_prior(incremental_outcome=INC_REV, incremental_outcome_se=se_roas * SPEND, spend=SPEND)
if prior is not None:
    lognormal_mean = np.exp(prior.mu + prior.sigma ** 2 / 2)
    print(f"   Meridian roi_m prior: mean {prior.roi_mean:.3f}, sd {prior.roi_sd:.3f} -> LogNormal(mu={prior.mu:.3f}, "
          f"sigma={prior.sigma:.3f}); lognormal mean check {lognormal_mean:.3f}")
    ok = abs(prior.roi_mean - 1.5375) < 1e-3 and abs(lognormal_mean - prior.roi_mean) < 1e-6 and abs(prior.roi_sd - se_roas) < 1e-6
    print(f"[{'PASS' if ok else 'FAIL'}] Part 1 the experiment becomes a lognormal ROI prior (positive, right-skewed)")

    # -----------------------------------------------------------------------
    # Part 2: pool TWO experiments on the same channel (spend-weighted, per Google's calibration guidance)
    # Test 2: $40,000 spend, $44,000 incremental revenue (ROI 1.10), SE $12,000.
    # -----------------------------------------------------------------------
    pooled = None  # TODO: dd.to_meridian_roi_prior(incremental_outcome=[INC_REV, 44_000], incremental_outcome_se=[se_roas * SPEND, 12_000], spend=[SPEND, 40_000])
    if pooled is not None:
        by_hand = (80_000 * 1.5375 + 40_000 * 1.10) / 120_000
        print(f"   pooled ROI {pooled.roi_mean:.3f} (by hand {by_hand:.3f}), sd {pooled.roi_sd:.3f}")
        print(f"[{'PASS' if abs(pooled.roi_mean - by_hand) < 1e-6 else 'FAIL'}] Part 2 pooled ROI = spend-weighted average")

# ---------------------------------------------------------------------------
# Part 3: the same evidence in PyMC-Marketing's lift-test format
# A TV test raised weekly spend from $10,000 to $20,000 and added $12,300 (SE $1,225) of revenue per week.
# ---------------------------------------------------------------------------
lift_df = None  # TODO: dd.to_pymc_marketing_lift_test(channel="tv", x=10_000.0, delta_x=10_000.0, delta_y=12_300.0, sigma=1_225.0)
if lift_df is not None:
    print(lift_df.to_string(index=False))
    ok = list(lift_df.columns) == ["channel", "x", "delta_x", "delta_y", "sigma"] and lift_df["delta_y"].iloc[0] == 12_300.0
    print(f"[{'PASS' if ok else 'FAIL'}] Part 3 ready for MMM.add_lift_test_measurements(lift_df): it constrains the "
          "SATURATION CURVE between x and x + delta_x")

# ---------------------------------------------------------------------------
# Part 4: calibration by hand in the Day 52 conjugate MMM.
# A TV geo test measured TV ROAS 1.28 +/- 0.12. Convert it to a prior on beta and refit.
# ---------------------------------------------------------------------------


def adstock(x, d):
    o = np.zeros(len(x))
    for i in range(len(x)):
        o[i] = x[i] + (d * o[i - 1] if i else 0.0)
    return o


def hill(x, half):
    return x / (x + half)


rng = np.random.default_rng(51)                  # the Day 51/52 world (truth: TV ROAS 1.30)
T = 156
t = np.arange(T)
season = 10 * np.sin(2 * np.pi * t / 52)
tv = np.clip(rng.normal(50, 15, T) + 1.5 * season, 0, None)
search = np.clip(rng.normal(30, 8, T), 0, None)
sales = (500 + 4 * season + 120 * hill(adstock(tv, 0.6), 100) + 60 * hill(adstock(search, 0.1), 40)
         + rng.normal(0, 8, T))
X_full = np.column_stack([np.ones(T), hill(adstock(tv, 0.6), 100), hill(adstock(search, 0.1), 40),
                          np.sin(2 * np.pi * t / 52), np.cos(2 * np.pi * t / 52)])
TX_PER_SPEND = hill(adstock(tv, 0.6), 100).sum() / tv.sum()   # ROAS = beta * TX_PER_SPEND


def posterior(X, y, m0, sd0, sigma=8.0):
    lam0 = np.diag(1 / np.asarray(sd0, float) ** 2)
    C = np.linalg.inv(X.T @ X / sigma ** 2 + lam0)
    return C @ (X.T @ y / sigma ** 2 + lam0 @ m0), C


def roas_interval(m, C):
    d = np.random.default_rng(0).normal(m[1], np.sqrt(C[1, 1]), 4000) * TX_PER_SPEND
    return np.percentile(d, [5, 50, 95])


LIFT_ROAS, LIFT_SE = 1.28, 0.12
beta_prior_mean = None  # TODO: LIFT_ROAS / TX_PER_SPEND
beta_prior_sd = None    # TODO: LIFT_SE / TX_PER_SPEND
if beta_prior_mean is not None and beta_prior_sd is not None:
    weak = roas_interval(*posterior(X_full, sales, np.r_[500, 0, 0, 0, 0], np.full(5, 1e3)))
    calib = roas_interval(*posterior(X_full, sales, np.r_[500, beta_prior_mean, 0, 0, 0],
                                     np.r_[1e3, beta_prior_sd, 1e3, 1e3, 1e3]))
    print(f"   TV ROAS 90% interval: uncalibrated {weak[0]:.2f}-{weak[2]:.2f} | calibrated {calib[0]:.2f}-{calib[2]:.2f}"
          f" (truth 1.30)")
    ok = (calib[2] - calib[0]) < 0.75 * (weak[2] - weak[0]) and calib[0] > 1.0 and calib[0] < 1.30 < calib[2]
    print(f"[{'PASS' if ok else 'FAIL'}] Part 4 calibration narrows the interval, and now TV clearly pays for itself")

    # -----------------------------------------------------------------------
    # Part 5: calibration is not a cure-all. A MISSPECIFIED MMM (seasonality omitted) + the same lift prior.
    # -----------------------------------------------------------------------
    X_bad = X_full[:, :3]
    mb, Cb = posterior(X_bad, sales, np.r_[500, beta_prior_mean, 0], np.r_[1e3, beta_prior_sd, 1e3])
    bad = roas_interval(mb, Cb)
    conflict_z = None  # TODO: (bad[1] - LIFT_ROAS) / LIFT_SE      (how many lift-test SEs away is the posterior?)
    if conflict_z is not None:
        print(f"   misspecified MMM + lift prior: TV ROAS median {bad[1]:.2f} vs lift test {LIFT_ROAS} "
              f"-> conflict z = {conflict_z:.0f}")
        print(f"[{'PASS' if conflict_z > 5 else 'FAIL'}] Part 5 a huge prior-data conflict is a DIAGNOSTIC: fix the model "
              "(missing demand drivers), don't just trust the blend")
        # Q-A (answers.md): what would you check first when the MMM and the lift test disagree this much?
        # Q-B (answers.md): which channels would you lift-test next to calibrate the MMM, and why?
