# Day 36 (Sunday): Week 6 review (Days 30–35)

**Time:** about 45 minutes. No new topic today.
**Plan:** read the summary below, take the **15-question cumulative quiz** in [`quiz.md`](quiz.md) (pass mark **12/15**), and revisit the day for each question you miss.
**Bonus:** [`../video-week6-staggered-did.md`](../video-week6-staggered-did.md) is this whole week as an 18-minute video script. Recording yourself explaining one chapter is the best review there is.

## Week 6 on one page
| Day | Topic | The one idea to remember |
|---|---|---|
| 30 | Why TWFE fails | TWFE = weighted average of all 2x2s (Goodman-Bacon). **Later-vs-earlier** comparisons use already-treated units as controls. With growing effects: truth **4.20**, TWFE **1.51** (49% weight on comparisons averaging 0.11). Constant effects are fine (1.99 vs. 2.00). |
| 31 | Callaway & Sant'Anna | Build every **ATT(g, t)** as a clean 2x2 vs. never- or not-yet-treated units from base g − 1, then aggregate (`simple`, `event_study`, `group`). Truth 4.22, **CS 4.25**, TWFE 3.01. Use `not_yet_treated` when there are no never-treated units. |
| 32 | Sun & Abraham | Naive leads-and-lags regressions are **contaminated** when cohorts differ: a **fake pre-trend of 1.30** at e = −5. Interaction-weighted estimation removes it. SA 5.90 = CS 5.90 (truth 5.86). |
| 33 | Imputation, two-stage, stacked | **Imputation**: fit FE on untreated observations, impute Y(0), average τ. It's the most efficient, but needs parallel trends in *all* pre-periods. **Two-stage** = the same point estimate, different SEs. **Stacked** targets a *trimmed* estimand (drops cohorts that can't fill the window). |
| 34 | Presenting | Business units + baseline; shaded pre-period; sup-t bands; **annotate composition**; never plot naive TWFE leads and lags. The rise to +6.7 was partly early adopters only. One sentence reconciles the robustness table. |
| 35 | mpdta project | CS −0.040 = SA; TWFE −0.037 (86% clean weight); imputation −0.048 (pre-period drift = **assumption** gap); stacked −0.029 = CS on the same estimand (**estimand** gap). |

## The four reasons estimators disagree (memorize)
**Estimand** (cohorts, window, weights) · **Control group** (never vs. not-yet) · **Assumption** (base period, how much pre-history) · **Noise**.

## How to use your score
| Missed… | Revisit |
|---|---|
| Q1–Q3 | Day 30 |
| Q4–Q5 | Day 31 |
| Q6–Q7 | Day 32 |
| Q8–Q10 | Day 33 |
| Q11–Q12 | Day 34 |
| Q13–Q14 | Day 35 |
| Q15 | Days 30–35; practice it out loud twice |
