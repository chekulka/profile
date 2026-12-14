# Day 37 quiz: Honest DiD (Rambachan & Roth)

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** In β = τ + δ, what is observed in the pre-period and what must be assumed in the post-period?

<details><summary>Answer</summary>

Pre-period: τ = 0, so **β_pre = δ_pre**, and the violation of parallel trends is directly observed. Post-period: δ_post is **unknown** and mixed with τ. Standard DiD assumes δ_post = 0; Honest DiD assumes only that δ_post lies in a set Δ(M) tied to what the pre-period shows.
</details>

---

**Q2.** Multiple choice: what does M = 0 correspond to under the relative-magnitudes restriction?
(a) No restriction at all, (b) exact parallel trends after treatment: the usual point estimate and CI, (c) the violation equals the largest pre-period change, (d) linear extrapolation of the pre-trend.

<details><summary>Answer</summary>

**(b).** With M = 0, post-period changes in δ must be zero, so you get back ordinary DiD: the identified set collapses to the point estimate (Part 1: −0.0772). (d) describes **smoothness** with M = 0.
</details>

---

**Q3.** Define the breakdown value M̄ in one sentence.

<details><summary>Answer</summary>

**The smallest M at which the robust CI first includes zero**: how large post-treatment violations must be, relative to the restriction's yardstick, to overturn the conclusion. On mpdta (RM), M̄ ≈ 0.62.
</details>

---

**Q4 (calculation).** The pre-period levels relative to e = −1 are (e = −4, −3, −2, −1) = (0.003, 0.025, 0.0245, 0). What is the largest absolute pre-period change?

<details><summary>Answer</summary>

Changes: 0.025 − 0.003 = 0.022; 0.0245 − 0.025 = −0.0005; 0 − 0.0245 = −0.0245. The largest |change| is **0.0245**. Under RM, this is the yardstick M multiplies.
</details>

---

**Q5 (calculation).** θ̂ = −0.077 is the average over 4 post periods, and the max pre change is 0.0245. What is the RM identified set at M = 1?

<details><summary>Answer</summary>

The violation can drift up to (k + 1)·M·0.0245 at post period k, which averages to 2.5 × 0.0245 = 0.061. The set is −0.077 ± 0.061 = **[−0.138, −0.016]**, exactly matching diff-diff (Part 2). The robust CI adds sampling uncertainty on top: [−0.178, +0.023], which includes 0.
</details>

---

**Q6.** True or false: a breakdown value of M̄ = 0.62 under RM means the result is robust.

<details><summary>Answer</summary>

**Only moderately.** The effect survives post-period violations up to 62% of the largest pre-period wobble, but **not** violations as large as those already seen pre-treatment (M = 1). Conventionally, M̄ ≥ 1 is the reassuring benchmark. Report it honestly: the conclusion depends on post-treatment confounding being smaller than pre-treatment.
</details>

---

**Q7.** When is the smoothness restriction (Δ^SD) more appropriate than relative magnitudes?

<details><summary>Answer</summary>

When you worry about a **smoothly evolving confounder**, such as a secular trend that differs between groups (e.g., treated regions already declining). SD lets the pre-trend extrapolate linearly and bounds how much its **slope** can change. RM fits better when confounding comes as **shocks** of similar size before and after treatment.
</details>

---

**Q8.** Why were the on-impact bounds (e = 0 only, CI width 0.095) tighter than the 4-year-average bounds (width 0.201) at M = 1?

<details><summary>Answer</summary>

Under both restrictions, **violations accumulate over time**: at e = k the allowed drift grows like (k + 1)·M·max|Δδ_pre|. Long-run targets therefore have wider identified sets. This is why the choice of target (`l_vec`) must be pre-specified. Note that R's HonestDiD defaults to on-impact, while diff-diff defaults to the average.
</details>

---

**Q9.** Why should the event study for Honest DiD use a universal base period?

<details><summary>Answer</summary>

Honest DiD restricts **changes in δ across adjacent periods**, so the pre-period coefficients must be **levels** relative to a common reference (e = −1). With CS's default "varying" base, pre-period estimates are period-to-period short differences, which have a different meaning. That's why the homework used `base_period="universal"`.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Your pre-trend test passed, so why should I worry about parallel trends? And if I should, what do you do about it?"

<details><summary>Model answer</summary>

"Passing a pre-trend test doesn't prove parallel trends. Pre-tests often have low power, so they can miss violations big enough to matter, and conditioning on passing can even bias the estimate. So instead of a yes-or-no test, I'd run a sensitivity analysis à la Rambachan and Roth. I treat the pre-period deviations as a yardstick and ask how large post-treatment violations would have to be to overturn the result. Concretely, I'd report the **breakdown value**. For example: 'the effect stays significant unless post-treatment violations exceed 0.6 times the largest pre-treatment deviation.' I'd pick the restriction in advance: relative magnitudes if confounding looks like shocks, smoothness if it looks like a diverging trend. I'd also show the robust CI across a range of M. That turns 'trust me' into a quantified statement the decision-maker can weigh."

**What scores well:** low pre-test power and pre-test bias, β = τ + δ intuition, the breakdown value as the headline, justifying RM vs. SD, and a sensitivity plot instead of one number.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 38 (synthetic control) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.1–1.4 and Rambachan & Roth §1–2, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q8`.
