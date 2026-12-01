# Day 24 (Week 5, Day 1): Parallel trends: what pre-tests can and can't tell you

**Time:** about 90 minutes (35 study, 35 homework, 15 quiz)
**Job skill:** "deep expertise in … causal inference" (OpenAI); quasi-experiments with diff-diff (Discord, Anthropic). **Phase 2 begins.** This is step 3 of diff-diff's 8-step practitioner workflow.

## 1. Concepts

### 1.1 Parallel trends, again (Day 1)
DiD assumes that **without treatment**, the treated group's outcome would have changed by the same amount as the control group's. It's about the **counterfactual post-period**, which you never observe, so it **can't be tested directly**.

### 1.2 What you *can* check: pre-period trends
If the two groups moved in parallel **before** treatment, that's supporting evidence, though not proof. diff-diff provides:
| Function | What it does |
|---|---|
| `check_parallel_trends(data, outcome, time, treatment_group, pre_periods)` | Compares pre-period **slopes**; reports `trend_difference`, `p_value`, `parallel_trends_plausible` |
| `equivalence_test_trends(..., unit, pre_periods, equivalence_margin)` | **TOST**: tests whether the trend difference is *within a margin* (default 0.5 × pooled SD) |
| `check_parallel_trends_robust(...)` | Compares the *distributions* of changes (Wasserstein distance, with permutation inference) |

### 1.3 Why violations matter: the bias formula
With a differential linear trend of δ per period, the 2x2 DiD (mean of post periods vs. mean of pre periods) is biased by:

  **bias = δ × (mean post period − mean pre period)**

Homework: δ = 0.4, periods 0–3 vs. 4–7, so the bias is 0.4 × (5.5 − 1.5) = **1.6**, and the estimate is **3.6 instead of the true 2.0**.

### 1.4 The trap: "no significant pre-trend" ≠ parallel trends (Roth, 2022)
1. **Low power:** with 20 units, a real violation (bias = 40% of the effect) passed the simple pre-test **100%** of the time in the homework.
2. **Pre-testing distorts inference:** if you only report studies that pass the pre-test, the surviving estimates can be *more* biased, and their CIs under-cover.

**Better practice:**
- **Equivalence tests (TOST)** put the burden of proof on showing that pre-trends are *small*. They're more cautious (homework: certified only 22%), but choose the margin relative to *your* effect size.
- **Pre-trends power analysis** (`compute_pretrends_power`, Day 27): what violation could your pre-test even detect?
- **Sensitivity analysis** (`compute_honest_did`, week 7): how big a violation would overturn the conclusion?
- Plot an **event study** (week 6), and bring in **domain knowledge** about why the groups might diverge.

## 2. Study materials (in this order)
1. 📖 ⭐ **Mixtape, ch. 9 "Difference-in-Differences"**, the parallel trends and event-study sections: https://mixtape.scunning.com/
2. 📄 ⭐ **Roth (2022), "Pretest with Caution: Event-Study Estimates after Testing for Parallel Trends"** (AER: Insights). Read the introduction and §2 (free PDF): https://www.jonathandroth.com/assets/files/roth_pretrends_testing.pdf
3. 📖 **diff-diff diagnostics API** (`check_parallel_trends`, `equivalence_test_trends`, robust test): https://diff-diff.readthedocs.io/en/stable/api/diagnostics.html · offline: `python -c "import diff_diff as d; help(d.equivalence_test_trends)"`
4. 📖 **Jonathan Roth's DiD Resources**, lecture 1 slides: https://www.jonathandroth.com/did-resources/
5. 📖 Offline: `python -c "import diff_diff as d; print(d.get_llm_guide('practitioner'))"`. Re-read steps 2–3.

## 3. Homework
```bash
python learning/day24/homework.py
```
3 parts: parallel data, a violated trend (check the bias formula), and the low-power trap. Answer Q-A and Q-B in `learning/day24/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can explain why parallel trends can't be tested directly.
- [ ] I can use `check_parallel_trends` and `equivalence_test_trends` and interpret their outputs.
- [ ] I can compute the bias from a differential linear trend.
- [ ] I can explain Roth's two warnings (low power, pre-test distortion).
- [ ] I know the better practices: TOST, pre-trend power, Honest DiD, event studies.
