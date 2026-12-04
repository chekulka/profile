# Day 27 (Week 5, Day 4): Pre-trends power: what could your pre-test even detect?

**Time:** about 80 minutes (30 study, 35 homework, 15 quiz)
**Job skill:** "deep expertise in … causal inference" (OpenAI, Discord). This turns Day 24's warning ("no significant pre-trend ≠ parallel trends") into **numbers you can report**.

## 1. Concepts

### 1.1 The question Roth (2022) asks
Before trusting "pre-trends look fine", ask: **how big a violation could this pre-test detect?** If it can only see huge violations, passing it means little.

### 1.2 Minimum detectable violation (MDV)
For a chosen violation shape (linear, constant, last period only), the MDV is the **smallest violation that the pre-test detects with 80% power**. In diff-diff:
```python
es = dd.TwoWayFixedEffects().fit(data, outcome=..., treatment=..., time=..., unit=...,
                                 event_study=True, post_periods=[4, 5, 6, 7])
pt = dd.compute_pretrends_power(es, M=0.3)   # M = a violation size to evaluate
pt.mdv, pt.power, pt.power_at(0.15)
```
It works with event-study results from TWFE (event-study mode), Callaway-Sant'Anna, Sun-Abraham and others (weeks 6–7).

### 1.3 Translate the MDV into bias
For a **linear** violation of slope M per period (relative to the reference period, the last pre-period), event time e is biased by M·e. With 4 post periods, the average bias is **M × 2.5**.
| Panel | MDV (per period) | Bias at MDV | Share of the true ATT (2.0) |
|---|---|---|---|
| 40 units | **0.30** | 0.74 | **37%** |
| 400 units | 0.12 | 0.30 | 15% |

With 40 units, a violation big enough to inflate the estimate by **37%** would still pass the pre-test **20% of the time**, and smaller harmful violations pass most of the time (only 36% power at slope 0.15).

### 1.4 How to report it
Instead of "no significant pre-trends", write:
> *"Our pre-trend test has 80% power only against linear violations of at least 0.30 per period, which would bias the estimate by up to about 37%. Smaller violations can't be ruled out, so we complement the test with Honest DiD sensitivity bounds."*

Then use **Honest DiD** (week 7) to show how the CI changes under violations up to a stated size.

### 1.5 The event study is the key visual
The pre-period coefficients (relative to the reference period) are what the pre-test examines. Always plot them with CIs (`plot_event_study`), and read them **together with the MDV**: wide CIs mean "flat-looking" proves little.

## 2. Study materials (in this order)
1. 📄 ⭐ **Roth (2022), "Pretest with Caution"**. Read §2–3 (power of pre-tests and the proposed power analysis): https://www.jonathandroth.com/assets/files/roth_pretrends_testing.pdf
2. 📖 **diff-diff pre-trends power API** (`compute_pretrends_power`, `PreTrendsPower`, `plot_pretrends_power`): https://diff-diff.readthedocs.io/en/stable/api/pretrends.html · offline: `python -c "import diff_diff as d; help(d.compute_pretrends_power)"`
3. 📖 **The Effect, ch. 17 "Event Studies"** (reading event-study plots): https://theeffectbook.net/ch-EventStudies.html
4. 📖 **Jonathan Roth's DiD Resources**, lecture slides on pre-trends and sensitivity: https://www.jonathandroth.com/did-resources/

## 3. Homework
```bash
python learning/day27/homework.py
```
3 parts: the MDV and bias for 40 units, the same with 400 units, and reading the event-study table. Answer Q-A and Q-B in `learning/day27/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can define the MDV and compute it with `compute_pretrends_power`.
- [ ] I can convert a linear-violation MDV into bias on the ATT.
- [ ] I can write an honest pre-trends sentence for a readout.
- [ ] I can run a TWFE event study in diff-diff (`event_study=True, post_periods=...`).
