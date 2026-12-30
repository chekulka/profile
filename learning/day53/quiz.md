# Day 53 quiz: Calibrating MMM with lift tests

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Why calibrate an MMM with lift tests, in one sentence?

<details><summary>Answer</summary>

MMM estimates are observational, so demand-driven spend can confound them, and they're weakly identified. A randomized lift test gives a **causal** ROI for a channel, and calibration constrains the MMM to agree, reducing bias and narrowing uncertainty.
</details>

---

**Q2 (calculation).** A geo test measured $150,000 incremental revenue on $100,000 spend, with SE $20,000. What are the ROI mean and SD for a Meridian `roi_m` prior?

<details><summary>Answer</summary>

ROI = 150,000 / 100,000 = **1.5**, and SD = 20,000 / 100,000 = **0.2**. diff-diff maps these to a LogNormal(μ, σ) whose mean and SD equal 1.5 and 0.2.
</details>

---

**Q3 (calculation).** Two TV tests: ROI 1.6 on $60k spend and ROI 1.0 on $20k spend. What's the spend-weighted pooled ROI?

<details><summary>Answer</summary>

(60 × 1.6 + 20 × 1.0) / 80 = (96 + 20) / 80 = **1.45**. The larger test gets more weight.
</details>

---

**Q4.** What do PyMC-Marketing lift-test rows (x, delta_x, delta_y, sigma) constrain in the model?

<details><summary>Answer</summary>

The **saturation curve** between spend x and x + Δx: the model's predicted saturation(x + Δx) − saturation(x), times the channel coefficient, must match the observed Δy within σ. That anchors the curve's **slope where you tested**, which directly informs marginal ROI.
</details>

---

**Q5.** Multiple choice: a go-dark holdout (spend cut to zero in test markets) informs which Meridian parameter?
(a) `mroi_m` (marginal ROI), (b) `roi_m` (ROI vs. zero spend), (c) the adstock decay, (d) the intercept.

<details><summary>Answer</summary>

**(b).** A holdout compares current spend with **zero**, which is the average ROI estimand. A small spend **increase** test measures **marginal** ROI (`mroi_m`). Mapping a test to the wrong parameter is a common calibration error.
</details>

---

**Q6.** In the homework, calibration moved the TV ROAS interval from 0.93–1.41 to 1.08–1.39. What changed for the business decision?

<details><summary>Answer</summary>

The uncalibrated interval **spanned 1.0** ("might not pay"). The calibrated one is **entirely above 1.0**: TV likely pays for itself on average. Budget changes still need **marginal** ROI from the calibrated response curve.
</details>

---

**Q7.** True or false: if the MMM says TV ROAS is 3.2 and a lift test says 1.28 ± 0.12, calibrating will fix the MMM.

<details><summary>Answer</summary>

**False.** A conflict of more than 15 SEs means the MMM is **misspecified**, e.g., missing seasonality or demand drivers (Part 5). Calibration only partly pulls it back. Treat the conflict as a **diagnostic**: check controls, collinearity, the transforms, and the estimand match (window, population, ROI vs. marginal ROI).
</details>

---

**Q8.** Name two reasons to **widen** an experiment-based prior before using it.

<details><summary>Answer</summary>

Any two of these:
- The experiment's **population or markets** differ from the MMM's scope.
- **Different season, creative or spend level.**
- **A short window** that misses long carryover.
- **Multiple experiments sharing controls**, so they aren't independent.
- **The experiment is old**, and the channel has changed.
</details>

---

**Q9.** Describe the test-and-learn loop between MMM and experiments.

<details><summary>Answer</summary>

Fit the MMM → find **high-spend channels with wide ROI intervals** → run **lift tests** on them → **calibrate** the MMM → re-optimize the budget on calibrated **marginal** ROIs → repeat on a regular cadence. Each cycle narrows uncertainty where it matters most for money.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Our MMM says podcasts are our best channel, but a geo test last quarter showed podcasts barely moved sign-ups. What do you do?"

<details><summary>Model answer</summary>

"That disagreement is valuable, so I'd investigate rather than pick a winner.
**First, check whether they measure the same thing.** The geo test measured podcasts in specific markets over six weeks, maybe at a different spend level. The MMM's number may be average ROI over two years, including long carryover the short test missed. Was the test a holdout, which measures average ROI, or a spend increase, which measures marginal? Is the MMM's podcast effect coming from weeks where podcast spend coincided with launches or seasonal peaks?
**Second, check the test's precision.** If its interval is wide, it may not contradict the MMM. If it's tight and far from the MMM, I trust the experiment's causal answer for that context.
**Third, if the MMM is clearly off, that points to misspecification.** Missing demand controls, or podcast spend collinear with another channel. I'd fix those, then **calibrate**, adding the test as an ROI prior or a lift-test likelihood term, widened if the contexts differ.
Then re-run budget optimization on the calibrated marginal returns, and plan a second podcast test with a longer window to resolve the carryover question."

**What scores well:** checking the estimand and window alignment, test precision, treating a large conflict as a misspecification diagnostic, calibration mechanics (prior or likelihood, widening), and a follow-up experiment.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 54 (multi-touch attribution and triangulation) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.5 and the Meridian calibration guide, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q5`.
