# Day 52 (Week 9, Day 2): Bayesian MMM in practice: priors, posteriors, and honest uncertainty

**Time:** about 90 minutes (40 study, 35 homework, 15 quiz)
**Job skill:** **Anthropic Brand Measurement Lead**: "build and maintain MMMs (e.g., Meridian, PyMC-Marketing)". Modern MMMs are **Bayesian**: they combine weak data (about 2–3 years of weekly points, many parameters) with **prior knowledge**, and report **posterior intervals**. Today you learn the mechanics with a model simple enough to see inside.

## 1. Concepts

### 1.1 Why Bayesian for MMM?
An MMM has many parameters (β, decay and half-saturation per channel, plus seasonality and controls) and few data points (52–156 weeks per geo). Ordinary least squares is unstable here, with collinear channels and transforms that trade off. **Priors** add information: ROAS is positive, decay is in [0, 1), past models said TV's effect is about X, a **lift test** measured Y. The output is a **posterior distribution**, not a point estimate.

### 1.2 The mechanics: a conjugate normal model
With β ~ N(m₀, Λ₀⁻¹) and y ~ N(Xβ, σ²I):

  **Posterior precision = X'X/σ² + Λ₀**   **Posterior mean = C·(X'y/σ² + Λ₀·m₀)**, where C = (posterior precision)⁻¹

**The posterior is a precision-weighted average of the data and the prior.** Scarce or collinear data mean the prior weighs more.

### 1.3 What the homework shows (truth: TV β = 120)
| Setting | TV β posterior |
|---|---|
| 156 weeks, weak prior | 108 ± 14 |
| 52 weeks, weak prior | 134 ± **23** (much less informative) |
| 52 weeks, **good** prior N(120, 20) | **126 ± 15** |
| 52 weeks, **wrong** prior N(250, 20) | **201** ❌ (the prior dominates) |
| 156 weeks, the same wrong prior | 153 (data push back, but not all the way) |

**Lessons:**
- Priors are powerful in both directions. **Where the prior comes from matters**: previous models, industry benchmarks, or, best of all, **experiments** (Day 53).
- Always run **prior sensitivity**: refit with different reasonable priors. If conclusions flip, say so.
- Use **prior predictive checks**: simulate data from the priors alone. Do they produce plausible sales?

### 1.4 Learning the transforms
Bayesian MMMs put priors on decay and saturation too and **average over** them. In the homework, comparing marginal likelihoods over a decay grid gives P(0.6) ≈ 0.77 and P(0.4) ≈ 0.23. The data favor the truth but don't nail it, and an honest model carries that uncertainty into ROAS.

### 1.5 Reporting
- The **posterior ROAS interval**: TV median 1.17, 90% interval **0.93–1.42** (truth 1.30). It **spans 1.0**, so the honest statement is "TV probably pays for itself, but we can't rule out that it doesn't".
- **Response curves with bands**, marginal ROAS at current spend, and the budget optimizer's recommendation **with** uncertainty.
- **Model health:** convergence (R-hat ≈ 1, effective sample size), posterior predictive fit, and holdout-period forecast accuracy.

### 1.6 PyMC-Marketing vs. Google Meridian (what to know for interviews)
| | PyMC-Marketing | Meridian |
|---|---|---|
| Stack | Python, PyMC (NUTS sampling) | Python, TensorFlow Probability |
| Strengths | Flexible components (adstock and saturation choices), budget allocator, lift-test calibration | **Geo-level hierarchical** MMM, ROI priors, reach and frequency, built-in **calibration with experiments** |
| Typical use | Custom models, data-science-heavy teams | Standardized geo MMMs, marketer-facing outputs |

Both: Bayesian, adstock + saturation, priors on ROI/β, posterior budget optimization. **diff-diff exports lift results to both** (Day 53).

## 2. Study materials (in this order)
1. 📖 ⭐ **PyMC-Marketing MMM example notebook**: priors, sampling, response curves, ROAS, budget allocation. Read through the model specification and results sections: https://pymc-marketing.readthedocs.io/en/stable/notebooks/mmm/mmm_example.html
2. 📖 ⭐ **Google Meridian, "An introduction to Meridian"** and the docs hub. Read the introduction, then skim the priors guides ("Your next steps" recommends them): https://developers.google.com/meridian/docs/basics/meridian-introduction (hub: https://developers.google.com/meridian ; next steps: https://developers.google.com/meridian/docs/basics/your-next-steps)
3. 📄 **"Bayesian Methods for Media Mix Modeling with Carryover and Shape Effects"** (Google, 2017). Note its finding that **priors strongly affect posteriors when samples are small**, exactly Part 2: https://research.google/pubs/pub46001/
4. 📖 **Juan Orduz's PyMC MMM walkthrough** (code you can run if you install PyMC): https://juanitorduz.github.io/pymc_mmm

**Optional (not checked):** `pip install pymc-marketing` and run the example notebook locally. Sampling takes minutes.

## 3. Homework
```bash
python learning/day52/homework.py
```
There are 4 parts:
1. Data size vs. posterior width.
2. Good vs. wrong priors.
3. The posterior over the adstock decay.
4. A posterior ROAS interval.

Answer Q-A and Q-B in `learning/day52/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can explain why MMMs are Bayesian and what priors add.
- [ ] I can write the conjugate posterior and explain "precision-weighted average".
- [ ] I can show how a wrong prior biases scarce-data results, and how to run prior sensitivity.
- [ ] I can read and report a posterior ROAS interval, including when it spans 1.0.
- [ ] I can compare PyMC-Marketing and Meridian in two sentences each.
