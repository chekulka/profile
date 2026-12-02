# Day 25 (Week 5, Day 2): DiD inference: clustering, few clusters, wild bootstrap, covariates

**Time:** about 90 minutes (35 study, 40 homework, 15 quiz)
**Job skill:** "deep expertise in statistics, causal inference" (OpenAI, Discord). This is step 5 of diff-diff's workflow: *"Always print the cluster count first and choose the inference method based on it."*

## 1. Concepts

### 1.1 Why clustering matters in DiD
Treatment is usually assigned to **groups** (states, markets, servers), and outcomes within a group share shocks (local news, weather, economy). Individual-level SEs treat every person as independent, so they're far too small. Bertrand, Duflo & Mullainathan (2004) found that placebo laws looked "significant" in up to **45%** of cases. Your homework: **70%** false positives with no clustering.
**Rule: cluster at the level of treatment assignment** (and of serial correlation).

### 1.2 Cluster-robust SEs (CR1) need *many* clusters, and many *treated* clusters
CR1 (Liang-Zeger) is consistent as the number of clusters grows. With few clusters, and especially **few treated clusters**, it **under-estimates** uncertainty. Homework: 20 states with only 2 treated gives **22%** false positives with CR1.

### 1.3 The wild cluster bootstrap
Resample by flipping the signs (Rademacher weights) of whole clusters' residuals under the null, then recompute the test statistic many times. It's much more reliable with few clusters (homework: **0.5%** FPR, which is conservative; with very few treated clusters it can be under-powered). In diff-diff: `DifferenceInDifferences(cluster="state", inference="wild_bootstrap", n_bootstrap=999)`.
diff-diff's guide: **≥ 50 clusters → cluster-robust; fewer → wild bootstrap.** With 1–3 treated units, consider **synthetic control or SDiD** (week 7) and permutation or placebo inference (Day 26).

### 1.4 Covariates and fixed effects in DiD
- `fit(..., covariates=["x"])` adds **pre-treatment** covariates (conditional parallel trends, or precision).
- `fixed_effects=[...]` (dummies) or `absorb=[...]` (demeaning) add group fixed effects. In a 2x2 design, unit or state FEs **don't change the ATT**, since DiD already differences out fixed differences (Part 2b).
- **Surprise in Part 2:** a strong individual-level covariate barely changes the SE, because the noise that matters is the **state × period shock**. Individual covariates can't remove cluster-level noise. You need more clusters, or covariates that explain the cluster-level shocks.
- Bad-control rule (Day 13): never add a covariate that the treatment can change.

## 2. Study materials (in this order)
1. 📄 ⭐ **Bertrand, Duflo & Mullainathan (2004), "How Much Should We Trust Differences-in-Differences Estimates?"** (QJE). Read the introduction and the placebo-law results (free PDF): https://personal.utdallas.edu/~d.sul/Econo2/Marianne_etal_QJE_04.pdf · NBER WP: https://www.nber.org/papers/w8841
2. 📄 ⭐ **Cameron & Miller (2015), "A Practitioner's Guide to Cluster-Robust Inference"** (JHR). Read §II (basics) and §VI (few clusters, the wild bootstrap): https://cameron.econ.ucdavis.edu/research/Cameron_Miller_JHR_2015_February.pdf
3. 📄 Optional: **MacKinnon, Nielsen & Webb, "Cluster-Robust Inference: A Guide to Empirical Practice"** (2022): https://arxiv.org/pdf/2205.03285
4. 📖 diff-diff: `help(dd.DifferenceInDifferences)` (see the `cluster`, `vcov_type`, `inference` parameters) and `get_llm_guide('practitioner')` step 5.

## 3. Homework
```bash
python learning/day25/homework.py   # about 30-60 seconds
```
2 parts: false positive rates under few treated clusters, then covariates and fixed effects. Answer Q-A and Q-B in `learning/day25/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I always cluster at the level of treatment assignment, and I can explain why.
- [ ] I know why CR1 fails with few (treated) clusters, and what the wild cluster bootstrap does.
- [ ] I can run DiD with `cluster=`, `inference="wild_bootstrap"`, `covariates=`, `absorb=` in diff-diff.
- [ ] I understand why individual covariates can't fix cluster-level noise.
