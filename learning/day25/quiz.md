# Day 25 quiz: DiD inference

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** A policy is assigned at the state level, and you have 10,000 individuals across 30 states. At what level do you cluster SEs, and why?

<details><summary>Answer</summary>

**State.** That's the level of treatment assignment, and people in the same state share shocks. Clustering by individual (or not at all) treats correlated observations as independent and badly understates the SE (homework: 70% false positives).
</details>

---

**Q2.** What did Bertrand, Duflo & Mullainathan (2004) show?

<details><summary>Answer</summary>

Using placebo laws (with no true effect) on real panel data, standard DiD with conventional SEs found "significant" effects in **up to 45%** of cases, because of serial correlation within states. Clustering by state (with enough states) fixes most of it.
</details>

---

**Q3.** You have 20 clusters, but only 2 are treated. Why might CR1 cluster-robust SEs still be misleading?

<details><summary>Answer</summary>

CR1's validity relies on **many clusters, and especially many treated clusters**. With 2 treated clusters, the treated-side variance is estimated from essentially two values, so it's badly underestimated (homework: 22% FPR). Effective information scales with the number of treated clusters, not the total.
</details>

---

**Q4.** What does the wild cluster bootstrap do?

<details><summary>Answer</summary>

Under the null, it repeatedly **multiplies each cluster's residuals by a random sign** (Rademacher weights), rebuilds the outcome, and re-estimates the test statistic, giving a reference distribution that respects within-cluster correlation. It's more reliable than CR1 with few clusters.
</details>

---

**Q5.** What is diff-diff's rule of thumb for choosing inference based on the number of clusters?

<details><summary>Answer</summary>

**Print the cluster count first. ≥ 50 clusters: cluster-robust SEs. Fewer: wild cluster bootstrap** (`inference="wild_bootstrap"`). With only 1–3 treated units, move to synthetic control or SDiD and permutation or placebo inference.
</details>

---

**Q6.** In the homework, the wild bootstrap had 0.5% FPR with 2 treated states. Is that "better" than 5%?

<details><summary>Answer</summary>

**Not exactly.** It means the test is **conservative**: it rarely gives false positives, but it also has **low power** to detect real effects. With very few treated clusters, no method is great; the design itself is weak. That's why synthetic control or SDiD and honest reporting of uncertainty matter.
</details>

---

**Q7.** Adding state fixed effects to a 2x2 DiD didn't change the ATT. Why?

<details><summary>Answer</summary>

The 2x2 DiD **already differences out time-invariant state differences**: each state's own pre-post change is what's compared. State FEs absorb the same fixed differences, so the estimate is unchanged. (They matter more in unbalanced panels or with time-varying designs.)
</details>

---

**Q8.** A strong individual-level covariate barely changed the SE in Part 2. Explain.

<details><summary>Answer</summary>

The dominant noise is the **state × period shock**, shared by everyone in the state. Individual covariates remove individual noise, which already averages out with 200 people per state, but they can't explain state-level shocks. To shrink the SE you need **more clusters**, or covariates that predict the cluster-level variation (such as pre-period state outcomes).
</details>

---

**Q9.** Which covariate should you NOT add to a DiD of a minimum-wage policy on employment? A) Store size before the policy; B) Store hours after the policy; C) Region; D) Chain.

<details><summary>Answer</summary>

**B.** Store hours after the policy can be **affected by the treatment** (stores may cut hours in response), which makes it a bad control (Day 13). A, C and D are fixed before treatment.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "We rolled out a feature in 4 of our 12 regions and saw +3% engagement, p = 0.01. How confident should we be?"

<details><summary>Model answer</summary>

"First I'd check how the p-value was computed. If it treats users as independent, it's almost certainly far too small, because users in the same region share shocks, so we must cluster by region. But with 12 clusters and only 4 treated, even cluster-robust SEs are unreliable; they tend to over-reject. I'd re-run inference with a **wild cluster bootstrap** by region, and I'd run **placebo tests**: pretend the feature launched in other region combinations or at an earlier date, and see how often we get +3% by chance. I'd also check pre-trends for those regions. If the result survives, I'd report it with the wider bootstrap interval. If the launch plan allows, randomizing more regions, or switching to a user-level randomized test, would give far more power. And with so few treated regions, synthetic DiD is worth comparing as a robustness check."

**What scores well:** spotting the clustering issue, few treated clusters, the wild bootstrap, placebo or permutation inference, pre-trends, and a better design for next time.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 26 |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.1–1.3 and Cameron & Miller §VI, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q6`.
