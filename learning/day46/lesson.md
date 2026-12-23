# Day 46 (Week 8, Day 3): Designing geo-lift (incrementality) tests

**Time:** about 90 minutes (35 study, 40 homework, 15 quiz)
**Job skill:** **Anthropic Brand Measurement Lead**: "design and run incrementality tests (geo-lift, holdouts)". Week 7 was about rescuing campaigns that weren't designed for measurement. Today: **design them so you don't need rescuing**. The analysis can only be as good as the market assignment.

## 1. Concepts

### 1.1 Why geo tests?
You can't randomize *people* for TV, podcasts, out-of-home or broad brand campaigns, and user-level ad tracking is increasingly limited by privacy. So **randomize markets** (DMAs, cities, regions): campaign markets vs. holdout markets, compared on a business outcome (sign-ups, revenue).

### 1.2 Three ways to choose campaign markets (homework simulation: 400 possible futures)
| Design | Bias (average) | SD of estimate | MDE (80% power) |
|---|---|---|---|
| Business picks its 20 biggest | ~0 *on average* | **0.034** | **~9.9%** |
| Complete randomization (20 of 40) | ~0 | 0.013 | ~3.6% |
| **Matched pairs** (pair on pre-period trajectory, coin flip within pair) | ~0 | **0.007** | **~1.9%** |

**The "biggest" trap:** across many hypothetical futures it averages out. But in **the one future you get**, the biggest markets ride national trends differently from the rest, so your estimate can be far off (SD 3.4 pp on a 4% effect). That's exactly what happened on Day 42 (−1.3% vs. +6%). Randomization turns "systematic confounding" into "random noise you can quantify". **Matching before randomizing** shrinks that noise further.

### 1.3 Matched-pair design (Vaver & Koehler; Chen & Au "Trimmed Match")
1. Use **pre-period data only** (e.g., 26 weeks).
2. Pair markets whose (demeaned) pre-period **trajectories** are most alike.
3. **Flip a coin within each pair**: one campaign, one holdout.
4. **Analyze as designed:** the effect = the mean of within-pair differences in (post − pre) change, SE = sd(pair differences)/√(#pairs).

Homework: one test gives +4.7% (CI +3.9% to +5.5%; truth 4.0%). The paired SE is smaller than the unpaired DiD's. **Trimmed Match** (Google) additionally trims badly matched pairs for robustness.

### 1.4 Other design levers
- **Stratified randomization:** randomize within size tiers, which guarantees balance on size.
- **Synthetic-control-based market selection** (Meta's **GeoLift**): search for treatment market sets whose synthetic control fits well and that give the best **power** for the planned lift. This is useful when you can only treat a few markets.
- **Exclusions:** keep markets with known local events, or the HQ city, in the control pool only.
- **Holdout size and duration:** more markets and weeks mean lower MDE. Include a **post-campaign holdout** period to catch lagged brand effects (Day 47 sizes this).
- **Spillovers:** choose non-adjacent markets, or use larger units (DMAs, not ZIP codes), to limit commuting and media overlap (Day 40).

### 1.5 The design checklist (pre-register it)
1. The outcome and the unit (log weekly sign-ups per DMA).
2. Assignment: stratified or matched-pair randomization, with the seed recorded.
3. The **break-even lift** (Day 42) and the **MDE**. The MDE must be below break-even, or the test can't answer "did it pay?"
4. Duration, including post-period.
5. The analysis method, matching the design (paired analysis, or SDiD/TBR for few markets), and the inference method.
6. A balance check on pre-period data (a placebo DiD on the pre-period).

## 2. Study materials (in this order)
1. 📄 ⭐ **Vaver & Koehler (2011), "Measuring Ad Effectiveness Using Geo Experiments"** (Google). Read §2–4 (randomized geo design, analysis, how many geos): https://services.google.com/fh/files/blogs/geo_experiments_final_version.pdf
2. 📄 ⭐ **Chen & Au (2022), "Robust Causal Inference for Incremental Return on Ad Spend with Randomized Paired Geo Experiments"** (Annals of Applied Statistics; Trimmed Match). Read §1–2: https://arxiv.org/abs/1908.02922. The design follow-up is at https://arxiv.org/abs/2105.07060
3. 📖 **Meta GeoLift walkthrough**: market selection by power analysis with synthetic control: https://facebookincubator.github.io/GeoLift/docs/GettingStarted/Walkthrough
4. 🔁 Day 3 (power and MDE), Day 25 (few clusters), Day 42 (iROAS, break-even).

## 3. Homework
```bash
python learning/day46/homework.py
```
There are 3 parts:
1. Write the random and matched-pair assignment rules.
2. Simulate 400 futures to compare the designs' noise and MDE.
3. Run one matched-pairs test and analyze it **as designed**.

Answer Q-A and Q-B in `learning/day46/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can explain why "the business picks the markets" is a bad design even if it's unbiased on average.
- [ ] I can build a matched-pair geo design from pre-period data and analyze it by pairs.
- [ ] I know the main design levers: stratification, pairs, GeoLift-style selection, duration, exclusions, spillovers.
- [ ] I can state why the MDE must be below the break-even lift.
- [ ] I can write a pre-registration checklist for a geo test.
