# Day 36: Week 6 review quiz (staggered rollouts)

**Pass mark: 12/15.** Answer on paper first, then open the answers.

---

**Q1.** Under what two conditions does static TWFE become badly biased?

<details><summary>Answer</summary>

**Staggered adoption** (cohorts treated at different times) **and treatment effects that vary over time or across cohorts**. With constant effects, TWFE is fine (Day 30: 1.99 vs. truth 2.00). With growing effects it fell to 1.51 vs. 4.20, because already-treated units act as controls.
</details>

---

**Q2 (calculation).** A Bacon decomposition gives three comparison types: treated vs. never (weight 0.6, 2x2 effect 2.0), earlier vs. later (weight 0.3, effect 1.0) and later vs. earlier (weight 0.1, effect −3.0). What is the TWFE estimate?

<details><summary>Answer</summary>

0.6 × 2.0 + 0.3 × 1.0 + 0.1 × (−3.0) = 1.2 + 0.3 − 0.3 = **1.2**. TWFE is exactly this weighted average of 2x2s. The "forbidden" later-vs-earlier comparison drags it down because its control group (the early cohort) is still absorbing a growing treatment effect.
</details>

---

**Q3.** Multiple choice: which comparison is "forbidden"?
(a) a treated cohort vs. never-treated, (b) an early cohort vs. a not-yet-treated later cohort, (c) a later cohort vs. an already-treated earlier cohort, (d) the never-treated vs. itself.

<details><summary>Answer</summary>

**(c).** Once the earlier cohort is treated, its outcome changes include treatment effects. Using it as a "control" subtracts those effects from the later cohort's estimate. (b) is a valid comparison: the later cohort is still untreated during that window.
</details>

---

**Q4.** What is ATT(g, t), and why is it the building block of Callaway & Sant'Anna?

<details><summary>Answer</summary>

The average effect for cohort g (first treated at g) at calendar time t. Each one is estimated as a **clean 2x2** against never- or not-yet-treated units from base period g − 1, so no forbidden comparisons enter. You then choose an aggregation explicitly (overall, by event time, by cohort) instead of letting regression weights choose for you.
</details>

---

**Q5 (calculation).** Two cohorts in the first post year: cohort 2004 (n = 20) with ATT −0.10 and cohort 2006 (n = 40) with ATT −0.04. What is the group-size-weighted average effect?

<details><summary>Answer</summary>

(20 × −0.10 + 40 × −0.04) / 60 = (−2.0 − 1.6) / 60 = **−0.06**. CS aggregations are exactly such explicit, interpretable weighted averages, and this is how you reproduced the stacked estimate on Day 35.
</details>

---

**Q6.** True or false: if the classic event-study regression (unit FE, time FE, leads and lags) shows a non-zero lead, parallel trends must be violated.

<details><summary>Answer</summary>

**False.** With staggered adoption and heterogeneous effects across cohorts, leads are **contaminated** by effects from other relative periods (Sun & Abraham). Day 32 showed a fake pre-trend of **1.30** when the truth was 0. Re-estimate with SA or CS before concluding anything about the design.
</details>

---

**Q7.** Describe the Sun-Abraham interaction-weighted estimator in two steps.

<details><summary>Answer</summary>

(1) Estimate **cohort × relative-time** effects in a saturated regression with clean controls (never-treated or last-treated). (2) Average across cohorts at each relative time, **weighted by each cohort's share** at that relative time. Each event-time estimate then uses only its own information.
</details>

---

**Q8 (calculation).** Imputation: a treated unit has α̂ᵢ = 10.0 (from its untreated periods), λ̂ₜ = 3.0 for this period, and observed Y = 15.5. What is τ̂ᵢₜ?

<details><summary>Answer</summary>

Ŷ(0) = 10.0 + 3.0 = 13.0, so τ̂ = 15.5 − 13.0 = **2.5**. Averaging these τ̂ᵢₜ over treated observations gives the imputation ATT. On Day 33 your 4-line version matched diff-diff to 6 decimals.
</details>

---

**Q9.** Imputation and two-stage DiD produced identical point estimates but SEs of 0.035 and 0.198. What's going on, and what should a readout say?

<details><summary>Answer</summary>

They're algebraically the same estimator. The difference is the **variance formula**: diff-diff's imputation uses the BJS conservative variance, while two-stage uses a GMM sandwich that accounts for the first stage. A readout should **name the variance estimator** and not treat the two SEs as competing estimates of the same thing.
</details>

---

**Q10 (calculation).** Periods 0–9, cohorts first treated at 3, 5 and 7, stacked DiD with κ_pre = 2 and κ_post = 3. Which cohorts survive, and what does the estimate target?

<details><summary>Answer</summary>

**Cohorts 3 and 5.** Cohort 7 would need period 10. The estimate targets the **trimmed aggregate ATT**: surviving cohorts at e = 0–3 only. On Day 33 it gave 5.72 vs. its own truth of 5.67, while the full-sample ATT was 6.20. Lower, but not biased.
</details>

---

**Q11.** The event study rises from +2.3 at launch to +6.7 at week 6, and weeks 5–6 come only from wave 1. A PM says "it's still accelerating". Your answer?

<details><summary>Answer</summary>

That's the **composition trap**: the last points average a different set of units (early-access power users, whose effect is about 2.4× larger). Compare on a **balanced window** (`balance_e=4`, plotted for e ≤ 4: +2.6 → +4.5, so some growth is real) or show the effect **by wave**. Don't forecast from the single-wave tail.
</details>

---

**Q12 (calculation).** An event-study plot has 6 pre-period points with pointwise 95% CIs. Treating them as independent with no true pre-trend, what's P(at least one looks significant)?

<details><summary>Answer</summary>

1 − 0.95⁶ ≈ **0.26**. That's why one starred pre-period isn't a verdict: use simultaneous (sup-t) bands or a joint test, and remember pre-trends power (Day 27).
</details>

---

**Q13.** On mpdta, imputation gave −0.048 and CS −0.040. Which disagreement category is this, and what's the evidence?

<details><summary>Answer</summary>

An **assumption** gap. On a universal base, treated counties sit about **+0.025** above e = −1 at e = −3 and −2, so they were drifting down before treatment. CS anchors on g − 1; imputation fits Y(0) on all pre-years, so it absorbs that drift into a more negative effect. Next step: a sensitivity analysis (Honest DiD, Week 7).
</details>

---

**Q14.** How did you prove that stacked (−0.029) vs. CS (−0.040) on mpdta was an *estimand* gap?

<details><summary>Answer</summary>

By computing CS on the **same estimand**: the n-weighted average of ATT(g, t) for waves 2004 and 2006 at e = 0–1, with never-treated controls. It equals stacked **exactly (−0.0288)**. Once you align the estimand and the control group, the gap disappears.
</details>

---

**Q15 (interview, answer out loud in 3 minutes).** "We rolled out a new recommendation feed to our 50 regional markets in 5 waves over 6 months. Leadership wants to know if it increased weekly engagement, and the analyst's TWFE regression says +1%. Walk me through what you'd do."

<details><summary>Model answer (pulls together Week 6)</summary>

"**Step 1, question the +1%.** With staggered waves, TWFE mixes in comparisons that use already-launched markets as controls. If the effect grows over time, that biases it, often toward zero, sometimes past it. I'd run a **Bacon decomposition** to see how much weight sits on those forbidden comparisons.
**Step 2, primary estimate.** I'd use **Callaway-Sant'Anna** with not-yet-launched markets as controls, chosen in advance. It gives clean ATT(g, t)s that I aggregate into an overall effect, an event study and a by-wave view.
**Step 3, validity.** I'd check how wave timing was chosen. Pre-launch coefficients from a **robust** event study (not leads and lags in TWFE), shown with simultaneous bands, plus pre-trends power so we know what we could detect. With only 50 markets clustered at the market level, I'd use wild-bootstrap inference.
**Step 4, robustness table.** Sun-Abraham, imputation (more efficient, stronger pre-trend assumption) and stacked (fixed window). I'd classify every gap as estimand, control group, assumption or noise. If imputation differs, that's a pre-trend signal I'd follow up with Honest DiD.
**Step 5, readout.** One number in engagement units with a CI. An event-study plot annotated with which waves feed each week, so the late points aren't read as acceleration. One sentence on why TWFE differs. The by-wave caveat if early waves were self-selected. A recommendation, ideally a randomized holdout for the next launch."

**What scores well:** doubting TWFE for the right reason, a pre-committed robust primary estimator, honest pre-trend checks, the right inference for 50 clusters, a robustness table with *classified* gaps, the composition caveat, and a decision-oriented close.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 14–15 | Week 6 mastered 🏹 On to Week 7: sensitivity and few treated units |
| 12–13 | Pass. Revisit the days for the questions you missed |
| ≤ 11 | Spend next weekend re-doing the days you missed |

Record your score in `learning/day36/answers.md`, e.g. `Week 6 review: 13/15, missed Q10, Q12`.
