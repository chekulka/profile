# Day 31 quiz: Callaway & Sant'Anna

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Define ATT(g, t) in words.

<details><summary>Answer</summary>

The average treatment effect in period t for the **cohort first treated in period g**, estimated by comparing that cohort's change from period g − 1 to t with the change for **clean controls** (never-treated or not-yet-treated units) over the same window.
</details>

---

**Q2.** Why does Callaway-Sant'Anna avoid TWFE's "forbidden comparisons"?

<details><summary>Answer</summary>

Each ATT(g, t) uses **only never-treated or not-yet-treated units as controls**, never units that are already treated. So already-treated units' evolving effects can't contaminate the comparison, however heterogeneous the effects are.
</details>

---

**Q3.** In the homework: truth 4.22, TWFE 3.01, CS 4.25. Why is TWFE off even though 30% of units are never treated?

<details><summary>Answer</summary>

TWFE still puts weight on **later-vs-earlier comparisons** that use already-treated cohorts as controls. With effects growing over time, those comparisons subtract real effect. Never-treated units reduce the problem (compared with Day 30's 1.51) but don't eliminate it.
</details>

---

**Q4.** Name three aggregations of ATT(g, t) and the question each answers.

<details><summary>Answer</summary>

**Simple/overall:** the average effect across all treated unit-periods. **Event study:** how the effect evolves with **time since adoption**. **Group/cohort:** the average effect for each adoption cohort. (Calendar-time aggregation, effect by period, is also common.)
</details>

---

**Q5.** The event study shows 2.0 at e = 0, 3.0 at e = 1, 4.0 at e = 2. What product insight follows?

<details><summary>Answer</summary>

**The effect builds over time** (adoption or learning), about +1 per period. Short post-launch evaluations will **under-measure** the long-run impact; forecasts should use the matured effect, and launch reviews should wait for, or model, the ramp.
</details>

---

**Q6.** Cohort 3's average effect is 5.0 and cohort 7's is 3.0. Does that mean the feature works better for early adopters?

<details><summary>Answer</summary>

**Not necessarily.** Cohort 3 is observed for more post-treatment periods, so with effects that grow, its average naturally includes later, bigger event-time effects. Compare cohorts **at the same event time** (via the event study by cohort) before concluding they differ.
</details>

---

**Q7.** All units are eventually treated (no never-treated units). Which control group must you use?

<details><summary>Answer</summary>

**Not-yet-treated** (`control_group="not_yet_treated"`). Effects can only be estimated while some units are still untreated, so ATT(g, t) for periods after the last cohort adopts isn't identified. diff-diff raises an error if you request never-treated controls and none exist.
</details>

---

**Q8.** Never-treated vs. not-yet-treated controls: what different assumption does each rely on?

<details><summary>Answer</summary>

**Never-treated:** parallel trends between each cohort and units that never adopt (they may differ systematically, e.g. regions that never launch). **Not-yet-treated:** parallel trends with units that adopt later (often more similar), plus **no anticipation** among them. They differ when never-adopters are a different kind of unit, or when later adopters anticipate.
</details>

---

**Q9.** How do you allow parallel trends to hold only conditional on covariates in CS?

<details><summary>Answer</summary>

Pass **pre-treatment covariates** (`covariates=[...]`). CS then uses outcome regression, inverse probability weighting, or the **doubly robust** combination so that each comparison balances those covariates. As always, the covariates must not be affected by treatment.
</details>

---

**Q10 (interview, answer out loud in 2 minutes).** "Discord launched a new server-discovery feature to servers in waves over 4 months. How would you measure its effect on server growth?"

<details><summary>Model answer</summary>

"This is a staggered rollout, so I wouldn't use a plain TWFE regression. With growing or heterogeneous effects it makes forbidden comparisons and can be badly biased. I'd use **Callaway-Sant'Anna**: define cohorts by launch wave and estimate ATT(g, t) for each wave and week, using servers **not yet launched** as controls (there may be no never-treated servers). Then aggregate: an **event study** by weeks since launch to see the ramp and check pre-launch coefficients, **cohort effects** to see whether waves differ at the same event time, and an **overall ATT** for the headline. I'd check how waves were chosen (if big servers went first, I'd condition on pre-launch size and growth via covariates), cluster by server or community, and run placebo launch dates. I'd report the matured effect, not just week 1, and compare Sun-Abraham or imputation estimators as robustness."

**What scores well:** recognizing the staggered design, CS with the right control group, the three aggregations, the selection of waves, clustering and placebos, and reporting the ramp.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 32 |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.1–1.3 and the `did` vignette, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q8`.
