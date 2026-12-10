# Day 33 quiz: Imputation, two-stage and stacked DiD

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** What are the 3 steps of the Borusyak-Jaravel-Spiess imputation estimator?

<details><summary>Answer</summary>

(1) Fit unit and time fixed effects on **untreated observations only** (never-treated units plus not-yet-treated periods). (2) **Impute Y(0)** for each treated observation as α̂ᵢ + λ̂ₜ and compute τ̂ᵢₜ = Y − Ŷ(0). (3) **Aggregate** the τ̂ᵢₜ (overall, by event time or by cohort). Because treated observations never help estimate the fixed effects, already-treated units are never used as controls.
</details>

---

**Q2.** Multiple choice: compared with imputation, Gardner's two-stage DiD gives:
(a) a different point estimate and the same SE, (b) the same point estimate, possibly a different SE, (c) a different point estimate and a different SE, (d) the same point estimate and the same SE by construction.

<details><summary>Answer</summary>

**(b).** Both fit the FE on untreated observations and then use the residualized outcome, so the **point estimates are identical** (6.165 vs. 6.165 in the homework). They differ in inference: two-stage uses a GMM sandwich that accounts for the first stage, while diff-diff's `ImputationDiD` uses the BJS conservative variance. In the homework the SEs were 0.198 vs. 0.035.
</details>

---

**Q3.** Why is imputation more efficient than Callaway-Sant'Anna in the homework simulation (error SD 0.036 vs. 0.055)?

<details><summary>Answer</summary>

Imputation uses **all untreated periods** to learn each unit's fixed effect, so it averages away more noise. CS (with its default base period) compares each post-period to a **single pre-period**. BJS show imputation is the efficient linear unbiased estimator under homoskedastic, serially uncorrelated errors. With strong serial correlation, the efficiency ranking can change.
</details>

---

**Q4.** What is the price of that efficiency? Name the extra assumption.

<details><summary>Answer</summary>

Imputation assumes the untreated-outcome model (unit FE + time FE, i.e., **parallel trends**) holds in **all periods, including every pre-period**, plus no anticipation. CS only needs parallel trends from the base period onward. If early pre-periods have a trend violation, imputation's estimates absorb it. Check pre-trends with `pretrends=True` or a robust event study.
</details>

---

**Q5.** Describe how to build a stacked DiD dataset.

<details><summary>Answer</summary>

For each adoption cohort, create a **sub-experiment**: that cohort plus **clean controls** (never-treated or not-yet-treated throughout the window), restricted to event times **[−κ_pre, κ_post]**. Stack all sub-experiments and run an event-study regression with **sub-experiment × unit** and **sub-experiment × time** fixed effects, using the Wing et al. corrective weights.
</details>

---

**Q6 (calculation).** The panel has periods 0–9 and cohorts first treated in 3, 5 and 7. With κ_pre = 2 and κ_post = 3, which cohorts stay in the stack, and why?

<details><summary>Answer</summary>

**Cohorts 3 and 5.** A cohort needs observations from g − 2 through g + 3:
- Cohort 3 needs periods 1–6 ✓.
- Cohort 5 needs periods 3–8 ✓.
- Cohort 7 needs periods 5–10 ✗, because period 10 doesn't exist.

So cohort 7 is **trimmed**, and the homework printed `cohorts kept: [3, 5]`.
</details>

---

**Q7.** The homework stacked ATT was 5.72 while the full-sample truth was 6.20. Is stacked DiD biased here?

<details><summary>Answer</summary>

**No.** It targets a different estimand, the **trimmed aggregate ATT** (cohorts 3 and 5, event times 0–3 only), whose truth was **5.67**. It excludes the long-run event times (e = 4–6) where effects are biggest, which is why it's lower. Always compare an estimator with *its own* target before calling it biased.
</details>

---

**Q8.** True or false: Wing, Freedman & Hollingsworth show that the simple *unweighted* stacked regression identifies the trimmed aggregate ATT.

<details><summary>Answer</summary>

**False.** The unweighted stack gives treatment and control trends **different implicit weights** across sub-experiments, so it does *not* identify the target. Their contribution is the **corrective sample weights**, which make the stacked regression identify the trimmed aggregate ATT. diff-diff's `StackedDiD(weighting='aggregate')` applies them.
</details>

---

**Q9.** Imputation gives 6.16, CS gives 6.23 and stacked gives 5.72. List the three checks you'd run, in order, to reconcile them.

<details><summary>Answer</summary>

1. **Align estimands:** the same cohorts, event-time window and aggregation weights. This explains the stacked gap here.
2. **Align control groups:** never-treated vs. not-yet-treated.
3. **Check assumptions and pre-period use:** the base period, anticipation, and parallel trends across all pre-periods (imputation) vs. only from the base period onward (CS).

A small gap that remains after these checks (6.16 vs. 6.23) is sampling noise and modeling differences. Report the estimators side by side in a robustness table.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "We rolled out a feature in 4 waves. You've heard of CS, Sun-Abraham, imputation and stacked DiD. Which one would you use, and what would you show leadership?"

<details><summary>Model answer</summary>

"Any of the heterogeneity-robust estimators beats plain TWFE, which can be badly biased when early waves respond differently. My **primary** estimator would be Callaway-Sant'Anna with not-yet-treated controls: it's transparent, handles covariates with doubly robust estimation, and only needs parallel trends from the base period on. As **robustness**, I'd run imputation, which is more efficient and gives tighter intervals when pre-trends look clean, and Sun-Abraham for a regression-style event study. If leadership wants 'one clean experiment per wave', I'd add stacked DiD with a fixed window, stating clearly that it drops waves that can't fill the window. I'd show one event-study plot, one robustness table with the estimates side by side, and one sentence on why they agree or differ: usually the estimand, the control group or the pre-period assumptions. If they all tell the same story, that's the headline."

**What scores well:** rejecting naive TWFE, picking a primary estimator with a reason, using the others as robustness checks, naming the stacked trimming, and a reconciliation sentence a leader understands.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 34 (weekend project: 3 estimators on one rollout) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.1–1.4 and BJS §4, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q8`.
