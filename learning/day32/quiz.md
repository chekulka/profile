# Day 32 quiz: Sun & Abraham event studies

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** What does "contamination" mean for a TWFE event-study coefficient μ̂ₑ?

<details><summary>Answer</summary>

With staggered adoption and heterogeneous effects, μ̂ₑ is a weighted mix that includes **treatment effects from other relative periods** (other leads and lags), not just event time e. So μ̂ₑ doesn't cleanly measure the effect at e.
</details>

---

**Q2.** Can a naive event study show non-zero pre-period coefficients when true pre-trends are exactly zero?

<details><summary>Answer</summary>

**Yes.** Sun & Abraham show that apparent pre-trends can arise **solely from treatment-effect heterogeneity across cohorts**. Homework: the naive e = −5 coefficient was 1.30 when the truth was 0.
</details>

---

**Q3.** Why does that matter in practice?

<details><summary>Answer</summary>

You might **wrongly reject a valid design** ("parallel trends fail") or, in other cases, miss a real violation. Your diagnostic (the event-study plot) is itself biased, so use heterogeneity-robust event studies (SA, CS) for pre-trend checks.
</details>

---

**Q4.** Describe the Sun-Abraham interaction-weighted estimator in two steps.

<details><summary>Answer</summary>

(1) Estimate **cohort-specific effects at each relative time** using a saturated regression with clean controls (never-treated or last-treated). (2) **Average across cohorts** at each relative time, weighted by each cohort's share of units observed at that relative time.
</details>

---

**Q5.** What control group does Sun-Abraham use?

<details><summary>Answer</summary>

**Never-treated units**, or, if there are none, the **last-treated cohort** (dropping periods after it's treated). Either way, controls are never already-treated units in the comparison.
</details>

---

**Q6.** In the homework, SA and CS gave the same overall ATT (5.90). Is that guaranteed?

<details><summary>Answer</summary>

**No.** They're different estimators that coincide under the same assumptions and design; here, never-treated controls and a clean simulated DGP. In real data, differences in control groups, base periods, covariates or weighting can produce gaps. Agreement is **robustness evidence**, and disagreement is a signal to investigate.
</details>

---

**Q7.** When do naive TWFE event studies remain valid?

<details><summary>Answer</summary>

When treatment effects are **homogeneous across cohorts** at each relative time, or when there's no staggered timing (a single adoption date). With homogeneous cohorts, contamination weights don't distort the coefficients.
</details>

---

**Q8.** Your earliest-adopting cohort benefits much more (+4). Besides fixing the estimator, what business question does that raise?

<details><summary>Answer</summary>

**Why did early adopters benefit more?** Selection (the most engaged markets launched first), different implementation, or different user bases. It matters for forecasting the effect on remaining markets: they may benefit less than the overall ATT suggests.
</details>

---

**Q9.** Which diff-diff attributes give you SA's event-study path and its overall ATT?

<details><summary>Answer</summary>

**`results.event_study_effects`** (a dict of event time → effect, SE, CI…), **`results.att`** for the overall effect, and **`results.cohort_effects`** for cohort-level detail. `plot_event_study(results)` draws the plot.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Our event-study plot shows a pre-trend, so the team wants to abandon the analysis. What would you check first?"

<details><summary>Model answer</summary>

"First, how the event study was estimated. If it's a classic TWFE regression with leads and lags on a staggered rollout, the pre-period coefficients can be **contaminated** by treatment effects from other periods whenever cohorts respond differently. Sun and Abraham showed this can create apparent pre-trends even when trends are truly parallel. So I'd re-estimate with a heterogeneity-robust event study, **Sun-Abraham** or **Callaway-Sant'Anna**, and see whether the pre-trend survives. If it disappears, the design is probably fine and the earlier plot was an artifact. If it persists, it's a real concern: then I'd look at how cohorts were selected, add pre-treatment covariates, check pre-trends power, and run Honest DiD sensitivity bounds before deciding."

**What scores well:** suspecting the estimator before the design, naming contamination, re-estimating with SA/CS, and a clear plan for both outcomes.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 33 |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.3 and Sun & Abraham §1–2, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q6`.
