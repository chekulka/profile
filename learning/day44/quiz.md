# Day 44 quiz: Brand funnel metrics and survey weighting

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** What's the difference between aided and unaided awareness, and which is more diagnostic for a well-known brand?

<details><summary>Answer</summary>

**Unaided:** the respondent names the brand without prompts. **Aided:** they recognize it from a list. For a well-known brand, aided awareness **saturates** near 100% and barely moves, so **unaided** awareness (top-of-mind) is more sensitive to brand-building.
</details>

---

**Q2 (calculation).** The population is 30% aged 18–34, while your sample is 55% aged 18–34. What is the post-stratification weight for an 18–34 respondent? And for a 55+ respondent if the population is 35% and the sample 15%?

<details><summary>Answer</summary>

18–34: 0.30 / 0.55 ≈ **0.545**. 55+: 0.35 / 0.15 ≈ **2.33**. Over-represented groups are weighted down and under-represented groups up, so the weighted sample mirrors the population on age.
</details>

---

**Q3.** What does raking do that one-variable post-stratification can't, and how does it work?

<details><summary>Answer</summary>

Raking matches **several margins at once** (e.g., age AND region) **without** needing the joint population distribution. It iteratively rescales weights to match one margin, then the next, repeating until all margins match (iterative proportional fitting). Pew found it performs nearly as well as far more complex methods.
</details>

---

**Q4 (calculation).** Four respondents have weights 1, 1, 1 and 3. What are n_eff and deff?

<details><summary>Answer</summary>

Σw = 6, Σw² = 1 + 1 + 1 + 9 = 12, so n_eff = 36/12 = **3** and deff = 4/3 ≈ **1.33**. Unequal weights cost precision: 4 respondents are "worth" 3.
</details>

---

**Q5.** Multiple choice: the homework's raked estimate has n = 1,500 and n_eff ≈ 1,031. By how much is the true SE larger than the naive SRS SE?
(a) 1.00×, (b) ≈ 1.21×, (c) ≈ 1.45×, (d) ≈ 2×.

<details><summary>Answer</summary>

**(b).** SE scales with 1/√n, so the ratio is √(1500/1031) = √1.45 ≈ **1.21** (1.56 pp vs. 1.29 pp in the homework). (c) is the **variance** inflation (deff), not the SE inflation.
</details>

---

**Q6.** Why trim extreme weights, and what's the trade-off?

<details><summary>Answer</summary>

A few huge weights let a handful of respondents dominate the estimate and inflate **variance** (high deff). Trimming (e.g., capping at the 99th percentile) cuts variance a lot at the cost of a **little bias**, since the trimmed cells become slightly under-represented. A good rule is to review weights when their CV exceeds about 30%.
</details>

---

**Q7.** True or false: after raking on age, region, gender and education, an opt-in panel's brand awareness estimate is unbiased.

<details><summary>Answer</summary>

**False.** Weighting fixes imbalance on **the weighting variables only**. Panelists may differ on **unobservables** (tech-curiosity, media habits) within every cell. Pew found the best adjustments removed only about 30% of bias. Hence: weight on variables that predict the outcome, validate against benchmarks, and focus on **changes over time**.
</details>

---

**Q8 (calculation).** Weighted funnel: aware 50%, consider 22%, prefer 11%. What are the consider/aware and prefer/consider conversion rates?

<details><summary>Answer</summary>

Consider/aware = 22/50 = **44%**, and prefer/consider = 11/22 = **50%**. Conversion ratios locate the leak: here, more than half of aware people don't consider, which is a mid-funnel problem.
</details>

---

**Q9.** A campaign lifts awareness by 5 pp, but consideration/awareness falls from 45% to 40%. Interpret.

<details><summary>Answer</summary>

The campaign brought in **newly aware people who convert less** (lower-intent audiences), or the creative built recognition without relevance. Consideration in absolute terms may be flat. Tell the brand team to judge the campaign on **consideration and intent**, not awareness alone, and to test messages that convert.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Our monthly brand tracker says awareness jumped 4 points this month. The CMO wants to celebrate. What do you check first?"

<details><summary>Model answer</summary>

"Four checks before celebrating.
**One, is it real or noise?** With raking weights, our effective sample is smaller than the headcount, say about 1,000 effective out of 1,500. So the month-over-month change has an SE around 2 points, and a 4-point jump is about 2 SEs: suggestive, not certain.
**Two, did the sample change?** Look at sample composition and the weights. If this wave over-recruited young or tech-savvy people, and our weighting variables don't fully capture that, awareness rises mechanically. Check the design effect and any extreme weights.
**Three, did the questionnaire change?** Question order, a new aided list, or a new vendor can shift levels.
**Four, is it the campaign?** A single tracker jump isn't causal. If the campaign ran only in some regions, compare treated vs. untreated regions over waves, a survey-based DiD, which is exactly the analysis I'd set up next.
If it survives all four, it's worth celebrating, and I'd also check whether **consideration** moved, since awareness alone doesn't pay the bills."

**What scores well:** sampling error with deff and n_eff, composition and weighting checks, instrument changes, the causal vs. descriptive distinction (DiD across waves), and pushing to mid-funnel metrics.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 45 (survey-based DiD) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.5 and the Pew overview, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q5`.
