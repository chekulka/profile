# Day 49 (Weekend project, Week 8): A mock geo-lift test from design to decision

**Time:** about 2 hours. If Days 1–48 are still open, do **Day 1 first**, then come back.
**Job skill:** the complete **Anthropic Brand Measurement Lead** workflow in one script: design → power → run → analyze → money → brand funnel → decision. This is your seventh portfolio piece and the strongest one for the Anthropic interview loop.

## The case
- **The campaign:** a brand campaign with an $80,000 budget; each sign-up is worth $120.
- **The markets:** 40 DMAs with 30 weeks of history, and an 8-week campaign.
- **The decision rule (pre-registered on Day 48):** scale nationally if iROAS ≥ 1.2 **and** its 95% CI lower bound ≥ 1.0.
- **The brand tracker:** 120 respondents per DMA per wave, pre and post.

## What you'll find (I ran a completed copy)
| Step | Result |
|---|---|
| 1. Design | 20 matched pairs on pre-period trajectories, with a coin flip in each pair. Placebo "lift" before launch: **+0.25%** (SE 0.28%) ✅ balanced |
| 2. Power | MDE **~2.2%** vs. break-even **2.5%** (667 incremental sign-ups on ~26,600 expected) ✅ |
| 3. Analysis | Paired **+3.85%** (CI +3.22% to +4.48%); **SDiD +3.76%** ✅ (truth +4%) |
| 4. Money | **~1,025 incremental sign-ups, iROAS 1.54 (CI 1.30–1.78)** → rule says **SCALE** |
| 5. Brand funnel | Awareness **+4.4 pp** (CI +0.3 to +8.5); consideration **+5.2 pp** (CI +2.1 to +8.4) |

## The lessons inside the case
1. **Design decides credibility.** Matched pairs and a passing placebo mean the estimate is believable *before* you see it.
2. **Power before launch.** MDE < break-even is what makes the test **decision-grade**.
3. **Analyze as designed, then cross-check.** The paired analysis and SDiD agree within 0.1 pp.
4. **Translate to money and to the decision rule.** No post-hoc goalpost moving.
5. **Business and brand metrics together.** Sign-ups say it paid; the tracker says *why* (awareness and consideration moved). Note how much wider the survey CIs are: brand metrics are noisy, which is why the primary metric was sign-ups.
6. **The next question is "how much more?"** iROAS at $80k doesn't tell you iROAS at $500k. Saturation (diminishing returns) is the bridge to **Week 9: media mix modeling**. A national rollout should keep a **holdout** so you keep measuring.

## Study materials
1. 🔁 Days 44–48 (survey weights, survey DiD, geo design, power, test plans): this project uses all of them.
2. 📄 **Vaver & Koehler (2011)**, a reference for the full geo-experiment workflow: https://services.google.com/fh/files/blogs/geo_experiments_final_version.pdf
3. 📄 **Chen & Au (2022), Trimmed Match**, paired geo analysis: https://arxiv.org/abs/1908.02922
4. 📖 **diff-diff tutorial 17, "Brand awareness survey"** (the tracker side): https://diff-diff.readthedocs.io/en/stable/tutorials/17_brand_awareness_survey.html

## Project
```bash
python learning/day49/homework.py
```
There are 7 TODOs across Parts 1–5, then **Part 6**: a one-page CMO readout in `learning/day49/answers.md`, ending with your **next-step recommendation**, e.g., "scale with a 10% randomized holdout, and test 2× spend in a subset to learn the saturation curve".

## Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## Check yourself
- [ ] I can run the full lifecycle: design, balance, power, analysis, iROAS, decision, brand funnel.
- [ ] I can explain why the placebo check comes before looking at results.
- [ ] I can apply a pre-registered decision rule to an iROAS CI.
- [ ] I can explain why brand-tracker CIs are wider and why sign-ups were the primary metric.
- [ ] I can say what the test doesn't tell us (returns at other spend levels) and how to learn it.
