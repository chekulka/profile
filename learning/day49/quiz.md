# Day 49 quiz: A mock geo-lift test from design to decision

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Why run a placebo ("fake launch") check on the pre-period after forming pairs but before the campaign?

<details><summary>Answer</summary>

It verifies the **design is balanced**: matched pairs shouldn't show a "lift" when nothing happened. Doing it before launch, without peeking at outcomes, means a failed check can still be fixed (re-pair, exclude unstable DMAs). In the homework the placebo was +0.25% (SE 0.28%), consistent with zero.
</details>

---

**Q2 (calculation).** Spend $80,000, value $120, expected sign-ups in treated DMAs 26,600. What is the break-even lift?

<details><summary>Answer</summary>

80,000 / 120 ≈ 667 incremental sign-ups, and 667 / 26,600 ≈ **2.5%**. With an MDE of about 2.2%, the test can detect a campaign that just pays for itself.
</details>

---

**Q3.** Multiple choice: the paired estimate is +3.85% and SDiD is +3.76%. What does their agreement add?

(a) Nothing: one is enough.
(b) Robustness: two different identification approaches (design-based pairing vs. synthetic weighting) give the same answer, so the result isn't an artifact of one method.
(c) Proof that the effect is exactly 3.8%.
(d) It doubles the sample size.

<details><summary>Answer</summary>

**(b).** Cross-checking with a method that has different assumptions guards against method-specific failures. It doesn't prove the exact value, and it doesn't add data.
</details>

---

**Q4 (calculation).** Actual sign-ups in campaign DMAs during the campaign: 27,650. Estimated log lift 0.0377. Compute the incremental sign-ups and the iROAS ($120 value, $80,000 spend).

<details><summary>Answer</summary>

Incremental = 27,650 × (1 − e^(−0.0377)) ≈ 27,650 × 0.0370 ≈ **1,023**. iROAS = 1,023 × 120 / 80,000 ≈ **1.53**. That matches the homework's 1,025 and 1.54 up to rounding.
</details>

---

**Q5.** The pre-registered rule was "scale if iROAS ≥ 1.2 and CI lower bound ≥ 1.0". With iROAS 1.54 (CI 1.30–1.78), what's the decision, and why does pre-registration matter here?

<details><summary>Answer</summary>

**Scale.** Both conditions hold. Because the rule was fixed before results, the decision isn't open to post-hoc reinterpretation in either direction. A skeptic can't move the bar up, and an enthusiast can't lower it after a weak result.
</details>

---

**Q6.** Why are the brand-tracker CIs (awareness +0.3 to +8.5 pp) so much wider than the sign-up CI?

<details><summary>Answer</summary>

Survey outcomes are **binary** and noisy. There are only 120 respondents per DMA-wave, weighting reduces n_eff, and clustering by DMA (40 clusters) inflates the SE further. Sign-ups are aggregate counts measured for the whole market every week. That's why the **primary** decision metric was sign-ups, and the tracker explains *why* (the funnel).
</details>

---

**Q7.** True or false: an iROAS of 1.54 at $80k spend means a $400k national campaign will also return about $1.54 per $1.

<details><summary>Answer</summary>

**False.** Media response typically **saturates**: each extra dollar reaches less responsive audiences or the same people again. The test measured the average return at one spend level. Learning the curve needs varied spend (e.g., a 2× spend arm) or a **media mix model** calibrated with lift tests (Week 9).
</details>

---

**Q8.** Name two reasons to keep a randomized holdout after deciding to scale nationally.

<details><summary>Answer</summary>

Any two of these:
- **Keep measuring** as creative fatigue, competition and seasonality change the effect.
- **Calibrate the MMM** with ongoing lift estimates.
- **Detect saturation** at the higher spend level.
- **Guard against regressions** (e.g., a creative change that stops working).
</details>

---

**Q9.** Consideration rose 5.2 pp while awareness rose 4.4 pp. What story does the funnel tell?

<details><summary>Answer</summary>

The campaign didn't just make people aware: it moved them **mid-funnel**, and conversion from aware to consider improved, which is consistent with the sign-up lift. If awareness had risen but consideration hadn't, the creative would be building recognition without relevance (Day 44). With overlapping CIs, treat the exact ratio cautiously.
</details>

---

**Q10 (interview, answer out loud in 2 minutes).** "Tell me about a measurement project end to end."

<details><summary>Model answer (use your own project details in a real interview)</summary>

"I designed and analyzed a geo-lift test for an $80k brand campaign across 40 markets.
**Plan:** with finance, we set break-even at about a 2.5% sign-up lift and pre-registered the rule: scale if return on ad spend is at least 1.2 with a lower bound of at least 1.
**Design:** I paired markets on 30 weeks of sign-up trajectories and randomized within pairs. A fake-launch check on history showed no spurious lift, and simulations on historical patterns gave an MDE of about 2.2%, below break-even.
**Analysis:** we analyzed by pair, as designed: **+3.9% lift, CI 3.2 to 4.5%**. Synthetic DiD agreed at 3.8%. That's about **1,000 incremental sign-ups, iROAS 1.54 with a CI of 1.30 to 1.78**, so by the rule we agreed in advance, we scaled.
**Funnel:** our brand tracker, with weighting and clustering by market, showed awareness up about 4 points and consideration up about 5, explaining *why* sign-ups rose.
**Next:** I recommended scaling with a randomized holdout and a higher-spend arm, because returns at 5× spend won't equal returns at 1×. That fed into our media mix model."

**What scores well:** a clear STAR arc (situation, task, action, result), decision-first planning, design and power numbers, analysis-matches-design plus a cross-check, money and decision outcome, the brand funnel, and the forward-looking saturation and holdout recommendation.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 50 (Week 8 review) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read the lesson's "lessons inside the case" and redo Parts 2–4 |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q4`.
