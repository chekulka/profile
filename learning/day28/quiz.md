# Day 28 quiz: an end-to-end DiD (Card & Krueger)

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** List diff-diff's 8 practitioner steps in order (short names).

<details><summary>Answer</summary>

**1** target parameter → **2** identification assumptions → **3** test parallel trends → **4** choose estimator → **5** estimate (print the cluster count, choose inference) → **6** sensitivity analysis → **7** heterogeneity → **8** robustness.
</details>

---

**Q2.** Why can't you run a pre-trend test in Card & Krueger's data?

<details><summary>Answer</summary>

There's **only one pre-treatment period** (Feb 1992). A pre-trend test needs at least two pre-periods to compare how the groups changed before treatment. You must argue parallel trends from the design (similar neighboring regions, same industry), or bring in extra data.
</details>

---

**Q3.** What is the "first stage" here, and why check it?

<details><summary>Answer</summary>

Whether the policy actually changed **wages**: a DiD on starting wages shows NJ rose about $0.48 more than PA. If wages hadn't changed (stores already paying above $5.05, or not complying), there would be no treatment to evaluate, and a null employment effect would mean nothing.
</details>

---

**Q4.** The main estimate is +2.75 FTE (95% CI +0.19 to +5.32). State it in one plain sentence.

<details><summary>Answer</summary>

"Relative to Pennsylvania, NJ fast-food stores' employment **rose by about 2.75 full-time-equivalent workers per store** after the minimum-wage increase, with a 95% CI of roughly 0.2 to 5.3; the data are inconsistent with a large employment decline." Add the caveats from the threats section.
</details>

---

**Q5.** Treatment varies by state, and there are 2 states. Why do store-clustered SEs overstate certainty?

<details><summary>Answer</summary>

Any **state-level shock** in 1992 (NJ's economy, local demand) hits all NJ stores together and looks exactly like a policy effect. Clustering by store assumes stores are independent, so it ignores this common shock. With only 2 clusters at the treatment level, valid cluster-robust inference is essentially impossible (Day 25), and the true uncertainty is larger than the reported CI.
</details>

---

**Q6.** The chain results range from −1.35 (KFC) to +4.67 (Burger King). Is KFC's effect really negative?

<details><summary>Answer</summary>

**Probably just noise.** The SEs are 1.1–2.9, so every chain's CI overlaps the others, and with 4 subgroups some divergence is expected by chance (Day 11). Treat heterogeneity as a hypothesis unless it was pre-specified and survives a correction or replication.
</details>

---

**Q7.** Adding chain fixed effects barely changed the ATT (2.75 → 2.81). Why is that expected?

<details><summary>Answer</summary>

The 2x2 DiD already differences out fixed store (and chain) characteristics, so chain FEs mostly absorb level differences that don't affect the DiD. A stable estimate across specifications is a good sign of robustness, but it doesn't address the state-level threat.
</details>

---

**Q8.** What did Neumark & Wascher (2000) argue, and what's the general lesson?

<details><summary>Answer</summary>

Using **payroll records** instead of phone-survey employment counts, they found that NJ employment **fell** relative to PA. Card & Krueger replied with BLS data supporting their original finding. **Lesson: measurement quality can flip a causal conclusion**, so validate the outcome data, not just the design.
</details>

---

**Q9.** How would a modern researcher make this study more convincing?

<details><summary>Answer</summary>

Use **many states that raised minimum wages at different times** (staggered adoption) with modern estimators (Callaway-Sant'Anna, Sun-Abraham; week 6), event studies with pre-trends, administrative employment data, many clusters for valid inference, and Honest DiD sensitivity. For a single state, use synthetic control or SDiD (week 7).
</details>

---

**Q10 (interview, answer out loud in 3 minutes).** "Walk me through how you'd evaluate a policy that one state adopted, using a neighboring state as the control."

<details><summary>Model answer</summary>

"I'd follow a structured workflow. **Target:** the ATT on the outcome for the adopting state's units, over a clearly defined window. **Assumptions:** parallel trends with the neighbor, no anticipation, no cross-border spillovers. **Evidence for parallel trends:** if I have several pre-periods, an event study plus a pre-trends power analysis; with one pre-period, I can only argue from design. **First stage:** confirm the policy actually changed what it targets. **Estimation:** 2x2 DiD on unit-level panel data, balanced and unbalanced versions. **Inference:** this is the weak spot. With two states, state-level shocks are confounded with the policy, and unit-clustered SEs overstate certainty, so I'd say that explicitly, try **synthetic control or SDiD** with many donor states, and use **placebo-in-space** inference. **Robustness:** fixed effects, subgroups (labeled exploratory), alternative data sources. Then a readout that leads with the estimate and range, and states the threats honestly."

**What scores well:** structure, the first stage, recognizing the 2-cluster problem, a better design (SCM/SDiD, staggered), and honest communication.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Week 5 done 🎉 Sunday review next |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Revisit Days 24–27 |
