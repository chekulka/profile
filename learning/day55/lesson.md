# Day 55 (Week 9, Day 5, Friday communication): One story from three numbers: presenting the measurement stack

**Time:** about 70 minutes (20 study, 35 written exercise, 15 quiz). A New Year's Day-friendly load 🎆
**Job skill:** **Anthropic Brand Measurement Lead**: "establish a trusted measurement framework leadership uses to allocate budget". The hardest meeting in marketing science is when **three tools give three different ROIs** for the same channel. Today you learn to turn that into one credible story and a decision.

## 1. Concepts

### 1.1 Why the numbers differ (name the reason, not just the numbers)
| Tool | What it measures | Typical bias |
|---|---|---|
| **MTA / platform dashboard** | Credit for observed, trackable conversions | Over-credits intent-harvesting channels (search, retargeting); **misses** offline and upper-funnel channels (Day 54) |
| **MMM** | Average (and marginal) ROI across all weeks and channels | Confounded by demand-driven spend, collinearity and priors, **unless calibrated** (Days 51–53) |
| **Lift test** (geo or holdout) | **Causal** incremental ROI, in a given place, time and spend level | Local and episodic, with a wide CI. Watch the estimand (ROI vs. marginal) and the window |

### 1.2 The reconciliation ladder
1. **Align estimands:** average vs. marginal ROI, window (6-week test vs. 2-year MMM, carryover), population, and outcome definition.
2. **Rank the evidence by causal strength:** **experiment > calibrated MMM > uncalibrated MMM > attribution**.
3. **Check the uncertainty:** do the intervals actually conflict?
4. **Resolve:** calibrate the MMM to the experiment. If they still conflict sharply, treat it as a **model problem** to fix (Day 53 Part 5).
5. **Decide:** use the **calibrated marginal** ROI for budget, with a plan to test what's still uncertain.

### 1.3 Presenting to leadership: the "one number" slide
- **Lead with the decision-relevant number** (the calibrated ROI and its interval), then show the **other numbers in a "why they differ" table**, not as competing truths.
- Use a **hierarchy of evidence graphic**: experiments at the top.
- **Give each number a job:**
  - experiments = truth anchors;
  - MMM = budget allocation;
  - attribution = within-channel tactics.
- **Close with the test roadmap:** which channels get tested next quarter and why (largest spend × widest interval).

### 1.4 Language that defuses "which number is right?"
- "They're answering different questions." Then say which question each answers.
- "The experiment is our most reliable evidence, so we anchor to it."
- "The dashboard isn't wrong about clicks; it's not built to measure causation."
- "Here's the number we'll plan with, and what would change it."

## 2. Study materials
1. 🔁 Days 41, 48 (communication), 53 (calibration), 54 (MTA). Today puts them together.
2. 📖 **Meridian, "ROI priors and calibration"**: notice how Google frames experiments as the anchor for MMM: https://developers.google.com/meridian/docs/advanced-modeling/roi-priors-and-calibration
3. 📄 **Gordon et al. (2019) non-technical whitepaper**, a persuasive source to cite when leadership trusts dashboards: https://www.kellogg.northwestern.edu/faculty/gordon_b/files/kellogg_fb_whitepaper.pdf
4. 📄 **Chan & Perry (2017)**, the MMM limitations to acknowledge honestly: https://research.google/pubs/pub45998/

## 3. Exercise (written)
Do [`exercise.md`](exercise.md):
- a reconciliation memo for three podcast ROIs;
- a critique of a bad "measurement update";
- a 5-slide outline;
- 2-sentence answers to the CMO and the CFO.

Answers go in `learning/day55/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can explain why MTA, MMM and lift tests give different ROIs for the same channel.
- [ ] I can walk the reconciliation ladder: estimands → evidence rank → uncertainty → calibrate → decide.
- [ ] I can design a "one number" slide plus a "why they differ" table.
- [ ] I can give each tool its job (truth anchor, allocation, tactics).
- [ ] I can propose a test roadmap prioritized by spend × uncertainty.
