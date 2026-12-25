# Day 48 quiz: The test plan and the brand-lift readout

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1 (calculation).** Spend $50,000, value per sign-up $100, and expected sign-ups in treated markets without the campaign 20,000. What is the break-even lift?

<details><summary>Answer</summary>

Needed incremental = 50,000 / 100 = 500 sign-ups, and 500 / 20,000 = **2.5%**. That's the lift the test must be able to detect to answer "did it pay?"
</details>

---

**Q2.** Name the seven sections of a one-page geo test plan.

<details><summary>Answer</summary>

(1) **Decision rule.** (2) **Hypothesis and primary metric** (plus secondary). (3) **Design:** unit, assignment, seed, exclusions, duration, post-window. (4) **Economics:** spend, value, break-even. (5) **Power:** MDE, power, size vs. break-even. (6) **Analysis:** estimator, inference, robustness. (7) **Threats and guardrails.**
</details>

---

**Q3.** Why does pre-registration make a null result informative?

<details><summary>Answer</summary>

Because the metric, window, markets and power were fixed in advance, a null result means "the lift is likely **below the MDE**", a real finding. Without pre-registration, a null invites post-hoc searching (other metrics, windows, segments) until something is "significant", which inflates false positives.
</details>

---

**Q4.** Multiple choice: a design has MDE 4% and break-even 2.5%. Leadership's question is "did it pay?". The design is:
(a) adequate, (b) inadequate: profitable lifts between 2.5% and 4% will often be missed, (c) adequate if the size is 5%, (d) adequate if run longer.

<details><summary>Answer</summary>

**(b).** The MDE must be **at or below** break-even. Longer runs help only if the noise is week-to-week, not drifting trends (Day 47), so (d) isn't guaranteed.
</details>

---

**Q5.** In the exercise, Design C (6 GeoLift markets) had MDE 3.8%, but its break-even was 6.25%. Why is its break-even so high?

<details><summary>Answer</summary>

The same $90k is spent on **fewer, smaller markets** (12,000 expected sign-ups vs. 31,000), so the 750 incremental sign-ups needed are a larger **percentage** of the base. Concentrating spend raises the bar the campaign has to clear.
</details>

---

**Q6.** A brand-lift readout reports "awareness rose from 38% to 42% in campaign regions". What's the first thing missing?

<details><summary>Answer</summary>

A **control group**: the same change in non-campaign regions (DiD). Without it, seasonality, national news or competitor activity are indistinguishable from the campaign.
</details>

---

**Q7.** True or false: n = 1,800 respondents per wave means the readout's SE should be computed as if there were 1,800 independent observations.

<details><summary>Answer</summary>

**False.** Weighting reduces the **effective** sample size (deff), and respondents within regions are correlated, with treatment assigned by region. Use design-based SEs (weights + PSU = region), report n_eff and the number of regions, and consider a wild bootstrap with few regions.
</details>

---

**Q8.** Why shouldn't a +4 pt awareness lift justify "tripling the budget"?

<details><summary>Answer</summary>

(1) Awareness is upstream: consideration and sign-ups may not move. (2) No iROAS was computed. (3) Effects **saturate**: the marginal return at 3× spend is typically far below the average return at 1× (MMM saturation curves, Week 9). (4) The test says nothing about spend levels it didn't test.
</details>

---

**Q9.** Rewrite for leadership: "The effect was not statistically significant (p = 0.31)."

<details><summary>Answer</summary>

Something like: "The estimated lift was +1.1%, and our test could have detected lifts of about 2.2% or more. So if there is an effect, it's most likely **smaller than about 2%**, below our 2.4% break-even." Give the estimate, the range or MDE, and the business implication, not just "not significant".
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Walk me through how you'd set up measurement for a new brand campaign before it launches."

<details><summary>Model answer</summary>

"I start from the decision. What will we do if it works, and what does 'works' mean in money? With finance, I compute the break-even: spend divided by the value of an outcome gives the incremental outcomes needed, which I express as a percentage lift on the expected baseline.
Then the design. If the media can be geo-targeted, I randomize markets, ideally in pairs matched on historical trends, with exclusions for markets with known local events, plus a post-campaign window for lagged brand effects.
I simulate power on our own history to get the MDE and confirm the false-positive rate is about 5%. If the MDE is above break-even, I fix the design before launch: more markets, tighter pairs or a less noisy metric.
I pre-register one primary business metric, like sign-ups, the analysis method that matches the design, and secondary brand-tracker metrics like awareness and consideration via survey DiD.
After the campaign, the readout follows the plan: lift with an interval, iROAS vs. break-even, the funnel, the agreed robustness checks, and the decision we agreed on in advance. That way even a null result tells us something."

**What scores well:** decision-first framing, the break-even calculation, randomized or matched geo design, simulated power vs. break-even with a size check, pre-registration, brand plus business metrics, and a readout tied back to the plan.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 49 (weekend: design and analyze a mock geo-lift test) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.1–1.4, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q5`.
