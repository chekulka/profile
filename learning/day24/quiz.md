# Day 24 quiz: parallel trends

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Why can't the parallel trends assumption be tested directly?

<details><summary>Answer</summary>

It's about the **treated group's untreated outcome in the post-period**, a counterfactual that's never observed. Pre-period data can provide evidence *against* it (diverging pre-trends) but can't confirm what would have happened after treatment.
</details>

---

**Q2.** Treated units have an extra trend of +0.5 per period. Pre periods are 0–3 and post periods are 4–7. What is the bias of the 2x2 DiD?

<details><summary>Answer</summary>

**+2.0.** Bias = δ × (mean post − mean pre) = 0.5 × (5.5 − 1.5) = 2.0. The estimate is too large by 2.0, which could easily be bigger than the true effect.
</details>

---

**Q3.** `check_parallel_trends` returns p = 0.62 and `parallel_trends_plausible = True`. What can you conclude?

<details><summary>Answer</summary>

Only that **you found no evidence of different pre-trends**, not that trends are parallel. With low power, real violations pass easily (homework: 100% pass rate with a violation causing 40% bias). Look at the CI of the trend difference, the pre-trend power, and sensitivity analysis.
</details>

---

**Q4.** What does an equivalence test (TOST) for pre-trends do differently?

<details><summary>Answer</summary>

It **reverses the burden of proof**: the null is "trends differ by at least the margin", and you must reject it to claim equivalence. A small, noisy study can't claim parallel trends just by failing to find a difference (homework: TOST certified only 22% of the violated datasets).
</details>

---

**Q5.** diff-diff's TOST default margin is 0.5 × the pooled SD of outcome changes. Why might you override it?

<details><summary>Answer</summary>

The margin should reflect **what violation would matter for your conclusion**, typically relative to the effect size you're estimating, not a generic share of the outcome's SD. If your effect is 2 and a trend difference of 0.3/period would bias it by 1.2, the margin should be well below that. Set `equivalence_margin` deliberately.
</details>

---

**Q6.** State Roth's (2022) two main warnings about pre-trend testing.

<details><summary>Answer</summary>

(1) **Low power**: conventional pre-tests often can't detect violations large enough to matter. (2) **Distortion from pre-testing**: conditioning the analysis on passing the pre-test can make the remaining estimates *more* biased and their CIs under-cover.
</details>

---

**Q7.** Your pre-test flags a significant pre-trend (p = 0.0005). Name three possible next steps.

<details><summary>Answer</summary>

Any three of: find a **better control group** (more similar units, synthetic control or SDiD); add **pre-treatment covariates** for conditional parallel trends; run **Honest DiD** sensitivity analysis to bound the effect under plausible violations; model the trends (with caution); or **don't make causal claims** if no design is credible. Report the violation honestly.
</details>

---

**Q8.** Which is better evidence for parallel trends? A) A non-significant pre-test with 20 units; B) TOST equivalence with a meaningful margin plus an event-study plot with flat, tight pre-period coefficients; C) a large p-value on a single pre-period.

<details><summary>Answer</summary>

**B.** It shows pre-trends are *demonstrably small* relative to a meaningful margin, and the event study shows the full pre-period pattern. A and C are absence of evidence, often from low power.
</details>

---

**Q9.** Which step of diff-diff's 8-step practitioner workflow is parallel-trends testing, and what must come before it?

<details><summary>Answer</summary>

**Step 3.** Before it: **step 1, define the target parameter** (e.g. the ATT) and **step 2, state the identification assumptions** (which parallel-trends variant, no anticipation). You test the assumption you've stated, not a vague one.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "We launched a feature in 3 states first. The PM shows a chart where pre-launch trends look similar and says DiD is valid. How do you respond?"

<details><summary>Model answer</summary>

"Similar-looking pre-trends are encouraging but not proof. Parallel trends is about what would have happened *after* launch, which we can't observe. I'd do four things. First, a formal look at the pre-period: an **event study** with confidence intervals per period, plus an **equivalence test** with a margin tied to the effect size we care about, because 'not significantly different' with only 3 treated states is weak evidence (Roth's point about low power). Second, check **why the states were chosen**: if they were picked because they were growing, trends may diverge right at launch. Third, consider a better counterfactual: with few treated units, **synthetic control or synthetic DiD** often beats a simple comparison. Fourth, run **Honest DiD sensitivity analysis** to show how large a trend violation would need to be to overturn the result. Then report the estimate with that robustness range, not just one number."

**What scores well:** distinguishing evidence from proof, quantifying power, questioning the selection mechanism, the few-treated-units alternative (SDiD), and sensitivity analysis.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 25 |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.3–1.4 and Roth's introduction, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q5`.
