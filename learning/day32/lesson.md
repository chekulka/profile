# Day 32 (Week 6, Day 3): Sun & Abraham: event studies without contamination

**Time:** about 85 minutes (35 study, 35 homework, 15 quiz)
**Job skill:** "causal inference … heterogeneous effects" (OpenAI, Discord). Event-study plots are the main visual in every quasi-experiment readout, so you need to know when they lie.

## 1. Concepts

### 1.1 The naive dynamic TWFE event study
The standard event-study regression adds relative-time dummies (leads and lags) to TWFE:

  **yᵢₜ = αᵢ + λₜ + Σ_{e ≠ −1} μₑ · 1[t − Gᵢ = e] + εᵢₜ**

and plots the μ̂ₑ: pre-period values (e < 0) are read as pre-trends and post values as the effect path.

### 1.2 The problem (Sun & Abraham, 2021)
With staggered adoption **and effects that differ across cohorts**, each μ̂ₑ is **contaminated by effects from other relative periods**; its implicit weights mix in other leads and lags. Consequences:
- **Fake pre-trends**: non-zero pre-period coefficients even when true pre-trends are exactly zero. Homework: naive **e = −5: 1.30**, Sun-Abraham: −0.07, truth: 0.
- **Distorted post-period paths**: naive **e = 5: 10.1**, Sun-Abraham 11.2, truth 11.0.

So you might wrongly **reject a valid design** (fake pre-trends) or misread the dynamics.

### 1.3 The interaction-weighted (IW) estimator
1. Estimate **cohort × relative-time** effects separately (saturating the regression), using never-treated units, or the last-treated cohort, as controls.
2. Average across cohorts at each relative time e, **weighted by each cohort's share** of units observed at e.

Each event-time estimate then only uses that event time's own information, so there's no contamination. In diff-diff: `dd.SunAbraham().fit(data, outcome, unit, time, first_treat)`, with `results.event_study_effects`, `cohort_effects` and `att`.

### 1.4 CS vs. SA, in one line
Both are heterogeneity-robust and here give the **same overall ATT (5.90 vs. 5.90; truth 5.86)**. CS builds from ATT(g, t) 2x2s, with flexible controls and covariates (doubly robust). SA is a regression-based event study (interaction-weighted). Running **both as a robustness check** is diff-diff's step 8.

## 2. Study materials (in this order)
1. 📄 ⭐ **Sun & Abraham (2021), "Estimating Dynamic Treatment Effects in Event Studies with Heterogeneous Treatment Effects"** (J. Econometrics). Read §1–2 and the IW estimator section: https://arxiv.org/abs/1804.05785
2. 📖 **Teaching slides on Sun & Abraham** (a clear walkthrough of the contamination result): https://francescoruggieri.github.io/files/DiDES03_SunAbraham.pdf
3. 📖 **The Effect, ch. 17 "Event Studies"**: https://theeffectbook.net/ch-EventStudies.html
4. 📖 **diff-diff staggered API** (`SunAbraham`, `plot_event_study`): https://diff-diff.readthedocs.io/en/stable/api/staggered.html

## 3. Homework
```bash
python learning/day32/homework.py
```
3 parts: fit Sun-Abraham, compare pre-periods (fake vs. real pre-trends), compare post-periods, and cross-check with CS. Answer Q-A in `learning/day32/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can write the naive dynamic TWFE regression and explain contamination.
- [ ] I can explain how fake pre-trends arise from cohort heterogeneity alone.
- [ ] I can describe the interaction-weighted estimator in two steps.
- [ ] I can run `SunAbraham` and compare it with CS as a robustness check.
