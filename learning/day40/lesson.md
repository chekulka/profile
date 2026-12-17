# Day 40 (Week 7, Day 4): Beyond the 2x2: triple differences, continuous treatment, spillovers

**Time:** about 100 minutes (40 study, 45 homework, 15 quiz)
**Job skill:**
- **Discord, "network effects and interference":** today's spillovers part covers it.
- **OpenAI and Anthropic, "dose" questions:** e.g., "how much does *more* usage, spend or exposure move the outcome?"
- **Policy-style launches that hit only an eligible segment:** today's triple-differences part covers it.

Three common ways real data break the textbook 2x2, and the fix for each.

## 1. Triple differences (DDD): when the comparison region had its own shock

**Setting:** a policy in state A applies only to an **eligible** group (e.g., enterprise accounts). State B is the control. But state A also had a **region-wide shock** at the same time (a local recession or a marketing push).

**DDD = DiD(eligible: A vs. B) − DiD(ineligible: A vs. B)**

The ineligible group in A experiences the shock but not the policy, so subtracting its DiD **removes the A-specific shock**. The key assumption (Olden & Møen, 2022): you **don't need two parallel-trend assumptions**. You only need the *bias* to be the same in both DiDs, i.e., parallel trends in the **difference** between eligible and ineligible.

**Homework** (true effect 2.0; state A's shock is our +1.5 **plus** about +0.9 already built into the generator's A × post cell, so about +2.4 in total):

| Estimator | Value |
|---|---|
| DiD among eligible only | **4.47** ❌ (2.0 + the A-specific shock) |
| DiD among ineligible ("placebo DiD") | **2.40** (the A-specific shock alone) |
| **DDD** | **2.08** ✅, the same as `dd.TripleDifference` |

**Interview line:** "The ineligible group's DiD is an estimate of the bias; DDD subtracts it."

## 2. Continuous treatment (dose): "how much" instead of "whether"

**Setting:** units receive different **doses** D, e.g., ad spend, the share of users with the feature enabled, or the size of a price cut. Two targets (Callaway, Goodman-Bacon & Sant'Anna, 2024):
- **ATT(d)**: the effect of dose d on units that got dose d. The **dose-response curve**.
- **ACRT(d) = ∂ATT(d)/∂d**: the average causal response, the **marginal** effect of a bit more dose. Its average across doses is the overall ACRT.

**Key warnings:**
- **TWFE on a continuous D** (Y ~ D + unit FE + time FE) gives a weighted mix of these with strange weights (it can even have the wrong sign).
- **Comparing ATT across doses** (is d = 3 better than d = 1?) needs a **stronger** assumption, "strong parallel trends", because units choosing higher doses may differ. Plain parallel trends identifies each ATT(d), but **not** the causal slope across doses.

**Homework** (true ATT(d) = 1 + 2d): `ContinuousDiD` gives overall ACRT **2.03** (true slope 2), overall ATT **4.71** (true 4.76), and a dose-response curve you can read off at any d.

## 3. Spillovers (interference): when controls are partly treated

**Setting:** treated stores, regions or users affect **nearby controls**, e.g., customers shift to a nearby treated store, or a viral feature leaks across friend networks. This is a **SUTVA violation** (Day 10). Contaminated controls bias DiD:

  **bias ≈ −(share of controls exposed) × (spillover effect)** (when spillover is in the same direction as the effect)

**Fix (Butts, 2021):** define **exposure rings** by distance (or network distance) to treated units. Estimate the direct effect against **far-away controls only**, and estimate the spillover per ring explicitly.

**Homework:**
- **Setup:** direct effect 2.0; controls within 1.5 units of a treated unit get +1.0. That's 59 of 376 controls.
- **Naive TWFE:** **1.83**. Predicted bias = (59/376) × 1.0 = 0.157, and 2.0 − 0.157 = 1.84 ✓.
- **`SpilloverDiD`:** direct **1.99**, ring [0, 1.5): **+0.99**, ring [1.5, 3]: **+0.00** (the outer ring is clean).

**Practice:** in experiments, prevent spillovers by design (cluster or geo randomization, ego-network clusters). In observational DiD, model them with rings and **report the spillover itself**; it's often a business result too, e.g., cannibalization.

## 4. Study materials (in this order)
1. 📄 ⭐ **Olden & Møen (2022), "The Triple Difference Estimator"** (Econometrics Journal). Read §1–3 (the one-parallel-trend result). Open-access version: https://openaccess.nhh.no/nhh-xmlui/handle/11250/2652016
2. 📄 ⭐ **Callaway, Goodman-Bacon & Sant'Anna, "Difference-in-Differences with a Continuous Treatment"** (AER). Read §1 (intro and the ATT(d) vs. ACRT distinction) and the section on strong parallel trends: https://arxiv.org/abs/2107.02637
3. 📄 **Butts, "Difference-in-Differences Estimation with Spatial Spillovers"**. Read §1–2 (the bias formula and ring estimator): https://arxiv.org/abs/2105.03737
4. 📖 diff-diff offline: `help(dd.TripleDifference)`, `help(dd.ContinuousDiD)`, `help(dd.SpilloverDiD)`

🎥 No verified video for these three papers. Brady Neal's course (in `resources.md`) covers interference/SUTVA conceptually.

## 5. Homework
```bash
python learning/day40/homework.py
```
3 checked parts, one per topic:
1. DDD by hand from 8 cell means.
2. Dose-response with `ContinuousDiD`.
3. Predicting the spillover bias by hand, then fixing it with `SpilloverDiD`.

Answer Q-A, Q-B and Q-C in `learning/day40/answers.md`.

## 6. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 7. Check yourself
- [ ] I can compute DDD from 8 cell means and say what single assumption it needs.
- [ ] I can distinguish ATT(d) from ACRT, and say why comparing doses needs strong parallel trends.
- [ ] I know why TWFE on a continuous treatment is hard to interpret.
- [ ] I can predict spillover bias as (share exposed) × (spillover) and fix it with exposure rings.
- [ ] I can say when to prevent interference by design vs. model it.
