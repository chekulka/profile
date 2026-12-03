# Day 26 (Week 5, Day 3): Placebo and falsification tests

**Time:** about 85 minutes (30 study, 40 homework, 15 quiz)
**Job skill:** "deep expertise in causal inference … practical challenges" (OpenAI, Discord). This is step 6 of diff-diff's workflow (sensitivity and falsification). Placebo tests are how you *earn* trust in a quasi-experiment.

## 1. Concepts

### 1.1 The logic of a placebo test
Apply your method somewhere **an effect should NOT exist**. If you find one anyway, your design is picking up something other than the treatment: trends, shocks, chance or a data error.

### 1.2 The diff-diff placebo toolkit
| Test | Function | Question it asks |
|---|---|---|
| **Fake timing** | `placebo_timing_test(..., fake_treatment_period=2, post_periods=POST)` | Pretend treatment started earlier, using pre-period data only. Is there an "effect" before anything happened? |
| **Fake group** | `placebo_group_test(..., fake_treated_units=[...])` | Pretend some control units were treated. Is there an effect? |
| **Permutation** | `permutation_test(..., n_permutations=1000)` | Randomly reassign which units are treated many times. How often is the fake effect as big as the real one? |
| **Leave-one-out** | `leave_one_out_test(...)` | Drop each unit in turn. Does any single unit drive the result? |
| **All of the above** | `run_all_placebo_tests(..., pre_periods, post_periods, **estimator_kwargs)` | The suite. Pass `cluster="unit"` through! |

### 1.3 Reading the results (your homework)
- **Clean data:** fake-timing effects ≈ 0 (p 0.54–0.79); permutation p = 0.0033 (the real ATT beats all 300 reshuffles); leave-one-out ATTs range only **1.85–1.96**.
- **Permutation p-values have a floor:** with B permutations, the smallest possible p is 1/(B + 1) = 1/301 ≈ 0.0033. Its strength is that it needs **no distributional assumptions**, only that treatment assignment could have been exchangeable across units.
- **Violated pre-trends:** the fake-timing "effect" of +0.85 is **only detected when clustered by unit** (p = 0.0014 vs. 0.17). Diagnostics need correct inference too (Days 3, 25).
- **Leave-one-out** pinpoints a single corrupted unit that inflated the ATT from about 1.9 to **3.9**.

### 1.4 What placebo tests can't do
- Passing them doesn't *prove* the design is valid; they're falsification tests that can only reject.
- **Leave-one-out stability ≠ unbiasedness:** in Part 2's violated data, every unit is biased the same way, so dropping one changes nothing.
- They have the same **power** limits as pre-tests (Day 24), so report them alongside sensitivity analysis (Honest DiD, week 7).

## 2. Study materials (in this order)
1. 📖 ⭐ **The Effect, ch. 18 "Difference-in-Differences"**, the sections on testing prior trends and placebo tests (about 20 min): https://theeffectbook.net/ch-DifferenceinDifference.html
2. 📖 **"Randomization Inference: A Gentle Introduction"** (the logic behind permutation tests, about 15 min): https://vyasenov.github.io/blog/randomization-inference.html
3. 📖 **diff-diff diagnostics API** (placebo, permutation and leave-one-out functions): https://diff-diff.readthedocs.io/en/stable/api/diagnostics.html · offline: `python -c "import diff_diff as d; help(d.run_all_placebo_tests)"`
4. 📖 Optional: **World Bank DIME Wiki, "Difference-in-Differences"** (practical placebo checks): https://dimewiki.worldbank.org/Difference-in-Differences

## 3. Homework
```bash
python learning/day26/homework.py
```
3 parts: the full suite on clean data, the clustered vs. unclustered fake-timing test on violated data, and leave-one-out on an outlier. Answer Q-A, Q-B and Q-C in `learning/day26/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can explain the logic of placebo tests and name four types.
- [ ] I can run `run_all_placebo_tests` with the right clustering and interpret each output.
- [ ] I know the permutation p-value floor 1/(B + 1), and what the permutation test assumes.
- [ ] I can explain why leave-one-out stability doesn't prove unbiasedness.
