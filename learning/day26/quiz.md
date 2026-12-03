# Day 26 quiz: placebo and falsification tests

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** What is the core logic of a placebo test?

<details><summary>Answer</summary>

Apply the same method **where the true effect must be zero** (a fake time, fake group or fake outcome). Finding an "effect" there means the design picks up something other than the treatment (pre-existing trends, shocks, data errors), which undermines the real estimate.
</details>

---

**Q2.** A fake-timing test (treatment pretended to start at period 2, pre-period data only) finds +0.85 with p = 0.001. What does this suggest?

<details><summary>Answer</summary>

**A pre-existing differential trend**: the treated group was already diverging before treatment. The real DiD estimate likely includes this trend, so it's biased (Day 24's bias formula). Next steps: a better control group, covariates, synthetic DiD, or Honest DiD bounds.
</details>

---

**Q3.** In the homework, the unclustered fake-timing test gave p = 0.17 on violated data, while the clustered one gave p = 0.001. What's the lesson?

<details><summary>Answer</summary>

**Diagnostics need correct inference too.** With the wrong SEs (here too large, since unit-level correlation wasn't modeled correctly), the placebo test lacked power and **missed a real violation**. Always pass the same `cluster=` you'd use for the main estimate, e.g. via `**estimator_kwargs` in `run_all_placebo_tests`.
</details>

---

**Q4.** You run a permutation test with 300 permutations, and the real effect is larger than all of them. What is the p-value, and why can't it be smaller?

<details><summary>Answer</summary>

**p = 1/301 ≈ 0.0033.** The observed assignment is counted as one of the possible assignments, so the smallest attainable p is 1/(B + 1). For more resolution, run more permutations (e.g. 1,000 gives about 0.001).
</details>

---

**Q5.** What does a permutation (randomization-inference) test assume, and what doesn't it need?

<details><summary>Answer</summary>

It assumes that under the null, **treatment labels are exchangeable** across units (any unit could have been treated). It **doesn't** need normality, large samples, or a correct SE formula. That makes it valuable with few treated units, though exchangeability is questionable if treated units were chosen for a reason.
</details>

---

**Q6.** Leave-one-out shows ATTs between 1.85 and 1.96 when each unit is dropped. What can you conclude, and what can't you?

<details><summary>Answer</summary>

**Can:** no single unit drives the estimate, so it's robust to outliers and influential units. **Can't:** that it's unbiased. If parallel trends fails for all treated units, every leave-one-out estimate is biased the same way (Part 2's violated data looked "stable" too).
</details>

---

**Q7.** Leave-one-out shows that dropping unit 0 moves the ATT from 3.9 to 1.9. What do you do?

<details><summary>Answer</summary>

**Investigate unit 0 before anything else**: a data error (as in the homework), a genuinely different unit, or a concurrent shock. Report results with and without it and explain why. Never just drop it silently because it's "inconvenient".
</details>

---

**Q8.** Which placebo is most like the synthetic-control "placebo in space" approach? A) Fake timing B) Fake group / permutation C) Leave-one-out D) Fake outcome

<details><summary>Answer</summary>

**B.** Placebo-in-space reassigns the treatment to each control unit in turn and compares their fake effects with the real one, which is a permutation over units. (Synthetic control comes in week 7.)
</details>

---

**Q9.** Why should placebo tests be pre-planned, like the main analysis?

<details><summary>Answer</summary>

Running many placebo variations and reporting only the ones that pass is a form of **multiple testing and selective reporting** (Day 11). Pre-specify which placebos you'll run, and report all of them, including any that fail.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Your DiD shows a 5% lift from a regional launch. How would you convince a skeptical VP it's real?"

<details><summary>Model answer</summary>

"I'd present the estimate together with a falsification battery that was planned in advance. **Fake timing:** if I pretend the launch happened a few weeks earlier, using only pre-launch data, the 'effect' should be zero, and it is. **Permutation:** if I randomly reassign which regions were 'treated' a thousand times, the real 5% should be in the extreme tail; our p-value is about 0.001. **Leave-one-out:** dropping each region in turn, the estimate stays between 4.5% and 5.5%, so no single region drives it. **Event study:** flat before launch and a jump after. All diagnostics use the same clustered inference as the main estimate. Then I'd be honest about the limits: these tests can't prove parallel trends, so I'd add an Honest DiD sensitivity bound showing how big a trend violation would need to be to erase the effect."

**What scores well:** multiple complementary placebos, quantified results, consistent inference, and honesty about limits plus sensitivity analysis.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 27 |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.4 and The Effect ch. 18, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q5`.
