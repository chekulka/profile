"""Day 47 homework: powering a geo-lift test by simulation (how many markets? how long? how many treated?).

Run:  python learning/day47/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped. Parts 1-2 take ~30 s; Part 3 takes ~1 minute.
"""
import warnings

import numpy as np
import pandas as pd
import diff_diff as dd

warnings.filterwarnings("ignore")
print("Day 47 homework")


def geo_gen(n_units, n_periods, treatment_effect, treatment_fraction, treatment_period, noise_sd,
            seed=None, trend_scale=0.03, **kwargs):
    """Weekly LOG sign-ups for n_units markets. Two kinds of noise:
    - week-to-week noise (noise_sd), which averages away over more weeks;
    - drifting national trends that markets load on differently (trend_scale), which do NOT average away.
    simulate_power calls this with these keyword names (note: noise_sd, not sigma)."""
    r = np.random.default_rng(seed)
    F = np.cumsum(r.normal(0, 1, (n_periods, 2)), axis=0)
    L = r.uniform(0.2, 1.5, (n_units, 2))
    ly = r.normal(4.5, 0.6, n_units)[None, :] + trend_scale * F @ L.T + r.normal(0, noise_sd, (n_periods, n_units))
    tr = np.zeros(n_units, int)
    tr[r.choice(n_units, int(round(treatment_fraction * n_units)), replace=False)] = 1   # RANDOMIZED markets
    post = (np.arange(n_periods) >= treatment_period).astype(int)
    ly = ly + treatment_effect * tr[None, :] * post[:, None]
    df = pd.DataFrame([(u, t, ly[t, u], tr[u], post[t]) for t in range(n_periods) for u in range(n_units)],
                      columns=["unit", "period", "outcome", "treated", "post"])
    df["ever"] = df.groupby("unit")["treated"].transform("max")
    return df


DID_KW = dict(outcome="outcome", treatment="treated", post="post")


def power(n_markets, pre_weeks, post_weeks, frac, effect, trend_scale=0.03, sims=200):
    """Returns (size = rejection rate at effect 0, power at `effect`) for a clustered DiD."""
    r = dd.simulate_power(dd.DifferenceInDifferences(cluster="unit"), n_units=n_markets,
                          n_periods=pre_weeks + post_weeks, treatment_period=pre_weeks, treatment_fraction=frac,
                          sigma=0.02, effect_sizes=[0.0, effect], n_simulations=sims, seed=1,
                          data_generator=geo_gen, data_generator_kwargs=dict(trend_scale=trend_scale),
                          estimator_kwargs=DID_KW, progress=False)
    return float(r.powers[0]), float(r.powers[1])


# ---------------------------------------------------------------------------
# Part 1: more markets (26 pre-weeks, 8 campaign weeks, half treated, +3% lift)
# ---------------------------------------------------------------------------
by_n = {}
for n in (20, 40, 80):
    res = None  # TODO: power(n, 26, 8, 0.5, effect=0.03)
    if res is None:
        break
    by_n[n] = res
    print(f"   {n:>3} markets: size {res[0]:.3f} | power at +3% {res[1]:.2f}")
if len(by_n) == 3:
    ok = by_n[20][1] < by_n[40][1] < by_n[80][1] and by_n[80][1] > 0.7
    print(f"[{'PASS' if ok else 'FAIL'}] Part 1 power grows with the number of markets")

# ---------------------------------------------------------------------------
# Part 2: longer campaigns. Do they help? It depends on the KIND of noise.
# ---------------------------------------------------------------------------
drift, iid = {}, {}
for weeks in (4, 8, 12):
    d = None  # TODO: power(40, 26, weeks, 0.5, effect=0.03)                       (drifting national trends)
    i = None  # TODO: power(40, 26, weeks, 0.5, effect=0.01, trend_scale=0.0)      (week-to-week noise only, smaller lift)
    if d is None or i is None:
        break
    drift[weeks], iid[weeks] = d[1], i[1]
    print(f"   {weeks:>2} campaign weeks: power with drifting trends (+3%) {d[1]:.2f} | "
          f"with only weekly noise (+1%) {i[1]:.2f}")
if len(drift) == 3:
    ok = iid[4] < iid[8] < iid[12] and iid[12] > 0.9 and abs(drift[12] - drift[4]) < 0.15
    print(f"[{'PASS' if ok else 'FAIL'}] Part 2 duration averages away weekly noise, but NOT diverging trends")
    # Q-A (answers.md): your historical data shows markets drift apart over months. What lever do you pull
    # instead of "run it longer"? (Hint: Part 1 and Day 46.)

# ---------------------------------------------------------------------------
# Part 3: only 4 of 40 markets can get the campaign (+4% lift). DiD vs synthetic DiD.
# ---------------------------------------------------------------------------
did4 = None  # TODO: power(40, 26, 8, 0.1, effect=0.04)
if did4 is not None:
    print(f"   DiD, 4 treated markets: size {did4[0]:.3f} (should be ~0.05) | power at +4% {did4[1]:.2f}")
    RUN_SDID = False  # TODO: set True (takes about a minute)
    if RUN_SDID:
        r = dd.simulate_power(dd.SyntheticDiD(seed=1), n_units=40, n_periods=34, treatment_period=26,
                              treatment_fraction=0.1, sigma=0.02, effect_sizes=[0.0, 0.04], n_simulations=40,
                              seed=1, data_generator=geo_gen,
                              estimator_kwargs=dict(outcome="outcome", treatment="ever", unit="unit",
                                                    time="period", post_periods=list(range(26, 34))),
                              progress=False)
        sd_size, sd_power = float(r.powers[0]), float(r.powers[1])
        print(f"   SDiD, 4 treated markets (40 sims): size {sd_size:.3f} | power at +4% {sd_power:.2f}")
        ok = did4[0] > 0.1 and sd_size <= 0.12 and sd_power > did4[1] + 0.15
        print(f"[{'PASS' if ok else 'FAIL'}] Part 3 with few treated markets, clustered DiD over-rejects (Day 25); "
              "SDiD keeps size and gains power")
        # Q-B (answers.md): write the one-paragraph power summary you would put in the test plan.
