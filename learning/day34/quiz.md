# Day 34 quiz: Presenting a staggered rollout

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Name the three sections a staggered-rollout readout needs that a standard A/B readout might skip.

<details><summary>Answer</summary>

(1) **How rollout timing was chosen** (random, capacity-driven, self-selected), because it determines how credible the comparison is. (2) **A pre-period validity check** (pre-launch coefficients and placebos) with its limits. (3) **Heterogeneity and composition caveats** (by wave, which waves feed which event times). An A/B test gets the first two from randomization; a rollout has to argue for them.
</details>

---

**Q2.** Multiple choice: in today's event study, why do e = 5 and e = 6 come only from wave 1?
(a) Waves 2–3 had no effect then, (b) the panel ends at week 9, so waves launching in weeks 5 and 7 are never observed 5+ weeks after launch, (c) CS drops late waves automatically, (d) a plotting bug.

<details><summary>Answer</summary>

**(b).** Wave 2 (week 5) reaches at most e = 4 and wave 3 (week 7) at most e = 2 in a 0–9 panel. Late event times are always estimated from the earliest adopters. That's the composition trap, and here those adopters were self-selected power users.
</details>

---

**Q3 (calculation).** The CS event study reads +4.47 at e = 4 (waves 1 and 2) and +6.16 at e = 5 (wave 1 only). Wave effects are +5.27 (wave 1), +2.27 (wave 2) and +2.05 (wave 3). Roughly what share of the overall wave-1 vs. typical-wave gap does wave 1 represent, i.e., how many times bigger is wave 1's effect than the average of waves 2–3?

<details><summary>Answer</summary>

Average of waves 2–3 = (2.27 + 2.05)/2 = **2.16**, and 5.27 / 2.16 ≈ **2.4×**. So when the e = 5 average switches to wave 1 only, a big jump is expected from composition alone, not from the feature "accelerating".
</details>

---

**Q4.** True or false: "TWFE gave 2.73 and the robust methods gave 3.7, so reporting 2.73 is the conservative choice."

<details><summary>Answer</summary>

**False.** TWFE under staggered adoption is **biased, not conservative**. Its implicit weights (some negative) can push it in either direction and can even flip the sign (Day 30). Here it happens to be lower. Pick and pre-commit to a robust primary estimator, and show TWFE only to explain why it isn't used.
</details>

---

**Q5.** Give 4 rules for an honest event-study plot.

<details><summary>Answer</summary>

Any 4 of these:
- y-axis in **business units**, with the **baseline** shown;
- a clearly marked **reference period** and a **shaded pre-period**;
- **CIs**, ideally **simultaneous (sup-t) bands**;
- **composition annotation** (which waves feed each event time);
- a **robust estimator** (never naive TWFE leads and lags on a staggered rollout);
- a takeaway title.

These keep the audience from reading noise, composition or contamination as signal.
</details>

---

**Q6 (calculation).** Your plot has 6 pre-period points with pointwise 95% CIs. Treating them as independent and assuming there are no true pre-trends, what's the chance at least one looks "significant"?

<details><summary>Answer</summary>

1 − 0.95⁶ = 1 − 0.735 ≈ **26%**. That's why a single starred pre-period isn't evidence of a violation, and why sup-t bands or a joint pre-trends test (with power in mind, Day 27) are the better tool.
</details>

---

**Q7.** What does `cs.aggregate("event_study", balance_e=4)` do in diff-diff, and what does it NOT do?

<details><summary>Answer</summary>

It keeps only cohorts **observed at least 4 periods after launch** (here waves 1–2), so e = 0 to 4 are computed on a **fixed set of waves**: +2.6 → +4.5, showing real growth. It does **not** drop the later event times (e = 5–6 still appear, from wave 1 only), so restrict the plot to e ≤ 4 yourself.
</details>

---

**Q8.** Translate "we use not-yet-treated units as controls under a parallel-trends assumption" for a product VP.

<details><summary>Answer</summary>

Something like: **"We compare servers that just got the feature with servers that hadn't got it yet. Before launch, both groups were moving together, so the not-yet-launched servers show what would have happened without the feature."** Good translations keep the logic (a comparison group and why it's fair) and drop the vocabulary.
</details>

---

**Q9.** Wave 1 joined early access voluntarily; waves 2–3 were rolled out by server capacity. How should that change your causal-confidence statement?

<details><summary>Answer</summary>

Wave 1's estimate is **less credible and less generalizable**: self-selected servers may differ in ways pre-trends don't reveal (e.g., anticipation, eagerness to adopt). Capacity-driven timing for waves 2–3 is closer to as-good-as-random, so lean on them for the forecast for typical servers (+2 to +2.5). Match your confidence to how timing was assigned, not to the p-value.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Walk me through how you'd present the results of a feature rolled out in waves to our product leadership."

<details><summary>Model answer</summary>

"I'd lead with one sentence: the effect in business terms with a range, and a decision. For example, '+3.7 messages per member per week, about +7%, launch it, but plan on +2 to +2.5 for typical servers.'
Then the design in two lines: who got it when, and how the timing was chosen, because that's what makes the comparison believable.
Then one plot: an event study from a robust estimator like Callaway-Sant'Anna, with the pre-launch period shaded. I'd say 'left of the line is our placebo, and it's flat.' I'd annotate that the last weeks come only from the early-access wave, so nobody reads that as acceleration.
Then a small table showing three robust methods agree, with the simple regression included only to explain why we don't use it.
I'd close with the caveats that change decisions: early adopters responded about twice as much, and we haven't observed typical servers past four weeks. So the next step is a small holdout to measure the long-run effect."

**What scores well:** a TL;DR with units and a CI, how timing was assigned, one honest plot, a robustness table with a one-line reconciliation, the composition caveat, and a decision-oriented next step.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 35 (weekend project: one rollout, 3 estimators, reconcile) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.4 and Miller (2023), then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q7`.
