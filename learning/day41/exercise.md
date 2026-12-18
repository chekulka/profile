# Day 41 written exercise

Run `python learning/day41/readout_numbers.py` first.

## Scenario A: a brand campaign in one region
A brand campaign (TV + podcasts + out-of-home) ran **only in Pacific NW**, weeks 40–51. The other 30 regions had no campaign. The outcome is weekly sign-ups per 100k adults (Pacific NW baseline ≈ 233). Pacific NW is the company's **strongest** region, already well above the others. The CMO wants to know: *did it work, and should we roll it out nationally next year?*

### Part A: the readout (in `answers.md`, ≤ 1 page, TL;DR ≤ 3 lines)
It must include:
1. The effect in units and % of baseline, with the interval and its caveat.
2. Why SDiD and not SC (use the pre-fit numbers).
3. The in-time placebo evidence.
4. Two threats.
5. A recommendation, including how to measure the national rollout better.

### Part B: critique this readout (at least 6 problems)
> **Campaign drove +36.7 sign-ups/week (+16%)! 📈**
> Using synthetic control, the gold standard for regional campaigns, Pacific NW beat its synthetic twin by 36.7 per week. Pacific NW has always been our best region, which shows the campaign works best where the brand is strong. The placebo p-value was 0.13, which isn't significant, but that's because placebo tests are conservative. We recommend rolling out nationally and expect +16% sign-ups everywhere.

## Scenario B: sensitivity, in plain English
Using the Honest DiD output (Scenario B in the script), write **one paragraph (≤ 5 sentences)** for a policy director with no econometrics background. Say:
- what the estimated effect is;
- what has to be true for it to hold;
- how confident we should be;
- what would strengthen it.

Don't use the words "relative magnitudes", "M̄" or "identified set".

## Part C (2 sentences): the CMO asks, *"Why is your number a third of the agency's number?"*

---

<details><summary>Model answer for Part A (open only after writing yours)</summary>

**TL;DR:** **The campaign likely added about 13 sign-ups per 100k adults per week (+5.4%; approximate 95% CI +9.9 to +15.3) in Pacific NW.** Recommend a national rollout **as a designed geo test** (randomized holdout regions), not a full launch, because one region can't tell us how the campaign performs elsewhere.

**Design:** The campaign ran in Pacific NW only (weeks 40–51). We built a weighted comparison from 30 non-campaign regions that tracked Pacific NW's **week-to-week trend** over the 40 pre-campaign weeks (synthetic difference-in-differences).

**Why this method:** Pacific NW runs about 35 sign-ups above every other region, so no blend of other regions can match its *level*. Plain synthetic control fails here (pre-period error 24) and would wrongly report +36.7. SDiD matches trends and allows a level difference.

**Validity checks:** Fake launch dates at weeks 28, 32 and 36 produce near-zero "effects" (−0.8, +0.7, −1.6), consistent with a real campaign effect rather than pre-existing drift. The comparison draws on about 24 regions (no single region dominates).

**Caveats:**
1. One treated region, so the interval is approximate.
2. National podcast and TV spillover into comparison regions would make this an **underestimate**.
3. The strongest region may respond differently from the average region.

**Recommendation:** Roll out next year in **randomly chosen regions with matched holdouts** (a geo experiment sized for a ~5% lift). That gives a clean national estimate and the budget evidence the CMO needs.
</details>

<details><summary>Model answer for Part B</summary>

1. **The headline uses the SC number (+36.7)** when SC's pre-fit was poor (RMSPE 24): it's mostly the pre-existing level gap.
2. "Gold standard" is overclaiming. SC is only valid when the twin matches pre-period, and here it doesn't.
3. **"Best region, so it works best where the brand is strong"** confuses the level gap with a treatment effect.
4. **Dismissing p = 0.13** as "placebo tests are conservative" is motivated reasoning. The placebo is telling you the SC result isn't distinguishable.
5. **"+16% everywhere"** extrapolates from one atypical region to all regions.
6. No interval, no baseline definition, no pre-period fit or placebo-date checks shown.
7. No threats named (spillovers, concurrent events).
8. Recommends a full rollout with no plan to measure it.
</details>

<details><summary>Model answer for Scenario B</summary>

"Raising the minimum wage reduced teen employment by about 7% on average over four years, according to our best estimate. That conclusion depends on one condition: any other forces that pushed treated and untreated counties apart after the policy must have been smaller than about 60% of the largest such gap we saw *before* the policy. If they were as large as before, we couldn't rule out no effect at all. So treat this as moderate evidence, stronger for the first-year effect than for the four-year average. Evidence on what else changed in these counties at the same time, or a comparison using different control counties, would strengthen it."
</details>

<details><summary>Model answer for Part C</summary>

"The agency compared Pacific NW with a blend of regions that never looked like Pacific NW in the first place, because it's our strongest region, so most of their 37 is the difference that existed before the campaign. Our method compares how sign-ups *changed* relative to regions that were trending the same way, which isolates the campaign's lift: about 13 a week, a solid but realistic 5%."
</details>
