# Day 52 quiz: Bayesian MMM in practice

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Why are modern MMMs usually Bayesian?

<details><summary>Answer</summary>

Many parameters (β, decay and saturation per channel, controls) with few data points (52–156 weeks) and collinear channels make least squares unstable. **Priors** add information: positivity, plausible ranges, past models and lift tests. **Posteriors** carry honest uncertainty into ROAS and budget recommendations.
</details>

---

**Q2 (calculation).** One parameter: prior N(100, 20²). The data alone give an estimate of 160 with SE 20. With normal-normal updating, what is the posterior mean?

<details><summary>Answer</summary>

The precisions are equal (1/20² each), so the posterior mean is the simple average (100 + 160)/2 = **130**, and the posterior SD is 20/√2 ≈ **14.1**. It's a precision-weighted average: equal precision gives equal weight.
</details>

---

**Q3 (calculation).** Same data (160, SE 20), but the prior is N(100, 10²). What's the posterior mean now?

<details><summary>Answer</summary>

Prior precision 1/100 = 0.01, data precision 1/400 = 0.0025. The weights are 0.8 (prior) and 0.2 (data). Mean = 0.8 × 100 + 0.2 × 160 = **112**. A tighter prior pulls harder.
</details>

---

**Q4.** In the homework, a wrong prior N(250, 20) moved the 52-week TV estimate to 201 (truth 120). What two practices protect against this?

<details><summary>Answer</summary>

(1) **Source priors from evidence**: lift tests, validated past models, benchmarks, not vendor optimism. (2) **Prior sensitivity analysis**: refit with alternative reasonable priors and report whether conclusions change. Also: prior predictive checks, and more data (156 weeks pulled the wrong prior back to 153).
</details>

---

**Q5.** Multiple choice: the posterior over TV decay was P(0.6) = 0.77 and P(0.4) = 0.23. What should the model do?
(a) Fix decay at 0.6 and ignore the rest, (b) average over decay values, propagating that uncertainty into ROAS, (c) use 0.5, (d) drop TV.

<details><summary>Answer</summary>

**(b).** Bayesian MMMs place priors on the transform parameters and integrate over them, so ROAS intervals reflect uncertainty in carryover, not just in β. Fixing the transform understates uncertainty.
</details>

---

**Q6.** The TV ROAS 90% posterior interval is 0.93–1.42. How do you report it?

<details><summary>Answer</summary>

"TV most likely returns about $1.17 per $1, and we're 90% confident it's between $0.93 and $1.42. So it probably pays for itself on average, but we **can't rule out** that it doesn't." Then recommend an experiment (a TV geo test) to narrow it, and look at **marginal** ROAS before changing budget.
</details>

---

**Q7.** True or false: if an MMM's chains converged (R-hat ≈ 1), its ROAS estimates are causally correct.

<details><summary>Answer</summary>

**False.** Convergence means the sampler explored the **posterior of this model** correctly. The model can still be **confounded** (Day 51) or misspecified. Causal validity needs good controls, sensible priors and **calibration against experiments**.
</details>

---

**Q8.** Name three model-health checks for a Bayesian MMM.

<details><summary>Answer</summary>

Any three of these:
- **Convergence diagnostics** (R-hat, effective sample size, divergences).
- **Posterior predictive checks** (does simulated sales data look like reality?).
- **Holdout or out-of-sample forecast accuracy.**
- **Prior predictive checks.**
- **Prior sensitivity.**
- **Agreement with lift tests.**
</details>

---

**Q9.** Compare PyMC-Marketing and Google Meridian in one line each.

<details><summary>Answer</summary>

**PyMC-Marketing:** a flexible Python/PyMC Bayesian MMM toolkit with configurable adstock and saturation, budget allocation and lift-test calibration, suited to custom data-science models. **Meridian:** Google's open-source Bayesian MMM on TensorFlow Probability, with **geo-level hierarchical** modeling, ROI priors, reach and frequency, and built-in experiment calibration.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "We have 2 years of weekly data and 8 channels. How would you build our MMM?"

<details><summary>Model answer</summary>

"With about 100 weeks and 8 channels, the data alone can't separate every channel's carryover, saturation and effect, so I'd build a **Bayesian** MMM, in Meridian or PyMC-Marketing. If we have regional data, I'd use a **geo-level** model, which multiplies the data points and the spend variation.
**Priors:** positive effects, decay ranges by channel type (brand and TV slower, search faster), and most importantly **ROI priors from our lift tests** where we have them. Channels without tests get weaker, benchmark-based priors.
**Controls:** seasonality, promotions, pricing and macro factors, because spend is planned around demand, and leaving demand drivers out inflates media effects.
**Validation:** convergence diagnostics, posterior predictive checks, a holdout period for forecast accuracy, prior sensitivity, and agreement with experiments.
**Output:** ROAS and **marginal** ROAS per channel with intervals, response curves, and a budget scenario. I'd be explicit about which channels are well identified and which aren't, and I'd propose lift tests for the uncertain, high-spend channels to feed the next model refresh."

**What scores well:** recognizing the data scarcity, Bayesian plus geo-level, evidence-based priors (lift tests), demand controls, a validation suite, marginal-ROAS outputs with uncertainty, and a test-and-learn loop.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 53 (calibrating MMM with lift tests) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.5 and the PyMC-Marketing example, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q3`.
