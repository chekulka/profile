# Day 48 written exercise

## Scenario
Marketing plans an **8-week podcast campaign** with a **$90,000** budget. A sign-up is worth **$120**. You simulated three designs on 2 years of historical DMA data (Day 47 method):

| Design | Markets treated | Expected sign-ups in treated markets over 8 weeks without the campaign | MDE (80% power) | Size (false-positive rate) |
|---|---|---|---|---|
| A: the 8 biggest markets, standard DiD | 8 | 25,000 | 9.5% | 13% |
| B: 20 matched pairs (40 markets), paired analysis | 20 | 31,000 | 2.2% | 5% |
| C: 6 markets chosen by GeoLift, synthetic DiD | 6 | 12,000 | 3.8% | 6% |

## Part A: the one-page test plan (in `answers.md`)
1. Compute the **break-even lift** for each design (incremental sign-ups needed = spend / value; break-even lift = that / expected sign-ups).
2. Recommend a design and justify it with MDE vs. break-even and size.
3. Write the full plan using lesson §1.1 (decision rule, metric, design, economics, power, analysis, threats).

## Part B: critique this brand-lift readout (at least 6 problems)
> **Podcast campaign drove +4 pts awareness! 🎙️**
> In campaign regions, aided awareness rose from 38% to 42% between the pre-wave and the post-wave (n = 1,800 respondents per wave). That's highly significant (p < 0.01). Since awareness went up, the campaign is working, and we recommend tripling the podcast budget.

## Part C (2 sentences): the CMO asks, "Why not just run it in our 8 biggest markets? They matter most."

## Part D (1–2 sentences): suppose Design B finds +1.1% (95% CI −1.0% to +3.2%). Write the result sentence for leadership.

---

<details><summary>Model answer for Part A (open only after writing yours)</summary>

**Break-even:** 90,000 / 120 = **750 incremental sign-ups** needed.
- **A:** 750 / 25,000 = **3.0%**.
- **B:** 750 / 31,000 = **2.4%**.
- **C:** 750 / 12,000 = **6.25%**.

**Recommendation: Design B.** It's the only design whose MDE (2.2%) is below its break-even (2.4%) **with** a correct 5% false-positive rate and broad, representative markets.
- **A** can only detect lifts above 9.5% (3× break-even) and gives false alarms 13% of the time.
- **C** is valid (MDE 3.8% < 6.25%), but concentrating $90k on 6 smaller markets means the campaign must lift sign-ups by 6.25% just to pay off, and 6 hand-picked markets generalize less well to a national rollout.

**Test plan, Podcast Campaign Geo Test (pre-registered)**
- **Decision rule:** scale nationally if iROAS ≥ 1.2 with its 90% CI lower bound ≥ 1.0. Stop if the CI's upper bound < 1.0. Otherwise, extend or redesign.
- **Primary metric:** log weekly sign-ups per DMA. **Secondary:** aided and unaided awareness and consideration from the brand tracker (survey DiD, weighted, clustered by region).
- **Design:** 40 DMAs in 20 pairs matched on 26 weeks of pre-period trajectories, with a coin flip within each pair (seed recorded). HQ city and markets with known local events are kept in control only. 8 campaign weeks plus a 4-week post-campaign window.
- **Economics:** $90k spend, $120 per sign-up, so break-even = 750 incremental sign-ups (2.4%).
- **Power:** simulated on 2 years of history: MDE 2.2% at 80% power; false-positive rate 5%.
- **Analysis:** within-pair difference in (post − pre) log sign-ups; SE from the pair differences. Robustness: SDiD, and Trimmed Match (dropping poorly matched pairs).
- **Threats:** national podcast feeds reaching control DMAs (geo-targeted placements only), concurrent promotions (frozen during the test), adjacency (no paired DMAs sharing a border).
</details>

<details><summary>Model answer for Part B</summary>

1. **No control group.** The pre/post change in campaign regions includes seasonality and national trends. It needs a DiD vs. non-campaign regions.
2. **Weighting not mentioned.** Composition shifts between waves can create fake lift (Day 45).
3. **The p-value ignores clustering** by region and the design effect. With n_eff below 1,800, the true SE is larger.
4. **Awareness only.** Did consideration or intent move? Conversion ratios are missing.
5. **"Highly significant" ≠ large or profitable.** There's no link to sign-ups or iROAS.
6. **"Tripling the budget"** extrapolates far beyond the tested spend; returns typically diminish (saturation, Week 9).
7. **No interval for the lift**, no n_eff, and no number of regions.
8. **No pre-registration.** Was "aided awareness" the planned primary metric?
</details>

<details><summary>Model answer for Part C</summary>

"Our biggest markets move differently from everyone else with national trends, so a test there can't separate the campaign from those swings. It could only detect a lift above 9.5%, while we need about 3% to break even. A matched-pair design across 40 markets, including big ones, detects about 2% with the same budget, so it can actually tell us whether the money worked."
</details>

<details><summary>Model answer for Part D</summary>

"The campaign's estimated lift was +1.1%, but the range runs from −1.0% to +3.2%, so we can't confirm it paid for itself (break-even 2.4%). The data are most consistent with a lift **below break-even**, so we recommend not scaling as-is; test a revised creative or channel mix instead."
</details>
