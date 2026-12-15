# Day 38 (Week 7, Day 2): Synthetic control: one treated unit, a weighted twin, placebo inference

**Time:** about 90 minutes (35 study, 40 homework, 15 quiz)
**Job skill:**
- **Anthropic (Brand Measurement):** "incrementality and geo-lift": one campaign market vs. a constructed control.
- **Discord / OpenAI:** launches that hit one region, one platform or one big partner, where you **can't randomize**.

When there's a single treated unit, DiD's "average of the controls" is often a bad twin. Synthetic control **builds** a better one.

## 1. Concepts

### 1.1 The problem DiD can't solve well
With **one treated unit** (California, one country, one big customer), DiD compares it with the **average** of all controls, which assumes California would have followed that average's trend. If California is unusual (e.g., smoking was already declining faster than average), DiD is biased. **Homework:** naive DiD **−24.9** vs. truth **−21.3**.

### 1.2 The estimator (Abadie, Diamond & Hainmueller, 2010)
Choose donor weights **w = (w₁, …, w_J)** with **wⱼ ≥ 0 and Σwⱼ = 1** so that the weighted donors match the treated unit **before** treatment:

  **w* = argmin over w of ‖X₁ − X₀w‖_V**   (X = pre-period outcomes and predictors; V weighs predictor importance)

Then the counterfactual is **Ŷ₁ₜ(0) = Σⱼ wⱼ* Yⱼₜ**, and the effect is **gapₜ = Y₁ₜ − Ŷ₁ₜ(0)** for each post period.
- **Convex weights** (non-negative, sum to 1) mean **no extrapolation**: synthetic California is an interpolation of real states. The weights are usually **sparse** (a handful of donors).
- **V:** `"nested"` (default) picks V to minimize pre-period MSPE; `"inverse_variance"` is a fast standard choice. With only pre-period outcomes as predictors, it's just a constrained least-squares fit of the pre-period path: you'll code it with scipy in 5 lines.
- **Fit quality matters:** report the **pre-period RMSPE**. A poor pre-fit means you can't trust the post-period gap.

### 1.3 Inference: placebo (permutation) tests
There is no large-N asymptotics with one treated unit. Instead:
1. **In-space placebos:** pretend each donor was treated, rebuild its synthetic control, and record its gap.
2. **The test statistic:** the **post/pre RMSPE ratio** (scaling by pre-fit penalizes donors that are hard to fit).
3. **The p-value** = rank of the treated unit's ratio / (J + 1). With 38 donors, the **smallest possible p is 1/39 ≈ 0.026**. California ranked 1st in ADH 2010, and in your homework.

Also run **in-time placebos** (a fake treatment date before the real one should show no gap) and **leave-one-out** (drop each high-weight donor; the result shouldn't hinge on one state).

### 1.4 Prop 99 (the classic)
- **What happened:** in 1988 California passed Proposition 99, a 25¢/pack cigarette tax plus anti-smoking programs, effective 1989.
- **The study:** ADH used 38 donor states without major tobacco programs, with pre-period data from 1970–1988.
- **The finding:** by 2000, annual per-capita cigarette sales in California were **about 26 packs lower** than synthetic California's, with placebo p = 1/39.
- **The weights:** synthetic California is mostly Utah, Nevada, Montana, Colorado and Connecticut (ADH Table 2).

### 1.5 When synthetic control works and when it fails
| Works when | Fails when |
|---|---|
| A long pre-period (many years of good fit) | A short pre-period; overfitting noise |
| The treated unit lies **inside the convex hull** of the donors | The treated unit is extreme (largest or most extreme unit), so no convex combination matches it |
| Donors unaffected by treatment (no spillovers) | Spillovers to donors, or donors hit by their own shocks |
| An aggregate, smooth outcome | A very noisy outcome |

Next: **synthetic DiD** (Day 39) combines SC's unit weights with DiD's level shift and time weights, to relax the convex-hull and level-matching requirements.

## 2. Study materials (in this order)
1. 📄 ⭐ **Abadie, Diamond & Hainmueller (2010), "Synthetic Control Methods for Comparative Case Studies: Estimating the Effect of California's Tobacco Control Program"** (JASA). Read §2 (the estimator, inference) and §3 (Prop 99: Figures 1–4, Table 2 weights, the placebo figures): https://www.mit.edu/~jhainm/Paper/ccs.pdf
2. 📄 **Abadie (2021), "Using Synthetic Controls: Feasibility, Data Requirements, and Methodological Aspects"** (JEL). Read the sections on when SC is (and isn't) appropriate and on inference: https://dspace.mit.edu/handle/1721.1/144417 (PDF copy: https://conference.nber.org/confer/2021/SI2021/Abadie_2021.pdf)
3. 📖 **Causal Inference: The Mixtape, "Synthetic Control" chapter**: the estimator, placebo inference, and code: https://mixtape.scunning.com/10-synthetic_control
4. 📖 diff-diff offline: `python -c "import diff_diff as d; help(d.SyntheticControl)"`

## 3. Homework
```bash
python learning/day38/homework.py
```
Parts 1–4 are checked and use a simulated "California" with a **known** effect:
1. Fit `SyntheticControl`.
2. Build synthetic control **by hand** with scipy.
3. Run placebo inference.
4. Show SC vs. naive DiD.

**Part 5** (unchecked) runs on the **real Prop 99** data. It needs internet, since `dd.load_prop99()` downloads it. Answer Q-A and Q-B in `learning/day38/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can write the SC weight problem with its constraints and explain why convexity matters.
- [ ] I can compute SC by hand as constrained least squares on pre-period outcomes.
- [ ] I can explain in-space placebo inference, the RMSPE ratio and the p-value floor 1/(J + 1).
- [ ] I know when SC fails (short pre-period, outside the convex hull, spillovers).
- [ ] I can state the Prop 99 result and how it was tested.
