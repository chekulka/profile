# Day 23 (Week 4, Day 4): Bayesian A/B testing: what "probability to beat control" really means

**Time:** about 80 minutes (30 study, 35 homework, 15 quiz)
**Job skill:** "deep expertise in statistics … communicate complex statistical concepts clearly" (OpenAI). Many tools (VWO, some internal platforms) report Bayesian numbers, and interviewers like asking for an honest comparison.

## 1. Concepts

### 1.1 The Bayesian recipe for conversion rates
- Prior: p ~ Beta(α₀, β₀) (Beta(1, 1) = flat)
- Data: c conversions out of n users
- **Posterior: p ~ Beta(α₀ + c, β₀ + n − c)**
- Draw from both arms' posteriors and compute **P(B > A)**, the "probability to beat control".

### 1.2 What it is, and what it isn't
- With a flat prior and lots of data, **P(B > A) ≈ 1 − one-sided p-value** (homework: 0.919 vs. 0.919). It's mostly a different *wording* of the same evidence, not new information.
- "92% chance B is better" says **nothing about how much better**. B could be better by a trivial amount.
- It depends on the **prior**. A flat prior is a choice too, and with small samples, priors matter.

### 1.3 Expected loss (Stucchio / VWO)
Decision-focused: **E[max(p_A − p_B, 0)]** = the expected shortfall in conversion rate if you ship B and it's actually worse. Ship when the expected loss falls below a **threshold of caring** that you set in advance as a business-risk decision. Homework: shipping B risks only 0.016 pp of conversion, below a 0.05 pp threshold, so you ship.

### 1.4 Bayesian ≠ peeking-proof
A popular claim is that "Bayesian tests can be checked anytime." But if you **stop when P(B > A) > 95% (or < 5%)**, the frequency of declaring false winners in A/A tests still rises with every look. Homework: **10% with one look, 47% with daily looks**. (David Robinson: "Not Exactly.") Bayesian posteriors are coherent *given the prior*, but a fixed threshold used as a stopping rule doesn't control error rates. Use sequential designs (Days 19–20), or Bayesian decision rules analyzed for their operating characteristics.

### 1.5 Why Spotify isn't (mainly) Bayesian
Spotify argues that frequentist methods give **error-rate guarantees across a program of experiments**, which matter for a platform. Bayesian benefits (shrinkage against the winner's curse, intuitive outputs) are real but "earned, not free": they need good priors, usually learned from past experiments.

## 2. Study materials (in this order)
1. 📖 ⭐ **David Robinson, "Is Bayesian A/B Testing Immune to Peeking? Not Exactly"** (about 15 min): http://varianceexplained.org/r/bayesian-ab-testing/
2. 📄 **Chris Stucchio, "Bayesian A/B Testing at VWO"** (the expected-loss whitepaper). Read §1–3: https://wingify.com/downloads/VWO_SmartStats_technical_whitepaper.pdf
3. 📖 **Spotify Confidence, "Why not Bayes?"** (about 10 min): https://confidence.spotify.com/why-not-bayes
4. 📖 Optional: **Spotify Engineering, "Why Spotify Is Not Using Bayesian A/B Testing"** (2026): https://engineering.atspotify.com/2026/9/why-spotify-is-not-using-bayesian-a-b-testing

## 3. Homework
```bash
python learning/day23/homework.py
```
3 parts with automatic checks. Write answers to Q-A and Q-B in `learning/day23/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can compute Beta posteriors and P(B > A) by simulation.
- [ ] I can explain why P(B > A) ≈ 1 − one-sided p with a flat prior, and what it leaves out.
- [ ] I can explain expected loss and the "threshold of caring".
- [ ] I can explain why Bayesian stopping rules aren't automatically peeking-proof.
- [ ] I can give a balanced Bayesian vs. frequentist answer for a platform.
