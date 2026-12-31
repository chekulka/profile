# Day 54 (Week 9, Day 4): Multi-touch attribution: why it isn't causal, and how to triangulate

**Time:** about 85 minutes (30 study, 40 homework, 15 quiz)
**Job skill:**
- **Anthropic Brand Measurement Lead:** "triangulate MMM, attribution and experiments".
- **OpenAI and Discord:** growth teams constantly see attribution dashboards.

Knowing exactly **why last-touch and even "data-driven" attribution aren't causal**, and what to do instead, is a staff-level skill.

## 1. Concepts

### 1.1 What multi-touch attribution (MTA) does
It takes user-level **paths** (display → social → email → search → sign-up) and splits each conversion's credit across touchpoints:

| Rule | Credit |
|---|---|
| Last-touch / first-touch | 100% to the last (or first) touch |
| Linear | Equal split |
| Time-decay / position-based (U-shaped) | Heuristic weights |
| "Data-driven" (Shapley values, Markov **removal effect**) | Credit from how conversion rates differ across paths with and without a channel |

### 1.2 Why MTA isn't causal (homework: 200k users; truth known)
1. **No counterfactual.** MTA divides up **all converting paths**, including people who'd have converted anyway. Homework: MTA credited **23,604** conversions to ads; only **5,551** were truly incremental (**4.3×**).
2. **Selection on intent.** Search (and retargeting, brand keywords, email to engaged users) **reaches people who already intend to convert**. Exposure is a *symptom* of intent.
   - **Last-touch** gives search **64.7%** of the credit; its true incremental share is **5.6%**.
   - **Display**, untargeted and upper-funnel, gets **8.4%** of the credit; its true share is **54%**.
3. **"Fairer" rules don't fix it.** Linear still gives display 27.8% and search 29.5%. Shapley and Markov use the **same observational paths**, so they inherit the same selection bias (Gordon et al. 2019: observational methods "often fail" to match Facebook's RCTs, even with rich covariates).
4. **Missing touches.** TV, podcasts, out-of-home, word of mouth and walled gardens are invisible in user paths.
5. **Privacy erosion.** Third-party cookies, mobile ad IDs (Apple's App Tracking Transparency) and cross-device tracking gaps mean paths are increasingly incomplete.

### 1.3 The fix: randomize exposure
- **Holdouts or ghost ads** (Johnson, Lewis & Nubbemeyer): randomly withhold ads from a share of users who *would* have seen them, and compare. Homework: display holdout lift **2.95 pp (SE 0.33)**, i.e., **2,960 incremental** conversions vs. **3,007 true**. Last-touch said 1,993.
- **Geo experiments** (Days 46–49) when user-level randomization isn't possible.
- **Platform conversion-lift studies**: use them, but check what they randomize.

### 1.4 Triangulation: how the three tools fit
| Tool | Good for | Weakness |
|---|---|---|
| **Experiments** (holdouts, geo-lift) | Causal truth for a channel, place and time | Costly, episodic, local |
| **MMM** | All channels including offline, budget allocation, saturation | Observational, needs calibration |
| **MTA** | Fast, granular **within-channel optimization** (creative, keyword, audience) when used carefully | Not causal across channels; privacy-limited |

**The practical rule:** experiments **calibrate** MMM (Day 53). MMM sets **cross-channel budgets**. MTA is used only for **within-channel, relative** decisions, ideally corrected with incrementality factors from experiments (here: search's true incremental share is about 6%, not the 65% last-touch shows).

## 2. Study materials (in this order)
1. 📄 ⭐ **Gordon, Zettelmeyer, Bhargava & Chapsky (2019), "A Comparison of Approaches to Advertising Measurement: Evidence from Big Field Experiments at Facebook"** (Marketing Science). Read the intro and conclusions (observational methods vs. RCTs): https://www.kellogg.northwestern.edu/faculty/gordon_b/files/fb_comparison.pdf (non-technical whitepaper: https://www.kellogg.northwestern.edu/faculty/gordon_b/files/kellogg_fb_whitepaper.pdf)
2. 📄 **Johnson, Lewis & Nubbemeyer, "Ghost Ads: Improving the Economics of Measuring Online Ad Effectiveness"** (JMR). Read §1–2: https://conference.nber.org/conf_papers/f84173.pdf
3. 📄 **Chan & Perry (2017), "Challenges and Opportunities in Media Mix Modeling"**, a refresher on where MMM fits vs. attribution: https://research.google/pubs/pub45998/
4. 🔁 Day 10 (interference), Day 46 (geo design), Day 53 (calibration).

## 3. Homework
```bash
python learning/day54/homework.py
```
There are 4 parts:
1. Last-touch attribution.
2. Linear attribution.
3. MTA vs. true incremental totals.
4. A randomized display holdout.

Answer Q-A and Q-B in `learning/day54/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can name four MTA rules and why all are observational.
- [ ] I can explain selection-on-intent (why search and retargeting look great in attribution).
- [ ] I can explain why MTA's total credited conversions exceed incremental conversions.
- [ ] I can describe a holdout or ghost-ads test and why it recovers incrementality.
- [ ] I can lay out the triangulation roles of experiments, MMM and MTA.
