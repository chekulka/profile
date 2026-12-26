"""Day 49 weekend project: design, power, run and analyse a mock geo-lift test for a brand campaign.

Run:  python learning/day49/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped. Then write Part 6 in answers.md.
The full lifecycle from this week: matched-pair design -> balance check -> simulated power vs break-even ->
campaign -> paired analysis + SDiD cross-check -> iROAS vs the pre-registered decision rule -> brand tracker DiD.
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 49 weekend project: mock geo-lift test")

M, PRE, POST = 40, 30, 8                      # 40 DMAs, 30 weeks of history, 8 campaign weeks
W = PRE + POST
SPEND, VALUE = 80_000, 120                    # campaign budget; value of a sign-up
TRUE_LIFT = np.log(1.04)                      # unknown to you in real life: +4% sign-ups
_r = np.random.default_rng(49)
size = np.exp(_r.normal(0, 0.6, M))
L = _r.uniform(0.2, 1.5, (M, 2))


def world(seed):
    """Log weekly sign-ups per DMA (W x M) without the campaign: size + drifting national trends + noise."""
    r = np.random.default_rng(seed)
    F = np.cumsum(r.normal(0, 1, (W, 2)), axis=0)
    return np.log(120 * size)[None, :] + 0.03 * F @ L.T + r.normal(0, 0.02, (W, M))


def pairs_assign(ly, r):
    """Greedy matched pairs on demeaned PRE-period trajectories; coin flip within pairs."""
    X = ly[:PRE] - ly[:PRE].mean(0)
    D = ((X[:, :, None] - X[:, None, :]) ** 2).sum(0)
    np.fill_diagonal(D, np.inf)
    left, tr, pairs = set(range(M)), np.zeros(M, int), []
    while left:
        idx = sorted(left)
        i, j = np.unravel_index(np.argmin(D[np.ix_(idx, idx)]), (len(idx), len(idx)))
        a, b = idx[i], idx[j]
        winner = None  # TODO: a if r.random() < 0.5 else b
        if winner is None:
            return None, None
        tr[winner] = 1
        pairs.append((winner, b if winner == a else a))
        left -= {a, b}
    return tr, pairs


def paired(ly, pairs, pre=slice(0, PRE), post=slice(PRE, W)):
    """Paired estimate: mean over pairs of the (post - pre) change difference; SE from the pair spread."""
    ch = ly[post].mean(0) - ly[pre].mean(0)
    d = np.array([ch[t] - ch[c] for t, c in pairs])
    return d.mean(), d.std(ddof=1) / np.sqrt(len(d))


# ---------------------------------------------------------------------------
# Part 1: DESIGN on the history, plus a balance (placebo) check inside the pre-period
# ---------------------------------------------------------------------------
history = world(2032)                                   # the data you have before launch
tr, pairs = pairs_assign(history, np.random.default_rng(1))
if tr is not None:
    plac = None  # TODO: paired(history, pairs, pre=slice(0, 22), post=slice(22, 30))   (fake "launch" at week 22)
    if plac is not None:
        print(f"   design: {tr.sum()} campaign DMAs in {len(pairs)} matched pairs | "
              f"placebo 'lift' {plac[0]:+.4f} (SE {plac[1]:.4f})")
        print(f"[{'PASS' if abs(plac[0]) < 2 * plac[1] else 'FAIL'}] Part 1 pairs are balanced: no fake lift before launch")

        # -------------------------------------------------------------------
        # Part 2: POWER by simulating 300 futures with NO campaign, vs the break-even lift
        # -------------------------------------------------------------------
        null_est = [paired(world(5000 + s), pairs_assign(world(5000 + s), np.random.default_rng(s))[1])[0]
                    for s in range(300)]
        mde = None  # TODO: np.exp(2.8 * np.std(null_est)) - 1          (80% power, 5% two-sided, as a % lift)
        expected = np.exp(history)[PRE:, tr == 1].sum()                 # treated sign-ups if no campaign (forecast)
        breakeven = None  # TODO: SPEND / VALUE / expected
        if mde is not None and breakeven is not None:
            print(f"   power: MDE ~ {mde:.1%} | break-even lift {breakeven:.1%} "
                  f"({SPEND / VALUE:,.0f} incremental sign-ups on ~{expected:,.0f})")
            print(f"[{'PASS' if mde < breakeven else 'FAIL'}] Part 2 the test can answer 'did it pay?' (MDE < break-even)")

            # ---------------------------------------------------------------
            # Part 3: the campaign runs. Analyse as designed (paired) + SDiD cross-check
            # ---------------------------------------------------------------
            ly = history + TRUE_LIFT * tr[None, :] * (np.arange(W) >= PRE)[:, None]
            est, se = paired(ly, pairs)
            df = pd.DataFrame([(m, t, ly[t, m], tr[m]) for t in range(W) for m in range(M)],
                              columns=["dma", "week", "log_signups", "camp"])
            sdid = None  # TODO: dd.SyntheticDiD(variance_method="jackknife", seed=1).fit(df, outcome="log_signups", treatment="camp", unit="dma", time="week", post_periods=list(range(PRE, W)))
            if sdid is not None:
                pct = lambda x: 100 * (np.exp(x) - 1)
                print(f"   paired: {pct(est):+.2f}% (95% CI {pct(est - 1.96 * se):+.2f}% to {pct(est + 1.96 * se):+.2f}%)"
                      f" | SDiD cross-check: {pct(sdid.att):+.2f}% (SE {sdid.se:.4f})")
                ok = abs(est - TRUE_LIFT) < 2 * se and abs(est - sdid.att) < 0.005
                print(f"[{'PASS' if ok else 'FAIL'}] Part 3 paired estimate covers the truth (+4%) and SDiD agrees")

                # -----------------------------------------------------------
                # Part 4: iROAS vs the PRE-REGISTERED rule: scale if iROAS >= 1.2 AND CI lower bound >= 1.0
                # -----------------------------------------------------------
                actual = np.exp(ly)[PRE:, tr == 1].sum()
                inc = lambda x: actual * (1 - np.exp(-x))
                iroas = None  # TODO: inc(est) * VALUE / SPEND
                if iroas is not None:
                    lo, hi = inc(est - 1.96 * se) * VALUE / SPEND, inc(est + 1.96 * se) * VALUE / SPEND
                    decision = "SCALE" if (iroas >= 1.2 and lo >= 1.0) else ("STOP" if hi < 1.0 else "EXTEND/REDESIGN")
                    print(f"   incremental sign-ups {inc(est):,.0f} | iROAS {iroas:.2f} (95% CI {lo:.2f}-{hi:.2f}) "
                          f"-> decision: {decision}")
                    print(f"[{'PASS' if decision == 'SCALE' else 'FAIL'}] Part 4 the pre-registered rule says scale")

# ---------------------------------------------------------------------------
# Part 5: the brand tracker. 2 survey waves (pre, post), 120 respondents per DMA per wave, raking weights,
# respondents clustered by DMA. True campaign effect on aided awareness: +5 pp.
# ---------------------------------------------------------------------------
if tr is not None:
    r = np.random.default_rng(4949)
    dma_fx, shock, rows = r.normal(0, 0.06, M), r.normal(0, 0.03, (M, 2)), []
    for m in range(M):
        for wave in (0, 1):
            share_young = r.uniform(0.35, 0.6)
            young = r.binomial(1, share_young, 120)
            camp_post = tr[m] == 1 and wave == 1
            p = 0.35 + 0.15 * young + dma_fx[m] + shock[m, wave] + 0.02 * wave + (0.05 if camp_post else 0)
            aware = r.binomial(1, np.clip(p, 0.01, 0.99))
            consider = aware * r.binomial(1, 0.44 if camp_post else 0.40, 120)
            w = np.where(young == 1, 0.3 / share_young, 0.7 / (1 - share_young))
            rows += [(m, wave, aware[i], consider[i], w[i], tr[m]) for i in range(120)]
    survey = pd.DataFrame(rows, columns=["dma", "wave", "aware", "consider", "w", "camp"])
    brand = None  # TODO: dd.DifferenceInDifferences().fit(survey, outcome="aware", treatment="camp", post="wave", survey_design=dd.SurveyDesign(weights="w", psu="dma"))
    if brand is not None:
        cons = dd.DifferenceInDifferences().fit(survey, outcome="consider", treatment="camp", post="wave",
                                                survey_design=dd.SurveyDesign(weights="w", psu="dma"))
        print(f"   brand tracker: awareness {100 * brand.att:+.1f} pp (95% CI {100 * brand.conf_int[0]:+.1f} to "
              f"{100 * brand.conf_int[1]:+.1f}) | consideration {100 * cons.att:+.1f} pp "
              f"(CI {100 * cons.conf_int[0]:+.1f} to {100 * cons.conf_int[1]:+.1f})")
        ok = brand.conf_int[0] < 0.05 < brand.conf_int[1] and brand.conf_int[0] > 0
        print(f"[{'PASS' if ok else 'FAIL'}] Part 5 the campaign lifted awareness (and consideration) in the tracker too")

# ---------------------------------------------------------------------------
# Part 6 (answers.md): the CMO readout (Day 41/48 format), ONE page:
# TL;DR (lift, incremental sign-ups, iROAS + CI, decision per the pre-registered rule) / design & balance /
# power (MDE vs break-even) / results (paired + SDiD) / brand funnel (awareness, consideration) /
# threats / next step (national rollout WITH a holdout? saturation at higher spend - Week 9).
