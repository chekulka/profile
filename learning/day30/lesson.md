# Day 30 (Week 6, Day 1): Why TWFE fails with staggered rollouts

**Time:** about 90 minutes (40 study, 35 homework, 15 quiz)
**Job skill:** "deep expertise in causal inference … experience with heterogeneous effects" (OpenAI, Discord). Staggered rollouts are **the most common quasi-experiment in industry**: features launch market by market, cohort by cohort.

## 1. Concepts

### 1.1 The setup
Units adopt treatment at **different times** (cohorts g = 3, 5, 7…). The habit has been to run the two-way fixed effects (TWFE) regression

  **yᵢₜ = αᵢ + λₜ + β·Dᵢₜ + εᵢₜ**

and report β̂ as "the effect".

### 1.2 What TWFE actually estimates (Goodman-Bacon, 2021)
β̂_TWFE is a **weighted average of every 2x2 DiD** in the data:
| Comparison | Treated | "Control" | OK? |
|---|---|---|---|
| Treated vs. never-treated | a cohort | units never treated | ✅ clean |
| **Earlier vs. later** | early cohort | later cohort, *before* it's treated | ✅ clean |
| **Later vs. earlier** | late cohort | early cohort, **already treated** | ❌ **forbidden** |

In the "forbidden" comparisons, already-treated units serve as controls. If their effects are **still changing** (growing over time), their outcome changes include treatment dynamics, and subtracting those changes **removes real effect**. With strong enough dynamics, the weights can even become **negative**, and the estimate can **flip sign**.

### 1.3 Your homework
| Scenario | Truth | TWFE |
|---|---|---|
| Constant effects | 2.00 | **1.99** ✅ |
| Effects that grow after adoption, everyone eventually treated | **4.20** | **1.51** ❌ |

The Bacon decomposition shows why: **49%** of the weight sits on later-vs.-earlier comparisons whose average 2x2 effect is only **0.11**.

### 1.4 When to worry
TWFE is biased when **all three** hold: (1) staggered timing, (2) **heterogeneous effects** across cohorts or over time since treatment, (3) already-treated units end up as controls (this is especially severe when there are no never-treated units). Product rollouts often have all three: effects grow as users discover features.

### 1.5 What to do (the next 3 days)
Use estimators that **only make clean comparisons**: **Callaway-Sant'Anna** (Day 31), **Sun-Abraham** (Day 32), and imputation, two-stage or stacked DiD (Day 33). diff-diff's practitioner guide says it plainly: *staggered adoption → CS/SA/BJS, NOT plain TWFE; run `BaconDecomposition` to diagnose TWFE bias.*

## 2. Study materials (in this order)
1. 📖 ⭐ **Mixtape, ch. 9**, the section on the Bacon decomposition and differential timing: https://mixtape.scunning.com/
2. 📄 ⭐ **Baker, Callaway, Cunningham, Goodman-Bacon & Sant'Anna, "Difference-in-Differences Designs: A Practitioner's Guide"** (JEL). Read the staggered-adoption section (it's the basis of diff-diff's 8-step workflow): https://psantanna.com/files/DiD_JEL.pdf
3. 📄 **Goodman-Bacon (2021), "Difference-in-differences with variation in treatment timing"** (J. Econometrics). The working paper is free: https://cdn.vanderbilt.edu/vu-my/wp-content/uploads/sites/2318/2019/07/29170757/ddtiming_7_29_2019.pdf
4. 📄 Optional: **Baker, Larcker & Wang, "How Much Should We Trust Staggered DiD Estimates?"** (simulations of TWFE failures): https://www.ecgi.global/sites/default/files/working_papers/documents/bakerlarkerwangfinal.pdf
5. 📖 **Jonathan Roth's DiD Resources**, the staggered-timing lecture: https://www.jonathandroth.com/did-resources/

## 3. Homework
```bash
python learning/day30/homework.py
```
3 parts: constant effects, growing effects, then the Bacon decomposition. Answer Q-A in `learning/day30/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can write the TWFE regression and explain what β̂ is a weighted average of.
- [ ] I can name the three Bacon comparison types and identify the forbidden one.
- [ ] I can explain why growing effects bias TWFE downward, and when it can flip sign.
- [ ] I can run `BaconDecomposition` and read its weights and effects.
