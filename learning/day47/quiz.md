# Day 47 quiz: Powering a lift test

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Why do geo-lift tests usually need simulation-based power analysis?

<details><summary>Answer</summary>

The SE depends on market heterogeneity, trend drift (factor structure), serial correlation, few clusters and the chosen estimator (e.g., SDiD). Textbook formulas don't capture these. Simulating the **planned design and analysis** on realistic data, ideally resampled from history, gives an honest power estimate.
</details>

---

**Q2.** In a power simulation, what is "size", and why check it?

<details><summary>Answer</summary>

**Size** is the rejection rate when the true effect is **zero**: the real false-positive rate. It should be close to α (0.05). In the homework, DiD with 4 treated markets had size **0.135**, so its "power" is inflated by over-rejection. Always report both.
</details>

---

**Q3.** Multiple choice: with drifting national trends, what happened to power when the campaign went from 4 to 12 weeks?
(a) It rose sharply, (b) roughly flat (0.59 → 0.60), (c) it fell to zero, (d) it doubled.

<details><summary>Answer</summary>

**(b).** Diverging market trends don't average out with more weeks; they accumulate. Duration only helped when the noise was purely week-to-week (0.79 → 0.99).
</details>

---

**Q4.** Your historical data shows markets' sign-ups drift apart over months. Name two levers that will improve power more than running longer.

<details><summary>Answer</summary>

Any two of these:
- **More markets** (Part 1: 20 → 80 raised power from 0.41 to 0.77).
- **Matched pairs on pre-period trajectories** (Day 46), which cancels shared drift within pairs.
- An estimator that models drift, like **SDiD**.
- A **less noisy or closer-to-campaign metric**.
</details>

---

**Q5 (calculation).** The simulated SE of your planned test is 0.012 (log points). What's the MDE at 80% power, and can the test answer "did it pay?" if break-even is a 2.5% lift?

<details><summary>Answer</summary>

MDE ≈ 2.8 × 0.012 = 0.0336 log points ≈ **3.4%**. Since 3.4% > 2.5%, a campaign that just pays for itself would often be missed. **Not adequate**: redesign with more markets, pairing or a better metric, or agree a different decision rule in advance.
</details>

---

**Q6.** For a fixed number of markets, what treated fraction maximizes power for a simple DiD, and why?

<details><summary>Answer</summary>

**About 50/50.** The variance of a difference in means is proportional to 1/n_T + 1/n_C, which is minimized when the groups are equal. Business constraints often force fewer treated markets; then expect lower power, and watch the size problem with few treated clusters.
</details>

---

**Q7.** With 4 of 40 markets treated, why did clustered DiD over-reject while SDiD didn't?

<details><summary>Answer</summary>

Cluster-robust SEs rely on many **treated** clusters. With 4, they're too small, so false positives run around 13.5% (Day 25). SDiD's placebo-based variance and its unit and time weights better capture the drift between markets: size 0.075 and power 0.90 in the homework (40 simulations, so approximate).
</details>

---

**Q8.** True or false: a power simulation that uses i.i.d. normal noise is a good default for planning a geo test.

<details><summary>Answer</summary>

**False.** I.i.d. noise ignores serial correlation and market drift, which dominate geo-test noise, so it **overstates power**, sometimes badly (Part 2). Prefer data generators fitted to or **resampled from your historical market data** (GeoLift-style: run placebo "tests" on past periods).
</details>

---

**Q9.** Fill in the test-plan sentence: what are the four numbers leadership needs from a power analysis?

<details><summary>Answer</summary>

(1) **Power** at the planned lift. (2) The **MDE** (the lift detectable with 80% power). (3) The **size** (false-positive rate) of the analysis. (4) A comparison to the **break-even lift**. Plus the design inputs: number of markets, treated count, weeks and estimator.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Marketing wants to test a new podcast campaign. Budget allows 6 treated markets for 6 weeks. Is that enough?"

<details><summary>Model answer</summary>

"I'd answer that with a power simulation on our own history, not a rule of thumb.
First, the target: break-even. If the campaign costs X and a sign-up is worth Y, we need roughly a Z% lift to pay off, so the test must detect about Z%.
Then I'd simulate the exact plan: 6 treated markets chosen by matched pairs from our 40, six campaign weeks, and the analysis we'd actually run, likely synthetic DiD given so few treated markets. I'd do it by replaying past periods with a fake lift injected, and count how often we detect it. I'd also run it with **zero** lift, to make sure the analysis doesn't give false positives much more than 5% of the time. With only 6 treated markets, standard clustered DiD often does.
If the MDE comes out above break-even, longer isn't automatically better: if our markets drift apart over time, extra weeks don't help much. I'd rather add treated markets, pair them more tightly, or switch to a less noisy outcome like branded search.
Then I'd give marketing a one-paragraph plan: power, MDE, false-positive rate, and whether the test can tell us if the campaign paid for itself."

**What scores well:** anchoring on break-even, simulating the actual design and estimator on historical data, checking size, the few-treated-markets caveat, knowing when duration helps, and clear alternatives.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 48 (Friday: communicating brand measurement) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.4 and the diff-diff power tutorial, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q5`.
