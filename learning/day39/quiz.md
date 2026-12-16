# Day 39 quiz: Synthetic difference-in-differences

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** In the weighted two-way regression framework, how does SDiD differ from synthetic control?

<details><summary>Answer</summary>

SDiD (1) **keeps unit fixed effects**, so the treated unit and its synthetic twin only need parallel **trends**, not equal levels; (2) adds **time weights λ** that emphasize the most informative pre-periods; and (3) **regularizes** the unit weights (a ridge penalty), which spreads them across more donors. SC has no unit FE, so levels must match, and it uses no time weights.
</details>

---

**Q2.** Multiple choice: in SDiD, what do the time weights λ do?
(a) Downweight post-periods with noisy outcomes, (b) choose the pre-periods whose control outcomes best predict the controls' post-period average, (c) give equal weight to all pre-periods, (d) choose donors.

<details><summary>Answer</summary>

**(b).** λ is chosen so that a weighted average of the controls' pre-period outcomes (plus an intercept) matches their post-period average. It usually concentrates on the **last few pre-periods**: in the homework, 1987–88 got 0.77 of the weight. (d) is what the unit weights ω do.
</details>

---

**Q3 (calculation).** Weighted cells: treated post average 70, treated λ-weighted pre average 95, controls' ω-weighted post average 80, and ω-and-λ-weighted pre average 83. What is τ̂_SDiD?

<details><summary>Answer</summary>

τ̂ = (70 − 95) − (80 − 83) = −25 − (−3) = **−22**. SDiD is literally a DiD computed on ω- and λ-weighted cells; Part 2 reproduced diff-diff's estimate to 6 decimals this way.
</details>

---

**Q4.** In Part 3, California was shifted +60 packs above every state. Why did SC fail (+23.6) while SDiD held (−22.05)?

<details><summary>Answer</summary>

SC must match **levels** with convex weights. No non-negative combination summing to 1 can reach a unit above all donors, so the pre-fit is terrible (RMSPE 49.5) and the post gap is meaningless. SDiD's **unit fixed effect absorbs the constant level gap** (reported as +59.0) and matches only trends, so the estimate is unchanged.
</details>

---

**Q5.** True or false: you can pass a unit × time "treated" indicator (0 before, 1 after) for California to diff-diff's `SyntheticDiD`.

<details><summary>Answer</summary>

**False.** `SyntheticDiD` needs **block treatment**: a unit-level indicator (ever treated) that's constant over time, with timing given by `post_periods`. A varying indicator raises an error. For staggered adoption, use CS or imputation instead.
</details>

---

**Q6.** Which variance method fits a design with one or a few treated units, and why not the bootstrap?

<details><summary>Answer</summary>

**Placebo variance** (`variance_method="placebo"`, the default): reassign treatment to control units and use the spread of placebo estimates. A unit-level **bootstrap** resamples treated units, which is meaningless with one or two of them. Still describe the SE as approximate with one treated unit, and back it up with in-time placebos.
</details>

---

**Q7 (calculation).** Unit weights: 4 donors each at 0.25 and the rest at zero. What is the effective number of donors 1/Σωᵢ²?

<details><summary>Answer</summary>

Σω² = 4 × 0.0625 = 0.25, so the effective number = **4**. In the homework, SDiD's regularized weights gave about **26 effective donors out of 38**, while Day 38's SC concentrated on a handful. More spread means lower variance and less reliance on any single donor.
</details>

---

**Q8.** Why does DiD (−24.9) not suffer from the +60 level shift, yet still miss the truth (−21.3)?

<details><summary>Answer</summary>

DiD's unit fixed effects make it **level-invariant**, like SDiD. But it compares California's trend with the **unweighted average** donor's trend, and those trends differ because California loads on different latent factors. SDiD's unit weights pick donors whose **trends** match, removing that bias.
</details>

---

**Q9.** Name three diagnostics you'd report with an SDiD estimate.

<details><summary>Answer</summary>

Any three of these:
- pre-treatment trend fit, and the level gap absorbed by the unit FE;
- unit-weight concentration (effective donors);
- time-weight distribution (not all weight on one odd year);
- **in-time placebo** (a fake earlier treatment date shows no effect);
- **leave-one-out** over top donors;
- the placebo-based SE and p-value.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "We launched a pricing change in our 3 largest markets only. Which method would you use to measure the effect, and why not plain synthetic control?"

<details><summary>Model answer</summary>

"With only three treated markets I can't rely on large-sample DiD. And because these are our **largest** markets, they likely sit outside the range of the other markets in levels, so plain synthetic control would struggle: no convex combination of smaller markets can reproduce their level, and the pre-fit would be poor. I'd use **synthetic difference-in-differences**. It keeps unit fixed effects, so it only needs the weighted control markets to match the treated markets' **trends**, not levels. It also chooses time weights that focus on the most relevant pre-launch weeks, and it regularizes the weights so we don't lean on one or two markets. For inference I'd use **placebo variance**, reassigning the launch to control markets, and I'd add an in-time placebo with a fake launch date and leave-one-out checks on the top donor markets. I'd report the pre-period fit and effective number of donors so reviewers can judge the comparison. And for the next launch, I'd push for a **designed geo experiment** with randomized market assignment."

**What scores well:** spotting the convex-hull problem for the largest markets, SDiD's trend-only matching and time weights, the right variance method for few treated units, diagnostics, and proposing a designed experiment next time.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 40 (triple differences, continuous treatment, spillovers) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.1–1.3 and Arkhangelsky et al. §1–2, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q7`.
