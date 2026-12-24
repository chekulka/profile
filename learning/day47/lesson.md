# Day 47 (Week 8, Day 4): Powering a lift test: how many markets, how long, how many treated?

**Time:** about 90 minutes (30 study, 45 homework, 15 quiz)
**Job skill:** **Anthropic Brand Measurement Lead**: "design measurement programs, determine test feasibility". Before any campaign test, leadership asks *"can we even detect it?"* Today you answer by simulation, because geo tests rarely fit textbook formulas.

## 1. Concepts

### 1.1 Why simulate power for geo tests?
The Day 3 formula (MDE ≈ 2.8 × SE) still holds, but **the SE of a geo test is hard to write down**:
- markets differ in size and in how they track national trends (factor structure);
- noise is correlated over time;
- there are few clusters;
- the estimator may be SDiD.

So **simulate**: generate realistic fake data (ideally resampled from your own history), inject a known lift, run the planned analysis, and count how often it's detected. `dd.simulate_power` does this loop for any diff-diff estimator, including your own `data_generator`.

### 1.2 Lever 1: more markets (homework, +3% lift, 8 weeks, half treated)
| Markets | Power |
|---|---|
| 20 | 0.41 |
| 40 | 0.55 |
| 80 | 0.77 |

Even 80 markets don't quite reach 80% power at +3%. That's the cue to combine levers: matched pairs (Day 46), a less noisy metric, or accepting a larger MDE.

### 1.3 Lever 2: a longer campaign. It depends on the noise.
| Campaign weeks | Drifting national trends (+3%) | Weekly noise only (+1%) |
|---|---|---|
| 4 | 0.59 | 0.79 |
| 8 | 0.55 | 0.96 |
| 12 | 0.60 | 0.99 |

- **Week-to-week noise** averages out: power rises with duration.
- **Markets drifting apart** (they load differently on national trends) does **not** average out. Longer tests even give trends more time to diverge.

So look at your **historical data first**. If markets drift, don't buy duration: buy **markets**, **pairing on trajectories**, or an estimator that models the drift (SDiD).

### 1.4 Lever 3: how many get treated? The few-treated trap.
**Power is best near a 50/50 split** for a fixed total. With only **4 of 40** markets treated:
- **Clustered DiD:** size **0.135**, i.e., 13.5% false positives at a nominal 5% (Day 25: few treated clusters), with power 0.56.
- **Synthetic DiD** (40 sims): size **0.075**, power **0.90** at +4%. It models the drift with unit and time weights.

**Always check the size** (power at effect 0) in a power simulation. A design that "has great power" but rejects 13% of the time under the null is lying to you.

### 1.5 The test-plan power paragraph (template)
> "With [N] markets ([n_T] treated, randomized in matched pairs), [pre] weeks of history and a [k]-week campaign, analyzed with [estimator], simulations on our historical data show [power]% power to detect a [x]% lift at α = 0.05 (false-positive rate [size]%). Our break-even lift is [b]%, so the test [can / cannot] tell us whether the campaign pays for itself."

### 1.6 Other practical levers
- **A better metric:** less noisy, closer to the campaign (e.g., branded search, site visits), or CUPED-style pre-period adjustment (Week 3).
- **A post-period holdout:** extend measurement after the flight for lagged brand effects (more weeks, but with the drift caveat).
- **Fewer, bigger units vs. many small units:** trade spillover risk against power.

## 2. Study materials (in this order)
1. 📖 ⭐ **diff-diff tutorial 06, "Power analysis"**: `PowerAnalysis` (analytical) vs. `simulate_power`, power curves, and the simulation-based MDE. Read the simulation sections: https://diff-diff.readthedocs.io/en/stable/tutorials/06_power_analysis.html
2. 📖 **diff-diff Power Analysis API** (`simulate_power`, `simulate_mde`, `simulate_sample_size`): https://diff-diff.readthedocs.io/en/latest/api/power.html
3. 📖 **Meta GeoLift walkthrough**, the power-analysis and market-selection sections (simulated historical tests over a lift grid): https://facebookincubator.github.io/GeoLift/docs/GettingStarted/Walkthrough
4. 📄 **Vaver & Koehler (2011)**, the section on how many geos and test length: https://services.google.com/fh/files/blogs/geo_experiments_final_version.pdf
5. 🔁 Day 3 (power and MDE), Day 25 (few clusters), Day 46 (matched pairs).

## 3. Homework
```bash
python learning/day47/homework.py
```
There are 3 parts:
1. Vary the number of markets.
2. Vary the duration, under two kinds of noise.
3. 4 treated markets: DiD vs. SDiD, checking both **size** and power.

Answer Q-A and Q-B in `learning/day47/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can explain why geo-test power is simulated rather than computed by formula.
- [ ] I can use `dd.simulate_power` with a custom data generator.
- [ ] I know when a longer test helps (weekly noise) and when it doesn't (drifting trends).
- [ ] I always report size (the false-positive rate) alongside power.
- [ ] I can write the test-plan power paragraph, with the MDE compared to break-even.
