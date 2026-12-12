# Day 35 quiz: Reconciling estimators on a real staggered rollout (mpdta)

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** In `mpdta`, the outcome is log teen employment. CS gives ATT = −0.040. What does that mean in plain words?

<details><summary>Answer</summary>

Counties that raised their minimum wage had **about 4% lower teen employment** (exp(−0.040) − 1 ≈ −3.9%) than they would have without the increase, averaged across all treated county-years. With a log outcome, small coefficients are approximately percentage changes.
</details>

---

**Q2.** The Bacon decomposition puts 86% of TWFE's weight on treated-vs-never comparisons. What does that predict, and was it right?

<details><summary>Answer</summary>

It predicts TWFE **won't be far from the robust estimators**, because only about 5% of the weight is on forbidden later-vs-earlier comparisons. It was right: TWFE −0.037 vs. CS −0.040. Bacon is a quick diagnostic for whether TWFE bias is likely to matter, though you still report the robust estimator.
</details>

---

**Q3.** Multiple choice: CS and Sun-Abraham agree to 4 decimals on mpdta. The best interpretation:
(a) proof that parallel trends holds, (b) expected, since both are heterogeneity-robust with the same never-treated controls, so it's a consistency check, not proof of identification, (c) a sign one of them is misconfigured, (d) both must be biased the same way by TWFE.

<details><summary>Answer</summary>

**(b).** Both build clean comparisons against never-treated units, so on a balanced panel without covariates they target the same thing. Agreement rules out coding and estimator errors, but **every estimator here shares the parallel-trends assumption**, so agreement can't validate that assumption.
</details>

---

**Q4.** Why is imputation (−0.048) more negative than CS (−0.040) on mpdta?

<details><summary>Answer</summary>

On a universal base, treated counties sit about **+0.025 above their e = −1 level at e = −3 and −2**: they were already drifting down relative to controls. CS anchors each comparison on year g − 1, so it ignores that earlier drift. Imputation fits Y(0) using **all** untreated years, so its counterfactual sits higher and the estimated effect is more negative. It's an **assumption** gap (parallel trends over all pre-periods vs. from g − 1 on), not noise.
</details>

---

**Q5 (calculation).** Stacked DiD with κ_pre = κ_post = 1 on 2003–2007 data with waves 2004, 2006 and 2007: which waves are kept?

<details><summary>Answer</summary>

**2004 and 2006.**
- 2004 needs 2003–2005 ✓.
- 2006 needs 2005–2007 ✓.
- 2007 needs 2006–2008 ✗, because 2008 isn't in the data.

The homework printed `kept waves [2004, 2006]`.
</details>

---

**Q6.** Stacked gave −0.029 and CS overall gave −0.040. What did you do to show the gap was purely the estimand?

<details><summary>Answer</summary>

Computed CS on the **same estimand**: the n-treated-weighted average of ATT(g, t) for g ∈ {2004, 2006} and e ∈ {0, 1}. It's **−0.0288, identical to stacked** once both use never-treated controls. The stacked number is lower in magnitude because it excludes e = 2–3, where effects are largest (−0.137, −0.101).
</details>

---

**Q7.** Classify each gap as estimand, control group, assumption or noise: (i) TWFE vs. CS, (ii) stacked vs. CS overall, (iii) imputation vs. CS, (iv) stacked with not-yet-treated (−0.032) vs. stacked with never-treated (−0.029).

<details><summary>Answer</summary>

- (i) **Weighting/estimand.** TWFE's implicit weights include some forbidden comparisons; the gap is small here.
- (ii) **Estimand**: trimmed waves and event times.
- (iii) **Assumption**: how much pre-period history the counterfactual relies on.
- (iv) **Control group.**

Naming the category of each gap is what makes a robustness table convincing rather than confusing.
</details>

---

**Q8.** True or false: the CS event study shows a pre-period coefficient of +0.031 at e = −3 (varying base), so the design is invalid and the analysis should be dropped.

<details><summary>Answer</summary>

**False.** It's a warning sign, not a verdict. With the varying base, pre-period estimates are period-to-period changes, and one marginal value among several can arise by chance (Day 34 Q6). The right move is a **sensitivity analysis** (Honest DiD, Week 7: how big a violation would overturn the result?) plus reporting the imputation-vs-CS gap transparently.
</details>

---

**Q9.** Name three threats specific to this design that no estimator choice fixes.

<details><summary>Answer</summary>

Any three of these:
- **Policy endogeneity**: states raise minimum wages when their labor markets are strong, or in response to trends.
- **State-level shocks** coinciding with adoption (treatment is assigned by state; cluster accordingly).
- **Spillovers** to neighboring untreated counties (teens commuting, firms relocating).
- **Composition and measurement** of teen employment (log of a small base is noisy).
- Few early-treated units (only 20 counties in 2004).

Estimators fix *comparison* problems, not *design* problems.
</details>

---

**Q10 (interview, answer out loud in 2 minutes).** "You ran five DiD estimators on a staggered policy and got −0.029 to −0.048. Your stakeholder asks which one is right. Answer."

<details><summary>Model answer</summary>

"They mostly answer slightly different questions, so first I'd line them up. Callaway-Sant'Anna is my pre-registered primary estimate: about −4%, CI roughly −1.6% to −6.2%. Sun-Abraham gives the identical number, which is a good consistency check. The plain regression is close at −3.6%, and the Bacon decomposition explains why: 86% of its weight is on clean comparisons. The stacked estimate of −2.9% isn't a disagreement: it covers only the first two years after adoption for the two earliest waves. When I compute Callaway-Sant'Anna on exactly that window, I get the identical −2.9%. The one real disagreement is imputation at −4.7%. It leans on earlier pre-treatment years, when treated counties were already trending down, so it's a signal about parallel trends rather than noise. So my answer: about −4%, with a range of −4% to −5% depending on how much pre-period history we trust. I'd add a formal sensitivity analysis showing how large a trend violation would be needed to erase the effect."

**What scores well:** a primary estimate stated up front, each gap classified (estimand, weighting, assumption), the exact stacked-vs-CS reproduction, honest handling of the pre-trend signal, and a concrete next step.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 36 (Week 6 review) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson "The reconciliation story" and redo homework Parts 3–4 |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q7`.
