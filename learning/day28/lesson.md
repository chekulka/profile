# Day 28 (Weekend project, Week 5): A complete DiD analysis on real data

**Time:** about 2 hours. If Days 1–27 are still open, do **Day 1 first**. It uses the same dataset, so it's the perfect warm-up.
**Job skill:** an end-to-end quasi-experiment with diff-diff's **8-step practitioner workflow**, exactly what a causal-inference interview case looks like. This is your fourth portfolio piece.

## The study
Card & Krueger (1994): New Jersey raised its minimum wage from **$4.25 to $5.05** in April 1992, while eastern Pennsylvania didn't. They surveyed fast-food stores in Feb and Nov 1992. The standard textbook model predicts employment falls; they found it didn't. It's one of the most famous (and debated) DiDs ever.

## The 8 steps, applied
| Step | What you do here |
|---|---|
| 1. Target | ATT on FTE employment in NJ stores |
| 2. Assumptions | Parallel trends NJ vs. PA, no anticipation, no cross-border spillovers, stable composition |
| 3. Test PT | **Not possible:** only one pre-period. Argue from design (neighboring regions, similar stores) |
| 4. Estimator | 2x2 DiD on the store panel |
| 5. Estimate | Print the cluster count, cluster by store: **ATT ≈ +2.75 FTE (CI +0.19 to +5.32)** |
| 6. Sensitivity | Balanced panel (stores in both waves): +2.75 |
| 7. Heterogeneity | By chain: BK +4.7, KFC −1.4, Roy Rogers +2.5, Wendy's +3.4 (wide SEs) |
| 8. Robustness | Chain fixed effects: +2.81 |

Plus a **first stage**: starting wages rose **$0.48** more in NJ, so the policy really bit.

## The deep lesson: the threats you must name
- **Only 2 states:** treatment varies at the *state* level, so state-level shocks (NJ's economy in 1992) are confounded with the policy. Clustering by store treats 410 stores as independent evidence about a **2-cluster** comparison (Day 25). The honest uncertainty is larger than the reported CI.
- **No pre-trend evidence** (one pre-period; Days 24, 27).
- **Measurement:** Neumark & Wascher (2000) used payroll records and found a *decline*; Card & Krueger's (2000) reply, using BLS data, didn't. Data quality can flip conclusions.
- **Modern fix:** many states adopting at different times, i.e. **staggered DiD** (week 6).

## Study materials
1. 📄 ⭐ **Card & Krueger (1994)**, a summary with tables (course notes): https://economia.uc3m.es/docencia/EconomiaAplicada/materiales/CardKrueger94_en.pdf
2. 📄 **The debate:** Neumark & Wascher (2000) and Card & Krueger's reply (AER 90(5)): https://www.aeaweb.org/articles?id=10.1257%2Faer.90.5.1397 · reply PDF: https://inequality.stanford.edu/sites/default/files/media/_media/pdf/Reference%20Media/Card%20and%20Krueger_2000_Policy.pdf
3. 📖 **Mixtape ch. 9**, which discusses Card & Krueger as the canonical example: https://mixtape.scunning.com/
4. 📖 Offline: `python -c "import diff_diff as d; print(d.get_llm_guide('practitioner'))"`

## Project
```bash
python learning/day28/homework.py
```
4 TODOs, then **Part 9**: write a one-page readout (Day 5 format) with a **threats** section in `learning/day28/answers.md`.

## Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## Check yourself
- [ ] All checks pass, and I can walk through all 8 steps out loud.
- [ ] I can explain why the first stage matters.
- [ ] I can explain the 2-cluster problem and why store-clustered SEs overstate certainty.
- [ ] My readout names the threats honestly.
