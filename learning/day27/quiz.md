# Day 27 quiz: pre-trends power

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** What is the minimum detectable violation (MDV) of a pre-trends test?

<details><summary>Answer</summary>

The **smallest violation of parallel trends** (of a chosen shape, e.g. a linear slope per period) that the pre-test would **detect with a target power**, usually 80%. Smaller violations are likely to pass unnoticed.
</details>

---

**Q2.** Linear violation, slope M per period, reference period = the last pre-period, 4 post periods. What is the average bias on the post-period ATT?

<details><summary>Answer</summary>

**2.5 × M.** Event times 1–4 are biased by M, 2M, 3M, 4M, and the average is 2.5M. With MDV = 0.30, that's about 0.74.
</details>

---

**Q3.** With 40 units the MDV is 0.30 and the true ATT is 2.0. Interpret this for a stakeholder.

<details><summary>Answer</summary>

"Our pre-test can reliably catch only fairly large pre-trend violations. One big enough to **inflate the estimate by about 37%** would still slip through 1 time in 5, and smaller (but still harmful) ones would mostly go unnoticed." So passing the pre-test is weak reassurance here.
</details>

---

**Q4.** Going from 40 to 400 units cut the MDV from about 0.30 to about 0.12. Why not exactly by √10?

<details><summary>Answer</summary>

The MDV depends on the **SEs of the pre-period coefficients**, which roughly scale with 1/√n, but also on the design: the number of pre-periods, the correlation between coefficients, finite-sample noise in one dataset, and the NIS box test's geometry. Roughly √10-ish (0.30 → about 0.095) is the expectation; 0.12 is in the same ballpark.
</details>

---

**Q5.** Which diff-diff call runs an event study suitable for `compute_pretrends_power`?

<details><summary>Answer</summary>

**`dd.TwoWayFixedEffects().fit(data, outcome, treatment, time=..., unit=..., event_study=True, post_periods=[...])`**, which returns `EventStudyResults`. CallawaySantAnna, SunAbraham and other event-study containers also work. Note that diff-diff 4.0 requires explicit `post_periods`.
</details>

---

**Q6.** `power_at(0.15)` = 0.36. What does that mean?

<details><summary>Answer</summary>

A linear violation of 0.15 per period (bias about 0.38, or 19% of the effect) would be detected only **36% of the time**. It would *pass* the pre-test about 64% of the time.
</details>

---

**Q7.** Which sentence is the most honest pre-trends statement?
A) "Pre-trends are parallel (p = 0.4)."
B) "No significant pre-trends, so the DiD is valid."
C) "Our pre-test has 80% power against linear violations ≥ 0.30/period (bias ≤ about 37%). We can't rule out smaller violations and report Honest DiD bounds."
D) "Event study looks flat."

<details><summary>Answer</summary>

**C.** It quantifies what the test could and couldn't detect, links that to bias, and commits to a sensitivity analysis. A, B and D all treat absence of evidence as evidence of absence.
</details>

---

**Q8.** Name two ways to make a pre-trends test more informative (lower the MDV).

<details><summary>Answer</summary>

**More units** (or larger clusters with more information), **more pre-periods**, **lower outcome noise** (variance reduction, better metrics, covariates), or **pooling** information across pre-periods with a well-chosen test. Each one shrinks the pre-period coefficient SEs.
</details>

---

**Q9.** Why does the pre-test examine coefficients *relative to the reference period*?

<details><summary>Answer</summary>

Event-study coefficients are identified only relative to an omitted reference period (usually the last pre-period, normalized to 0). Pre-period coefficients measure how the treated–control gap at each earlier period differs from the gap just before treatment. Under parallel trends, they should all be about 0.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Your event study's pre-period coefficients are all insignificant. Is DiD validated?"

<details><summary>Model answer</summary>

"Not by itself. Insignificant pre-period coefficients only mean we didn't detect a violation, and with our sample the pre-test may simply lack power. I'd run a **pre-trends power analysis** (Roth 2022): compute the minimum violation our test detects with 80% power and translate it into bias. For example: 'we'd only reliably catch linear violations of 0.3 per period, which would bias the ATT by about 37%'. If that's large relative to our effect, I'd say so explicitly and add **Honest DiD** sensitivity analysis, showing how the confidence interval widens as we allow larger violations and the breakdown point where the effect is no longer significant. I'd also look at the pre-period coefficients' CIs, not just their p-values, and think about *why* trends might differ: how treated units were chosen, and concurrent events."

**What scores well:** rejecting the "insignificant = valid" logic, quantifying power (MDV → bias), Honest DiD, and reasoning about the selection mechanism.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Week 5 done 🎉 Weekend project next |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.4 and Roth §2–3, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q4`.
