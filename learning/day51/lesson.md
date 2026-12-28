# Day 51 (Week 9, Day 1): Media mix modeling foundations: adstock, saturation, and why MMM is observational

**Time:** about 90 minutes (35 study, 40 homework, 15 quiz)
**Job skill:** **Anthropic Brand Measurement Lead**: "media mix modeling, budget allocation across channels". MMM is the third layer of the measurement stack (Day 50): it answers **"how much to spend, where"** across *all* channels and weeks, including ones you can't geo-test. It's also the layer most often over-trusted.

## 1. Concepts

### 1.1 The MMM equation
Weekly (or daily) sales or sign-ups are regressed on transformed media spend plus controls:

  **yₜ = base + Σ_c β_c · Sat_c(Adstock_c(x_c,t)) + seasonality + trend + controls + εₜ**

### 1.2 Adstock (carryover)
Ads keep working after the week they run. **Geometric adstock:** aₜ = xₜ + λ·aₜ₋₁, with decay λ ∈ [0, 1).
- A single burst of 100 with λ = 0.5 gives 100, 50, 25, 12.5…
- **TV and brand** typically have high λ (slow decay); **search** has low λ (immediate).
- The long-run multiplier is 1/(1 − λ): λ = 0.6 means 2.5× the week-1 impact in total.

### 1.3 Saturation (diminishing returns)
Doubling spend doesn't double impact. **Hill curve:** Sat(x) = xˢ / (xˢ + Kˢ). K = half-saturation (Sat = 0.5 at x = K); s = shape.
- **Average ROAS** = total contribution / total spend.
- **Marginal ROAS** = the extra contribution from the *next* dollar.

**Homework:** TV average ROAS **1.30**, but marginal ROAS of +10% spend is only **0.55**. Budget decisions must use **marginal** returns: "average ROAS > 1, so spend more" is a classic mistake.

### 1.4 Why MMM is observational (the big caveat)
Media spend isn't randomized. Teams spend **more when demand is high** (holidays, launches), so spend is correlated with seasonality and demand.
- **Homework:** TV spend correlates 0.58 with seasonality. **Omit seasonality** and the TV coefficient is **397**; with seasonality controls it's **108 (SE 14)**; truth 120.
- Even with controls, any **unmeasured demand driver** correlated with spend biases β (Chan & Perry, 2017: "generally correlational").
- Other pitfalls: **multicollinearity** (channels flighted together), **few data points** (156 weeks for many parameters), and **weak identification of transforms** (decay and β trade off).

**The fixes:**
- **Bayesian priors** (Day 52).
- **Calibration with lift tests** (Day 53): randomized geo experiments pin down the causal effect of a channel, and MMM is constrained to agree.
- **Plan variation into spend**: deliberately vary flighting so spend isn't perfectly tied to demand.

### 1.5 What MMM is good for (when done carefully)
- **Budget allocation** across channels, using marginal ROAS curves.
- **Long-term and offline channels** where user-level tracking is impossible.
- **Privacy-safe:** it needs only aggregate data.

Report **uncertainty** (posterior intervals), not single numbers, and treat MMM as a model to **calibrate**, not ground truth.

## 2. Study materials (in this order)
1. 📄 ⭐ **Chan & Perry (2017), "Challenges and Opportunities in Media Mix Modeling"** (Google). Read the sections on selection bias and data limitations, the heart of "MMM is observational": https://research.google/pubs/pub45998/ (PDF: https://research.google.com/pubs/archive/2d0395bc7d4d13ddedef54d744ba7748e8ba8dd1.pdf)
2. 📄 **"Bayesian Methods for Media Mix Modeling with Carryover and Shape Effects"** (Google, 2017). Read §2–3, the adstock and Hill/shape functions this lesson uses: https://research.google/pubs/pub46001/
3. 📖 **Juan Orduz, "Media Effect Estimation with PyMC: Adstock, Saturation & Diminishing Returns"**, a hands-on walkthrough with code: https://juanitorduz.github.io/pymc_mmm
4. 📖 **PyMC-Marketing MMM example notebook** (preview for tomorrow): https://pymc-marketing.readthedocs.io/en/stable/notebooks/mmm/mmm_example.html

## 3. Homework
```bash
python learning/day51/homework.py
```
There are 4 parts:
1. Code adstock and Hill.
2. Omitting seasonality: the confounding trap.
3. Estimate the decay by AIC.
4. Average vs. marginal ROAS.

Answer Q-A and Q-B in `learning/day51/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can write the MMM equation and explain adstock and saturation.
- [ ] I can compute an adstocked series and a Hill value by hand.
- [ ] I can explain why MMM coefficients can be confounded by demand-driven spend.
- [ ] I know the difference between average and marginal ROAS, and which drives budgets.
- [ ] I can name three fixes: priors, calibration with lift tests, planned spend variation.
