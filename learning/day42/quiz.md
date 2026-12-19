# Day 42 quiz: Geo-lift case study

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Why analyze log sign-ups in a geo test where markets differ 3–4× in size?

<details><summary>Answer</summary>

Campaign effects are naturally **proportional** (+6% in big and small markets alike), so in logs the effect is one number and comparable across markets. National trends also hit markets roughly proportionally, so trends are parallel in logs, not levels. In levels, big markets dominate both the effect and the noise.
</details>

---

**Q2.** The DiD pre-period placebo passed (p = 0.25), yet DiD estimated −1.3% for a true +6% lift. How?

<details><summary>Answer</summary>

A passing placebo only means no *detectable* divergence over the 8 fake weeks. It has **limited power** (Day 27) and says nothing about divergence that happens **during** the campaign window. The 4 biggest markets load on national demand trends differently from the average holdout, so their counterfactual path differed from the holdout average when those trends moved.
</details>

---

**Q3.** Multiple choice: what is the root cause of the problem in this case?
(a) Too few weeks, (b) the business chose the treated markets (the biggest) instead of randomizing, (c) using a wild bootstrap, (d) the log transform.

<details><summary>Answer</summary>

**(b).** Non-random market selection breaks the "holdouts are a fair comparison" logic. Estimators like SDiD can repair much of it, but the best fix is **design**: randomize (stratified by size) which markets get the campaign (Week 8).
</details>

---

**Q4.** Which SDiD diagnostics did you check, and what did they show?

<details><summary>Answer</summary>

**In-time placebos** (fake launch weeks 14, 18 and 22): +0.013, +0.005 and +0.000 log points, all near zero, so no spurious "effect" before the campaign. **Weight concentration**: about 17 effective holdout markets, so no single market drives the result. Plus the SE (0.008) and the closeness to truth (5.5% vs. 6.0%).
</details>

---

**Q5 (calculation).** Post-period sign-ups in the campaign markets totaled 16,300, and the estimated log lift is 0.054. How many sign-ups were incremental?

<details><summary>Answer</summary>

Incremental = actual × (1 − e^(−0.054)) = 16,300 × (1 − 0.9474) ≈ 16,300 × 0.0526 ≈ **857**. The counterfactual is actual / e^(0.054) ≈ 15,443, and the difference is the campaign's contribution. (The homework's exact figure is 850.)
</details>

---

**Q6 (calculation).** 850 incremental sign-ups, value $120 each, spend $60,000. What are the iROAS and the cost per incremental sign-up?

<details><summary>Answer</summary>

iROAS = 850 × 120 / 60,000 = 102,000 / 60,000 = **1.70**. Cost per incremental sign-up = 60,000 / 850 ≈ **$70.6**. Since $70.6 < $120 per sign-up, the campaign paid for itself.
</details>

---

**Q7.** Why report the confidence interval on iROAS, not just the point estimate?

<details><summary>Answer</summary>

Budget decisions depend on whether iROAS clears **break-even (1.0)**. A point estimate of 1.7 with a CI of 0.6–2.8 means something very different from 1.7 with 1.2–2.2. Here the low end (1.20) is above 1, so even a pessimistic reading says the campaign paid for itself.
</details>

---

**Q8 (calculation).** Break-even: the counterfactual is 15,450 sign-ups, spend $60,000, value $120. What lift (%) is needed for iROAS = 1?

<details><summary>Answer</summary>

Needed incremental = 60,000 / 120 = 500 sign-ups, and 500 / 15,450 ≈ **3.2%**. This break-even lift is the number to design the next test around: the test must be powered to detect lifts near 3%, or it can't answer "did it pay?"
</details>

---

**Q9.** Name three threats to this readout that the estimator can't fix.

<details><summary>Answer</summary>

Any three of these:
- **National spillover**: TV or podcast reaching holdout markets, which makes it an underestimate.
- **Concurrent events** in the 4 big markets (a local promo, a competitor exit).
- **Short window**: 8 weeks misses lagged brand effects (likely an underestimate) and novelty.
- **The value-per-sign-up assumption** ($120 may differ for campaign-driven sign-ups).
- **Generalizability**: the biggest markets may not respond like the rest.
</details>

---

**Q10 (interview, answer out loud in 2 minutes).** "Our brand campaign ran in 4 markets we chose. Did it pay for itself, and how would you run the next one?"

<details><summary>Model answer</summary>

"**Analysis.** Because the four markets were our biggest, I'd work in log sign-ups so the effect is a percentage, and I wouldn't trust a simple comparison with the average holdout. Big markets follow different national trends, and here a plain DiD actually showed a *negative* effect even though its pre-period check passed. I'd use **synthetic difference-in-differences**, which weights the holdout markets whose trends match the big ones. It estimates **about +5.5%**, roughly 850 incremental sign-ups. Fake launch dates show no effect, and the weights spread over about 17 markets.
**Money.** At $120 per sign-up and $60k spend, iROAS is about **1.7, with a CI of roughly 1.2–2.2**, so even the pessimistic end clears break-even. Caveats: national media may have reached holdouts, so this is if anything an underestimate, and 8 weeks misses longer brand effects.
**Next time.** Randomize which markets get the campaign, stratified by size. Size it to detect about a 3% lift, since that's break-even. Pre-register SDiD or time-based regression as the analysis, and keep a clean holdout for several weeks after the flight to capture lagged effects."

**What scores well:** logs, recognizing selection bias and DiD's failure, SDiD with diagnostics, a dollars-and-CI answer (iROAS vs. break-even), honest caveats with their direction, and a concrete randomized and powered design.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 43 (Week 7 review) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read the lesson's "lessons inside the case" and redo Parts 2–4 |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q8`.
