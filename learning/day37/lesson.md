# Day 37 (Week 7, Day 1): Honest DiD: how wrong can parallel trends be before your result breaks?

**Time:** about 90 minutes (35 study, 40 homework, 15 quiz)
**Job skill:** "rigorous causal inference … quasi-experimental methods" (OpenAI, Discord) and "defensible measurement" (Anthropic). Pre-trend tests can't prove parallel trends (Days 24 and 27). Honest DiD replaces "pass/fail" with **"our conclusion survives violations up to size X"**, the sentence senior reviewers want to hear.

## 1. Concepts

### 1.1 The idea (Rambachan & Roth, 2023)
Write the event-study coefficients as **β = τ + δ**: the true effect τ plus a parallel-trends violation δ.
- Pre-period: τ = 0, so **β_pre = δ_pre**. We observe the violation directly.
- Post-period: δ_post is **unknown**. Standard DiD assumes δ_post = 0.

Honest DiD instead assumes **δ_post lies in a set Δ(M)** whose size is tied to what we saw pre-treatment. The result has two parts:
- **An identified set** for the target θ (e.g., the average of τ over post periods): all values consistent with the data and Δ(M).
- **A robust CI** that covers θ for any δ in Δ(M).
At **M = 0** you're back to the usual DiD (a point estimate and a normal CI).

### 1.2 Two ways to restrict the violation
| Restriction | Δ(M) says | Read M as | Use when |
|---|---|---|---|
| **Relative magnitudes** (`relative_magnitude`, Δ^RM) | each post-period **change** in δ is at most M × the **largest pre-period change** | "post violations up to M times as big as the worst pre-period wobble" | confounding shocks are similar in size before and after |
| **Smoothness** (`smoothness`, Δ^SD) | the slope of δ can change by at most M per period (M = 0 means linear extrapolation of the pre-trend) | "how much the trend can bend" | you worry about a smooth, trending confounder |

### 1.3 The breakdown value
**M̄ = the smallest M at which the robust CI includes 0.** That's the headline: "the effect stays significant unless post-launch violations are more than M̄ × the largest pre-launch one." For relative magnitudes, **M̄ ≥ 1** is generally read as reassuring (the result survives violations as large as anything seen before treatment).

### 1.4 On today's data (mpdta, CS with a universal base)
- **Pre-period coefficients:** e = −4: +0.003, e = −3: +0.025, e = −2: +0.025, e = −1: 0 (reference). Adjacent changes are +0.022, −0.0005 and −0.025, so the **largest |change| = 0.0245**.
- **Target θ = average over e = 0–3:** (−0.020 − 0.051 − 0.137 − 0.101)/4 = **−0.077**.
- **The RM identified set (hand formula):** δ can change by at most M·0.0245 each period, so at e = k it can drift up to (k + 1)·M·0.0245. Averaged over 4 post periods: **θ̂ ± 2.5 · M · 0.0245**. At M = 1: [−0.138, −0.016] ✓, matching diff-diff exactly.

| M (RM) | Robust 95% CI | Significant? |
|---|---|---|
| 0 | [−0.116, −0.038] | ✅ |
| 0.5 | [−0.147, −0.008] | ✅ |
| 0.75 | [−0.162, +0.008] | ❌ |
| 1.0 | [−0.178, +0.023] | ❌ |

**Breakdown M̄ ≈ 0.62.** The minimum-wage effect survives post-period violations up to **62% of the largest pre-period wobble**, which is only moderate robustness. Under **smoothness**, M̄ ≈ 0.005: the result is fragile to the trend bending. This is consistent with Day 35's finding that treated counties were already drifting down before treatment.

### 1.5 How to report it
> "Our estimate is −0.077 log points (≈ −7.4% teen employment, averaged over the 4 post-treatment years). It remains significant if post-treatment violations of parallel trends are up to 0.6× the largest pre-treatment deviation, but not at 1×. So the conclusion depends on believing that post-treatment confounding was smaller than what we saw pre-treatment."

Rules:
1. **Choose the restriction and the target θ in advance**, and justify the restriction with domain knowledge (shocks vs. trends).
2. **Show the sensitivity plot** (robust CI vs. M), not one cherry-picked M.
3. **The target matters.** On-impact (e = 0) effects are usually more robust than long-run averages, because violations accumulate over time. diff-diff's default is the **average over post periods**; R's HonestDiD defaults to **on-impact** (`l_vec = [1, 0, …]`).
4. **Use a universal base period** for the event study, so the pre-period coefficients are levels relative to e = −1.

## 2. Study materials (in this order)
1. 📄 ⭐ **Rambachan & Roth (2023), "A More Credible Approach to Parallel Trends"** (Review of Economic Studies). The author-hosted draft is free. Read §1 (intro), §2 (the setup β = τ + δ) and the section defining Δ^SD and Δ^RM with the empirical illustrations: https://asheshrambachan.github.io/assets/files/hpt-draft.pdf (paper page: https://economics.mit.edu/research/publications/more-credible-approach-parallel-trends)
2. 📖 **Mixtape Sessions, Advanced DiD, slide deck 03 "Violations of parallel trends"** (Roth's teaching slides; the sensitivity-analysis section): https://raw.githack.com/Mixtape-Sessions/Advanced-DID/main/Slides/03-violations.pdf
3. 📄 **Roth, Sant'Anna, Bilinski & Poe, "What's Trending in Difference-in-Differences?"** Read the section on relaxing or testing parallel trends: https://arxiv.org/abs/2201.01194
4. 💻 **HonestDiD R package README** (worked examples; compare with your diff-diff numbers): https://github.com/asheshrambachan/HonestDiD
5. 📖 diff-diff offline: `python -c "import diff_diff as d; help(d.compute_honest_did)"`

🎥 I couldn't find a verified recording of a Roth or Rambachan talk; item 2 is the talk's slide deck.

## 3. Homework
```bash
python learning/day37/homework.py
```
There are 4 parts:
1. Event study and target θ.
2. The RM identified set by hand (matches diff-diff).
3. A sensitivity grid and the breakdown value.
4. Smoothness vs. RM, and on-impact vs. average.

Answer Q-A and Q-B in `learning/day37/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can write β = τ + δ and explain what's observed pre-treatment vs. assumed post-treatment.
- [ ] I can explain Δ^RM and Δ^SD and when each is appropriate.
- [ ] I can compute the RM identified set by hand: θ̂ ± (average of (k + 1)) · M · max|Δδ_pre|.
- [ ] I can find and interpret a breakdown value in one sentence.
- [ ] I know why on-impact effects are more robust than long-run averages.
