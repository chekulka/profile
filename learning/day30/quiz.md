# Day 30 quiz: why TWFE fails with staggered rollouts

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Write the TWFE regression used for staggered DiD.

<details><summary>Answer</summary>

**yᵢₜ = αᵢ + λₜ + β·Dᵢₜ + εᵢₜ**, with unit fixed effects αᵢ, time fixed effects λₜ, and Dᵢₜ = 1 once unit i is treated. β̂ is often reported as "the treatment effect".
</details>

---

**Q2.** According to Goodman-Bacon (2021), what is β̂_TWFE?

<details><summary>Answer</summary>

A **weighted average of all possible 2x2 DiD comparisons** between timing groups (and never-treated units), with weights based on group sizes and the variance of treatment in each comparison window.
</details>

---

**Q3.** Which comparison type is "forbidden", and why?

<details><summary>Answer</summary>

**Later-treated vs. earlier-treated**, where the earlier cohort is **already treated** and acts as the control. If the earlier cohort's effect is still evolving, its outcome changes reflect treatment dynamics, not just the counterfactual trend, so they contaminate the comparison.
</details>

---

**Q4.** In the homework, why was TWFE fine with constant effects (1.99 vs. 2.00)?

<details><summary>Answer</summary>

With a **constant, homogeneous effect**, an already-treated cohort's outcome shifts once and then moves in parallel, so using it as a control introduces no bias. The forbidden comparisons only cause bias when effects **vary over time or across cohorts**.
</details>

---

**Q5.** With growing effects (truth 4.20), TWFE gave 1.51. Which direction is the bias when effects grow over time, and why?

<details><summary>Answer</summary>

**Downward.** In the forbidden comparisons, the already-treated "controls" keep rising as their effects grow, so subtracting their change removes part of the later cohort's effect. Homework: those comparisons averaged only about 0.11 while carrying about 49% of the weight.
</details>

---

**Q6.** Can TWFE produce a negative estimate when every true effect is positive?

<details><summary>Answer</summary>

**Yes.** With strong enough dynamics and enough weight on forbidden comparisons, some implicit weights on cohort-period effects become **negative**, and the weighted average can flip sign. Baker, Larcker & Wang show cases like this in simulations.
</details>

---

**Q7.** Which three conditions together make TWFE unreliable?

<details><summary>Answer</summary>

**(1) Staggered treatment timing**, **(2) heterogeneous treatment effects** (over time since treatment or across cohorts), and **(3) already-treated units serving as controls**. Without heterogeneity, or with only clean comparisons, TWFE is fine.
</details>

---

**Q8.** Why is the problem worse when there are **no never-treated units**?

<details><summary>Answer</summary>

Then every comparison after the first adoption uses other treated cohorts as controls, and once all cohorts are treated, the only "controls" left are already-treated units. More of the weight lands on forbidden comparisons (about 49% in the homework).
</details>

---

**Q9.** Which diff-diff tools would you use to (a) diagnose and (b) fix TWFE bias?

<details><summary>Answer</summary>

**(a)** `BaconDecomposition` (and `decompose_twfe_weights`) shows the comparisons and their weights. **(b)** Heterogeneity-robust estimators: `CallawaySantAnna`, `SunAbraham`, `ImputationDiD` (BJS), `TwoStageDiD`, `StackedDiD`, which only make clean comparisons. These are Days 31–33.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "We rolled a feature out to 3 regional cohorts over 6 months. An analyst ran a fixed-effects regression and found a small effect. Do you trust it?"

<details><summary>Model answer</summary>

"Not without checking. A two-way fixed-effects regression with staggered adoption is a weighted average of many 2x2 comparisons, and some of them use **already-treated cohorts as controls**. If the feature's effect grows as users discover it, which is common, those comparisons subtract part of the real effect, so TWFE is biased toward zero and can even flip sign. I'd run a **Goodman-Bacon decomposition** to see how much weight sits on those forbidden comparisons, then re-estimate with a heterogeneity-robust estimator such as **Callaway-Sant'Anna** or **Sun-Abraham**, which only compare treated cohorts with not-yet-treated or never-treated units. I'd also look at the event-study profile by time since adoption, because growing effects are themselves a product insight. If the robust estimate is much larger, the analyst's 'small effect' was an artifact of the method."

**What scores well:** naming the mechanism (forbidden comparisons plus dynamic effects), a diagnostic (Bacon), the fix (CS/SA), and the product insight from dynamics.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 31 |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.4 and the Mixtape Bacon section, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q6`.
