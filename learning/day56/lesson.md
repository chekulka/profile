# Day 56 (Weekend project, Week 9): The executive readout: "Is our brand spend working?"

**Time:** about 2 hours. If Days 1–55 are still open, do **Day 1 first**, then come back.
**Job skill:** the capstone of the Anthropic marketing track. A **one-page dashboard plus a 5-slide story** that a CMO and CFO can act on, built from the geo test (Day 49), the calibrated MMM (Day 53) and the triangulation logic (Day 55). This is your eighth portfolio piece. Pair it with Day 49's analysis in interviews.

## The story in one line
**Yes: the brand campaign paid for itself (+3.9% sign-ups, iROAS 1.54, 95% CI 1.30–1.78). TV is saturated (the next $1 returns about $0.56), so hold it. Display and search have no experimental anchor yet, so test them next.**

## The dashboard (4 panels, each titled with its takeaway)
See [`reference_dashboard.png`](reference_dashboard.png). Your script produces the same as `dashboard.png`.

| Panel | Shows | Takeaway title |
|---|---|---|
| 1 | Weekly gap, campaign vs. matched holdout | "Campaign markets ran about 4% ahead once the campaign started" (flat before: +0.00% pre-mean) |
| 2 | Brand tracker lifts with CIs | "Awareness and consideration both rose" (+4.4 and +5.2 pp) |
| 3 | Calibrated TV response curve, current spend marked | "TV is on the flat part: the next $1 returns about $0.56" (average 1.26) |
| 4 | Planning ROI per channel, colored by evidence | Purple = anchored by an experiment; grey = "MMM only: test next" |

## The 5-slide story
1. **The answer:** "Yes, brand spend is working: +3.9% sign-ups, about 1,025 incremental, $1.54 back per $1 (1.30–1.78)."
2. **How we know:** "A randomized test in 40 markets: matched pairs, no lift before launch, confirmed by a second method."
3. **Why it worked:** "Awareness +4.4 pp and consideration +5.2 pp in campaign markets: it moved people down the funnel."
4. **Where the next dollar goes:** "TV is saturated (next $1 → about $0.56); podcasts 1.6 average but 1.1 marginal. Hold both and re-flight away from peaks."
5. **What we'll test next, and the asks:** "Display ($ at risk × widest uncertainty) and a podcast spend-increase test. Approve a 10% holdout on national rollout."

## Design rules you're practicing
- **Lead with the answer; methods come second.**
- **One planning number per channel, with an evidence label.**
- **Average vs. marginal ROI, always**, for the budget conversation.
- **Uncertainty shown, not hidden:** CIs on every number. The tracker CIs are wide, so say so.
- **End with decisions and a test roadmap**, not "more research needed".

## Study materials
1. 🔁 Day 41 (few-unit results), Day 48 (test plans), Day 49 (geo-lift project), Day 53 (calibration), Day 55 (triangulation).
2. 📄 **Gordon et al. (2019) whitepaper**, for the "why experiments" slide: https://www.kellogg.northwestern.edu/faculty/gordon_b/files/kellogg_fb_whitepaper.pdf
3. 📖 **Meridian "ROI priors and calibration"**, for the "how the MMM is anchored" appendix: https://developers.google.com/meridian/docs/advanced-modeling/roi-priors-and-calibration
4. 📖 **PyMC-Marketing MMM example**: response curves and budget-allocation visuals to borrow from: https://pymc-marketing.readthedocs.io/en/stable/notebooks/mmm/mmm_example.html

## Project
```bash
python learning/day56/homework.py
```
There are 4 TODOs across Parts 1–3, then the dashboard is drawn (Part 4). **Part 5:** write the 5-slide story in `learning/day56/answers.md`, with a headline sentence per slide plus what's on it. Then rehearse it **out loud in 5 minutes**.

## Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## Check yourself
- [ ] I can state the whole readout in one sentence.
- [ ] Every chart title states a takeaway.
- [ ] I can explain average vs. marginal ROI with the TV curve.
- [ ] Every channel has one planning number with an evidence label.
- [ ] My last slide asks for decisions and names the next tests.
