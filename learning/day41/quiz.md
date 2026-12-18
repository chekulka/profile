# Day 41 quiz: Presenting few-unit results and sensitivity

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** A synthetic control readout shows a large effect, but the pre-period RMSPE is 24 on a baseline of about 233. What should you conclude?

<details><summary>Answer</summary>

The **pre-fit is poor**: synthetic control never tracked the treated unit, so the post-period gap mostly reflects that mismatch, typically a **level gap** when the treated unit lies outside the donors' range. Don't report the effect. Switch to SDiD (or augmented SC) and show the pre-fit alongside any number.
</details>

---

**Q2.** Multiple choice: which evidence best supports a single-region SDiD estimate?
(a) A small p-value from the placebo SE alone, (b) near-zero effects at fake launch dates in the pre-period, (c) a large point estimate, (d) high R².

<details><summary>Answer</summary>

**(b).** **In-time placebos** show that the method doesn't "find" effects when nothing happened, which directly supports the comparison. With one treated unit, the placebo SE is approximate, so it's supporting evidence, not proof.
</details>

---

**Q3.** Why must a single-market readout call its interval "approximate"?

<details><summary>Answer</summary>

With **one treated unit**, there's no large-sample theory: the interval comes from **placebo variation across control units**, which assumes the treated unit behaves like a typical control in noise. It's informative, but it can't carry the weight of a randomized-experiment CI.
</details>

---

**Q4.** Translate into plain English: "Breakdown value M̄ = 0.62 under relative magnitudes."

<details><summary>Answer</summary>

"The result holds unless other forces after the policy were **more than about 60% as large** as the biggest deviations we saw **before** it." Good translations name the **condition** and its **benchmark** (pre-period deviations) without jargon.
</details>

---

**Q5 (calculation).** The SDiD estimate is +12.6 sign-ups/week on a baseline of 233.3. Express it as a % lift, and give the 95% CI in % if the SE is 1.4.

<details><summary>Answer</summary>

12.6 / 233.3 ≈ **+5.4%**. CI: 12.6 ± 1.96 × 1.4 = **+9.9 to +15.3** sign-ups, i.e., **+4.2% to +6.6%** of baseline. Always give both units and %, so leaders can compare across regions and budgets.
</details>

---

**Q6.** True or false: "The placebo p-value was 0.13, but placebo tests are conservative, so the effect is still real."

<details><summary>Answer</summary>

**False, and a red flag.** Explaining away a check you chose is motivated reasoning. Here p = 0.13 for SC correctly signals that its gap isn't distinguishable from the placebo units' gaps (partly because its pre-fit was poor). Report it honestly and use the better-suited method.
</details>

---

**Q7.** Which three charts would you show for a single-region study, and which one for a sensitivity analysis?

<details><summary>Answer</summary>

**Few-unit:**
1. Treated vs. synthetic **trajectory** (pre-period overlap visible).
2. The **gap** over time.
3. **Placebo spaghetti**: the treated gap in bold vs. grey placebo gaps.

**Sensitivity:** **the robust CI vs. M**, with the breakdown point and an M = 1 reference line.

Each chart gets a takeaway title, not a method name.
</details>

---

**Q8.** A national campaign spills into your "untreated" comparison regions through national TV. Which way does that bias your single-region estimate?

<details><summary>Answer</summary>

**Toward zero (an underestimate):** comparison regions get some lift too, shrinking the treated-minus-synthetic gap (Day 40's spillover logic). Say so in the readout. It's a reason the true effect could be *larger*, which matters for budget decisions.
</details>

---

**Q9.** The result is conditional (it holds only if post-period confounding is smaller than pre-period). Should you still make a recommendation?

<details><summary>Answer</summary>

**Yes.** State the decision **with the condition attached**: e.g., "proceed, because the domain evidence makes large post-policy confounding unlikely, but verify with X." Uncertainty is input to a decision. Analysts who never commit lose influence; analysts who hide conditions lose trust.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Our agency says the regional campaign lifted sign-ups 16%. Your analysis says 5%. The CMO asks you to explain the difference in the exec meeting. Go."

<details><summary>Model answer</summary>

"Both of us compared Pacific NW with a blend of other regions. The difference is *how*. Pacific NW was already our strongest region before the campaign, running about 35 sign-ups a week above anywhere else. The agency's method tries to build a look-alike from other regions, but no blend of weaker regions can match our strongest one. So their 'lift' mostly captures a gap that existed before the campaign started: their model was off by about 24 a week even before launch. Our method compares how sign-ups **changed** in Pacific NW against regions that were moving the same way, so the pre-existing gap drops out. We checked it by pretending the campaign started at three earlier dates, and it correctly found no effect each time. So the campaign's real lift is about **5%, roughly 13 sign-ups per 100k adults a week**. That's a good result, just not 16%. For next year's national plan, I'd run it as a geo test with random holdout regions, so we get a clean number before committing the full budget."

**What scores well:** a non-technical explanation of the level gap, citing the pre-fit evidence, the placebo-date check, a confident and fair number with no agency-bashing, and a constructive next step.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 42 (weekend: a geo-experiment case study) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.1–1.5, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q7`.
