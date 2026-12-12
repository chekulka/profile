# Day 35 (Weekend project, Week 6): One real rollout, five estimators, one reconciled answer

**Time:** about 2 hours. If Days 1–34 are still open, do **Day 1 first**, then come back.
**Job skill:** the exact interview case for causal-inference roles: *"Here's a staggered policy rollout. Estimate the effect, show it's robust, and explain why your methods disagree."* This is your fifth portfolio piece.

## The study: minimum wage and teen employment (`mpdta`)
This is Callaway & Sant'Anna's own example dataset, built into diff-diff (`dd.load_mpdta()`, no download needed).
- **Units:** 500 US counties, observed 2003–2007.
- **Treatment:** the state raised its minimum wage. **Waves:** 2004 (20 counties), 2006 (40), 2007 (131); 309 counties never treated in the window.
- **Outcome:** `lemp`, log teen employment. A coefficient of −0.04 ≈ **−4%**.

## What you'll find (I ran a completed copy)
| Estimator | ATT | SE | What it compares |
|---|---|---|---|
| TWFE (naive) | −0.037 | 0.015 | everything: 86% clean, 8% earlier-vs-later, 5% forbidden later-vs-earlier |
| **Callaway-Sant'Anna (primary)** | **−0.040** | **0.012** | each wave vs. never-treated, base year g − 1 |
| Sun-Abraham | −0.040 | 0.012 | interaction-weighted event study |
| Imputation (BJS) | −0.048 | 0.013 | Y(0) from *all* untreated years |
| Stacked, κ = (1, 1), never-treated controls | −0.029 | 0.015 | waves 2004 and 2006 only, e = 0–1 |

Your CS numbers match the R `did` package's published output: overall −0.040; event study e = 0: −0.020, e = 1: −0.051, e = 2: −0.137, e = 3: −0.101.

## The reconciliation story (the real deliverable)
1. **TWFE vs. CS (−0.037 vs. −0.040): small gap.** The Bacon decomposition shows **86%** of TWFE's weight is on clean treated-vs-never comparisons, so the bias is small *here*. Bacon tells you when TWFE is "probably fine", and this is one of those cases.
2. **CS = SA (to 4 decimals).** Both are heterogeneity-robust with the same control group. Agreement is expected, but it's still evidence.
3. **Imputation vs. CS (−0.048 vs. −0.040): an assumption gap.** The universal-base event study shows treated counties sitting **+0.025 above** their e = −1 level at e = −3 and −2. In other words, they were **already drifting down relative to controls** before treatment.
   - CS anchors on g − 1, so it ignores that earlier drift.
   - Imputation's Y(0) is fit on all untreated years, so its counterfactual sits higher and the effect looks **more negative**.
   - The disagreement is a **pre-trend signal**, not noise. Next week's Honest DiD is the tool for it.
4. **Stacked vs. CS (−0.029 vs. −0.040): an estimand gap.** Stacked with κ = (1, 1) drops the 2007 wave and keeps only e ∈ {0, 1}. Compute CS on **that same estimand**, the n-weighted average of ATT(g, t) for g ∈ {2004, 2006} and e ∈ {0, 1}: you get **−0.0288, identical to stacked** once both use never-treated controls. Align the estimand and the control group, and the gap disappears.

**The one-line answer for a hiring manager:** "Robust estimators agree on about −4% teen employment. TWFE happens to be close because most of its weight is on clean comparisons. Imputation is more negative because it leans on early pre-periods where treated counties were already declining, so I'd report CS as primary with a pre-trend sensitivity analysis."

## Study materials
1. 📄 ⭐ **Callaway & Sant'Anna (2021), "Difference-in-Differences with Multiple Time Periods"**. Read the empirical application section (it's this exact dataset) and §3 on aggregations: https://arxiv.org/abs/1803.09015
2. 📖 **R `did` package vignette, "Getting Started with the did Package"**: the mpdta walkthrough. Compare your numbers line by line: https://cran.r-project.org/web/packages/did/vignettes/did-basics.html
3. 📖 **"Introduction to DiD with Multiple Time Periods"** (the authors' background vignette): https://cran.r-project.org/web/packages/did/vignettes/multi-period-did.html
4. 🔁 Your notes from Days 30–34 (Bacon, CS, SA, imputation/stacked, presenting).

## Project
```bash
python learning/day35/homework.py
```
There are 5 TODOs across Parts 1–4, then **Part 5**: a one-page readout (Day 34 format) in `learning/day35/answers.md`, with a **reconciliation** paragraph covering all five estimators and a **threats** section.

## Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## Check yourself
- [ ] I can run Bacon, CS, SA, imputation and stacked DiD on one dataset in under 30 lines.
- [ ] I can classify each disagreement as **estimand**, **control group**, **assumption** or **noise**.
- [ ] I reproduced the stacked estimate *exactly* from CS's ATT(g, t) by aligning the estimand.
- [ ] I can explain why imputation is more negative on mpdta (pre-period drift).
- [ ] I can state when TWFE is "probably fine" (Bacon weight on clean comparisons).
