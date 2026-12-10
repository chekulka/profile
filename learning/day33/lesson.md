# Day 33 (Week 6, Day 4): Imputation, two-stage and stacked DiD: comparing estimators

**Time:** about 90 minutes (35 study, 40 homework, 15 quiz)
**Job skill:** "causal inference … quasi-experimental methods" (OpenAI, Discord). Interviewers ask: *"CS, Sun-Abraham, imputation, stacked: which would you use, and why do they disagree?"* Today you'll be able to answer.

## 1. Concepts

### 1.1 Imputation DiD (Borusyak, Jaravel & Spiess, 2024)
Think of it as "fit the counterfactual, then subtract":
1. **Fit a TWFE model on untreated observations only** (never-treated units plus not-yet-treated periods): **Yᵢₜ(0) = αᵢ + λₜ + εᵢₜ**.
2. **Impute Ŷᵢₜ(0) = α̂ᵢ + λ̂ₜ for every treated observation**, then compute **τ̂ᵢₜ = Yᵢₜ − Ŷᵢₜ(0)**.
3. **Aggregate** the τ̂ᵢₜ any way you like: an overall average, by event time (an event study) or by cohort.

Why it's robust: treated observations never enter the estimation of α and λ, so there are no forbidden comparisons and no negative weights.
Why it's efficient: under homoskedastic, uncorrelated errors it's the **most efficient** linear unbiased estimator. It uses *all* pre-periods to learn αᵢ, whereas CS (with its default base period) uses a single pre-period per comparison.
Homework (300 units, 10 periods, cohort 3 gets an extra +4):

| Estimator | ATT |
|---|---|
| Truth | 6.20 |
| TWFE | 4.29 (biased) |
| Imputation | 6.16 |
| CS | 6.23 |

Across 40 simulated datasets, the estimation error had SD **0.037 for imputation vs. 0.056 for CS**.

### 1.2 Two-stage DiD (Gardner, 2022)
This is the same idea written as two regressions:
1. Regress Y on unit and period FE using untreated observations.
2. Regress the residualized outcome (Y − α̂ᵢ − λ̂ₜ) on the treatment indicators, using all observations.

**The point estimates are identical to imputation** (6.165 vs. 6.165 in the homework). The difference is **inference**. Gardner uses a GMM sandwich that accounts for first-stage estimation error, while diff-diff's `ImputationDiD` uses BJS's conservative variance. In the homework the SEs differ several-fold (0.035 vs. 0.198) **for the same point estimate**. Lesson: always say *which variance estimator* you used, and don't compare SEs across estimators as if they were the same thing.

### 1.3 Stacked DiD (Cengiz et al. 2019; Wing, Freedman & Hollingsworth 2024)
1. For each adoption cohort g, build a **sub-experiment**: cohort g plus clean controls (never-treated or not-yet-treated through the window), keeping only event times in **[−κ_pre, κ_post]**.
2. **Stack** the sub-experiments and run one event-study regression with sub-experiment × unit and sub-experiment × time fixed effects.
3. Apply **corrective weights**. Wing et al. show the unweighted stack gives treatment and control trends different implicit weights, so it misses the target.

The target is the **trimmed aggregate ATT**: only the cohorts observable for the full window, only event times in the window. Cohorts that can't fill the window are **dropped**.
Homework with κ = (2, 3): cohort 7 can't be observed through e = 3 in a 10-period panel, so only cohorts 3 and 5 remain. Stacked ATT is **5.72**, against its *own* truth of **5.67**, not 6.20. It isn't wrong; it answers a different question.

### 1.4 Why do robust estimators disagree? A checklist
| Source | Example |
|---|---|
| **Different estimand** | Stacked trims cohorts and event times; CS "simple" weights by group size; imputation averages every treated observation |
| **Different control group** | never-treated vs. not-yet-treated |
| **Different base period / pre-period use** | CS uses one base period; imputation uses all untreated periods |
| **Different assumptions** | Imputation needs parallel trends in *all* periods (stronger), CS only from the base period onward; anticipation settings |
| **Different variance estimators** | conservative vs. sandwich vs. bootstrap |

**How to reconcile them in an interview:** "First, I'd align the estimands: the same cohorts, event-time window and weights. Then the control group. Any remaining gap is about assumptions, and I'd report a robustness table."

### 1.5 Which one when?
- **CS:** you need covariates with doubly robust estimation, a flexible control group, or a solid default.
- **Imputation / two-stage:** you want the efficiency gain and a quick event study, and you're comfortable assuming parallel trends hold across all periods. Use two-stage when you want sandwich SEs.
- **Stacked:** the stakeholder thinks in "one clean experiment per launch wave", you want a fixed balanced window, or you want a regression framework you can easily extend.
- **SA:** you need a regression-based event study for a team used to TWFE-style plots.

## 2. Study materials (in this order)
1. 📄 ⭐ **Borusyak, Jaravel & Spiess (2024), "Revisiting Event Study Designs: Robust and Efficient Estimation"** (Review of Economic Studies). Read §1 (intro) and §4 (the imputation estimator, Theorem 2 on efficiency): https://arxiv.org/abs/2108.12419
2. 📖 **Teaching slides on BJS** (a compact walkthrough of the imputation steps): https://francescoruggieri.github.io/files/DiDES05_BorusyakJaravelSpiess.pdf
3. 📄 **Gardner et al., "Two-stage differences in differences"**. Read §1–3: https://arxiv.org/abs/2207.05943. For a gentler version, see the R `did2s` vignette (Butts & Gardner, R Journal): https://journal.r-project.org/articles/RJ-2022-048/RJ-2022-048.pdf
4. 📄 **Wing, Freedman & Hollingsworth (2024), "Stacked Difference-in-Differences"** (NBER w32054). Read the intro and the "trimmed aggregate ATT" section: https://www.nber.org/papers/w32054 (free PDF: https://coadywing.github.io/stacked_did.pdf)
5. 📖 **diff-diff docs**: two-stage (explains the variance difference from imputation): https://diff-diff.readthedocs.io/en/stable/api/two_stage.html; stacked: https://diff-diff.readthedocs.io/en/stable/api/stacked_did.html

🎥 I couldn't find a verified recording of a BJS talk, so the slides (item 2) take its place.

## 3. Homework
```bash
python learning/day33/homework.py
```
There are 4 parts:
1. Imputation vs. two-stage vs. TWFE.
2. **Imputation by hand** in 4 lines of statsmodels, matching diff-diff to 6 decimals.
3. Stacked DiD and its trimmed estimand.
4. A mini Monte Carlo comparing the efficiency of imputation and CS.

Answer Q-A and Q-B in `learning/day33/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can state the 3 steps of the imputation estimator and why it avoids forbidden comparisons.
- [ ] I can explain why two-stage and imputation give the same point estimate but different SEs.
- [ ] I can define the stacked "trimmed aggregate ATT" and say which cohorts get dropped.
- [ ] I can list 5 reasons robust estimators disagree and how to reconcile them.
- [ ] I know imputation's extra assumption (parallel trends in all pre-periods) and when CS is the safer choice.
