"""Day 51 homework: media mix modeling (MMM) foundations: adstock, saturation, seasonality, confounding.

Run:  python learning/day51/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

print("Day 51 homework")


# ---------------------------------------------------------------------------
# Part 1: the two MMM transforms
# ---------------------------------------------------------------------------
def adstock(x, decay):
    """Geometric adstock (carryover): a_t = x_t + decay * a_{t-1}."""
    out = np.zeros(len(x))
    for i in range(len(x)):
        out[i] = None  # TODO: x[i] + (decay * out[i - 1] if i else 0.0)
        if out[i] is None or np.isnan(out[i]):
            return None
    return out


def hill(x, half, shape=1.0):
    """Hill saturation: 0 at x = 0, 0.5 at x = half, approaching 1 as x grows (diminishing returns)."""
    return None  # TODO: x ** shape / (x ** shape + half ** shape)


a = adstock(np.array([100.0, 0, 0, 0]), 0.5)
h = hill(np.array([0.0, 50.0, 1e9]), 50.0)
if a is not None and h is not None:
    print(f"   adstock of a single 100 burst (decay 0.5): {a} | hill(0, 50, inf; half=50) = {np.round(h, 3)}")
    ok = np.allclose(a, [100, 50, 25, 12.5]) and np.allclose(h, [0, 0.5, 1], atol=1e-6)
    print(f"[{'PASS' if ok else 'FAIL'}] Part 1 carryover decays geometrically; saturation flattens at the top")

    # -----------------------------------------------------------------------
    # 3 years of weekly sales. TV is PLANNED around demand peaks (spend correlates with seasonality).
    # True: TV beta 120 (decay 0.6, half-saturation 100), Search beta 60 (decay 0.1, half 40).
    # -----------------------------------------------------------------------
    rng = np.random.default_rng(51)
    T = 156
    t = np.arange(T)
    season = 10 * np.sin(2 * np.pi * t / 52)
    tv = np.clip(rng.normal(50, 15, T) + 1.5 * season, 0, None)
    search = np.clip(rng.normal(30, 8, T), 0, None)
    tv_true = 120 * hill(adstock(tv, 0.6), 100)
    sales = 500 + 4 * season + tv_true + 60 * hill(adstock(search, 0.1), 40) + rng.normal(0, 8, T)
    df = pd.DataFrame(dict(sales=sales, sin=np.sin(2 * np.pi * t / 52), cos=np.cos(2 * np.pi * t / 52)))
    df["tv_x"] = hill(adstock(tv, 0.6), 100)
    df["s_x"] = hill(adstock(search, 0.1), 40)
    print(f"   corr(TV spend, seasonality) = {np.corrcoef(tv, season)[0, 1]:.2f}")

    # -----------------------------------------------------------------------
    # Part 2: MMM is OBSERVATIONAL. Leave out seasonality and see what happens.
    # -----------------------------------------------------------------------
    no_season = None  # TODO: smf.ols("sales ~ tv_x + s_x", data=df).fit()
    with_season = None  # TODO: smf.ols("sales ~ tv_x + s_x + sin + cos", data=df).fit()
    if no_season is not None and with_season is not None:
        print(f"   TV coefficient: without seasonality {no_season.params['tv_x']:.0f} | with seasonality "
              f"{with_season.params['tv_x']:.0f} (SE {with_season.bse['tv_x']:.0f}) | truth 120")
        ok = no_season.params["tv_x"] > 250 and abs(with_season.params["tv_x"] - 120) < 2 * with_season.bse["tv_x"]
        print(f"[{'PASS' if ok else 'FAIL'}] Part 2 omitting demand drivers credits TV with seasonal sales (confounding)")
        # Q-A (answers.md): TV is planned for high-demand weeks. Explain the bias in 2 sentences and name
        # the only clean way to break it (hint: Week 8).

        # -------------------------------------------------------------------
        # Part 3: transform parameters must be ESTIMATED; grid-search the TV decay by AIC
        # -------------------------------------------------------------------
        aic = {}
        for d in (0.2, 0.4, 0.6, 0.8):
            df["tv_grid"] = hill(adstock(tv, d), 100)
            fit = None  # TODO: smf.ols("sales ~ tv_grid + s_x + sin + cos", data=df).fit()
            if fit is None:
                break
            aic[d] = fit.aic
        if len(aic) == 4:
            best = min(aic, key=aic.get)
            print(f"   AIC by TV decay: {({k: round(v, 1) for k, v in aic.items()})} -> best decay {best}")
            print(f"[{'PASS' if abs(best - 0.6) <= 0.2 else 'FAIL'}] Part 3 the data roughly identify the carryover")

        # -------------------------------------------------------------------
        # Part 4: AVERAGE vs MARGINAL return (why saturation matters for budgets)
        # -------------------------------------------------------------------
        avg_roas = tv_true.sum() / tv.sum()
        tv_more = tv * 1.10
        extra = None  # TODO: (120 * hill(adstock(tv_more, 0.6), 100)).sum() - tv_true.sum()
        if extra is not None:
            marginal_roas = extra / (0.10 * tv.sum())
            print(f"   TV average ROAS {avg_roas:.2f} | marginal ROAS of the next 10% {marginal_roas:.2f}")
            ok = marginal_roas < 0.6 * avg_roas
            print(f"[{'PASS' if ok else 'FAIL'}] Part 4 the next dollar earns far less than the average dollar")
            # Q-B (answers.md): finance sees TV average ROAS 1.3 > 1 and wants to double TV. What do you say?
