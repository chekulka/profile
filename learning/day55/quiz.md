# Day 55 quiz: One story from three numbers

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Rank these by causal strength: an uncalibrated MMM, a randomized geo lift test, last-touch attribution, and an MMM calibrated to lift tests.

<details><summary>Answer</summary>

**Geo lift test > calibrated MMM > uncalibrated MMM > last-touch attribution.** Randomization is the only design that guarantees no confounding. Calibration transfers some of that strength to the MMM. Attribution is observational and incomplete.
</details>

---

**Q2.** Why does podcast last-touch attribution (0.4) sit so far below the geo test (1.5)?

<details><summary>Answer</summary>

Attribution only sees **trackable** responses (promo codes, UTM clicks). Most podcast-driven sign-ups happen later via search, direct visits or other devices, which is invisible in the path data. So attribution **under-credits** upper-funnel and offline channels, the opposite of its over-crediting of search.
</details>

---

**Q3.** Why might the uncalibrated MMM (2.6) sit above the geo test (1.5)?

<details><summary>Answer</summary>

**Confounding:** podcast spend was concentrated in Q4 peak season, so the model credits podcasts with some seasonal demand. Also wide uncertainty (1.2–4.1), and possible prior or collinearity effects. The test is randomized, so it doesn't suffer from this.
</details>

---

**Q4.** Multiple choice: the first rung of the reconciliation ladder is:
(a) pick the highest number, (b) align the estimands (average vs. marginal, window, population, outcome), (c) average the three numbers, (d) drop the dashboard.

<details><summary>Answer</summary>

**(b).** Numbers that answer different questions can't be compared until you know what each measures. Averaging mixes biased and unbiased estimates, and picking the highest is motivated reasoning.
</details>

---

**Q5 (calculation).** Calibrated podcast ROI is 1.6 on $1.2M spend. What's the estimated incremental revenue? Should spend double if marginal ROI is 1.1?

<details><summary>Answer</summary>

1.6 × $1.2M = **$1.92M** incremental revenue. **Don't double**: the next dollars return only about $1.10 (barely above break-even), and doubling moves further up the saturation curve, where marginal ROI likely drops below 1. Test a spend increase first.
</details>

---

**Q6.** True or false: "The geo test was only 8 weeks, so we can ignore it."

<details><summary>Answer</summary>

**False.** A short window may **miss carryover**, so the test may slightly *under*state long-run ROI. That's a reason to widen the prior or extend future tests, not to discard the only randomized evidence.
</details>

---

**Q7.** What goes on the "one number" slide, and what goes on the next slide?

<details><summary>Answer</summary>

**Slide 1:** the decision-relevant number, e.g., "We'll plan at ROI 1.6 (1.2–2.0)", and the decision. **Slide 2:** a "why they differ" table explaining what each tool measures and its bias. This avoids presenting three numbers as competing truths.
</details>

---

**Q8.** How do you prioritize which channels to lift-test next?

<details><summary>Answer</summary>

By **spend × uncertainty**: the channels where a wrong ROI costs the most money. Large budget with a wide MMM interval (or a big MMM–attribution gap) comes first. Also include channels where a decision is pending, e.g., a proposed spend increase, and prefer tests that measure the estimand needed (marginal ROI for scaling decisions).
</details>

---

**Q9.** Give each tool its proper job in one phrase each.

<details><summary>Answer</summary>

**Experiments:** causal truth anchors (and calibration inputs). **MMM (calibrated):** cross-channel budget allocation and saturation. **Attribution:** within-channel tactical optimization (creatives, keywords, audiences), adjusted by incrementality factors.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Leadership is confused: the dashboard, the MMM and the geo test all give different podcast ROIs. How do you run that meeting?"

<details><summary>Model answer</summary>

"I'd open with the number we'll plan with and the decision, not the three numbers. For example: 'We're planning podcasts at about $1.60 per dollar, with a range of $1.20 to $2.00, and holding spend flat.'
Then one slide explaining that the three tools answer different questions. The **dashboard** counts tracked clicks, which is why it's low: most podcast listeners sign up later without a code. The **media mix model** sees everything but is observational, and because we bought podcasts in our peak season, it over-credited them. The **geo test** randomized markets, so it's our most reliable causal evidence, and we used it to calibrate the model, which brought the 2.6 down to 1.6.
Then the budget logic: average return is 1.6, but the *next* dollar returns about 1.1, so doubling would be a mistake.
I'd close with the test roadmap: a spend-increase test for podcasts, and testing our next most uncertain big channel.
The goal is that leadership leaves with one number, a clear decision, and trust in how we got there, not a debate about which dashboard to believe."

**What scores well:** leading with the decision, the why-they-differ framing, the evidence hierarchy, calibration explained simply, average vs. marginal ROI, and a forward test roadmap.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 56 (weekend: executive readout, "Is our brand spend working?") |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.1–1.4, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q8`.
