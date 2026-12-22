# Day 45 quiz: Survey-based DiD

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1 (calculation).** Weighted aided awareness in campaign regions goes from 42% (pre) to 51% (post), and in control regions from 40% to 44%. What is the DiD estimate?

<details><summary>Answer</summary>

(51 − 42) − (44 − 40) = 9 − 4 = **+5 pp**. The control regions' +4 pp captures the general trend (seasonality, other marketing), and the campaign gets credit only for the extra 5 pp.
</details>

---

**Q2.** Why did a recruitment shift toward young respondents in campaign regions (only) bias the unweighted DiD upward?

<details><summary>Answer</summary>

Young people are more aware regardless of the campaign. The shift raised campaign regions' post-period awareness **mechanically**, at the same time as the campaign, so it's a time-varying confounder in one arm. DiD can't difference it out; weighting to the population age mix can.
</details>

---

**Q3 (calculation).** The young share rose by 15 pp in campaign regions only, and young respondents are 20 pp more aware. What's the approximate bias in the unweighted DiD?

<details><summary>Answer</summary>

0.15 × 0.20 = **+3 pp**, matching the homework (unweighted 8.1 vs. truth 5.0). Composition shift × outcome gap is a handy back-of-envelope check for any composition change.
</details>

---

**Q4.** Multiple choice: a recruitment shift that happens equally in campaign AND control regions at wave 5 would:
(a) bias DiD upward, (b) bias DiD downward, (c) cancel out in DiD (both arms move equally), (d) make DiD impossible.

<details><summary>Answer</summary>

**(c).** DiD removes changes common to both arms. The level estimates for each arm are still affected, and so are any cross-sectional readouts, but the **difference in changes** isn't.
</details>

---

**Q5.** Why cluster at the region level in this design?

<details><summary>Answer</summary>

Treatment is **assigned by region**, and respondents in a region share local shocks (media, events), so their answers are **correlated**. Treating 150 respondents per cell as independent overstates the information. The rule (Day 25): cluster at the level of treatment assignment.
</details>

---

**Q6.** The homework SEs were 1.30 (iid), 1.55 (weighted) and 1.86 (weighted + PSU). Explain each step up.

<details><summary>Answer</summary>

1.30 → 1.55: **unequal weights** reduce the effective sample size (deff from weighting, Day 44). 1.55 → 1.86: **within-region correlation** (clustering): a shared region shock moves all of a region's respondents together. Both are real and both belong in the reported CI.
</details>

---

**Q7.** True or false: with 20 regions (8 treated), the cluster-robust SE is always trustworthy.

<details><summary>Answer</summary>

**False.** With few clusters, and few *treated* clusters, cluster-robust (CR1) SEs can be too small (Day 25: false-positive rates far above 5%). Cross-check with the **wild cluster bootstrap** or permutation over regions, and report the number of clusters.
</details>

---

**Q8.** What does `aggregate_survey(..., by=["region", "wave"])` return, and why is it useful?

<details><summary>Answer</summary>

A **region × wave panel** of design-weighted cell means (with SEs and n_eff per cell), plus a **second-stage SurveyDesign** that clusters on region and carries population weights. That panel plugs directly into staggered estimators (CS, SA, imputation) and few-unit ones (SDiD), which need panel data, not microdata.
</details>

---

**Q9.** The campaign raised awareness 5 pp. Name two more analyses before telling the CMO "it worked".

<details><summary>Answer</summary>

Any two of these:
- An **event study by wave** with a pre-trend check (and Honest DiD if it's shaky).
- **The same DiD on consideration and intent** (awareness alone may not convert).
- **Wild-bootstrap or permutation inference** given 20 clusters.
- **Sensitivity to weighting choices** (trimmed vs. untrimmed weights).
- **Spillovers**: national media reaching control regions, which would make it an underestimate.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "We ran a brand campaign in 8 of 20 regions and we have a monthly brand tracker. How would you measure the campaign's impact on awareness?"

<details><summary>Model answer</summary>

"I'd run a difference-in-differences on the tracker: compare the change in awareness in the campaign regions before vs. after launch with the change in the other 12 regions, which nets out seasonality and national trends.
Three survey-specific things. **First, weights:** the tracker is an opt-in panel whose composition drifts. If recruitment shifted in the campaign regions, say toward younger people who are more aware anyway, the raw numbers would show fake lift. So I'd rake each wave to the population and run the DiD with those weights. **Second, clustering:** the campaign is assigned by region and people in a region share local shocks, so standard errors must be clustered by region. With 20 regions, I'd cross-check with a wild cluster bootstrap. **Third, aggregation:** I'd aggregate to a region-by-month panel with design-based cell means. That lets me plot an event study to check pre-trends, and use a staggered or synthetic-DiD estimator if the rollout wasn't simultaneous or only a few regions were treated.
I'd report the lift in percentage points with an honest interval, do the same for consideration and intent, and note that national media spilling into control regions would make it an underestimate."

**What scores well:** DiD logic, weights for composition drift, clustering at the assignment level with a few-clusters caveat, the region × wave panel for event studies and modern estimators, funnel metrics, and the spillover direction.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 46 (incrementality and geo-lift tests: design) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.4 and diff-diff tutorial 17, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q7`.
