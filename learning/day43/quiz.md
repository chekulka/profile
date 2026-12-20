# Day 43: Week 7 review quiz (sensitivity and few treated units)

**Pass mark: 12/15.** Answer on paper first, then open the answers.

---

**Q1.** In Honest DiD, what does M = 0 recover under relative magnitudes, and what does the breakdown value M̄ tell you?

<details><summary>Answer</summary>

M = 0 means post-period violations are zero, so you get the **ordinary DiD** point estimate and CI. **M̄** is the smallest M at which the robust CI includes zero: how large post-treatment violations (relative to the worst pre-period one) must be to overturn the conclusion.
</details>

---

**Q2 (calculation).** θ̂ = −0.080 averages 4 post periods, and the largest pre-period change is 0.02. What is the RM identified set at M = 0.5?

<details><summary>Answer</summary>

Half-width = 2.5 × M × 0.02 = 2.5 × 0.5 × 0.02 = 0.025, so the set is **[−0.105, −0.055]**. The factor 2.5 is the average of (k + 1) over k = 0..3, because allowed violations accumulate period by period.
</details>

---

**Q3.** Multiple choice: which restriction fits a worry that treated counties were on a smoothly diverging trend before the policy?
(a) Relative magnitudes, (b) smoothness, (c) neither: use a pre-trend test, (d) M = 0.

<details><summary>Answer</summary>

**(b) Smoothness**, which extrapolates the pre-trend and bounds how much its slope can change. Relative magnitudes suits shock-like confounding. On mpdta, smoothness gave M̄ ≈ 0.005, i.e., fragile to a bending trend.
</details>

---

**Q4 (calculation).** Synthetic = 0.6·A + 0.4·B. In a post year, A = 50, B = 70 and the treated unit = 48. What's the effect?

<details><summary>Answer</summary>

Synthetic = 30 + 28 = **58**, so the effect = 48 − 58 = **−10**. That's one point on the gap plot; the ATT averages these gaps over post periods.
</details>

---

**Q5.** You have 19 donor markets. What's the smallest possible in-space placebo p-value, and why does it matter?

<details><summary>Answer</summary>

**1/20 = 0.05.** Even if the treated market is the most extreme of all 20 units, p can't go below 0.05. Small donor pools make permutation inference coarse, which is a design consideration for geo tests.
</details>

---

**Q6.** Why does SDiD survive a level shift that breaks synthetic control?

<details><summary>Answer</summary>

SDiD includes **unit fixed effects**, so the weighted controls only need to match the treated unit's **trend**; the constant level gap is absorbed. SC has no intercept and must match **levels** with convex weights, which is impossible for a unit above all donors. Day 39: +60 shift, SC +23.6 vs. SDiD −22.05.
</details>

---

**Q7 (calculation).** The SDiD weighted cells are: treated post 40, treated λ-weighted pre 52, controls ω-weighted post 61, controls ω-λ-weighted pre 66. What is τ̂?

<details><summary>Answer</summary>

τ̂ = (40 − 52) − (61 − 66) = −12 − (−5) = **−7**. SDiD is a DiD on ω- and λ-weighted cells.
</details>

---

**Q8.** State the single identifying assumption of triple differences.

<details><summary>Answer</summary>

The **bias in the two DiDs is equal**: any shock specific to the treated region hits eligible and ineligible units the same way. Equivalently, parallel trends holds for the **eligible-minus-ineligible gap** across regions. Each DiD may be biased on its own.
</details>

---

**Q9.** True or false: with a continuous treatment, plain parallel trends lets you claim that raising every unit's dose from 1 to 3 would increase the outcome by ATT(3) − ATT(1).

<details><summary>Answer</summary>

**False.** Plain parallel trends identifies **ATT(d) for units that chose d**. Comparing doses mixes in selection (high-dose units may respond differently). The causal slope needs **strong parallel trends** (Callaway, Goodman-Bacon & Sant'Anna).
</details>

---

**Q10 (calculation).** The direct effect is +3.0. 25% of controls are exposed to a spillover of +2.0. What does naive DiD estimate, approximately?

<details><summary>Answer</summary>

Bias ≈ −0.25 × 2.0 = −0.5, so naive ≈ **2.5**. The fix: exposure rings with far-away controls, reporting the spillover itself.
</details>

---

**Q11.** A colleague reports "SC effect +37 (+16%)!" with pre-period RMSPE 24 and placebo p = 0.13. What do you say?

<details><summary>Answer</summary>

The **pre-fit is poor**, so synthetic control never tracked the treated unit (likely a level gap outside the donors' range), and the placebo can't distinguish the result. Don't report it. Use SDiD, show in-time placebos, and give an approximate interval. In Day 41 the SDiD answer was +12.6 (+5.4%).
</details>

---

**Q12.** In the geo-lift case, the DiD pre-period placebo passed (p = 0.25) but DiD was wrong (−1.3% vs. +6%). Give two reasons.

<details><summary>Answer</summary>

(1) **Low power**: a short placebo window can't detect modest divergence (Day 27). (2) The divergence came from **national trends moving during the campaign**, which the biggest markets ride differently from the average holdout, so pre-period checks can't see it. Root cause: **non-random market selection**.
</details>

---

**Q13 (calculation).** 900 incremental sign-ups, value $100 each, spend $75,000. What are the iROAS and the cost per incremental sign-up? Did it pay off?

<details><summary>Answer</summary>

iROAS = 900 × 100 / 75,000 = **1.2**. Cost per incremental = 75,000 / 900 ≈ **$83**, below the $100 value, so yes. But check whether the **CI's lower end** stays above 1.0 before calling it a clear win.
</details>

---

**Q14.** Why use log outcomes in geo tests with markets of very different sizes?

<details><summary>Answer</summary>

Campaign effects and national trends are roughly **proportional**, so in logs the effect is a single % and trends are comparable across market sizes. In levels, big markets dominate, and parallel trends in levels is implausible.
</details>

---

**Q15 (interview, answer out loud in 3 minutes).** "We launched a new creator program in 3 countries, chosen by the partnerships team. Leadership asks: did it raise creator retention, how sure are we, and how should we measure the global rollout?"

<details><summary>Model answer (pulls together Week 7)</summary>

"**Design reality:** 3 treated countries, picked by the business rather than randomly, so this is a few-treated-unit quasi-experiment with possible selection.
**Estimator:** I'd model country-level retention, in logs or rates, with **synthetic DiD**. It weights untreated countries whose pre-launch retention *trends* match, allows level differences (the chosen countries may be our biggest), and uses time weights. If the treated countries sit inside the donors' range and the pre-period is long, **synthetic control** is a cross-check, reported with its pre-fit.
**Inference and checks:** with 3 treated units, **placebo-based** intervals, which I'd call approximate. **In-time placebos** with fake launch dates should show ~0. Look at the donor-weight spread and leave-one-out on the top donors. If I also run an event-study DiD, I'd add **Honest DiD**: 'the effect holds unless post-launch confounding exceeds X times the largest pre-launch deviation.'
**Threats:** **spillovers**, since creators collaborate across borders, which would make it an underestimate; concurrent country events; and maybe a **triple difference** using non-eligible creators in the same countries to net out country shocks.
**Readout:** the effect in percentage points of retention with an approximate interval, the conditions it depends on, and a decision.
**Global rollout:** randomize the rollout order across countries, stratified by size and region, with cluster-level holdouts, powered for the minimum effect that justifies the program's cost."

**What scores well:** recognizing selection and few-unit inference, SDiD with SC as a cross-check, in-time placebos and weight diagnostics, Honest DiD language, spillovers and DDD as threats and fixes, and a randomized, powered rollout design.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 14–15 | Week 7 mastered 🏹 On to Week 8: brand and incrementality measurement |
| 12–13 | Pass. Revisit the days for the questions you missed |
| ≤ 11 | Spend next weekend re-doing the days you missed |

Record your score in `learning/day43/answers.md`, e.g. `Week 7 review: 13/15, missed Q2, Q9`.
