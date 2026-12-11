# Day 34 written exercise

## Scenario
A community app launched **"Activity Highlights"** (a weekly digest of the best conversations) to **400 servers** in 3 waves over 10 weeks:
- **Wave 1 (week 3):** 106 early-access servers that **signed up** for new features.
- **Waves 2 and 3 (weeks 5 and 7):** 101 and 93 servers, rolled out as server capacity allowed.
- **100 servers** never got it during the study (held back **at random**).

**Outcome:** weekly messages per active member (baseline ≈ 49.9).
**Decision:** launch to all servers, and fund a v2?

Run `python learning/day34/readout_numbers.py` for the robustness table, the CS event study, the effect by wave and `event_study.png`.

## Part A: one-page readout (in `answers.md`)
TL;DR ≤ 3 lines, whole readout ≤ 1 page, following lesson §1.1. It must:
1. State the effect in business units **and** as a % of baseline, with a CI, using the **primary** estimator.
2. Say how rollout timing was chosen and what that means for trusting the result (wave 1 self-selected!).
3. Report the pre-launch check correctly: what it supports and what it can't prove.
4. Handle the **composition trap** at weeks 5–6 (lesson §1.3).
5. Include the robustness table with **one** reconciliation sentence.
6. End with a recommendation and next steps.

## Part B: critique this bad readout (at least 6 problems)
> **Highlights = +6.7 messages! 🚀 And still growing!**
> Our regression (unit and week fixed effects with leads and lags) shows engagement up 6.7 messages per member by week 6, and the trend is still accelerating. Before launch there was no significant difference, so the feature is proven causal. The TWFE estimate is 2.73 (p < 0.001) and the fancy methods say 3.7, so we'll report the conservative 2.73 just to be safe. Every wave benefited about equally. Let's launch to all servers and project +6.7 messages per member across the whole platform.

## Part C: plot redesign (bullets)
Look at `event_study.png`. List **4 concrete changes** that would make it more honest and readable for a product leadership audience. Hint: lesson §1.2–1.3.

## Part D (2 sentences): a VP asks, *"Why don't you just report the simple regression number? It's the standard."*

---

<details><summary>Model answer for Part A (open only after writing yours)</summary>

**TL;DR:** **Launch to all servers; size the v2 investment on the conservative number.** Activity Highlights raised weekly messages per member by **+3.7 (+7.4% of baseline; 95% CI +3.5 to +3.9)** in the servers that got it. The effect is about **+2.2 for typical servers** and **+5.3 for early-access servers**, so plan on the lower figure for a full launch.

**Design:** The feature was launched in 3 waves (weeks 3, 5, 7) to 300 servers, and 100 randomly held-back servers never got it. We compare each wave with servers that **hadn't launched yet** (Callaway-Sant'Anna, decided before analysis).

**Validity:** In the 6 weeks before launch, launched and not-yet-launched servers moved together: all pre-launch estimates are within ±0.15 of zero. This **supports** the comparison but **can't prove** it. Wave 1 **chose** to join early access, so it may differ in ways that pre-trends don't reveal. Waves 2 and 3 were capacity-driven, which is closer to as-good-as-random timing.

**Results:**
| Method | Effect | 95% CI |
|---|---|---|
| **Callaway-Sant'Anna (primary)** | **+3.69** | **[3.48, 3.89]** |
| Sun-Abraham | +3.68 | [3.59, 3.77] |
| Imputation | +3.76 | [3.70, 3.82] |
| Simple regression (TWFE), shown for reference | +2.73 | [2.58, 2.87] |

Three methods built for staggered launches agree at about +3.7. The simple regression is lower because it partly compares new adopters against servers that already had the feature.

**Over time and by wave:** The effect is +2.3 in launch week. **Some growth is real**: for the waves observed 4+ weeks (waves 1–2), it rises from +2.6 to +4.5 over weeks 0–4. But the jump to +6.2 and +6.7 at weeks 5–6 is **composition**: those weeks are measured **only on early-access servers**, whose effect is about 2.4× larger (+5.3 vs. +2.3 and +2.1). We have no data yet on typical servers beyond week 4.

**Recommendation and next steps:**
1. Launch to all servers.
2. For the remaining servers, forecast about **+2 to +2.5 messages/member/week in the first weeks**, possibly growing, but **not** the +6.7 peak and not the wave-1-heavy +3.7.
3. Keep a **random 5% holdout** for 8 weeks to measure long-run effects on typical servers.
4. Check guardrails (reports per 1k messages, notification opt-outs) before funding v2.
</details>

<details><summary>Model answer for Part B</summary>

1. **Headline uses the peak event time (+6.7)**, which comes from wave 1 only: the composition trap.
2. **"Still accelerating"** confuses composition with dynamics: the jump at weeks 5–6 comes from switching to wave 1 only. Some growth is real (waves 1–2: +2.6 → +4.5 over weeks 0–4), but not the acceleration.
3. **Naive TWFE leads and lags** on a staggered rollout: contaminated coefficients, so the pre-period "check" itself is unreliable (Day 32).
4. **"No significant pre-trend → proven causal"**: pre-tests can't prove parallel trends, and low power can hide violations (Days 24 and 27). Timing for wave 1 was self-selected.
5. **"Report TWFE 2.73 to be safe"**: TWFE is *biased*, not *conservative*. Its bias can go either way and can even flip sign. Pick the primary estimator in advance.
6. **"Every wave benefited about equally"** is false: +5.3 vs. +2.3 vs. +2.1.
7. **Projects +6.7 to the whole platform**: extrapolates the most engaged, self-selected wave's long-run effect to typical servers.
8. No CI, no baseline/%, no design description (how timing was chosen), no guardrails.
</details>

<details><summary>Model answer for Part C</summary>

- Put the **baseline (≈ 49.9 messages/member/week)** in the subtitle, or add a secondary axis in %.
- **Annotate composition**: "waves contributing: 3" at e = 0–2, "2" at e = 3–4, "1 (early access only)" at e = 5–6, or grey out the single-wave points.
- Add a **balanced-window version** (e.g. `balance_e=4`, waves 1–2, plotted for e = 0 to 4 only) or **one line per wave**, so growth isn't confused with composition.
- Use **simultaneous (sup-t) bands** and say in a caption: "pre-launch estimates within ±0.15; consistent with parallel trends but not proof".
- Mark **launch (e = 0)** with a vertical line labeled "launch week", and write a one-line takeaway as the title instead of a description.
</details>

<details><summary>Model answer for Part D</summary>

"With a launch in waves, the simple regression quietly uses servers that already have the feature as part of the comparison group, which hides some of the effect; here it understates by about a quarter (2.7 vs. 3.7). Three newer methods that avoid that mistake all agree at 3.7, so that's the number we should plan with."
</details>
