# Day 48 (Week 8, Day 5, Friday communication): The test plan and the brand-lift readout

**Time:** about 70 minutes (20 study, 35 written exercise, 15 quiz). A lighter, holiday-friendly day 🎄
**Job skill:** **Anthropic Brand Measurement Lead**: "partner with marketing leadership to define how campaigns are measured *before* they launch". The most valuable document a measurement lead writes is often the **test plan**, not the final readout. It stops bad designs (Day 42) before money is spent.

## 1. Concepts

### 1.1 The one-page test plan (pre-registration)
Agree on these **before** launch, in writing, with marketing and finance:
1. **Decision:** what we'll do with each outcome ("scale to national if iROAS ≥ 1.2").
2. **Hypothesis and primary metric:** one primary metric (e.g., log weekly sign-ups per DMA), plus secondary funnel metrics (awareness, consideration from the tracker).
3. **Design:** treatment unit (DMA), assignment (matched pairs or GeoLift selection), seed, exclusions, campaign length, and post-campaign window.
4. **Economics:** spend, value per outcome, and the **break-even lift**.
5. **Power:** MDE, power and size from simulation on historical data (Day 47), **compared to break-even**.
6. **Analysis:** the estimator matching the design (paired analysis / SDiD / survey DiD), inference, and pre-specified robustness checks.
7. **Threats and guardrails:** spillovers, national media, concurrent promos, budget leakage.

**Why pre-register?** It prevents moving goalposts (choosing the metric, window or markets after seeing results) and makes a null result **informative** ("we could have detected 2.2%, so the lift is likely below that").

### 1.2 Comparing designs for leadership: one table
| Design | Break-even lift | MDE (80% power) | False-positive rate | Can it answer "did it pay?" |
|---|---|---|---|---|
| A: 8 biggest markets, DiD | 3.0% | 9.5% | 13% | ❌ MDE ≫ break-even, and it over-rejects |
| **B: 20 matched pairs, paired analysis** | **2.4%** | **2.2%** | **5%** | ✅ |
| C: 6 GeoLift-selected markets, SDiD | 6.25% | 3.8% | 6% | ✅, but the same spend on a smaller base needs a 6.25% lift to pay |

**Read the table the way leadership will:** "Can this test tell us whether the money worked?" Only rows where **MDE < break-even** and size ≈ 5% qualify.

### 1.3 The brand-lift readout (survey tracker)
The same discipline as Days 5, 34 and 41, plus survey specifics:
- **Lift in percentage points** of awareness or consideration, **DiD vs. control regions** (not just pre vs. post in campaign regions).
- **Weighted** (state how) and **clustered** (state the number of regions), with **n_eff**, not just n.
- **The funnel:** did consideration move, or only awareness? Show the conversion ratios.
- **Link to business outcomes:** brand metrics are leading indicators. Pair them with the sign-ups geo test.

### 1.4 Phrases that build trust
- "We agreed before launch that…" (the pre-registration).
- "Our test could detect lifts of about X%; the result was Y%."
- "Not significant here means 'smaller than about X%', not 'zero'."
- "Here's what would change our recommendation."

## 2. Study materials
1. 🔁 Day 41 (presenting few-unit results), Day 46 (design), Day 47 (power).
2. 📄 **Vaver & Koehler (2011)**: notice how they frame design, power and iROAS for decision-makers: https://services.google.com/fh/files/blogs/geo_experiments_final_version.pdf
3. 📖 **diff-diff tutorial 17, "Brand awareness survey"**, the stakeholder-communication section: https://diff-diff.readthedocs.io/en/stable/tutorials/17_brand_awareness_survey.html
4. 📖 **Meta GeoLift walkthrough**: how its output presents power and market recommendations: https://facebookincubator.github.io/GeoLift/docs/GettingStarted/Walkthrough

## 3. Exercise (written)
Do [`exercise.md`](exercise.md):
- write a one-page test plan;
- critique a bad brand-lift readout;
- give a 2-sentence CMO answer;
- write a "null result" sentence.

Answers go in `learning/day48/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can write a one-page test plan with decision rule, design, economics, power and analysis.
- [ ] I can compute a break-even lift and compare it with the MDE.
- [ ] I can explain why pre-registration makes null results informative.
- [ ] I can critique a brand-lift readout (no control, unweighted, no n_eff, awareness only).
- [ ] I can phrase a null result as "smaller than X%", not "no effect".
