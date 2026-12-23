# Day 46 quiz: Designing geo-lift tests

**Pass mark: 8/10.** Answer on paper first, then open the answers.

---

**Q1.** Why are geo experiments the default for measuring TV, podcast or brand campaigns?

<details><summary>Answer</summary>

You can't randomize *individuals'* exposure to broadcast media, and user-level ad tracking is limited by privacy. Randomizing **markets** to campaign vs. holdout gives a clean comparison on business outcomes (sign-ups, revenue) without tracking individuals.
</details>

---

**Q2.** In the simulation, "business picks the 20 biggest" was unbiased on average (mean 0.0395 vs. truth 0.0392). Why is it still a bad design?

<details><summary>Answer</summary>

Its **SD was 0.034**, about 3× complete randomization's, because big markets ride national trends differently. Unbiased "on average over futures" doesn't help: you only get **one** future, where the estimate can be off by several percentage points (Day 42: −1.3% vs. +6%). And you can't tell from inside that one realization how far off you are.
</details>

---

**Q3 (calculation).** A design's estimate has SD 0.013 (log points). What's the approximate MDE at 80% power, 5% two-sided, as a % lift?

<details><summary>Answer</summary>

MDE ≈ 2.8 × 0.013 = 0.0364 log points, and e^0.0364 − 1 ≈ **3.7%**. Effects smaller than that will usually be missed. (The homework printed ~3.6% using the unrounded SD.)
</details>

---

**Q4.** Describe a matched-pair geo design in 4 steps.

<details><summary>Answer</summary>

(1) Use only **pre-period data**. (2) **Pair** markets with the most similar pre-period trajectories (or levels and trends). (3) **Randomize within each pair**: a coin flip decides which gets the campaign. (4) **Analyze by pair**: the effect = the mean of within-pair (post − pre) differences, SE from the spread of pair differences.
</details>

---

**Q5.** Multiple choice: why did matched pairs cut the SD roughly in half vs. complete randomization?
(a) It uses more markets, (b) paired markets share similar trend exposure, so national shocks cancel within pairs, (c) it removes bias, (d) the coin flip is fairer.

<details><summary>Answer</summary>

**(b).** Markets with similar pre-period trajectories respond similarly to national demand swings. Within-pair differences cancel most of that shared noise, leaving the campaign effect plus a small residual. Both designs are unbiased; pairing improves **precision**.
</details>

---

**Q6.** True or false: after running a matched-pair test, a standard unpaired DiD is the most efficient analysis.

<details><summary>Answer</summary>

**False.** **Analyze as you randomized.** The paired analysis uses the design's structure: the SE comes from within-pair differences. In the homework the paired SE (0.0039) was below the unpaired DiD's (0.0049). Ignoring pairs throws away precision you paid for in the design.
</details>

---

**Q7 (calculation).** Break-even lift (Day 42) is 3%. Your planned design has an MDE of 5%. What should you do?

<details><summary>Answer</summary>

**Redesign before launch.** With MDE > break-even, a profitable campaign (lift between 3% and 5%) will often look "not significant", so the test can't answer "did it pay?". Options: more markets, longer duration, matched pairs or stratification, a better outcome metric (less noisy), or accept a one-sided or Bayesian decision rule agreed in advance.
</details>

---

**Q8.** What does Meta's GeoLift add for tests with only a few treatment markets?

<details><summary>Answer</summary>

It **searches over candidate treatment-market sets** and runs a **synthetic-control-based power analysis** on historical data, recommending the markets (and duration) with good pre-period fit and the highest power for the planned lift. It also lets you exclude markets from treatment while keeping them in the control pool.
</details>

---

**Q9.** Name three threats to a geo test's validity and the design response to each.

<details><summary>Answer</summary>

Any three of these:
- **Spillovers** (commuters, media overlap) → use large non-adjacent units such as DMAs, and buffer zones.
- **Local events** (a sports final, a storm) → exclude known event markets from treatment, and use matched pairs.
- **Lagged brand effects** → include a post-campaign observation window.
- **Budget leakage** (national buys reaching holdouts) → restrict media to geo-targetable channels.
- **Small number of markets** → randomization inference or Trimmed Match, and report the number of geos.
</details>

---

**Q10 (interview, answer out loud in 90 seconds).** "The CMO wants to run the new brand campaign in our 20 biggest markets and measure lift against the rest. How do you respond?"

<details><summary>Model answer</summary>

"I'd keep the budget at 20 markets but change **which** 20. If we pick the biggest, they differ systematically from the rest: they follow national trends differently, so any lift estimate gets mixed with those trends. In our simulations that made the estimate about 3× noisier, and on our last campaign a naive comparison even showed a negative effect when the real lift was positive.
Instead, I'd pair all 40 markets by how similarly their sign-ups moved over the last six months and flip a coin within each pair. We still treat 20 markets, a mix of large and small, and each has a look-alike holdout. That design can detect about a 2% lift, versus about 10% for 'the 20 biggest', and our break-even is about 3%, so only the paired design can tell us whether the campaign paid for itself.
If running in the biggest markets matters for other reasons, we can stratify by size so half the big markets are treated, or keep a randomized holdout among them. I'd pre-register the plan, the analysis and the break-even before launch."

**What scores well:** keeping the business constraint while fixing the selection, explaining confounding in plain terms, quantified precision (MDE vs. break-even), a matched-pair or stratified alternative, and pre-registration.
</details>

---

### Scoring
| Score | Next step |
|---|---|
| 9–10 | Move on to Day 47 (lift-test power and design: how many markets, how long) |
| 8 | Pass. Re-read the explanations for the questions you missed |
| ≤ 7 | Re-read lesson §1.2–1.5 and Vaver & Koehler §2–4, then retake tomorrow |

Record your score in `answers.md`, e.g. `Quiz: 9/10, missed Q3`.
