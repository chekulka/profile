# Day 50: Week 8 review quiz (brand and incrementality measurement)

**Pass mark: 12/15.** Answer on paper first, then open the answers.

---

**Q1 (calculation).** The population is 40% women and your sample is 25% women. What are the post-stratification weights for women and for men?

<details><summary>Answer</summary>

Women: 0.40 / 0.25 = **1.6**. Men: 0.60 / 0.75 = **0.8**. The under-represented group is weighted up and the over-represented group down.
</details>

---

**Q2 (calculation).** Weights for 5 respondents: 1, 1, 1, 1, 4. What are n_eff and deff?

<details><summary>Answer</summary>

Σw = 8, Σw² = 4 + 16 = 20, so n_eff = 64/20 = **3.2** and deff = 5/3.2 ≈ **1.56**. One big weight makes 5 respondents "worth" about 3.
</details>

---

**Q3.** Multiple choice: Pew's 2018 study found that the biggest driver of accuracy when weighting opt-in samples is:
(a) the weighting method, (b) the choice of weighting variables, (c) sample size, (d) the panel vendor.

<details><summary>Answer</summary>

**(b).** Raking performed nearly as well as complex methods, and going from 2,000 to 8,000 interviews barely helped. What mattered most was weighting on variables related to the outcome.
</details>

---

**Q4 (calculation).** Weighted awareness in campaign regions goes from 30% to 37%, and in control regions from 31% to 33%. What is the DiD lift?

<details><summary>Answer</summary>

(37 − 30) − (33 − 31) = 7 − 2 = **+5 pp**.
</details>

---

**Q5.** Why does a recruitment shift toward high-awareness respondents in campaign regions only bias the DiD, while the same shift everywhere doesn't?

<details><summary>Answer</summary>

A shift in one arm, coinciding with the campaign, changes that arm's outcome for reasons unrelated to the campaign: a time-varying confounder. A shift in **both** arms moves both changes equally and **differences out**. Weighting on the shifted variable removes the one-arm bias.
</details>

---

**Q6.** In survey DiD, what are the two sources that made the honest SE larger than the naive one?

<details><summary>Answer</summary>

(1) **Unequal weights**, which reduce n_eff (1.30 → 1.55). (2) **Within-region correlation**, because treatment is assigned by region and respondents share local shocks (1.55 → 1.86). Use `SurveyDesign(weights=..., psu="region")`.
</details>

---

**Q7.** Why is "the business picks its biggest markets" a bad geo design even when it's unbiased on average across hypothetical futures?

<details><summary>Answer</summary>

Its estimate is **very noisy** (SD 0.034 vs. 0.007 for matched pairs), because big markets ride national trends differently. You get only **one** realization, which can be far off (Day 42: −1.3% vs. +6%), and the MDE (~10%) far exceeds a typical break-even.
</details>

---

**Q8.** True or false: after a matched-pair randomization, you should analyze with a standard unpaired DiD.

<details><summary>Answer</summary>

**False.** **Analyze as designed**: use within-pair differences, with SEs from the pair spread. That uses the precision the design bought (Day 46: paired SE 0.0039 vs. unpaired 0.0049).
</details>

---

**Q9.** Your markets drift apart over months. Leadership suggests running the test longer to gain power. Your response?

<details><summary>Answer</summary>

Longer helps only with **week-to-week** noise. With **drifting trends**, divergence accumulates, and power stayed flat (0.59 → 0.60 from 4 to 12 weeks). Instead: **more markets**, **matched pairs on trajectories**, **SDiD**, or a **less noisy metric**.
</details>

---

**Q10.** A power simulation shows 90% power for a design with 4 treated markets, but its size is 13%. Is the design good?

<details><summary>Answer</summary>

**No, not with that analysis.** A 13% false-positive rate means the "power" is inflated by over-rejection. Use an analysis with correct size, like SDiD with placebo variance or randomization inference, and re-check power with it.
</details>

---

**Q11 (calculation).** Spend $45,000, value $90, expected sign-ups in treated markets 15,000. What is the break-even lift? Is a design with MDE 2.5% adequate?

<details><summary>Answer</summary>

Needed = 45,000 / 90 = 500 sign-ups, and 500 / 15,000 ≈ **3.3%**. MDE 2.5% < 3.3%, so **yes**: the test can detect a campaign that just pays for itself.
</details>

---

**Q12.** Rewrite for leadership: "Lift +0.8%, p = 0.40."

<details><summary>Answer</summary>

Something like: "Our best estimate is a +0.8% lift, and the test could reliably detect lifts above about X%. So any effect is most likely **smaller than X%**, below our Y% break-even, which means the campaign likely didn't pay for itself at this spend."
</details>

---

**Q13 (calculation).** Actual campaign-market sign-ups 30,000, estimated log lift 0.05, spend $100,000, value $80. What are the incremental sign-ups and the iROAS?

<details><summary>Answer</summary>

Incremental = 30,000 × (1 − e^(−0.05)) = 30,000 × 0.0488 ≈ **1,463**. iROAS = 1,463 × 80 / 100,000 ≈ **1.17**.
</details>

---

**Q14.** The pre-registered rule is "scale if iROAS ≥ 1.2 and CI lower bound ≥ 1.0". The result is iROAS 1.35 (CI 0.92–1.78). What's the decision?

<details><summary>Answer</summary>

**Not "scale".** The point estimate clears 1.2, but the CI's lower bound (0.92) is below 1.0. And it's not "stop", since the upper bound is above 1.0. So **extend or redesign** per the rule: more markets, a longer window if the noise is weekly, or a re-test. Don't reinterpret the rule after seeing the result.
</details>

---

**Q15 (interview, answer out loud in 3 minutes).** "As our Brand Measurement Lead, how would you build a measurement program for brand campaigns in your first 90 days?"

<details><summary>Model answer (pulls together Week 8)</summary>

"I'd build a three-layer stack and a process around it.
**Layer one, the brand tracker.** An always-on survey measuring aided and unaided awareness, consideration and preference. It's raked to the population on the variables that predict those metrics, I'd report effective sample sizes, and it's clustered by region. When campaigns run regionally, I'd measure them with survey DiD across waves on a region-by-wave panel, which also supports modern staggered estimators.
**Layer two, incrementality tests.** For major campaigns, randomized geo experiments: markets matched in pairs on historical trends, with a coin flip in each pair, powered by simulation on our own history so the MDE sits below the break-even lift. Analyze as designed, with synthetic DiD as a cross-check, and report iROAS with an interval.
**Layer three, media mix modeling.** For cross-channel budget allocation and saturation, calibrated with the lift-test results so it's anchored to experimental truth.
**The process:** every campaign gets a one-page pre-registered test plan, with decision rule, metric, design, break-even, power and analysis, agreed with marketing and finance before launch. Readouts follow the plan, state uncertainty in business terms, and always end with a decision. We'd keep randomized holdouts after scaling.
In the first 90 days: audit the existing tracker's weighting and sample, run one well-designed geo test on the next major campaign, and set up the test-plan template so every campaign after that is measurable by design."

**What scores well:** the three-layer stack (tracker, lift tests, MMM) and how the layers connect, survey rigor (weights, n_eff, clustering), design and power vs. break-even, pre-registration and decision rules, iROAS with uncertainty, and a concrete 90-day plan.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 14–15 | Week 8 mastered 🏹 On to Week 9: media mix modeling and attribution |
| 12–13 | Pass. Revisit the days for the questions you missed |
| ≤ 11 | Spend next weekend re-doing the days you missed |

Record your score in `learning/day50/answers.md`, e.g. `Week 8 review: 13/15, missed Q2, Q13`.
