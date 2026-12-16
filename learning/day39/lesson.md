# Day 39 (Week 7, Day 3): Synthetic DiD: unit weights + time weights + a level shift

**Time:** about 90 minutes (35 study, 40 homework, 15 quiz)
**Job skill:**
- **Anthropic (Brand Measurement):** "geo-lift with few treated markets". SDiD is the default modern estimator for that case (Week 8, Day 3 builds on it).
- **Discord / OpenAI:** a launch that hits a few regions or platforms.

SDiD fixes synthetic control's biggest weakness (the treated unit must look like a convex mix of donors in **levels**) while keeping its strength (a tailored comparison group).

## 1. Concepts

### 1.1 DiD and SC are special cases of one weighted regression
All three estimators solve:

  **(τ̂, μ, α, β) = argmin Σᵢ Σₜ (Yᵢₜ − μ − αᵢ − βₜ − Wᵢₜ τ)² · ωᵢ · λₜ**

| Estimator | Unit weights ωᵢ | Time weights λₜ | Unit fixed effects αᵢ |
|---|---|---|---|
| DiD | equal | equal | yes |
| Synthetic control | SC weights (convex) | none (all on post) | **no**, so levels must match |
| **Synthetic DiD** | **regularized SC weights** | **SDiD time weights** | **yes**, so only **trends** must match |

- **Unit weights ω:** make the weighted donors' pre-period **trend** parallel to the treated unit's. There's an intercept, so levels can differ, plus a ridge penalty (ζ) that spreads weight across more donors and reduces variance.
- **Time weights λ:** pick the pre-periods most predictive of the post-period for the controls. Typically they load on **the last few pre-years** (homework: 1988 gets 0.65).
- **The estimate:** a DiD on the weighted cells:

  **τ̂ = (Ȳ_tr,post − Σₜ λₜ Y_tr,t) − (Σᵢ ωᵢ Ȳᵢ,post − Σᵢ Σₜ ωᵢ λₜ Yᵢₜ)**

  You'll reproduce diff-diff's estimate **exactly** from these two weight vectors (Part 2).

### 1.2 Why the level shift matters (homework Part 3)
Shift "California" **+60 packs** above every state, putting it outside the donors' convex hull:

| Estimator | No shift | +60 shift | Truth |
|---|---|---|---|
| Synthetic control | −22.3 (pre-RMSPE 1.0) | **+23.6** (pre-RMSPE 49.5) ❌ | −21.3 |
| **Synthetic DiD** | **−22.05** | **−22.05** ✅ | −21.3 |
| DiD vs. donor average | −24.9 | −24.9 | −21.3 |

SDiD is **invariant to level shifts** (via the unit FE) and still gets SC's tailored comparison. DiD is also invariant to level, but it's biased because the *average* donor's trend differs from California's.

### 1.3 Inference
- `variance_method="placebo"` (the default, for **one or few treated units**): reassign treatment to donors, re-estimate, and use the spread as the SE. Homework: SE 2.01, p = 0.005.
- `"bootstrap"` (unit-level bootstrap) needs **many** treated units. `"jackknife"` is also available.
- With **one** treated unit, the SE is still informal: say so, and back it up with placebo and in-time checks.

### 1.4 Diagnostics to report
1. **Pre-treatment fit** of the trends, and the **level gap** (SDiD reports it: +59 after the shift, absorbed by αᵢ).
2. **Weight concentration:** the effective number of donors. Highly concentrated ω means you're leaning on a few units.
3. **Time weights:** if all weight sits on a single pre-period, check that period isn't anomalous.
4. **In-time placebo** and leave-one-out (`in_time_placebo`, `get_loo_effects_df`).
5. **Block treatment only:** `treatment` is a **unit-level** indicator ("ever treated"), constant over time, with timing given by `post_periods`. For staggered adoption, use CS or imputation (Week 6).

### 1.5 SC vs. SDiD vs. DiD: when to use which
- **SDiD (the default for few treated units):** the treated unit's *level* may differ from the donors, a moderately long pre-period, and parallel trends doubtful for the raw average.
- **SC:** the treated unit lies well inside the donor hull, a long pre-period, and stakeholders want an interpretable "X% Utah + Y% Nevada".
- **DiD:** many treated units and credible parallel trends against the average control.

## 2. Study materials (in this order)
1. 📄 ⭐ **Arkhangelsky, Athey, Hirshberg, Imbens & Wager (2021), "Synthetic Difference-in-Differences"** (AER). Read §1 (Figure 1, the Prop 99 comparison of DiD/SC/SDiD) and §2 (the estimator, Algorithm 1): https://arxiv.org/abs/1812.09970
2. 📖 **Athey's AEA 2020 slides on SDiD** (a visual intuition for unit and time weights): https://aeaweb.org/conference/2020/preliminary/powerpoint/fnQr9QDs
3. 💻 **synthdid R package docs and vignette** (the authors' reference implementation; compare its Prop 99 output): https://synth-inference.github.io/synthdid/
4. 📖 diff-diff offline: `python -c "import diff_diff as d; help(d.SyntheticDiD)"`

🎥 I couldn't find a verified recorded SDiD lecture, so the slides (item 2) are the visual walkthrough.

## 3. Homework
```bash
python learning/day39/homework.py
```
It uses the same simulated "Prop 99" as Day 38 (truth −21.3), in 4 checked parts:
1. Fit SDiD.
2. Reproduce τ̂ by hand from the weights.
3. The +60 level shift: SC breaks, SDiD doesn't.
4. Weight diagnostics.

Answer Q-A and Q-B in `learning/day39/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can write the weighted two-way regression and show how DiD, SC and SDiD differ.
- [ ] I can explain what unit weights and time weights each do.
- [ ] I can compute τ̂_SDiD from the weights by hand.
- [ ] I can explain why SDiD survives a level shift and SC doesn't.
- [ ] I know which variance method to use with one or few treated units, and why SDiD needs block treatment.
