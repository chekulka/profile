# Day 43 (Sunday): Week 7 review (Days 37–42)

**Time:** about 45 minutes. No new topic today.
**Plan:** read the summary below, take the **15-question cumulative quiz** in [`quiz.md`](quiz.md) (pass mark **12/15**), and revisit the day for each question you miss.

## Week 7 on one page
| Day | Topic | The one idea to remember |
|---|---|---|
| 37 | Honest DiD | β = τ + δ. Bound the post-period violation by the pre-period one (relative magnitudes) or limit how much the trend can bend (smoothness). **Breakdown M̄** = the smallest M where the robust CI includes 0. mpdta: M̄ ≈ **0.62** (moderate). The RM identified set = θ̂ ± 2.5·M·max\|Δδ_pre\| for 4 post periods. |
| 38 | Synthetic control | Convex donor weights (≥ 0, sum to 1) match the pre-period **levels and path**. Placebo inference on the **post/pre RMSPE ratio**; **p floor = 1/(J + 1)**. Prop 99: about **26 packs** by 2000, p = 1/39. Fails outside the convex hull. |
| 39 | Synthetic DiD | SC weights + **unit FE** + **time weights** = DiD on weighted cells. Matches **trends, not levels**: with a +60 shift, SC gave +23.6 and SDiD −22.05 (truth −21.3). Needs **block** treatment; use **placebo** variance for few treated units. |
| 40 | DDD, dose, spillovers | **DDD** = DiD(eligible) − DiD(ineligible); one assumption (equal bias). **Continuous:** ATT(d) vs. ACRT; comparing doses needs **strong** parallel trends. **Spillovers:** bias ≈ −(share exposed) × spillover; fix with **rings** and far-away controls. |
| 41 | Presenting | Never report SC without its pre-fit (the +36.7 trap). With one treated unit, intervals are **approximate**. Translate sensitivity into "holds if / breaks if". Always give a decision. |
| 42 | Geo-lift case | Logs for size differences. DiD **failed despite a passing placebo** (−1.3% vs. +6%). SDiD +5.5%, **iROAS 1.70 (1.20–2.19)**. Next time: **randomize** markets. |

## The decision tree for "few treated units"
- One or a few treated units, **inside** the donors' range, with a long pre-period → **SC** (report the pre-fit and placebos).
- One or a few treated units that differ in **level** → **SDiD** (placebo variance, in-time placebos).
- Many treated units, but a worry about parallel trends → **CS/DiD + Honest DiD** sensitivity.
- A shock that also hits an untreated subgroup in the same region → **DDD**.
- Controls that could be affected by the treatment → **ring/spillover** model, or randomize in clusters.

## How to use your score
| Missed… | Revisit |
|---|---|
| Q1–Q3 | Day 37 |
| Q4–Q5 | Day 38 |
| Q6–Q7 | Day 39 |
| Q8–Q10 | Day 40 |
| Q11 | Day 41 |
| Q12–Q14 | Day 42 |
| Q15 | Days 37–42; practice it out loud twice |
