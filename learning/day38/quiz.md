# Day 38 quiz: Synthetic control

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** What problem does synthetic control solve that a DiD against the average of all controls doesn't?

<details><summary>Answer</summary>

With a **single (or few) treated unit**, the plain average of controls may follow a different trend from the treated unit, so DiD's parallel-trends assumption fails. SC **builds a weighted twin** that matches the treated unit's entire pre-period path, which makes "no difference after treatment except the policy" much more plausible. Homework: DiD −24.9 vs. SC −22.3 (hand-rolled −21.6), truth −21.3.
</details>

---

**Q2.** What are the constraints on SC weights, and why do they matter?

<details><summary>Answer</summary>

**wⱼ ≥ 0 and Σwⱼ = 1** (convex weights). The counterfactual is then an **interpolation** of real units, with **no extrapolation**, so the weights are transparent ("40% Utah, 30% Nevada…") and usually sparse. The catch: the treated unit must lie inside the **convex hull** of the donors.
</details>

---

**Q3 (calculation).** Synthetic California = 0.5·A + 0.3·B + 0.2·C. In 1995, A = 100, B = 90 and C = 80 packs per capita, and California = 70. What is the estimated effect in 1995?

<details><summary>Answer</summary>

Synthetic = 0.5·100 + 0.3·90 + 0.2·80 = 50 + 27 + 16 = **93**. Gap = 70 − 93 = **−23 packs**. Each post-period effect is just the treated unit minus the weighted donors.
</details>

---

**Q4.** Multiple choice: which statistic does ADH-style in-space placebo inference rank across units?
(a) the raw post-period gap, (b) the post/pre RMSPE ratio, (c) the t-statistic, (d) the pre-period RMSPE alone.

<details><summary>Answer</summary>

**(b).** Dividing post-period RMSPE by pre-period RMSPE **penalizes units that were poorly fit before treatment**: their big post-period gaps are likely just bad fit, not effects. A large ratio means "fit well before, diverged after".
</details>

---

**Q5 (calculation).** With 38 donor states, what is the smallest achievable placebo p-value? And with 9 donor markets?

<details><summary>Answer</summary>

**1/39 ≈ 0.026** with 38 donors, and **1/10 = 0.10** with 9 donors. With 9 donor markets you can **never** get p < 0.05, however large the effect. Small donor pools make permutation inference coarse, which matters for geo tests.
</details>

---

**Q6.** Why report the pre-period RMSPE, and what do you do if it's large?

<details><summary>Answer</summary>

It measures **how well synthetic control tracks the treated unit before treatment**, i.e., how credible the counterfactual is. If it's large relative to the effect size, the post-period gap is uninterpretable. Then try better predictors or a donor pool closer to the treated unit, or switch to **synthetic DiD** (allows a level shift) or augmented SC.
</details>

---

**Q7.** True or false: SC works well when the treated unit has the highest outcome of all units in every pre-period.

<details><summary>Answer</summary>

**False.** If the treated unit lies **outside the convex hull**, no non-negative weights summing to 1 can reproduce its level, so the pre-fit is poor. Synthetic DiD (an intercept or level shift plus unit weights) or augmented SC (a bias correction) are the usual fixes.
</details>

---

**Q8.** Name two robustness checks besides in-space placebos.

<details><summary>Answer</summary>

**In-time placebo**: assign a fake treatment date before the real one; there should be no gap. **Leave-one-out**: drop each high-weight donor and refit; the result shouldn't hinge on one unit. Others include changing the donor pool or predictor set. diff-diff provides `in_time_placebo()` and `leave_one_out()`.
</details>

---

**Q9.** State the Prop 99 result from Abadie, Diamond & Hainmueller (2010).

<details><summary>Answer</summary>

California's 1988 tobacco-control program (a 25¢/pack tax plus anti-smoking campaigns) reduced per-capita cigarette sales by **about 26 packs by 2000** relative to synthetic California. California's post/pre RMSPE ratio ranked first among 39 units, so **p = 1/39 ≈ 0.026**. Synthetic California was mostly Utah, Nevada, Montana, Colorado and Connecticut.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "We ran a brand campaign only in Texas. Leadership wants to know if it raised sign-ups. How would you measure it?"

<details><summary>Model answer</summary>

"With one treated market I can't randomize after the fact, and comparing Texas with the national average assumes Texas would have trended like everyone else, which is risky. I'd use **synthetic control**: build a weighted combination of untreated states, with non-negative weights summing to one, that matches Texas's sign-up path over a long pre-period, ideally a year or more of weekly data, plus predictors like seasonality and population. The effect is the post-launch gap between Texas and its synthetic twin. I'd report the pre-period fit (RMSPE) so people can see the twin is credible. For inference I'd run placebo tests, treating each donor state as if it had the campaign, and rank Texas's post/pre RMSPE ratio. With about 40 donor states the minimum p is about 0.025. I'd also do an in-time placebo and leave-one-out on the top donors, and check for spillovers, e.g., national media reaching donor states. If Texas is extreme and hard to fit, I'd use synthetic DiD. And for the next campaign I'd **design a geo test up front**: choose treatment and holdout markets in advance."

**What scores well:** why the plain average fails, convex weights and pre-fit, placebo inference with the RMSPE ratio and the 1/(J + 1) floor, robustness checks, spillovers, the SDiD fallback, and moving to a designed geo experiment next time.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 39 (synthetic DiD) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.5 and ADH (2010) §2–3, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q5`.
