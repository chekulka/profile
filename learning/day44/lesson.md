# Day 44 (Week 8, Day 1): Brand funnel metrics and survey weighting

**Time:** about 90 minutes (35 study, 40 homework, 15 quiz)
**Job skill:** **Anthropic Brand Insights / Measurement Lead**: "brand health tracking, awareness and consideration, survey-based measurement". Brand trackers are surveys, and surveys are **biased samples** until you weight them. Today you learn the funnel, the weighting, and the honest uncertainty that weighting costs.

## 1. Concepts

### 1.1 The brand funnel
**Awareness → Familiarity → Consideration → Preference/Intent → Usage → Advocacy**

| Metric | Typical question | Notes |
|---|---|---|
| Unaided awareness | "Which AI assistants can you name?" | The strictest; most diagnostic of brand strength |
| Aided awareness | "Have you heard of X?" (shown a list) | Higher; saturates for big brands |
| Consideration | "Would you consider using X?" (asked of the aware) | The key mid-funnel metric |
| Preference / intent | "Which would you most likely use?" | Closest to behavior |
| NPS / advocacy | "How likely to recommend (0–10)?" | Promoters (9–10) − detractors (0–6) |

**Conversion ratios** (e.g., consideration / awareness) show *where* the funnel leaks. A campaign that lifts awareness but not conversion fills the top without moving the business. **Brand health trackers** repeat the survey in waves (monthly or quarterly), so you watch **changes**. That's why tomorrow is survey-based DiD.

### 1.2 Why weight? Online panels aren't the population
Opt-in panels over-represent some groups (younger, more online). If awareness differs by group, the raw sample average is **biased**. **Homework:** 55% of respondents are 18–34 vs. 30% of the population, so **unweighted awareness is 59.3%** while the population truth is **50.7%**.

**Post-stratification (one variable):** wᵢ = (population share of i's cell) / (sample share of i's cell).
**Raking (iterative proportional fitting):** match **several margins** (age AND region) without needing the joint distribution:
1. Scale weights so the age margins match the population.
2. Scale them again so the region margins match.
3. Repeat until both match (it converges fast).

Pew (2018) found raking performs nearly as well as far fancier methods. **Which variables you weight on matters more than the method.** Homework: raked estimate **49.8%**, within its SE of the truth.

### 1.3 The price of weighting: design effect and effective sample size
Unequal weights inflate variance. **Kish's effective sample size:**

  **n_eff = (Σwᵢ)² / Σwᵢ²**, and **deff = n / n_eff**

Homework: n = 1,500 gives **n_eff ≈ 1,031**, **deff ≈ 1.45**, so the real SE is about √1.45 ≈ 1.2× the naive one (**1.56 pp vs. 1.29 pp**). Report n_eff; leadership should know the survey is "worth" about 1,000 respondents, not 1,500. Extreme weights blow up deff, so **trim** them (`dd.trim_weights`, e.g., cap at the 99th percentile), accepting a little bias for a lot of variance reduction.

### 1.4 Design features you'll meet (`dd.SurveyDesign`)
- **weights**: sampling or raking weights (pweights).
- **strata**: you sampled within groups. This usually *reduces* variance.
- **psu**: clusters (households, panels, regions). This usually *increases* variance.
- `dd.aggregate_survey(data, by=..., outcomes=..., survey_design=...)` returns design-based cell means and SEs. Today, its SE matches your hand-computed Kish SE. Tomorrow, it builds the panel for survey DiD.

### 1.5 What weighting can't fix
Weighting fixes imbalance on the variables you weight on. It can't fix **selection on unobservables**: panelists who are more tech-curious within every age group. Pew found the best adjustments removed only about **30%** of bias vs. benchmarks. So **track changes** (DiD across waves) rather than over-interpreting levels, and validate against a benchmark when possible.

## 2. Study materials (in this order)
1. 📄 ⭐ **Pew Research Center (2018), "For Weighting Online Opt-In Samples, What Matters Most?"** Read the overview and the "How different weighting methods work" section: https://www.pewresearch.org/methods/2018/01/26/for-weighting-online-opt-in-samples-what-matters-most/ (PDF: https://www.pewresearch.org/wp-content/uploads/2018/01/Weighting-Online-Opt-In-Samples.pdf; method explainer: https://www.pewresearch.org/methods/2018/01/26/how-different-weighting-methods-work/)
2. 📖 ⭐ **diff-diff tutorial 17, "Brand awareness survey"**: survey design, brand funnel metrics, trust checks. Read through the survey-design and funnel sections today; the DiD part is tomorrow: https://diff-diff.readthedocs.io/en/stable/tutorials/17_brand_awareness_survey.html
3. 📖 **diff-diff "Getting Started: Measuring Campaign Impact"** (where `aggregate_survey` fits): https://diff-diff.readthedocs.io/en/stable/practitioner_getting_started.html

## 3. Homework
```bash
python learning/day44/homework.py
```
There are 5 checked parts:
1. The bias of the raw sample.
2. Post-stratification.
3. **Raking by hand.**
4. Kish n_eff, checked against `dd.aggregate_survey`.
5. Weighted funnel conversion.

Answer Q-A and Q-B in `learning/day44/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can define aided/unaided awareness, consideration and conversion ratios.
- [ ] I can compute post-stratification weights and explain raking.
- [ ] I can compute n_eff and deff and explain why weighting widens CIs.
- [ ] I know what weighting can't fix (selection on unobservables).
- [ ] I can get design-based means and SEs with `dd.SurveyDesign` + `aggregate_survey`.
