# Day 51 quiz: Media mix modeling foundations

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1 (calculation).** Geometric adstock with λ = 0.6, and spend of 50, 0, 0 over three weeks. What is the adstocked series?

<details><summary>Answer</summary>

a₁ = 50; a₂ = 0 + 0.6 × 50 = 30; a₃ = 0 + 0.6 × 30 = **18**. The series is **50, 30, 18**: the ad keeps working, decaying by 40% each week.
</details>

---

**Q2 (calculation).** With λ = 0.6, what is the total long-run impact of a one-week burst, relative to its first-week impact?

<details><summary>Answer</summary>

1 / (1 − 0.6) = **2.5×**. Ignoring carryover would undervalue TV or brand channels, whose effects linger for weeks.
</details>

---

**Q3 (calculation).** Hill saturation with K = 100 and s = 1. What are Sat(100), Sat(300) and Sat(25)?

<details><summary>Answer</summary>

Sat(100) = 100/200 = **0.5**; Sat(300) = 300/400 = **0.75**; Sat(25) = 25/125 = **0.2**. Tripling spend from 100 to 300 raises the response by only 50% (0.5 → 0.75): diminishing returns.
</details>

---

**Q4.** Average ROAS is 1.30 and marginal ROAS is 0.55. Should you increase spend in this channel?

<details><summary>Answer</summary>

**No**, at least not on these numbers. The **next** dollar returns only $0.55, a loss. Average ROAS includes the early, highly productive dollars. Allocate budget where **marginal** ROAS is highest, and stop increasing a channel when its marginal ROAS falls below 1 (or below the other channels' marginal returns).
</details>

---

**Q5.** Why did omitting seasonality inflate the TV coefficient from about 120 to 397?

<details><summary>Answer</summary>

TV spend was **planned for high-demand weeks** (correlation 0.58 with seasonality). Without seasonality in the model, TV absorbs the seasonal sales lift, so the model credits TV with sales that would have happened anyway. That's **omitted-variable bias / confounding**.
</details>

---

**Q6.** Multiple choice: the most reliable way to remove confounding from a channel's MMM estimate is:
(a) adding more lags, (b) a randomized geo lift test used to calibrate the MMM, (c) a longer time series, (d) a smaller ridge penalty.

<details><summary>Answer</summary>

**(b).** Randomization breaks the link between spend and demand. A lift test gives a causal estimate for that channel, and the MMM is then **calibrated** to agree, via priors or likelihood terms (Day 53). Longer series and lags don't remove confounding.
</details>

---

**Q7.** True or false: if an MMM fits historical sales with R² = 0.95, its channel ROAS estimates are reliable.

<details><summary>Answer</summary>

**False.** A high fit says the model **predicts** sales, not that it **attributes** them correctly. Collinear channels and confounded spend can fit well with wrong coefficients. Validate with holdout forecasting, lift-test calibration and sensible priors.
</details>

---

**Q8.** In Part 3, why must adstock decay (and saturation) be estimated rather than assumed, and what makes this hard?

<details><summary>Answer</summary>

The transforms change the regressor, so a wrong decay misattributes timing and biases β. It's hard because **decay, half-saturation and β trade off**: several combinations fit nearly equally well (the AIC differences were small), especially with about 150 weekly points. Bayesian priors from past models or lift tests help (Day 52).
</details>

---

**Q9.** Give two practical ways to make future MMMs more identifiable.

<details><summary>Answer</summary>

Any two of these:
- **Deliberately vary spend** (flighting tests, staggered or geo-varied bursts) so spend isn't locked to demand.
- **Run lift tests** for calibration.
- **Use geo-level MMM** (more data points, more variation).
- **Avoid perfectly co-flighted channels.**
- **Collect demand controls** (price, promotions, competitor activity, macro indicators).
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Our MMM vendor says TV has a ROAS of 3. Should we believe it and move budget to TV?"

<details><summary>Model answer</summary>

"I'd ask four questions before moving money.
**One, is 3 average or marginal?** Budget decisions need the marginal ROAS at our current spend. A channel can average 3 and still be saturated, so the next dollar returns far less.
**Two, how is confounding handled?** We usually buy TV around launches and holidays, when demand is high anyway. If the model doesn't control well for seasonality, promotions and other demand drivers, TV gets credit for sales that would have happened regardless. In simulations, leaving out seasonality can triple a TV coefficient.
**Three, what's the uncertainty?** I want an interval, and to know how sensitive the result is to the assumed carryover and saturation.
**Four, has it been calibrated against experiments?** The strongest check is a geo lift test on TV. If the experiment's incremental return agrees with the MMM, I'd trust it more, and the model should be calibrated to it either way.
If those hold up, I'd move budget gradually, toward where **marginal** returns are highest, and keep a holdout to measure the result."

**What scores well:** average vs. marginal, confounding from demand-driven spend, uncertainty and transform sensitivity, lift-test calibration, and a cautious, measured budget change.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 52 (Bayesian MMM in practice) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.4 and Chan & Perry, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q8`.
