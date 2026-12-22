# Day 45 (Week 8, Day 2): Survey-based DiD: did the campaign move brand awareness?

**Time:** about 90 minutes (30 study, 45 homework, 15 quiz)
**Job skill:** **Anthropic Brand Measurement Lead**: "measure the impact of brand campaigns on awareness and consideration". The usual design is a brand tracker (repeated survey waves) plus a campaign in some regions, which gives a **DiD on survey data**. It has two extra traps: **sample composition** and **clustered answers**.

## 1. Concepts

### 1.1 The setup
- **Data:** repeated cross-sections, with different respondents each wave: 20 regions × 8 monthly waves × 150 respondents.
- **The campaign:** ran in 8 regions from wave 5. Outcome: aided awareness (0/1).
- **The estimand:** the ATT in **percentage points** of awareness in campaign regions.

  **τ̂ = (ȳ_camp,post − ȳ_camp,pre) − (ȳ_ctrl,post − ȳ_ctrl,pre)**, with **weighted** means.

### 1.2 Trap 1: composition shifts (weights fix them)
Panel vendors change recruitment. In the homework, from wave 5 the campaign regions recruited **15 pp more young people**, who are 20 pp more aware anyway. Unweighted, that looks like campaign lift:

| Analysis | Estimate | SE |
|---|---|---|
| Unweighted, iid | **+8.1 pp** ❌ (bias ≈ 0.15 × 0.20 = +3 pp) | 1.30 |
| Weighted, no clustering | **+5.0 pp** ✅ | 1.55 |
| Weighted + PSU = region | **+5.0 pp** ✅ | **1.86** (CI +1.1 to +8.9) |

**Why only campaign-region shifts bias DiD:** a recruitment change in *all* regions moves both arms equally and differences out. A change in one arm, coinciding with the campaign, is a **time-varying confounder** that DiD can't remove, but weighting on the shifted variable can.

### 1.3 Trap 2: answers within a region are correlated (clustering fixes the SE)
Respondents in the same region share local media, events and shocks, so 150 people in a region-wave are not 150 independent pieces of evidence about the campaign. The treatment is assigned **by region**, so **cluster by region** (PSU = region in `SurveyDesign`). Day 25's rule: cluster at the level of treatment assignment. Here honest SEs are **1.4× the naive ones**. With only 20 regions (8 treated), consider the wild cluster bootstrap (Day 25) as well.

### 1.4 Two-stage: aggregate, then estimate
`dd.aggregate_survey(df, by=["region", "wave"], outcomes="aware", survey_design=...)` returns:
- a **region × wave panel** of design-weighted cell means (plus SEs and n_eff per cell);
- a **second-stage `SurveyDesign`** that clusters on the first `by` column (region) and carries population weights.

DiD on the panel reproduces the microdata answer (+5.0 pp, SE 1.89). The real payoff: the panel plugs straight into **Callaway-Sant'Anna, Sun-Abraham or imputation** (staggered campaigns, Week 6) and **SDiD** (a few treated regions, Week 7).

### 1.5 Brand-tracker DiD checklist
1. **Weights** are raked per wave (composition can drift wave to wave).
2. **Cluster** at the region (assignment) level, and count your clusters.
3. **Pre-trends** across waves: an event study by wave, with Honest DiD if they're shaky.
4. **The funnel:** run the same DiD on consideration and intent, not just awareness.
5. **Power:** brand metrics move by a few points, and survey noise plus deff plus clustering adds up. Day 47 shows how many regions and waves you need.

## 2. Study materials (in this order)
1. 📖 ⭐ **diff-diff tutorial 17, "Brand awareness survey"**, the DiD and trust-check sections (it reports about a +5 pp lift with a CI, the same shape as today): https://diff-diff.readthedocs.io/en/stable/tutorials/17_brand_awareness_survey.html
2. 📖 ⭐ **diff-diff tutorial 16, "Survey DiD"** (strata, PSUs, FPC, and why design-based SEs are larger): https://diff-diff.readthedocs.io/en/stable/tutorials/16_survey_did.html
3. 📖 **diff-diff "Getting Started: Measuring Campaign Impact"** (`aggregate_survey` → a staggered estimator): https://diff-diff.readthedocs.io/en/stable/practitioner_getting_started.html
4. 🔁 Day 25 (clustering, few clusters) and Day 44 (weights, n_eff).

## 3. Homework
```bash
python learning/day45/homework.py
```
There are 4 parts:
1. The naive result.
2. Weights.
3. Weights + PSU.
4. Two-stage aggregation.

Answer Q-A and Q-B in `learning/day45/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can explain how a composition shift in one arm biases DiD, and how weights fix it.
- [ ] I can justify clustering at the region level and explain why SEs grow.
- [ ] I can run DiD with `SurveyDesign(weights=..., psu=...)`.
- [ ] I can use `aggregate_survey` to build a panel for CS, SA or SDiD.
- [ ] I can list the 5-point brand-tracker DiD checklist.
