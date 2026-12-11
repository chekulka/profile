# Day 34 (Week 6, Day 5, Friday communication): Presenting a staggered rollout to stakeholders

**Time:** about 80 minutes (25 study, 40 written exercise, 15 quiz)
**Job skill:** "communicate complex statistical concepts to non-technical stakeholders" (all three roles). Discord's staff role explicitly asks for influencing product decisions, and Anthropic's measurement lead presents to leadership. This week you learned four estimators; today you learn to explain them in **one slide, one plot and one table**.

## 1. Concepts

### 1.1 The staggered-rollout readout: structure
Use the same skeleton as the Day 5 A/B readout, plus three things that only quasi-experiments need:
1. **TL;DR (≤ 3 lines):** the effect in business units and as a % of baseline, with a CI, plus a decision.
2. **Design:** who got the feature, when, and **why then**. Was rollout timing random, capacity-driven or self-selected? That decides how much to trust the comparison.
3. **Validity:** the pre-period coefficients near zero (and **what that can't prove**: Day 24 and Day 27), plus placebo results.
4. **Results:** the event-study plot and the robustness table.
5. **Heterogeneity and composition caveats** (§1.3).
6. **Recommendation and next steps.**

### 1.2 The event-study plot: rules that keep it honest
- **The y-axis is in business units** ("change in messages/member/week"), and the **baseline is in the title or a note** so the audience can turn it into a %.
- **Mark the reference period** (e = −1, normalized to 0) and **shade the pre-period**. Say aloud: "left of the line is the placebo; right of the line is the effect."
- **Show CIs**, ideally **simultaneous (sup-t) bands** when you invite the eye to scan many points (Freyaldenhoven et al. recommend these). With 6 pre-period points and pointwise 95% CIs, at least one looks "significant" by chance about 26% of the time (1 − 0.95⁶, treating them as independent).
- **Annotate composition:** write how many launch waves contribute to each event time. **Late event times are often estimated from early waves only.**
- **Never plot naive TWFE leads and lags on a staggered rollout** (Day 32: contamination gives fake pre-trends).

### 1.3 The composition trap (the #1 misread)
In today's data, **e = 5 and 6 come only from wave 1** (early-access power users). The plot rises from **+2.3 at launch to +6.7 at week 6**, and a stakeholder will say *"the effect keeps growing!"* Part of that rise is just **which servers are in the average**: wave 1's own effect is +5.3 against +2.3 and +2.1 for waves 2–3. Notice the jump from +4.5 (e = 4, waves 1–2) to +6.2 (e = 5, wave 1 only). To separate "growth" from "composition", use one of these:
- a **balanced event window**: only waves observed at every e in the window, and only plot e up to that window. In diff-diff, `cs.aggregate("event_study", balance_e=4)` keeps waves 1–2 (observed ≥ 4 weeks after launch). Over e = 0 to 4 their effect rises **+2.6 → +4.5**, so **some growth is real**. Note that `balance_e` doesn't hide the later single-wave points, so cut the plot at e = 4 yourself.
- the event study **by wave**.

### 1.4 The robustness table: one row per estimator, one sentence of reconciliation
| Estimator | ATT | 95% CI | Note |
|---|---|---|---|
| TWFE (naive) | 2.73 | [2.58, 2.87] | Biased: uses already-launched servers as controls |
| **Callaway-Sant'Anna (primary)** | **3.69** | **[3.48, 3.89]** | not-yet-launched controls |
| Sun-Abraham | 3.68 | [3.59, 3.77] | |
| Imputation | 3.76 | [3.70, 3.82] | most efficient; assumes parallel trends in all pre-weeks |

**The sentence:** "Three methods built for staggered launches agree at about +3.7 (+7.4%). The older standard method says +2.7 because it compares new adopters against servers that already have the feature, which understates the effect."
Rules: **lead with the primary estimator and pre-commit to it**, show the naive TWFE only to explain why it's not used, and keep CIs in the table, not just stars.

### 1.5 Translating the jargon
| Jargon | Say instead |
|---|---|
| ATT | "average effect on servers that got the feature" |
| Parallel trends | "before launch, the two groups were moving together, so the not-yet-launched servers are a fair stand-in for what would have happened" |
| Forbidden comparisons / TWFE bias | "the old method sometimes uses already-launched servers as the comparison group, which hides part of the effect" |
| Not-yet-treated controls | "servers that hadn't launched yet act as the comparison" |
| Heterogeneity across cohorts | "early-access servers responded about twice as strongly" |

### 1.6 What to say about causality
Even with clean pre-trends, a staggered rollout is **not a randomized experiment**. Say what the timing was driven by (here: early access by sign-up, the other waves by capacity), and name the residual risk (e.g., wave 1 servers are more engaged, so their effect may not generalize). **Your confidence statement should match the design**, not the p-value.

## 2. Study materials (in this order)
1. 📄 ⭐ **Miller (2023), "An Introductory Guide to Event Study Models"** (*Journal of Economic Perspectives* 37(2); free access). Read the sections on the event-study picture, normalization and pre-period "placebo" coefficients: https://www.aeaweb.org/doi/10.1257/jep.37.2.203
2. 📄 **Freyaldenhoven, Hansen, Pérez Pérez & Shapiro, "Visualization, Identification, and Estimation in the Linear Panel Event-Study Design"** (NBER w29170). Read §3, plotting recommendations: sup-t bands and the outcome-mean label: https://www.nber.org/system/files/working_papers/w29170/w29170.pdf
3. 📖 **The Effect, ch. 17 "Event Studies"** (refresher on reading the plot): https://theeffectbook.net/ch-EventStudies.html
4. 🔁 Re-read your **Day 5 lesson §1.1** (the readout skeleton) and **Day 33 §1.4** (why estimators disagree).

## 3. Exercise (written; no code to fill in)
```bash
python learning/day34/readout_numbers.py     # prints the numbers and writes event_study.png
```
Then do [`exercise.md`](exercise.md): write the readout, critique a bad one, redesign the plot, and give a 2-sentence VP answer. Answers go in `learning/day34/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can present a staggered-rollout result as a TL;DR in business units with a CI.
- [ ] I can list 5 rules for an honest event-study plot.
- [ ] I can spot the composition trap at late event times and fix it with a balanced window or a by-wave view.
- [ ] I can explain the gap between TWFE and robust estimators in one non-technical sentence.
- [ ] I state causal confidence according to the design (how timing was chosen), not the p-value.
