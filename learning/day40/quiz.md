# Day 40 quiz: Triple differences, continuous treatment, spillovers

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1 (calculation).** DiD among eligible accounts (A vs. B) = 4.5, and DiD among ineligible accounts = 2.4. What is the DDD estimate, and what does 2.4 represent?

<details><summary>Answer</summary>

DDD = 4.5 − 2.4 = **2.1**. The ineligible DiD (2.4) is an estimate of the **A-specific shock**, which affects everyone in A whether eligible or not. DDD subtracts that bias from the eligible DiD.
</details>

---

**Q2.** Multiple choice: what identifying assumption does DDD need (Olden & Møen, 2022)?
(a) Parallel trends among eligible units AND among ineligible units, (b) parallel trends in the eligible-minus-ineligible gap between A and B, i.e., the same bias in both DiDs, (c) no shock in A, (d) random assignment of eligibility.

<details><summary>Answer</summary>

**(b).** DDD only needs the **bias to be equal** in the two DiDs. Each DiD can be biased on its own, as long as the A-specific shock hits eligible and ineligible accounts equally. That's **one** parallel-trends assumption, not two.
</details>

---

**Q3.** When would DDD fail even though both groups are in state A?

<details><summary>Answer</summary>

When the A-specific shock hits **eligible and ineligible accounts differently**. For example, a regional recession hurts small (ineligible) businesses more than enterprises (eligible). Then the ineligible DiD no longer measures the eligible group's bias, and DDD is biased. Check pre-period triple-difference trends.
</details>

---

**Q4.** Define ATT(d) and ACRT for a continuous treatment.

<details><summary>Answer</summary>

**ATT(d)** = the average effect of receiving dose d among units that received dose d: the **dose-response curve**. **ACRT(d)** = ∂ATT(d)/∂d, the average causal response, i.e., the **marginal** effect of a little more dose. The overall ACRT averages it across doses. Homework: ACRT 2.03 (true slope 2).
</details>

---

**Q5.** True or false: under standard parallel trends, the slope of the estimated dose-response curve tells you the causal effect of moving a unit from dose 1 to dose 3.

<details><summary>Answer</summary>

**False.** Standard parallel trends identifies each **ATT(d) for the units that chose d**. Comparing across doses mixes in **selection**: units that chose high doses may respond differently. Reading the slope causally needs **strong parallel trends** (roughly, no selection on treatment effects across doses), as Callaway, Goodman-Bacon & Sant'Anna emphasize.
</details>

---

**Q6.** Why is "Y ~ dose + unit FE + time FE" (TWFE with a continuous dose) risky?

<details><summary>Answer</summary>

Its coefficient is a **weighted average of causal responses with non-intuitive weights**, sometimes negative. It also mixes level effects (ATT) with marginal effects (ACRT), so it doesn't cleanly answer "what's the effect of dose d" or "what's the effect of a bit more". Use estimators that target ATT(d) and ACRT directly, like `ContinuousDiD`.
</details>

---

**Q7 (calculation).** The direct effect is 2.0. 20% of your control units are near treated units and receive a +1.0 spillover. What does naive DiD estimate, approximately?

<details><summary>Answer</summary>

Bias ≈ −(share exposed) × (spillover) = −0.20 × 1.0 = −0.2, so naive DiD ≈ **1.8**. Contaminated controls rise too, which shrinks the treated-minus-control gap. Homework: share 0.157, so predicted 1.843 vs. actual naive 1.834.
</details>

---

**Q8.** How does the ring estimator (Butts, 2021) fix spillover bias, and what extra result does it give?

<details><summary>Answer</summary>

It assigns each control to **distance rings** around treated units, estimates the direct effect against **far-away controls** only (assumed unaffected), and estimates a **separate spillover effect per ring**. Bonus: the spillover itself is a finding. Homework: +0.99 in the inner ring, 0.00 in the outer ring, which also validates the far-away assumption.
</details>

---

**Q9.** In a randomized experiment on a social product, how would you **prevent** interference rather than model it?

<details><summary>Answer</summary>

**Randomize at a level that contains the interference**: cluster randomization (communities or servers, ego-network or graph clusters) or geo randomization. Then most interactions happen within the same arm. Measure the remaining spillover with designs like varying treatment saturation across clusters. This trades statistical power for unbiasedness (Day 10).
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "We cut prices in some cities, by different amounts, and only for new customers. Our analyst ran a regression of revenue on price-cut size with city and week fixed effects. What concerns would you raise, and what would you do?"

<details><summary>Model answer</summary>

"Three concerns, one per complication.
**First, the dose:** the price cut varies by city, and TWFE with a continuous treatment gives a weighted average of marginal effects with odd, possibly negative weights. I'd estimate the **dose-response directly**, ATT at each cut size and the average marginal response, and be clear that comparing cut sizes causally needs a stronger assumption, since cities that chose bigger cuts may differ.
**Second, eligibility:** only new customers got the cut. I'd use **existing customers in the same cities** as a within-city control, a triple difference. That removes city-specific shocks like a local event, as long as those shocks hit new and existing customers similarly, which I'd check in pre-periods.
**Third, spillovers:** customers may cross from nearby non-cut cities, or competitors may respond regionally, which contaminates the controls. I'd define exposure rings by distance or shared market and estimate the direct effect against far-away cities, **reporting the spillover**, which here is cannibalization, a business result in itself.
Then a robustness table, and for the next pricing test, randomize cities in clusters to limit spillovers."

**What scores well:** naming all three issues, the correct fix for each (ATT(d)/ACRT with the strong-parallel-trends caveat, DDD with its one assumption, rings with far-away controls), and a design recommendation.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 41 (Friday: communicating sensitivity and few-unit results) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1–3 and the intro of each paper, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q5`.
