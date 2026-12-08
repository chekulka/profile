# Day 31 (Week 6, Day 2): Callaway & Sant'Anna: staggered DiD done right

**Time:** about 90 minutes (40 study, 35 homework, 15 quiz)
**Job skill:** "causal inference … heterogeneous effects" (OpenAI, Discord). `CallawaySantAnna` is the workhorse of modern staggered DiD and of diff-diff.

## 1. Concepts

### 1.1 The building block: group-time ATTs
For each **cohort g** (units first treated in period g) and each period t, estimate

  **ATT(g, t) = E[Yₜ − Y_{g−1} | cohort g] − E[Yₜ − Y_{g−1} | clean controls]**

That's a separate **clean 2x2 DiD** for each (g, t): compare cohort g's change since just before its adoption with the change for units **not treated by t**. Never-treated units (default), or **not-yet-treated** units (`control_group="not_yet_treated"`), are the only controls. **No forbidden comparisons** (Day 30).

### 1.2 Aggregations (post-fit, no refitting)
`cs.aggregate(...)` turns the many ATT(g, t) into interpretable summaries:
| Aggregation | Answers | Homework result |
|---|---|---|
| `"simple"` / `cs.att` | The overall average effect on the treated | **4.25** (truth 4.22; TWFE 3.01 ❌) |
| `"event_study"` | The effect by **time since adoption** e | e = 0: **2.04**, e = 3: **5.03**, growing by about 1 per period |
| `"group"` | The average effect per cohort | g = 3: 5.0 > g = 5: 4.1 > g = 7: 3.0 (longer exposure → bigger) |

### 1.3 Assumptions
- **Parallel trends** between each cohort and its comparison group. It can be **conditional on covariates** (`covariates=[...]`, doubly robust by default in the paper).
- **No anticipation** (or set `anticipation=k`).
- **Never-treated vs. not-yet-treated** controls rest on different parallel-trends assumptions. Not-yet-treated uses more data, and is **required when everyone is eventually treated**.

### 1.4 Reading an event study
- **Pre-period (e < 0) coefficients ≈ 0** support parallel trends (with Day 27's caveat about power).
- **The post-period shape** is a product insight: effects that grow mean a feature needs time, so short evaluations under-measure it, and launch forecasts should use the matured effect.

## 2. Study materials (in this order)
1. 📖 ⭐ **"Introduction to DiD with Multiple Time Periods"** (the authors' own vignette: ATT(g, t), aggregations, pitfalls): https://bcallaway11.github.io/did/articles/multi-period-did.html
2. 📄 **Callaway & Sant'Anna (2021), "Difference-in-Differences with Multiple Time Periods"** (J. Econometrics). Read §1–3: https://arxiv.org/abs/1803.09015
3. 📖 **diff-diff staggered API and tutorials** (`CallawaySantAnna`, `aggregate`): https://diff-diff.readthedocs.io/en/stable/api/staggered.html · offline: `python -c "import diff_diff as d; help(d.CallawaySantAnna)"`
4. 📖 **Baker et al., "DiD Designs: A Practitioner's Guide"**, the staggered-adoption section (continuing from Day 30): https://psantanna.com/files/DiD_JEL.pdf

## 3. Homework
```bash
python learning/day31/homework.py
```
3 parts: the overall ATT vs. TWFE, the event-study aggregation, and the group aggregation plus not-yet-treated controls. Answer Q-A and Q-B in `learning/day31/answers.md`.

## 4. Quiz
Take [`quiz.md`](quiz.md) (10 questions, pass mark 8/10).

## 5. Check yourself
- [ ] I can define ATT(g, t) and explain why it avoids forbidden comparisons.
- [ ] I can run `CallawaySantAnna` and use the `simple`, `event_study` and `group` aggregations.
- [ ] I know when to use never-treated vs. not-yet-treated controls.
- [ ] I can turn an event-study shape into a product recommendation.
