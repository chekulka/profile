"""Day 37 homework: Honest DiD (Rambachan & Roth) on the minimum-wage panel (mpdta).

Run:  python learning/day37/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import warnings

import numpy as np
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 37 homework")

d = dd.load_mpdta()
cols = dict(outcome="lemp", unit="countyreal", time="year", first_treat="first_treat")

# Event study with a UNIVERSAL base period: pre coefficients are levels relative to e = -1
cs = dd.CallawaySantAnna(base_period="universal").fit(d, **cols)
es = cs.aggregate("event_study")
beta = es.to_dataframe().set_index("event_time")["att"]
print("   event study:", beta.round(4).to_dict())

# ---------------------------------------------------------------------------
# Part 1: the target theta = average effect over post periods e = 0..3
# ---------------------------------------------------------------------------
theta_hat = None  # TODO: beta.loc[[0, 1, 2, 3]].mean()
if theta_hat is not None:
    r0 = dd.compute_honest_did(es, method="relative_magnitude", M=0.0)
    print(f"   theta_hat = {theta_hat:.4f} | Honest DiD at M=0: identified set [{r0.lb:.4f}, {r0.ub:.4f}], "
          f"robust CI [{r0.ci_lb:.4f}, {r0.ci_ub:.4f}]")
    print(f"[{'PASS' if abs(theta_hat - r0.lb) < 1e-6 and abs(r0.ub - r0.lb) < 1e-9 else 'FAIL'}] "
          "Part 1 at M = 0 the identified set collapses to the ordinary DiD point estimate")

    # -----------------------------------------------------------------------
    # Part 2: the relative-magnitudes identified set BY HAND
    # -----------------------------------------------------------------------
    pre = beta.loc[[-4, -3, -2, -1]].values                 # levels, with e = -1 normalized to 0
    max_pre_change = None  # TODO: np.abs(np.diff(pre)).max()
    if max_pre_change is not None:
        M = 1.0
        # at post period k (k = 0..3) the violation can drift up to (k + 1) * M * max_pre_change
        half_width = None  # TODO: np.mean([(k + 1) * M * max_pre_change for k in range(4)])
        if half_width is not None:
            r1 = dd.compute_honest_did(es, method="relative_magnitude", M=M)
            print(f"   max |pre change| = {max_pre_change:.4f} | by hand at M=1: "
                  f"[{theta_hat - half_width:.4f}, {theta_hat + half_width:.4f}] | diff-diff [{r1.lb:.4f}, {r1.ub:.4f}]")
            ok = abs((theta_hat - half_width) - r1.lb) < 1e-6 and abs((theta_hat + half_width) - r1.ub) < 1e-6
            print(f"[{'PASS' if ok else 'FAIL'}] Part 2 your hand-computed RM identified set matches diff-diff")

# ---------------------------------------------------------------------------
# Part 3: sensitivity grid + breakdown value
# ---------------------------------------------------------------------------
h = dd.HonestDiD(method="relative_magnitude")
grid = None  # TODO: h.sensitivity_analysis(es, M_grid=[0, 0.25, 0.5, 0.75, 1.0, 1.5])
if grid is not None:
    print(grid.to_dataframe()[["M", "ci_lb", "ci_ub", "is_significant"]].round(4).to_string(index=False))
    m_bar = None  # TODO: h.breakdown_value(es)
    if m_bar is not None:
        print(f"   breakdown value (RM): M_bar = {m_bar:.2f}")
        print(f"[{'PASS' if 0.5 < m_bar < 0.75 else 'FAIL'}] Part 3 the effect survives violations up to "
              f"~{m_bar:.0%} of the worst pre-period change, but not 1x")
        # Q-A (answers.md): write the one-sentence readout for this breakdown value. Would you call the
        # minimum-wage result "robust"? Why or why not?

# ---------------------------------------------------------------------------
# Part 4: the choice of restriction and target matters
# ---------------------------------------------------------------------------
m_bar_sd = None  # TODO: dd.HonestDiD(method="smoothness").breakdown_value(es)
on_impact = None  # TODO: dd.compute_honest_did(es, method="relative_magnitude", M=1.0, l_vec=np.array([1, 0, 0, 0]))
if m_bar_sd is not None and on_impact is not None:
    avg = dd.compute_honest_did(es, method="relative_magnitude", M=1.0)
    print(f"   smoothness breakdown M_bar = {m_bar_sd:.4f} (slope change per period, in log points)")
    print(f"   at RM M=1: CI width on-impact {on_impact.ci_ub - on_impact.ci_lb:.4f} | "
          f"4-year average {avg.ci_ub - avg.ci_lb:.4f}")
    ok = m_bar_sd < 0.02 and (on_impact.ci_ub - on_impact.ci_lb) < (avg.ci_ub - avg.ci_lb)
    print(f"[{'PASS' if ok else 'FAIL'}] Part 4 fragile to a bending trend (smoothness); "
          "on-impact bounds are tighter because violations accumulate over time")
    # Q-B (answers.md): given Day 35 (treated counties drifting down pre-treatment), which restriction
    # is more defensible here, RM or smoothness, and why? Which target would you pre-register?
