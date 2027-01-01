# Day 55 written exercise

## Scenario
Podcasts got **$1.2M** last year. Leadership sees three different ROIs (revenue per $1):

| Source | Podcast ROI | Notes |
|---|---|---|
| Attribution dashboard (last-touch, promo-code and UTM clicks) | **0.4** | Only counts listeners who typed the promo code or clicked a tracked link |
| MMM (uncalibrated, 2 years weekly) | **2.6** (90% interval 1.2–4.1) | Podcast spend was heavier in Q4, the company's peak season |
| Geo lift test (Q3, 20 matched pairs, 8 weeks, holdout design) | **1.5** (95% CI 1.0–2.0) | Measured average ROI vs. zero spend in test markets |
| MMM **recalibrated** with the geo test as an ROI prior | **1.6** (90% interval 1.2–2.0) | Marginal ROI at current spend: **1.1** |

The CMO asks: *"Which number is right, and what should we do with podcast budget next year?"*

## Part A: the reconciliation memo (in `answers.md`, ≤ 1 page)
1. One sentence per source: **what question it answers** and **why** its number differs.
2. Which number you plan with, and why (the evidence hierarchy).
3. A budget recommendation using the **marginal** ROI.
4. A test roadmap for next quarter.

## Part B: critique this "measurement update" email (at least 6 problems)
> Subject: Podcast ROI = 2.6x 🚀
> Team, great news: our new MMM shows podcasts deliver 2.6x ROI, way above the 0.4x in our dashboards (which clearly don't work). The geo test showed 1.5x, but it was only 8 weeks so we can ignore it. We recommend doubling podcast spend to $2.4M to capture the 2.6x return.

## Part C: a 5-slide outline (titles plus one line each)

## Part D (2 sentences each)
1. The CMO asks: *"Why is the dashboard so low if podcasts work?"*
2. The CFO asks: *"If ROI is 1.6, why not spend more?"*

---

<details><summary>Model answer for Part A (open only after writing yours)</summary>

**Podcast measurement: one number to plan with**

**Why the three numbers differ**
- **Attribution (0.4):** counts only listeners who used a promo code or tracked link. Most podcast listeners who sign up later never do either, so it **misses most of the effect**. It answers "how many tracked clicks?", not "what did podcasts cause?".
- **Uncalibrated MMM (2.6):** uses all weeks and all channels, but podcast spend was concentrated in **Q4 peak season**, so some seasonal demand was likely credited to podcasts (confounding). Its interval is wide (1.2–4.1).
- **Geo lift test (1.5, CI 1.0–2.0):** a randomized experiment, our **most reliable causal evidence**. It's local (20 market pairs) and short (8 weeks, possibly missing some carryover), but unbiased for what it measured.

**What we plan with:** the **MMM recalibrated to the geo test: ROI 1.6 (90% interval 1.2–2.0)**. It combines the experiment's causal anchor with the MMM's full-year, all-channel view. The uncalibrated 2.6 and the test's 1.5 are consistent once seasonality and carryover are accounted for.

**Budget recommendation:** average ROI is 1.6, but the **marginal** ROI at current spend is **1.1**: the next dollar barely pays. **Hold podcast spend roughly flat** (about $1.2M), shifting flights away from Q4 peaks so spend varies independently of demand. Don't double.

**Test roadmap (next quarter):**
1. A **podcast spend-increase geo test** (+50% in randomized markets) to measure **marginal** ROI directly.
2. A lift test on our next-largest **uncertain** channel (the largest spend × widest interval).
3. Refresh the MMM calibration with both results.
</details>

<details><summary>Model answer for Part B</summary>

1. **Headline uses the uncalibrated MMM (2.6)**, the least causal of the credible estimates, and ignores its wide interval (1.2–4.1).
2. **"Dashboards clearly don't work"** misreads attribution. It's accurate for tracked clicks, just not causal and incomplete for podcasts.
3. **Dismisses the geo test**, the only randomized evidence, because it's "only 8 weeks". Short windows call for caution about carryover, not for ignoring the test.
4. **Ignores the Q4 confounding** in podcast spend timing.
5. **"Doubling spend to capture 2.6x"** confuses **average** with **marginal** ROI. Saturation means the marginal return (1.1 calibrated) is far lower.
6. **No calibrated number**, even though one exists (1.6).
7. **No uncertainty or decision criteria**, and no test plan.
8. The 🚀 tone and "great news" framing before the analysis is settled.
</details>

<details><summary>Model answer for Part C</summary>

1. **"We'll plan podcasts at ROI 1.6 (1.2–2.0)."** The decision-relevant number up front.
2. **"Three tools answer three questions."** Attribution = tracked clicks; MMM = all-channel allocation; experiment = causal truth. A why-they-differ table.
3. **"Our experiment anchors the model."** The geo test design and result, and how calibration moved the MMM from 2.6 to 1.6.
4. **"The next dollar returns about $1.10."** The saturation curve with current spend marked, so: hold spend and re-flight away from Q4.
5. **"What we'll test next quarter."** A podcast spend-increase test plus the next highest-priority channel, with the calibration refresh date.
</details>

<details><summary>Model answer for Part D</summary>

1. **CMO:** "The dashboard only sees listeners who type our promo code or click a tracked link, and most people who hear a podcast ad sign up later some other way, so it misses most of the effect. Our randomized market test, which counts all sign-ups, shows podcasts return about $1.50 per $1."
2. **CFO:** "1.6 is the *average* return across all our podcast dollars. The *next* dollar returns only about $1.10 because we're already reaching most of the likely audience. So more spend barely breaks even; we'll test a higher-spend market group to confirm before deciding."
</details>
