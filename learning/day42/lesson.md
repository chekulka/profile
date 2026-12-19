# Day 42 (Weekend project, Week 7): A geo-lift case study: did the brand campaign pay for itself?

**Time:** about 2 hours. If Days 1–41 are still open, do **Day 1 first**, then come back.
**Job skill:** this is *the* Anthropic Brand Measurement Lead task ("incrementality", "geo-lift", "measurement that leadership trusts"). It's also a common marketing-science interview case at Discord and OpenAI. This is your sixth portfolio piece.

## The case
- **Markets:** 40 markets (DMAs), weekly sign-ups for 34 weeks.
- **Campaign:** ran in **4 markets chosen by the business** (the 4 biggest, about 3.5× the average holdout market), weeks 26–33. The other 36 markets are holdouts.
- **Economics:** spend $60,000; value per sign-up $120.
- **The question:** *did it work, and did it pay for itself?*
- **Truth (simulated so you can check):** +6% sign-ups.

## What you'll find (I ran a completed copy)
| Step | Result |
|---|---|
| 1. Scale | Campaign markets are **3.5×** the holdouts, so analyze **log sign-ups** (effects become %, trends become comparable) |
| 2. Naive DiD (wild cluster bootstrap) | **−1.3%** (p = 0.08) ❌, even though its **pre-period placebo passes** (p = 0.25) |
| 3. Synthetic DiD | **+5.5%** (log lift 0.054, SE 0.008); truth +6.0% ✅. In-time placebos: +0.013, +0.005, +0.000. About 17 effective holdout markets |
| 4. Incrementality | **≈ 850 incremental sign-ups** (95% CI 601–1,094), **iROAS 1.70** (CI 1.20–2.19): each $1 returned about $1.70 |

## The lessons inside the case
1. **Choosing markets non-randomly is the original sin.** The business picked the biggest markets. They ride national demand trends differently from the average holdout, so DiD's comparison is broken.
2. **A passing pre-trend placebo isn't a clean bill of health** (Day 27). It had low power over 8 fake weeks, and the divergence happened during the campaign window.
3. **SDiD fixes this here** by weighting holdouts whose trends match the big markets. Its in-time placebos are close to zero, and weights are spread over about 17 markets.
4. **Translate to money:** incremental sign-ups = actual × (1 − e^(−lift)); iROAS = incremental value / spend. **Report the CI on iROAS**, since that's what budget decisions use. Here even the low end (1.20) is above break-even.
5. **Next time, design it** (Week 8): randomize which markets get the campaign (stratified by size), size the test for the MDE, and pre-register the analysis.

## Formulas to remember
- **Incremental units** = Σ post-period actual in treated markets × (1 − e^(−τ̂_log))
- **iROAS** = incremental units × value per unit / spend. **CPI** (cost per incremental) = spend / incremental units ($70 here)
- **Break-even:** iROAS = 1, i.e., the needed lift = spend / (value × counterfactual units)

## Study materials
1. 📄 ⭐ **Vaver & Koehler (2011), "Measuring Ad Effectiveness Using Geo Experiments"** (Google). Read §1–3 (design, the regression estimator, iROAS): https://services.google.com/fh/files/blogs/geo_experiments_final_version.pdf
2. 📄 **Wang & Vaver (2017), "Estimating Ad Effectiveness using Geo Experiments in a Time-Based Regression Framework"** (Google), the method for when there are only **few** geos: https://research.google/pubs/pub45950/ (a PyMC walkthrough of the same idea: https://juanitorduz.github.io/time_based_regression_pymc)
3. 📄 **Arkhangelsky et al., "Synthetic Difference-in-Differences"** §1–2, a refresher from Day 39: https://arxiv.org/abs/1812.09970
4. 🔁 Day 27 (pre-trends power), Day 39 (SDiD), Day 41 (presenting few-unit results).

## Project
```bash
python learning/day42/homework.py
```
There are 7 TODOs across Parts 1–4, then **Part 5**: a one-page CMO readout in `learning/day42/answers.md`. Use the Day 41 format, end with a **design for the next campaign test**, and answer Q-A and Q-B.

## Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## Check yourself
- [ ] I can explain why geo tests use log outcomes when market sizes differ.
- [ ] I can explain why DiD failed even though its pre-period placebo passed.
- [ ] I can run SDiD with several treated markets and check in-time placebos and weight spread.
- [ ] I can compute incremental units, iROAS and CPI with confidence intervals.
- [ ] I can propose a randomized, powered design for the next campaign.
