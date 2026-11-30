# Day 23 quiz: Bayesian A/B testing

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Prior Beta(1, 1); a variant gets 120 conversions out of 1,000 users. What is the posterior?

<details><summary>Answer</summary>

**Beta(121, 881)**, i.e. Beta(1 + 120, 1 + 1000 − 120). The posterior mean is 121/1002 ≈ 12.1%.
</details>

---

**Q2.** With a flat prior and large samples, P(B > A) is approximately equal to what frequentist quantity?

<details><summary>Answer</summary>

**1 − the one-sided p-value** for "B > A" (homework: 0.919 vs. 0.919). It's largely the same evidence on a different scale, which is useful for communication but not extra information.
</details>

---

**Q3.** "P(B > A) = 92%, so ship it." What's missing?

<details><summary>Answer</summary>

**How much** better: B could win by a trivial or even unprofitable margin. Also missing: the **prior** behind the number, **guardrails**, and whether the decision rule was fixed in advance (peeking). Report an effect size with a credible interval, or the expected loss, not just a probability.
</details>

---

**Q4.** Define expected loss for shipping B.

<details><summary>Answer</summary>

**E[max(p_A − p_B, 0)]**: the posterior-averaged amount you'd lose by shipping B *if* A is actually better (zero when B is better). Ship when it's below a pre-set **threshold of caring** (for example, 0.05 pp of conversion or $0.025 per visitor in the VWO whitepaper).
</details>

---

**Q5.** Why does an A/A test with a single look and a "P > 95% or < 5%" rule declare a winner about 10% of the time, not 5%?

<details><summary>Answer</summary>

Because you declare a winner in **either direction**. Each tail has about 5% probability under the null (with a flat prior it's like a one-sided 5% test on each side), so together that's about 10%, like a two-sided test at α = 0.10.
</details>

---

**Q6.** True or false: Bayesian A/B tests can be checked daily and stopped at P > 95% without inflating false winners.

<details><summary>Answer</summary>

**False.** Homework: false winners rose from 10% with one look to **47% with daily looks**. The posterior is valid *given the prior*, but a fixed threshold used as a stopping rule doesn't control how often you declare false winners. David Robinson's analysis reaches the same conclusion.
</details>

---

**Q7.** Name one genuine advantage of Bayesian methods for an experimentation platform.

<details><summary>Answer</summary>

**Shrinkage with informative priors learned from past experiments**, which counteracts the winner's curse and noisy small-segment results. Also: **decision-focused outputs** (expected loss, probability of exceeding a business threshold) that stakeholders find intuitive. Spotify's point is that these benefits are "earned, not free": they need good priors.
</details>

---

**Q8.** Why might a platform prefer frequentist methods as the default?

<details><summary>Answer</summary>

They give **guaranteed error rates across a program of experiments** (e.g. at most 5% false positives, with sequential designs even under monitoring), without depending on prior choices that teams could tune. That makes results comparable and auditable across hundreds of teams.
</details>

---

**Q9.** With very little data (50 users per arm), how does the prior affect P(B > A)?

<details><summary>Answer</summary>

**A lot.** With little data, the posterior is dominated by the prior: a strong prior centered on the historical conversion rate pulls both arms together and moderates P(B > A), while a flat prior lets noise drive extreme probabilities. With large samples, the data overwhelm reasonable priors.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "Should our platform switch to Bayesian A/B testing?"

<details><summary>Model answer</summary>

"It depends on what we want to fix. The common pitch, 'Bayesian lets you peek', isn't true as usually implemented: a fixed posterior threshold used as a stopping rule inflates false winners almost as much as frequentist peeking, and in my simulation it went from 10% to 47%. If peeking is the problem, the fix is **sequential testing** (group sequential or always-valid). Where Bayesian methods genuinely help is **communication and shrinkage**: P(B > A) and **expected loss** are intuitive decision metrics, and **informative priors learned from past experiments** shrink noisy results and reduce the winner's curse. My recommendation: keep frequentist sequential tests as the source of truth for error control across the program, and add Bayesian-flavored outputs (credible intervals and expected loss with empirically calibrated priors) to the readout, with operating characteristics checked by simulation. That gets us the communication benefits without losing the guarantees."

**What scores well:** debunking the peeking myth with evidence, naming the real benefits (shrinkage, expected loss), a pragmatic hybrid, and simulation-based validation.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Week 4 done 🎉 On to Phase 2: diff-diff and DiD |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.4 and Robinson's post, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q5`.
