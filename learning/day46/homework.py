"""Day 46 homework: DESIGNING a geo-lift test. Who gets the campaign decides how much you can learn.

Run:  python learning/day46/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped. Takes about a second.
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 46 homework")

# 40 markets, 34 weeks (26 pre, 8 campaign weeks). Log weekly sign-ups. Markets differ in size, and
# bigger markets load more on a national demand trend. The campaign's true lift: +4% (log 0.0392).
M, W, START = 40, 34, 26
LIFT = np.log(1.04)
_rng = np.random.default_rng(46)
size = np.exp(_rng.normal(0, 0.6, M))
L = _rng.uniform(0.2, 1.5, (M, 2))
L[:, 0] = 0.4 + 0.9 * (np.log(size) - np.log(size).min()) / np.ptp(np.log(size))


def world(seed):
    """One possible future: national trends F are random; returns log sign-ups (W x M) without campaign."""
    r = np.random.default_rng(seed)
    F = np.cumsum(r.normal(0, 1, (W, 2)), axis=0)
    return np.log(100 * size)[None, :] + 0.03 * F @ L.T + r.normal(0, 0.02, (W, M))


def did(ly, tr):
    change = ly[START:].mean(0) - ly[:START].mean(0)
    return change[tr == 1].mean() - change[tr == 0].mean()


# ---------------------------------------------------------------------------
# Part 1: three ways to choose the 20 campaign markets
# ---------------------------------------------------------------------------
def assign_biggest(r, ly):
    tr = np.zeros(M, int)
    tr[np.argsort(-size)[:20]] = 1          # "the business picks its 20 biggest markets"
    return tr


def assign_random(r, ly):
    tr = np.zeros(M, int)
    chosen = None  # TODO: r.choice(M, 20, replace=False)      (complete randomization)
    if chosen is None:
        return None
    tr[chosen] = 1
    return tr


def assign_pairs(r, ly):
    """Matched pairs: greedily pair markets whose PRE-period trajectories (demeaned) are most alike,
    then flip a coin within each pair."""
    global LAST_PAIRS
    LAST_PAIRS = []
    tr = np.zeros(M, int)
    X = ly[:START] - ly[:START].mean(0)
    D = ((X[:, :, None] - X[:, None, :]) ** 2).sum(0)
    np.fill_diagonal(D, np.inf)
    left = set(range(M))
    while left:
        idx = sorted(left)
        i, j = np.unravel_index(np.argmin(D[np.ix_(idx, idx)]), (len(idx), len(idx)))
        a, b = idx[i], idx[j]
        winner = None  # TODO: a if r.random() < 0.5 else b      (coin flip within the pair)
        if winner is None:
            return None
        tr[winner] = 1
        LAST_PAIRS.append((winner, b if winner == a else a))     # (campaign market, its matched holdout)
        left -= {a, b}
    return tr


# ---------------------------------------------------------------------------
# Part 2: simulate 400 possible futures for each design and compare
# ---------------------------------------------------------------------------
results = {}
for name, fn in [("business picks biggest", assign_biggest), ("complete randomization", assign_random),
                 ("matched pairs", assign_pairs)]:
    est = []
    for s in range(400):
        ly = world(s)
        tr = fn(np.random.default_rng(1000 + s), ly)      # design uses PRE-period data only
        if tr is None:
            break
        ly = ly + LIFT * tr[None, :] * (np.arange(W) >= START)[:, None]
        est.append(did(ly, tr))
    if len(est) == 400:
        est = np.array(est)
        mde = None  # TODO: 2.8 * est.std()      (80% power, 5% two-sided: MDE ~ 2.8 x SE)
        if mde is not None:
            results[name] = (est.mean(), est.std(), mde)
            print(f"   {name:<24} mean {est.mean():.4f} (truth {LIFT:.4f}) | SD {est.std():.4f} | "
                  f"MDE ~ {100 * (np.exp(mde) - 1):.1f}% lift")
if len(results) == 3:
    b, rnd, p = (results[k] for k in ("business picks biggest", "complete randomization", "matched pairs"))
    ok = p[1] < 0.75 * rnd[1] and rnd[1] < 0.5 * b[1]
    print(f"[{'PASS' if ok else 'FAIL'}] Part 2 matched pairs < randomization << business picks (in noise / MDE)")
    # Q-A (answers.md): "biggest" is unbiased ON AVERAGE over futures here, yet Day 42 called it a bad
    # design. Reconcile: what does its huge SD mean for the ONE future you actually get?

    # -----------------------------------------------------------------------
    # Part 3: run ONE real matched-pairs test. The analysis must MATCH the design.
    # -----------------------------------------------------------------------
    ly = world(2028)
    tr = assign_pairs(np.random.default_rng(7), ly)
    ly = ly + LIFT * tr[None, :] * (np.arange(W) >= START)[:, None]
    df = pd.DataFrame([(m, t, ly[t, m], tr[m], int(t >= START)) for t in range(W) for m in range(M)],
                      columns=["market", "week", "log_signups", "geo", "post"])
    unpaired = dd.DifferenceInDifferences(cluster="market", inference="wild_bootstrap", seed=1).fit(
        df, outcome="log_signups", treatment="geo", post="post")
    change = ly[START:].mean(0) - ly[:START].mean(0)
    pair_diffs = None  # TODO: np.array([change[t] - change[c] for t, c in LAST_PAIRS])
    if pair_diffs is not None:
        est = pair_diffs.mean()
        se = None  # TODO: pair_diffs.std(ddof=1) / np.sqrt(len(pair_diffs))
        if se is not None:
            pct = lambda x: 100 * (np.exp(x) - 1)
            print(f"   unpaired DiD (ignores pairs): {pct(unpaired.att):+.1f}% (SE {unpaired.se:.4f})")
            print(f"   paired analysis (20 pairs):   {pct(est):+.1f}% (SE {se:.4f}; 95% CI "
                  f"{pct(est - 1.96 * se):+.1f}% to {pct(est + 1.96 * se):+.1f}%) | truth +4.0%")
            ok = est - 1.96 * se < LIFT < est + 1.96 * se and est - 1.96 * se > 0 and se < unpaired.se
            print(f"[{'PASS' if ok else 'FAIL'}] Part 3 analysing by pair (as designed) gives a tighter CI that covers the truth")
            # Q-B (answers.md): you have budget for 20 campaign markets. The CMO wants "the 20 biggest".
            # Write your 3-sentence counter-proposal.
