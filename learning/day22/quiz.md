# Weeks 3–4 review quiz (cumulative, Days 16–21)

**Pass mark: 12/15.** No notes. Answer every question on paper before opening any answer.

---

**Q1.** A CUPAC model's prediction correlates 0.8 with the outcome. What share of the variance remains after adjustment?

<details><summary>Answer</summary>

**36%** (1 − 0.8²). That's like having about 2.8× the traffic. (Day 16)
</details>

---

**Q2.** What is the single most important rule for CUPAC features, and what happens if you break it?

<details><summary>Answer</summary>

**Only pre-assignment features that the treatment can't affect.** Using post-treatment features, or training on the experiment's own treated outcomes, can absorb part of the effect or leak treatment, which **biases** the estimate. Train on historical data, or cross-fit. (Day 16)
</details>

---

**Q3.** Write the post-stratified estimator, and name one way it can hurt.

<details><summary>Answer</summary>

**τ̂ = Σₛ wₛ(ȳ_T,s − ȳ_C,s)**, with wₛ = stratum share. It can **increase variance with many small or poorly chosen strata**, because stratum-arm cells with few users give noisy means. (Day 16)
</details>

---

**Q4.** Write the linearized CTR metric, and say why it's useful.

<details><summary>Answer</summary>

**Lᵢ = (cᵢ − R·sᵢ)/s̄**, with pooled R = Σc/Σs. Its t-test matches the delta method, and because it's **per-user**, CUPED, regression adjustment, post-stratification and CUPAC all apply to ratio metrics. (Day 17)
</details>

---

**Q5.** A 28-day test gets 20% variance reduction. How many full weeks does it need now? What about with 30%?

<details><summary>Answer</summary>

**20%:** 28 × 0.8 = 22.4 days → still **4 weeks**. **30%:** 28 × 0.7 = 19.6 days → **3 weeks**. Report gains as weeks saved or MDE reduction, not just percent variance. (Day 17)
</details>

---

**Q6.** About what false positive rate results from looking daily over 4 weeks and stopping at the first p < 0.05?

<details><summary>Answer</summary>

**About 25–30%** (homework: 27.8%). Each look is another chance for the wandering z-statistic to cross 1.96. (Day 18)
</details>

---

**Q7.** Why are effects reported at an early, peeking-driven stop exaggerated?

<details><summary>Answer</summary>

You stop *because* the estimate just hit a high point, so conditioning on significance selects the overestimates (the **winner's curse**). With a small true effect, the homework found about 3× exaggeration. (Day 18)
</details>

---

**Q8.** How much α does the O'Brien-Fleming spending function use by t = 0.5 (α = 0.05)?

<details><summary>Answer</summary>

**≈ 0.0056.** 2 − 2Φ(1.96/√0.5) = 2 − 2Φ(2.77). Only about 11% of the budget is used halfway through; most is saved for the end. (Day 19)
</details>

---

**Q9.** OBF vs. Pocock with 4 looks: which loses less power, and which stops earlier on average?

<details><summary>Answer</summary>

**OBF loses less power** (0.79 vs. 0.80 for fixed-n in Day 19; 0.70 vs. 0.71 in Day 21). **Pocock stops earlier** on average (about 72–77% of the maximum sample vs. about 81–84%), at the cost of more power. (Days 19, 21)
</details>

---

**Q10.** You planned looks at 25/50/75/100%, but data arrived so you looked at 30/60/100%. Is the test still valid under Lan-DeMets?

<details><summary>Answer</summary>

**Yes.** Compute α spent at the actual information fractions from the same spending function. Just don't choose look times *based on the results*. (Day 19)
</details>

---

**Q11.** What is the mSPRT rejection threshold at α = 0.05, and what guarantees validity?

<details><summary>Answer</summary>

**Reject when Λ_n ≥ 1/α = 20.** Under H₀, Λ_n is a nonnegative martingale with mean 1, and **Ville's inequality** bounds the chance it ever reaches 20 at 5%, for any stopping time. (Day 20)
</details>

---

**Q12.** Confidence sequence vs. confidence interval: what's the difference in guarantee, and what's the price?

<details><summary>Answer</summary>

A **CS covers the truth at every n simultaneously** (homework: 97.8%), while a CI covers it at one pre-chosen n (checked at every n, only 44%). The price is width: about **1.55× wider** at n = 2,000. (Day 20)
</details>

---

**Q13.** Which teams should use always-valid inference instead of group sequential tests?

<details><summary>Answer</summary>

Those who **monitor continuously**: real-time ops and guardrail monitoring, safety metrics, and teams that can't commit to planned looks. Decision metrics on batch pipelines are better served by OBF group sequential tests, which have more power. (Days 20–21)
</details>

---

**Q14.** In the simulator, naive peeking had the "highest power". Explain to a PM why that doesn't matter.

<details><summary>Answer</summary>

Its **false positive rate was 24%**, so many of its "wins" are noise. Power only counts for a valid test. A method that calls everything a win has 100% power and is useless. (Day 21)
</details>

---

**Q15 (interview, answer out loud in 3 minutes).** "Our tests take 6 weeks and teams peek daily anyway. Design a plan to make experimentation both faster and trustworthy."

<details><summary>Model answer (pulls together Weeks 3–4)</summary>

"Two problems: **slow tests** and **invalid peeking**, so two levers. **Speed (variance reduction):** CUPED on primary metrics with a 4-week pre-period window; for ratio metrics, linearize first; for new users and nonlinear metrics, CUPAC with a model trained on history using pre-assignment features only; plus pre-registered capping of heavy-tailed metrics. Expect a 25–50% variance cut on engagement metrics, and I'd report it as **weeks saved** (6 weeks to about 4), validated on past experiments. **Trust (sequential testing):** decision metrics move to **group sequential with O'Brien-Fleming spending** at weekly looks, which loses almost no power and allows legitimate early stops, saving about 15% more traffic on real wins. Guardrails get **always-valid** mSPRT or confidence sequences so harm can be caught any day. The UI shows only adjusted results, so peeking stops being dangerous. **Validation:** my simulator and A/A tests in CI confirm FPR ≈ 5% under the real monitoring pattern, and I'd track replication rates and test duration on a dashboard. Combined, tests should take about 3–4 weeks with honest p-values."

**What scores well:** diagnosing both problems, the right tool for each metric type, quantified gains in weeks, a sequential policy split by use case, UI and process changes, and validation.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 14–15 | Weeks 3–4 mastered 🏹 On to Week 4's last topic and then DiD |
| 12–13 | Pass. Revisit the days for the questions you missed |
| ≤ 11 | Spend next weekend re-doing the days you missed |

Record your score in `learning/day22/answers.md`, e.g. `Weeks 3–4 review: 13/15, missed Q8, Q10`.
