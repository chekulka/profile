# Day 54 quiz: Multi-touch attribution vs. incrementality

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** What does multi-touch attribution (MTA) do, in one sentence?

<details><summary>Answer</summary>

It splits credit for each conversion across the marketing touchpoints in that user's observed path, using a rule (last-touch, linear, time-decay) or a path model (Shapley, Markov). It allocates **observed** conversions; it doesn't estimate what would have happened **without** the ads.
</details>

---

**Q2 (calculation).** A converting path is display → email → search. How much credit does each channel get under last-touch, first-touch and linear?

<details><summary>Answer</summary>

**Last-touch:** search 1, the others 0. **First-touch:** display 1, the others 0. **Linear:** 1/3 each. Three rules give three different stories from the same path, with no ground truth to choose between them.
</details>

---

**Q3.** Why does search look so good in last-touch attribution (64.7% of credit vs. a 5.6% true share)?

<details><summary>Answer</summary>

**Selection on intent:** people search *because* they already intend to sign up, and search is usually the last step. Exposure is a **symptom** of intent, not its cause, so search collects credit for conversions that would have happened anyway.
</details>

---

**Q4.** Multiple choice: replacing last-touch with Shapley-value attribution on the same path data:
(a) makes it causal, (b) redistributes credit, but still relies on observational paths, so it inherits selection bias, (c) removes baseline conversions, (d) works without user tracking.

<details><summary>Answer</summary>

**(b).** Data-driven rules compare conversion rates across paths with and without a channel, but those paths are **self-selected**. Without randomization, they can't separate the channel's effect from the intent that led to the exposure.
</details>

---

**Q5 (calculation).** MTA credits 23,600 conversions to ads, and experiments show 5,550 are incremental. What's the inflation factor, and where does the gap come from?

<details><summary>Answer</summary>

23,600 / 5,550 ≈ **4.3×**. MTA distributes **all** converting paths among channels, including the **baseline** conversions from people who would have signed up anyway. It has no counterfactual.
</details>

---

**Q6.** How does a ghost-ads (or holdout) experiment measure incrementality?

<details><summary>Answer</summary>

It **randomly** withholds the ad from a share of users who *would* have been shown it (ghost ads log who would have been served). Comparing conversion rates between the exposed group and the held-out group gives the causal lift. Homework: 2.95 pp (SE 0.33) → 2,960 incremental vs. 3,007 true.
</details>

---

**Q7.** True or false: privacy changes (losing third-party cookies, mobile ad IDs) mainly affect MTA, not geo experiments or MMM.

<details><summary>Answer</summary>

**True.** MTA needs **user-level cross-site and cross-device paths**, which are increasingly unavailable. Geo experiments and MMM use **aggregate** data (market-week sign-ups and spend), so they're privacy-durable. That's a major reason measurement stacks are shifting toward them.
</details>

---

**Q8.** Name three types of touchpoints MTA systematically misses.

<details><summary>Answer</summary>

Any three of these:
- **TV, radio and podcasts.**
- **Out-of-home.**
- **Word of mouth and PR.**
- **Walled-garden impressions** you can't join to your path data.
- **Cross-device** exposures.
- **Organic brand effects** from past campaigns.
</details>

---

**Q9.** In a triangulated measurement stack, what role should MTA play?

<details><summary>Answer</summary>

**Within-channel, relative optimization:** which keyword, creative or audience performs better inside a channel. Ideally it's adjusted by **incrementality factors** from experiments. Cross-channel budgets come from a **calibrated MMM**, and causal truth comes from **experiments**.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Our attribution dashboard says paid search drives 65% of sign-ups, so the search team wants display's budget. What's your take?"

<details><summary>Model answer</summary>

"That dashboard is last-touch attribution, which answers 'what was the last thing people clicked', not 'what caused the sign-up'. Search has a built-in advantage: people search for us *because* they already intend to sign up, so it's usually the final step whether or not the ad mattered. Display reaches people earlier, before they're looking, so it rarely gets the last click even when it creates the intent.
In simulations like ours, last-touch gives search about two-thirds of the credit while its true incremental share is around 6%, and display's real contribution can be several times what the dashboard shows. More broadly, attribution splits up *every* conversion, including people who'd have signed up anyway.
So before moving budget I'd run **incrementality tests**: a display holdout, or a geo test, plus a branded-search holdout, which often shows that people simply click the organic result instead. I'd use those results to calibrate our media mix model and set the budget split on **incremental** returns. Attribution is still useful for optimizing *within* search, like which keywords convert better, but not for deciding between search and display."

**What scores well:** naming selection on intent, the missing counterfactual, a concrete experiment plan (display holdout, branded-search holdout, geo test), calibrated MMM for cross-channel decisions, and MTA's legitimate within-channel role.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 55 (Friday: communicating the measurement stack) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.4 and Gordon et al.'s conclusions, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q4`.
