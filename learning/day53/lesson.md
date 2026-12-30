# Day 53 (Week 9, Day 3): Calibrating MMM with lift tests

**Time:** about 90 minutes (35 study, 40 homework, 15 quiz)
**Job skill:** **Anthropic Brand Measurement Lead**: "triangulate MMM with experiments". This is where the measurement stack (Day 50) becomes one system. **Experiments give causal truth for a few channels and periods; MMM extends it to all channels and weeks.** Calibration is how the two talk to each other.

## 1. Concepts

### 1.1 Why calibrate?
MMM is observational and confounded by demand-driven spend (Day 51), and it's weakly identified with scarce data (Day 52). A **lift test** gives an unbiased ROI for one channel at one spend level. Calibration injects that evidence into the MMM:
- **as a prior** (Meridian: an `roi_m` prior per channel), or
- **as an extra likelihood term** (PyMC-Marketing: `add_lift_test_measurements` makes the saturation curve agree with the observed Δy at spend x → x + Δx).

### 1.2 Lift result → Meridian ROI prior (`dd.to_meridian_roi_prior`)
- ROI = incremental outcome / spend, with SD = SE(incremental) / spend.
- Day 49's test ($123k incremental revenue on $80k, iROAS CI 1.30–1.78) gives **ROI mean 1.54, sd 0.12** → **LogNormal(μ = 0.427, σ = 0.080)**. Lognormal keeps ROI positive and right-skewed.
- **Several experiments on one channel** are pooled by **spend-weighted average**: (80k × 1.54 + 40k × 1.10)/120k = **1.39**.
- Widen the SD (`se_widening`) when the experiment's population, season or creative differs from the MMM period. An experiment is evidence about *that* context.

### 1.3 Lift result → PyMC-Marketing rows (`dd.to_pymc_marketing_lift_test`)
Columns: **channel, x (baseline spend), delta_x (spend change), delta_y (incremental outcome), sigma (its SE)**. PyMC-Marketing scores delta_y against **saturation(x + Δx) − saturation(x)**, so the test constrains the **shape of the response curve** where you tested. All values must describe the **same** population and period as one MMM row.

### 1.4 What calibration does (homework, truth ROAS 1.30)
| Model | TV ROAS 90% interval |
|---|---|
| Uncalibrated | 0.93–1.41 (spans 1.0) |
| **Calibrated with a lift test (1.28 ± 0.12)** | **1.08–1.39**: narrower, and clearly > 1 |
| Misspecified (no seasonality) + the same lift prior | median **3.18**, **16 SEs** from the lift test ❌ |

**The last row is the key lesson.** When MMM and experiment disagree that much, calibration only partly drags the model toward the truth. The **conflict itself is the finding**: the MMM is missing demand drivers or is otherwise misspecified. Fix the model; don't just blend.

### 1.5 Estimand alignment (where calibration goes wrong)
- **ROI vs. marginal ROI:** a go-dark holdout measures ROI against **zero spend** (Meridian's `roi_m`). A spend-increase test measures **marginal** ROI (`mroi_m`). Map each to the right parameter.
- **Window and lag:** a 6-week test misses long carryover. Restrict calibration to the test window (`meridian_calibration_mask`), or widen the prior.
- **Population:** test markets vs. national; brand-new vs. mature channel.

### 1.6 The test-and-learn loop
1. MMM →
2. find high-spend channels with **wide ROI intervals** (Meridian's channel calibration recommendation does this) →
3. **lift-test** them →
4. calibrate →
5. re-optimize the budget →
6. repeat each quarter.

## 2. Study materials (in this order)
1. 📖 ⭐ **Meridian, "ROI priors and calibration"** (how experiments become ROI priors, and the estimand caveats): https://developers.google.com/meridian/docs/advanced-modeling/roi-priors-and-calibration. Also "Set custom ROI priors using past experiments": https://developers.google.com/meridian/docs/advanced-modeling/set-custom-priors-past-experiments
2. 📖 ⭐ **PyMC-Marketing "Lift Test Calibration" notebook** (`add_lift_test_measurements`): https://pymc-marketing.readthedocs.io/en/stable/notebooks/mmm/mmm_lift_test.html
3. 📖 **diff-diff `to_pymc_marketing_lift_test` API**: https://diff-diff.readthedocs.io/en/latest/api/_autosummary/diff_diff.to_pymc_marketing_lift_test.html (and `help(dd.to_meridian_roi_prior)` offline)
4. 📖 **Meridian channel calibration recommendation** (which channels to test next): https://developers.google.com/meridian/docs/post-modeling/channel-recommendation

## 3. Homework
```bash
python learning/day53/homework.py
```
There are 5 parts:
1. A Meridian ROI prior from the Day 49 test.
2. Pooling two tests.
3. A PyMC-Marketing lift row.
4. Calibrating the Day 52 MMM by hand.
5. The prior-data conflict diagnostic.

Answer Q-A and Q-B in `learning/day53/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can convert a lift result into a Meridian ROI prior and a PyMC-Marketing lift row.
- [ ] I can pool multiple experiments (spend-weighted) and know when to widen the prior.
- [ ] I can explain how calibration narrows ROI intervals.
- [ ] I treat a large MMM–experiment conflict as a model diagnostic.
- [ ] I can align estimands (ROI vs. marginal ROI, window, population).
