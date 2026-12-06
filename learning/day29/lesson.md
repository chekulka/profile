# Day 29 (Sunday): Week 5 review (Days 23–28)

**Time:** about 45 minutes. No new topic today.
**Plan:** read the summary below, take the **15-question cumulative quiz** in [`quiz.md`](quiz.md) (pass mark **12/15**), and revisit the day for each question you miss.

## Week 5 on one page
| Day | Topic | The one idea to remember |
|---|---|---|
| 23 | Bayesian A/B | Beta(α₀ + c, β₀ + n − c). With a flat prior, P(B > A) ≈ 1 − one-sided p. Expected loss is a decision rule. **Bayesian is not peeking-proof** (10% → 47%). |
| 24 | Parallel trends | Untestable directly. Bias from a linear violation = δ × (mean post − mean pre). `check_parallel_trends`, `equivalence_test_trends` (TOST). "Not significant" ≠ parallel. |
| 25 | DiD inference | Cluster at the treatment level. CR1 fails with few *treated* clusters (22% FPR); use the **wild cluster bootstrap**. Individual covariates can't remove cluster-level noise. |
| 26 | Placebo tests | Fake timing, permutation (p floor 1/(B + 1)), leave-one-out; `run_all_placebo_tests(..., cluster=...)`. Leave-one-out stability ≠ unbiasedness. |
| 27 | Pre-trends power | MDV via `compute_pretrends_power`. Linear violation → average post bias 2.5 × M (4 post periods). Report what the test could detect. |
| 28 | Card & Krueger project | 8-step workflow. First stage +$0.48, ATT +2.75 FTE. Only 2 states, so store-clustered SEs overstate certainty. |

## How to use your score
| Missed… | Revisit |
|---|---|
| Q1–Q3 | Day 23 |
| Q4–Q6 | Day 24 |
| Q7–Q8 | Day 25 |
| Q9–Q10 | Day 26 |
| Q11–Q12 | Day 27 |
| Q13–Q14 | Day 28 |
| Q15 | Days 24–28; practice it out loud twice |
