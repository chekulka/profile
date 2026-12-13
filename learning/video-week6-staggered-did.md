# Video tutorial script: "Staggered rollouts: why TWFE lies and 5 estimators that don't"

**Source material:** Week 6 (Days 30–35) of this learning plan.
**Target length:** about 18 minutes, in 8 chapters.
**Audience:** data scientists and analysts who know basic A/B testing and 2x2 difference-in-differences.
**Format:** talking head plus screen recording (Python / Jupyter) plus a few slides.

**Promise to the viewer, said in the first 20 seconds:** "When a feature or policy rolls out in waves, the standard regression can give you the wrong answer, even the wrong sign. By the end of this video you'll know why, which modern estimators fix it, and how to explain to your boss why they don't all agree, using real data in about 20 lines of Python."

---

## Learning objectives (show as an on-screen checklist)
1. Explain why two-way fixed effects (TWFE) breaks with staggered adoption and heterogeneous effects.
2. Diagnose TWFE with the Goodman-Bacon decomposition.
3. Run Callaway-Sant'Anna, Sun-Abraham, imputation (BJS) and stacked DiD with the `diff-diff` Python library.
4. Reconcile disagreements by classifying each gap as **estimand**, **control group**, **assumption** or **noise**.
5. Present the result to non-technical stakeholders without falling into the composition trap.

---

## Chapter list (paste into the YouTube description)
```
00:00 Why staggered rollouts break the standard regression
01:30 The setup: waves, cohorts, event time
03:30 Why TWFE fails: forbidden comparisons and Bacon
06:00 Fix #1: Callaway & Sant'Anna
08:00 Fix #2: Sun & Abraham (fake pre-trends)
10:00 Fix #3 and #4: imputation, two-stage, stacked
12:30 Real data: 5 estimators on the minimum-wage panel
16:00 How to present it (and the composition trap)
17:30 Recap and interview answer
```

---

## Scene-by-scene script

### 0. Cold open (0:00–1:30)
**On screen:** two numbers side by side: "True effect: 4.20" and "TWFE regression: 1.51".
**Narration:**
> "This is a simulated feature launch where I *know* the true effect: 4.2. The regression that almost every team runs, unit and time fixed effects, says 1.5. That's not noise; it's a systematic bias. It happens whenever you launch in waves and the effect grows or differs across waves, which is most real launches. Let's see why, and how to fix it."

**B-roll idea:** a map or timeline with groups lighting up at different times.

### 1. The setup (1:30–3:30)
**Slide: key vocabulary.**
- **Cohort (g):** the period a unit first gets treated. Never-treated units have g = 0.
- **Event time (e = t − g):** periods since adoption. e < 0 is pre-launch.
- **ATT(g, t):** the average effect for cohort g at time t, the building block of everything that follows.
- **Staggered adoption:** different cohorts start at different times, and once treated they stay treated.

**Narration:**
> "A two-group, two-period DiD compares one before-after change with another. With waves there are many possible comparisons, and the regression picks a weighted mix of them for you, sometimes badly."

### 2. Why TWFE fails (3:30–6:00)
**Slide: the 'forbidden comparison'.**
- TWFE is a weighted average of every 2x2 comparison in the data (Goodman-Bacon, 2021).
- One of those comparisons uses **already-treated units as the control** (later vs. earlier). If the early cohort's effect is still growing, its "control trend" contains treatment effect, and that gets *subtracted*.
- The weights can even be negative, so TWFE can get the sign wrong.

**Screen recording (Day 30 numbers):**
| Scenario | Truth | TWFE |
|---|---|---|
| Constant effects | 2.00 | 1.99 ✅ |
| Effects grow after adoption, everyone eventually treated | 4.20 | 1.51 ❌ |

> "Bacon decomposition: **49%** of TWFE's weight sits on later-vs-earlier comparisons whose average effect is only **0.11**. That's where the answer went."

**Key line:** "TWFE is fine when effects are constant. It breaks when effects change over time **and** adoption is staggered."

### 3. Fix #1: Callaway & Sant'Anna (6:00–8:00)
**Slide: the recipe.**
1. Estimate every ATT(g, t) as a clean 2x2: cohort g vs. **never-treated** (or **not-yet-treated**) units, from base year g − 1.
2. Aggregate: `simple` (the overall effect), `event_study` (by e), `group` (by cohort).

**Code on screen:**
```python
cs = dd.CallawaySantAnna().fit(d, outcome="y", unit="unit", time="period", first_treat="first_treat")
cs.aggregate("event_study").to_dataframe()
```
**Day 31 numbers:** truth 4.22 · CS **4.25** ✅ · TWFE 3.01 ❌. Event study: e = 0: 2.04 → e = 3: 5.03.
**Tip to say:** "If there are no never-treated units, use `control_group='not_yet_treated'`."

### 4. Fix #2: Sun & Abraham (8:00–10:00)
**The hook:** "The event-study plot, our main diagnostic, can lie too."
**Slide:** the naive dynamic TWFE (leads and lags) is *contaminated* by effects from other event times when cohorts differ.
**Day 32 demo:** true pre-trends are exactly zero, yet the naive event study shows **+1.30 at e = −5** (a fake pre-trend). Sun-Abraham shows about zero.
> "Teams kill valid analyses because of fake pre-trends like this. Before you blame the design, check the estimator."

**Code:** `sa = dd.SunAbraham().fit(...)`, then `sa.event_study_effects`.
Day 32's simulation: overall SA 5.90 = CS 5.90, truth 5.86.

### 5. Fixes #3 and #4: imputation, two-stage, stacked (10:00–12:30)
**Slide: imputation (Borusyak, Jaravel & Spiess) in 3 steps.**
1. Fit unit + time fixed effects on **untreated observations only**.
2. Predict Y(0) for treated observations and compute τ = Y − Ŷ(0).
3. Average τ any way you like.

> "It's the most efficient of the bunch. The price: it assumes parallel trends in *every* pre-period, not just the last one."

**Two-stage (Gardner):** the same point estimate as imputation, computed in two regressions. Only the standard errors differ, so always say which variance estimator you used.

**Stacked DiD (Wing, Freedman & Hollingsworth):** one mini-experiment per cohort in a fixed window [−κ_pre, κ_post], stacked with corrective weights. It **drops cohorts** that can't fill the window, so it answers a narrower question (the "trimmed aggregate ATT").

**Day 33 numbers:**
- truth 6.20 · TWFE 4.29 ❌ · imputation 6.16 · CS 6.23.
- Stacked 5.72 vs. its *own* trimmed truth of 5.67 ✅.
- Efficiency over 20 simulated datasets: error SD 0.036 for imputation vs. 0.055 for CS.

**Show-off moment:** imputation by hand in 4 lines matches the library to 6 decimals:
```python
fe = smf.ols("y ~ C(unit) + C(period)", data=d[d.treated == 0]).fit()
tr = d[d.treated == 1].copy()
tr["y0_hat"] = fe.predict(tr)
att = (tr.y - tr.y0_hat).mean()
```

### 6. Real data: 5 estimators, one answer (12:30–16:00), the centerpiece
**Data:** `dd.load_mpdta()` is Callaway & Sant'Anna's own example.
- 500 US counties, 2003–2007.
- Minimum-wage increases in waves: **2004 (20 counties), 2006 (40), 2007 (131)**; 309 never treated.
- Outcome: log teen employment (−0.04 ≈ −4%).

**The full demo (tested, runs as-is):**
```python
import diff_diff as dd
import statsmodels.formula.api as smf

d = dd.load_mpdta()
d["treated"] = ((d.first_treat > 0) & (d.year >= d.first_treat)).astype(int)
cols = dict(outcome="lemp", unit="countyreal", time="year", first_treat="first_treat")

twfe = smf.ols("lemp ~ treated + C(countyreal) + C(year)", data=d).fit().params["treated"]
bacon = dd.BaconDecomposition().fit(d, **cols)
cs  = dd.CallawaySantAnna().fit(d, **cols)
sa  = dd.SunAbraham().fit(d, **cols)
imp = dd.ImputationDiD().fit(d, **cols)
stk = dd.StackedDiD(kappa_pre=1, kappa_post=1, control_group="never_treated").fit(d, **cols)

print(bacon.weight_by_type())
for name, att in [("TWFE", twfe), ("CS", cs.att), ("SA", sa.att), ("Imputation", imp.att), ("Stacked", stk.att)]:
    print(f"{name:<11}{att:+.3f}")

dd.plot_event_study(cs.aggregate("event_study"), title="Minimum wage and teen employment")
```

**Results table (put on screen):**
| Estimator | ATT | ≈ % | Why it differs from CS |
|---|---|---|---|
| TWFE (naive) | −0.037 | −3.6% | **Weighting**: 86% of its weight is on clean comparisons, so the bias is small *here* |
| **Callaway-Sant'Anna (primary)** | **−0.040** | **−3.9%** | (reference) |
| Sun-Abraham | −0.040 | −3.9% | same: a consistency check |
| Imputation | −0.048 | −4.7% | **Assumption**: uses all pre-years, and treated counties were already drifting down |
| Stacked, κ = (1, 1) | −0.029 | −2.9% | **Estimand**: drops the 2007 wave and keeps only e = 0–1 |

**The magic moment to film:** compute CS on stacked's exact estimand (waves 2004 and 2006, e = 0–1, weighted by cohort size) and you get **−0.0288, identical to stacked**.
> "The 'disagreement' disappears once you ask both methods the same question."

**The imputation gap:** on a common (universal) base, treated counties sit **+0.025** above their e = −1 level at e = −3 and −2, so they were already declining before treatment. CS anchors on the year before treatment and ignores that drift; imputation absorbs it.
> "This gap is a pre-trend signal, not noise. That's what sensitivity analysis (Honest DiD) is for."

**Sanity check to mention:** the CS numbers match the authors' R `did` package: overall −0.040; event study e = 0: −0.020, e = 1: −0.051, e = 2: −0.137, e = 3: −0.101.

### 7. Presenting it (16:00–17:30)
**Slide: 5 rules for an honest event-study plot.**
1. Business units on the y-axis, with the baseline in the subtitle.
2. Shade the pre-period and mark the reference period (e = −1).
3. Show CIs, ideally simultaneous (sup-t) bands. With 6 pre-periods, at least one looks "significant" by chance about 26% of the time.
4. **Annotate composition**: late event times often come from the earliest wave only.
5. Never plot naive TWFE leads and lags on a staggered rollout.

**The composition trap (Day 34 example):** the plot rises from +2.3 to +6.7, but weeks 5–6 come only from early-access power users, whose effect is about 2.4× bigger. Some growth is real (+2.6 → +4.5 for waves 1–2 over weeks 0–4), but the "acceleration" is composition.

**Jargon translation slide:**
| Say this… | …instead of |
|---|---|
| "servers that hadn't launched yet act as the comparison" | not-yet-treated controls |
| "before launch, both groups moved together" | parallel trends |
| "the old method sometimes compares against already-launched servers" | forbidden comparisons |

### 8. Recap and interview answer (17:30–18:00)
**On-screen recap (5 bullets):**
1. TWFE breaks with staggered timing and changing effects; diagnose it with Bacon.
2. CS and SA build clean comparisons and agree when set up the same way.
3. Imputation is the most efficient but needs parallel trends in every pre-period.
4. Stacked answers a trimmed question, so align estimands before comparing.
5. Classify every gap: **estimand · control group · assumption · noise**.

**Interview line to close on:**
> "Robust estimators agree on about −4%. TWFE is close because most of its weight is clean. Stacked differs only because it measures a narrower window, and I can reproduce it exactly. Imputation is more negative because it leans on pre-periods where treated counties were already declining, so I'd headline Callaway-Sant'Anna and add a sensitivity analysis."

**Call to action:** "Code and quiz are linked below. Try reproducing the stacked number from Callaway-Sant'Anna yourself."

---

## Production notes
- **Environment:** `pip install diff-diff statsmodels matplotlib` (`learning/requirements.txt`). `load_mpdta()` needs no download.
- **Figures to pre-render:** the CS event study on mpdta (from the demo), Day 34's `learning/day34/event_study.png` for the composition trap, and a Bacon scatter (2x2 effect vs. weight, colored by comparison type).
- **Keep on screen:** the 5-estimator table during all of chapter 6.
- **Common mistakes to call out in captions:**
  - "TWFE is conservative." False: it's biased in either direction.
  - "No significant pre-trend means it's causal." Pre-tests can't prove parallel trends.
  - Comparing estimators without aligning cohorts, windows and control groups.
  - Using `time=` for static TWFE in diff-diff; static TWFE takes `post=`.

**Thumbnail and title ideas:**
- "Your DiD regression is lying (staggered rollouts)"
- "1.51 vs 4.20: why TWFE fails"
- "5 DiD estimators, 1 answer"

---

## References (all free; show in the description)
- Goodman-Bacon (2021), *Difference-in-differences with variation in treatment timing*: the TWFE decomposition.
- Callaway & Sant'Anna (2021), *Difference-in-Differences with Multiple Time Periods*: https://arxiv.org/abs/1803.09015
- Sun & Abraham (2021), *Estimating Dynamic Treatment Effects in Event Studies…*: https://arxiv.org/abs/1804.05785
- Borusyak, Jaravel & Spiess (2024), *Revisiting Event Study Designs*: https://arxiv.org/abs/2108.12419
- Gardner et al., *Two-stage differences in differences*: https://arxiv.org/abs/2207.05943
- Wing, Freedman & Hollingsworth (2024), *Stacked Difference-in-Differences*: https://www.nber.org/papers/w32054
- Miller (2023), *An Introductory Guide to Event Study Models*, JEP: https://www.aeaweb.org/doi/10.1257/jep.37.2.203
- R `did` package mpdta walkthrough: https://cran.r-project.org/web/packages/did/vignettes/did-basics.html
- diff-diff docs: https://diff-diff.readthedocs.io/en/stable/
