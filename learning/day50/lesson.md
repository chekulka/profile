# Day 50 (Sunday): Week 8 review (Days 44–49) 🎉 Day 50!

**Time:** about 45 minutes. No new topic today.
**Plan:** read the summary below, take the **15-question cumulative quiz** in [`quiz.md`](quiz.md) (pass mark **12/15**), and revisit the day for each question you miss.

## Week 8 on one page
| Day | Topic | The one idea to remember |
|---|---|---|
| 44 | Brand funnel and weighting | Awareness → consideration → preference; **conversion ratios** locate leaks. **Post-stratify or rake** opt-in panels (raw 59.3% vs. truth 50.7% vs. raked 49.8%). **n_eff = (Σw)²/Σw²**, deff = n/n_eff (1,500 → ~1,031). Weighting can't fix selection on unobservables. |
| 45 | Survey DiD | DiD across tracker waves. **Composition shifts in one arm bias DiD**; weights fix them (+8.1 → +5.0 pp). **Cluster by region** (SE 1.30 → 1.86). `aggregate_survey` builds a region × wave panel for CS, SA or SDiD. |
| 46 | Geo-test design | "Business picks the biggest" gives SD 0.034 and MDE ~10%; random gives ~3.6%; **matched pairs ~1.9%**. Analyze **as designed** (by pair). |
| 47 | Power | **Simulate** the real design and estimator. More markets help. **Duration helps only for week-to-week noise, not drifting trends.** Always check **size**: DiD with 4 treated markets had 13.5% false positives; SDiD 7.5%. |
| 48 | Test plan | Decision rule, metric, design, economics (**break-even = spend/value/expected**), power (**MDE < break-even**), analysis, threats. Pre-registration makes nulls informative. |
| 49 | Mock geo-lift | Pairs + placebo ✅, MDE 2.2% < break-even 2.5%, **+3.85%** (SDiD +3.76%), **iROAS 1.54 (1.30–1.78) → scale**; awareness +4.4 pp, consideration +5.2 pp. |

## The brand measurement stack (memorize)
1. **Tracker** (survey, weighted, clustered): awareness and consideration. *Why* it worked.
2. **Geo-lift test** (randomized and powered): incremental business outcomes and iROAS. *Whether* it paid.
3. **MMM** (Week 9): budget allocation across channels and **saturation**. *How much* to spend next, calibrated by lift tests.

## How to use your score
| Missed… | Revisit |
|---|---|
| Q1–Q3 | Day 44 |
| Q4–Q6 | Day 45 |
| Q7–Q8 | Day 46 |
| Q9–Q10 | Day 47 |
| Q11–Q12 | Day 48 |
| Q13–Q14 | Day 49 |
| Q15 | Days 44–49; practice it out loud twice |
