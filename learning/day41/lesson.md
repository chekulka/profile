# Day 41 (Week 7, Day 5, Friday communication): Presenting few-unit results and sensitivity analyses

**Time:** about 80 minutes (25 study, 40 written exercise, 15 quiz)
**Job skill:**
- **Anthropic (Brand Measurement Lead):** "communicate incrementality results with appropriate uncertainty to leadership".
- **Discord and OpenAI:** "influence decisions with rigorous but accessible analysis".

This week's methods (Honest DiD, SC, SDiD) produce **ranges and conditions**, not just a number. Today you learn to say them in plain words without hiding the uncertainty or drowning the audience in it.

## 1. Concepts

### 1.1 The single-market readout: what's different
A campaign in **one** region has no randomization and only one treated unit, so the readout has to carry more of the burden of proof:
1. **The estimate, in business units and as % of baseline**, with an interval, plus a note that with one treated unit **the interval is approximate** (placebo-based).
2. **Why this comparison is credible:** pre-period fit, plus **in-time placebos** (fake launch dates show ~0).
3. **Why *this* method:** if the treated market is unusual in level (largest, richest), plain synthetic control can't match it. Say so and use SDiD.
4. **What could still be wrong:** spillovers (national media), concurrent local events, the donor pool.
5. **A decision plus the next test:** a designed geo experiment for the next flight.

### 1.2 Today's trap (Scenario A)
- **Plain SC:** +36.7 sign-ups/week, which looks spectacular. But the **pre-period RMSPE is 24**: SC never matched Pacific NW, which runs about 35 above every donor region. The "effect" is mostly that **level gap**. Its own placebo p is 0.13.
- **SDiD:** +12.6 (CI +9.9 to +15.3, **+5.4%**). It matches trends, not levels, and in-time placebos at weeks 28/32/36 show −0.8, +0.7 and −1.6, all small.

**Rule:** never report an SC number without its pre-fit. A big effect with a bad pre-fit is a red flag, not a win.

### 1.3 Presenting a sensitivity analysis (Scenario B, Honest DiD)
Leaders don't need "relative magnitudes" or "M̄". They need **what has to be true for the conclusion to hold**:

| Jargon | Plain version |
|---|---|
| "Breakdown value M̄ = 0.62 under Δ^RM" | "The result holds unless post-policy confounding was more than about 60% as large as the biggest pre-policy wobble we saw." |
| "The robust CI includes 0 at M = 1" | "If confounding after the policy were as large as before it, we couldn't rule out zero." |
| "The on-impact effect is more robust" | "We're more confident about the first-year effect than the 4-year average." |

**Structure:** headline → the condition it depends on → how plausible that condition is (domain argument) → what would strengthen it.

### 1.4 Visuals
- **Few-unit studies:** the treated vs. synthetic **trajectory plot** (pre-period overlap visible), the **gap plot**, and the **placebo "spaghetti"** (treated gap in bold, placebo gaps in grey).
- **Sensitivity:** the **robust CI vs. M** plot with the breakdown point marked and a dotted line at M = 1 ("as big as pre-period").
- One takeaway title per chart: say the conclusion, not the method.

### 1.5 Calibrated language (use these deliberately)
- "We estimate…", not "we proved…".
- "Consistent with…" for supportive checks (placebos, pre-fit).
- "Holds if… / breaks if…" for sensitivity.
- "Approximate (one treated region)" for inference with one unit.
- **Give a decision anyway.** Uncertainty is input to a decision, not a reason to skip one.

## 2. Study materials
1. 🔁 Your **Day 5** (readout skeleton) and **Day 34** (staggered readout) lessons. Today extends both.
2. 📄 **Abadie (2021), "Using Synthetic Controls"**: the sections on when SC is appropriate and on reporting fit and placebo results: https://conference.nber.org/confer/2021/SI2021/Abadie_2021.pdf
3. 📄 **Rambachan & Roth**, the empirical-illustration sections showing how the authors *present* sensitivity plots and breakdown values: https://asheshrambachan.github.io/assets/files/hpt-draft.pdf
4. 📖 **Roth's teaching slides on parallel-trends violations** (sensitivity plots as a communication tool): https://raw.githack.com/Mixtape-Sessions/Advanced-DID/main/Slides/03-violations.pdf

## 3. Exercise (written)
```bash
python learning/day41/readout_numbers.py
```
Then do [`exercise.md`](exercise.md): a single-region campaign readout, a critique of a bad readout, a plain-English sensitivity paragraph, and a 2-sentence answer for a CMO. Answers go in `learning/day41/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can write a single-market readout with an approximate interval, a pre-fit and placebos.
- [ ] I can spot a "big effect, bad pre-fit" SC result and explain the level problem.
- [ ] I can translate a breakdown value into a "holds if / breaks if" sentence.
- [ ] I can name the 3 charts for a few-unit study and the 1 chart for sensitivity.
- [ ] I make a decision recommendation even when the result is conditional.
