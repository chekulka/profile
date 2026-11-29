# Day 22 (Sunday): Weeks 3–4 review (Days 16–21)

**Time:** about 45 minutes. No new topic today.
**Plan:** read the summary below, take the **15-question cumulative quiz** in [`quiz.md`](quiz.md) (pass mark **12/15**), and revisit the day for each question you miss.

## Weeks 3–4 on one page
| Day | Topic | The one idea to remember |
|---|---|---|
| 16 | CUPAC and post-stratification | An ML **prediction from pre-assignment features** used as the CUPED covariate. Unbiased if the features are pre-treatment; train on history or cross-fit. Post-stratification = Σ wₛ(ȳ_T,s − ȳ_C,s). |
| 17 | Ratio-metric variance reduction | **Linearize** (Lᵢ = (cᵢ − R·sᵢ)/s̄): same inference as the delta method, and every per-user tool then works. Translate gains into **weeks saved**. |
| 18 | Peeking | Stopping at the first significant look inflates FPR (about 28% with daily looks over 4 weeks) and exaggerates effects (the winner's curse). |
| 19 | Group sequential | Lan-DeMets **alpha spending**. OBF: strict early, final boundary ≈ 2.04, almost no power lost. Pocock: flat ≈ 2.37, stops earlier but loses more power. |
| 20 | Always-valid inference | **mSPRT**: reject when Λ_n ≥ 1/α (Ville's inequality). **Confidence sequences** cover the truth at all n. Look any time, at a cost in power. |
| 21 | Simulator project | Fixed 0.71 power · OBF 0.70 (84% of the sample) · Pocock 0.62 · mSPRT 0.44 · naive peeking invalid (24% FPR). |

## How to use your score
| Missed… | Revisit |
|---|---|
| Q1–Q3 | Day 16 |
| Q4–Q5 | Day 17 |
| Q6–Q7 | Day 18 |
| Q8–Q10 | Day 19 |
| Q11–Q13 | Day 20 |
| Q14 | Day 21 |
| Q15 | Days 16–21; practice it out loud twice |
