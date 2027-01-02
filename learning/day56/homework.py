"""Day 56 weekend project: the executive readout, "Is our brand spend working?"

Run:  python learning/day56/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped. Produces learning/day56/dashboard.png,
then write the 5-slide story in answers.md (Part 5).
The numbers come from this track's own work: the Day 49 geo test, the Day 53 calibrated MMM, the Day 55 triangulation.
"""
import os
import warnings

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
print("Day 56 weekend project: executive readout")

# ---------------------------------------------------------------------------
# Inputs (recomputed from the Day 49 world so the dashboard is reproducible)
# ---------------------------------------------------------------------------
M, PRE, POST = 40, 30, 8
W = PRE + POST
_r = np.random.default_rng(49)
size = np.exp(_r.normal(0, 0.6, M))
L = _r.uniform(0.2, 1.5, (M, 2))


def world(seed):
    r = np.random.default_rng(seed)
    F = np.cumsum(r.normal(0, 1, (W, 2)), axis=0)
    return np.log(120 * size)[None, :] + 0.03 * F @ L.T + r.normal(0, 0.02, (W, M))


def pairs_assign(ly, r):
    X = ly[:PRE] - ly[:PRE].mean(0)
    D = ((X[:, :, None] - X[:, None, :]) ** 2).sum(0)
    np.fill_diagonal(D, np.inf)
    left, tr, pairs = set(range(M)), np.zeros(M, int), []
    while left:
        idx = sorted(left)
        i, j = np.unravel_index(np.argmin(D[np.ix_(idx, idx)]), (len(idx), len(idx)))
        a, b = idx[i], idx[j]
        w = a if r.random() < 0.5 else b
        tr[w] = 1
        pairs.append((w, b if w == a else a))
        left -= {a, b}
    return tr, pairs


history = world(2032)
tr, pairs = pairs_assign(history, np.random.default_rng(1))
ly = history + np.log(1.04) * tr[None, :] * (np.arange(W) >= PRE)[:, None]

# ---------------------------------------------------------------------------
# Part 1: the weekly geo-lift gap (campaign minus matched holdout, % vs pre-period), for the dashboard
# ---------------------------------------------------------------------------
t_idx = np.array([p[0] for p in pairs])
c_idx = np.array([p[1] for p in pairs])
base = ly[:PRE].mean(0)
gap = None  # TODO: 100 * (np.exp(((ly[:, t_idx] - base[t_idx]) - (ly[:, c_idx] - base[c_idx])).mean(1)) - 1)
if gap is not None:
    pre_gap, post_gap = gap[:PRE].mean(), gap[PRE:].mean()
    print(f"   weekly gap: pre-period mean {pre_gap:+.2f}% | campaign weeks mean {post_gap:+.2f}%")
    ok = abs(pre_gap) < 0.5 and 3.0 < post_gap < 5.0
    print(f"[{'PASS' if ok else 'FAIL'}] Part 1 flat before launch, about +4% during the campaign")

# ---------------------------------------------------------------------------
# Part 2: the calibrated TV response curve and marginal ROI at current spend (Day 53 calibrated model)
# revenue/week from TV = beta * hill(adstocked spend); steady-state adstock of weekly spend s = s / (1 - decay)
# ---------------------------------------------------------------------------
BETA, DECAY, HALF, CURRENT = 113.7, 0.6, 100.0, 50.0       # calibrated beta (Day 53), decay, half-sat, $k/week now
resp = lambda s: BETA * (s / (1 - DECAY)) / (s / (1 - DECAY) + HALF)
avg_roas = resp(CURRENT) / CURRENT
marginal = None  # TODO: (resp(CURRENT + 1) - resp(CURRENT - 1)) / 2        (revenue from the next $1k)
if marginal is not None:
    print(f"   TV at ${CURRENT:.0f}k/week: average ROAS {avg_roas:.2f} | marginal ROAS {marginal:.2f}")
    ok = marginal < avg_roas and 0 < marginal < 1.0
    print(f"[{'PASS' if ok else 'FAIL'}] Part 2 at current spend the next TV dollar returns less than $1: don't scale TV")

# ---------------------------------------------------------------------------
# Part 3: the triangulation table (Day 55 logic): pick the PLANNING number per channel
# ---------------------------------------------------------------------------
channels = {
    #            attribution, uncalibrated MMM, lift test (None if untested), calibrated MMM
    "Podcasts": (0.4, 2.6, 1.5, 1.6),
    "TV": (0.2, 1.7, 1.28, 1.23),
    "Paid search": (3.9, 1.1, None, 1.1),
    "Display": (0.5, 1.4, None, 1.4),
}


def planning_number(attr, mmm, lift, calib):
    """Evidence hierarchy: calibrated MMM if a lift test exists, else the MMM flagged as 'needs a test'."""
    return None  # TODO: (calib, "calibrated to lift test") if lift is not None else (mmm, "MMM only: TEST NEXT")


plan = {ch: planning_number(*v) for ch, v in channels.items()}
if all(p is not None for p in plan.values()):
    for ch, (val, note) in plan.items():
        print(f"   {ch:<12} plan with {val:.2f}  ({note})")
    ok = plan["Podcasts"][0] == 1.6 and "TEST" in plan["Display"][1]
    print(f"[{'PASS' if ok else 'FAIL'}] Part 3 every channel has ONE planning number and an evidence label")

# ---------------------------------------------------------------------------
# Part 4: the one-page dashboard (4 panels, each titled with its TAKEAWAY, not its method)
# ---------------------------------------------------------------------------
if gap is not None and marginal is not None and all(p is not None for p in plan.values()):
    fig, ax = plt.subplots(2, 2, figsize=(13, 8.5))
    ax[0, 0].plot(range(-PRE, POST), gap, color="#2563eb")
    ax[0, 0].axvline(-0.5, color="grey", ls="--")
    ax[0, 0].axhline(0, color="black", lw=0.8)
    ax[0, 0].set_title("Campaign markets ran ~4% ahead once the campaign started")
    ax[0, 0].set_xlabel("weeks relative to launch")
    ax[0, 0].set_ylabel("sign-ups vs matched holdout (%)")

    funnel = {"Awareness": (4.4, 0.3, 8.5), "Consideration": (5.2, 2.1, 8.4)}   # Day 49 tracker, pp with 95% CI
    names = list(funnel)
    vals = [funnel[n][0] for n in names]
    err = [[funnel[n][0] - funnel[n][1] for n in names], [funnel[n][2] - funnel[n][0] for n in names]]
    ax[0, 1].bar(names, vals, yerr=err, capsize=6, color="#10b981")
    ax[0, 1].set_title("Brand tracker: awareness and consideration both rose")
    ax[0, 1].set_ylabel("lift (percentage points, 95% CI)")

    s = np.linspace(1, 150, 300)
    ax[1, 0].plot(s, resp(s), color="#f59e0b")
    ax[1, 0].axvline(CURRENT, color="grey", ls="--")
    ax[1, 0].set_title(f"TV is on the flat part: next \\$1 returns ~\\${marginal:.2f}")
    ax[1, 0].set_xlabel("TV spend ($k/week)")
    ax[1, 0].set_ylabel("incremental revenue ($k/week)")

    ch = list(plan)
    ax[1, 1].barh(ch, [plan[c][0] for c in ch], color=["#6366f1" if "calibrated" in plan[c][1] else "#d1d5db" for c in ch])
    ax[1, 1].axvline(1.0, color="red", ls="--")
    ax[1, 1].set_title("Planning ROI by channel (purple = anchored by an experiment)")
    ax[1, 1].set_xlabel("revenue per $1")
    fig.suptitle("Is our brand spend working? Yes, it paid (iROAS 1.54); hold TV, test display next", fontsize=14)
    fig.tight_layout()
    out = os.path.join(HERE, "dashboard.png")
    fig.savefig(out, dpi=130)
    print(f"   saved {out}")
    print(f"[{'PASS' if os.path.getsize(out) > 20_000 else 'FAIL'}] Part 4 dashboard written")

# ---------------------------------------------------------------------------
# Part 5 (answers.md): the 5-slide story. One sentence headline per slide + what's on it:
# 1 Answer (yes: +3.9% sign-ups, iROAS 1.54, CI 1.30-1.78) / 2 How we know (randomized matched-pair geo test,
# placebo, SDiD cross-check) / 3 Why it worked (tracker funnel) / 4 Where the next dollar goes (calibrated
# MMM: marginal ROI, TV saturated) / 5 What we'll test next (display, podcast spend-increase) + decision asks.
