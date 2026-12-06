# Week 5 review quiz (cumulative, Days 23–28)

**Pass mark: 12/15.** No notes. Answer every question on paper before opening any answer.

---

**Q1.** Prior Beta(1, 1); 50 conversions out of 500. What is the posterior?

<details><summary>Answer</summary>

**Beta(51, 451).** (Day 23)
</details>

---

**Q2.** With a flat prior and large n, P(B > A) = 0.97. What is the approximate one-sided p-value?

<details><summary>Answer</summary>

**≈ 0.03** (P(B > A) ≈ 1 − one-sided p). The same evidence, worded differently. (Day 23)
</details>

---

**Q3.** True or false: stopping a test as soon as P(B > A) > 95% keeps false winners at 5%.

<details><summary>Answer</summary>

**False.** A fixed posterior threshold used as a stopping rule still inflates false winners with repeated looks (Day 23 homework: 10% with one look → 47% daily). (Day 23)
</details>

---

**Q4.** Treated units drift +0.3 per period relative to control. Pre periods 0–3, post 4–7. What is the bias of the 2x2 DiD?

<details><summary>Answer</summary>

**+1.2** = 0.3 × (5.5 − 1.5). (Day 24)
</details>

---

**Q5.** Why can't `check_parallel_trends` returning `parallel_trends_plausible = True` validate a DiD?

<details><summary>Answer</summary>

It only shows **no detected** pre-trend difference, and pre-tests often have low power (Day 24: a real violation passed 100% of the time with 20 units). It also says nothing about the post-period counterfactual. (Day 24)
</details>

---

**Q6.** What does an equivalence (TOST) pre-trend test require you to choose, and why does that choice matter?

<details><summary>Answer</summary>

The **equivalence margin**: the largest trend difference you'd consider negligible. It should be tied to how much bias would matter for *your* effect size; diff-diff's default (0.5 × pooled SD) may be far too generous. (Day 24)
</details>

---

**Q7.** 20 states, 2 treated, state-level policy. Which inference method, and why?

<details><summary>Answer</summary>

**Wild cluster bootstrap by state** (`inference="wild_bootstrap"`). Individual SEs give about 70% FPR and CR1 about 22% with only 2 treated clusters. The wild bootstrap doesn't over-reject (it's conservative). With so few treated units, also consider SCM or SDiD. (Day 25)
</details>

---

**Q8.** Why did a strong individual-level covariate barely shrink the SE in a state-policy DiD?

<details><summary>Answer</summary>

The SE was dominated by **state × period shocks**, which individual covariates can't explain. Only more clusters, or cluster-level predictors, reduce that noise. (Day 25)
</details>

---

**Q9.** A permutation test with 999 permutations finds the real effect beats all of them. What is the p-value?

<details><summary>Answer</summary>

**0.001** = 1/(999 + 1), the smallest attainable with 999 permutations. (Day 26)
</details>

---

**Q10.** Why must placebo tests use the same clustering as the main estimate?

<details><summary>Answer</summary>

With the wrong SEs, the placebo test can be powerless or over-sensitive. In Day 26, an unclustered fake-timing test **missed** a real violation (p = 0.17) that the clustered one caught (p = 0.001). (Day 26)
</details>

---

**Q11.** `compute_pretrends_power` reports MDV = 0.2 per period (linear), with 4 post periods. What average post-period bias could go undetected about 20% of the time?

<details><summary>Answer</summary>

**0.5** (2.5 × 0.2). Compare it with your effect size: if the ATT is 1.0, that's 50%. (Day 27)
</details>

---

**Q12.** Rewrite "no significant pre-trends" into an honest readout sentence.

<details><summary>Answer</summary>

Something like: **"Our pre-trend test has 80% power only against linear violations of ≥ X per period, which could bias the estimate by up to Y (Z% of the effect). Smaller violations can't be ruled out, so we report Honest DiD bounds."** (Day 27)
</details>

---

**Q13.** In Card & Krueger, what is the first stage, and what did it show?

<details><summary>Answer</summary>

Whether the minimum wage actually raised wages. Starting wages rose about **$0.48 more in NJ** than in PA, confirming the treatment "bit". Without it, an employment null would be uninterpretable. (Day 28)
</details>

---

**Q14.** Why do store-clustered SEs overstate certainty in Card & Krueger?

<details><summary>Answer</summary>

Treatment varies at the **state** level and there are only **2 states**. Any NJ-specific shock in 1992 is indistinguishable from the policy, and with 2 treatment-level clusters, valid cluster-robust inference isn't really possible. The store-level CI is too narrow. (Day 28)
</details>

---

**Q15 (interview, answer out loud in 3 minutes).** "We launched a new onboarding flow in 3 countries (out of 25). Estimate its effect on 30-day retention and tell me how much to trust it."

<details><summary>Model answer (pulls together Week 5)</summary>

"**Target and assumptions:** the ATT on 30-day retention for users in the 3 launch countries; parallel trends vs. the other 22 countries, no anticipation, no spillovers. **Pre-trends:** an event study over several pre-launch months, read together with a **pre-trends power analysis**, so I can say what violation size we could even detect, and an **equivalence test** with a margin tied to a meaningful bias. **Estimation:** DiD on country × week data (or user-level data clustered by country). **Inference:** treatment is at the country level with only 3 treated countries, so CR1 would over-reject; I'd use the **wild cluster bootstrap** and **permutation inference** over countries, and compare with **synthetic DiD**, which suits few treated units. **Falsification:** fake launch dates, placebo countries, leave-one-country-out. **Sensitivity:** Honest DiD bounds on how large a trend violation would erase the effect. **Readout:** the estimate with the bootstrap/permutation interval, what the pre-test could and couldn't rule out, and a recommendation to randomize the next rollout if possible."

**What scores well:** the 8-step structure, power-aware pre-trend checks, recognizing few treated clusters with correct inference, placebos, sensitivity, SDiD, and an honest readout.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 14–15 | Week 5 mastered 🏹 On to Week 6: staggered rollouts |
| 12–13 | Pass. Revisit the days for the questions you missed |
| ≤ 11 | Spend next weekend re-doing the days you missed |

Record your score in `learning/day29/answers.md`, e.g. `Week 5 review: 13/15, missed Q6, Q11`.
