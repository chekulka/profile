"""Day 52 homework: Bayesian MMM mechanics with a conjugate model you can see inside (numpy only).

Run:  python learning/day52/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
PyMC-Marketing / Meridian do the same thing with MCMC and many more parameters; here everything has a
closed form so you can SEE how priors, data size and transform choices move the posterior.
"""
import numpy as np

print("Day 52 homework")


def adstock(x, d):
    o = np.zeros(len(x))
    for i in range(len(x)):
        o[i] = x[i] + (d * o[i - 1] if i else 0.0)
    return o


def hill(x, half):
    return x / (x + half)


# Same world as Day 51: 156 weeks, TV planned around demand; true TV beta = 120 (decay 0.6).
rng = np.random.default_rng(51)
T = 156
t = np.arange(T)
season = 10 * np.sin(2 * np.pi * t / 52)
tv = np.clip(rng.normal(50, 15, T) + 1.5 * season, 0, None)
search = np.clip(rng.normal(30, 8, T), 0, None)
tv_true = 120 * hill(adstock(tv, 0.6), 100)
sales = 500 + 4 * season + tv_true + 60 * hill(adstock(search, 0.1), 40) + rng.normal(0, 8, T)
SIGMA = 8.0                                     # noise sd, treated as known to keep things conjugate
TRUE_ROAS = tv_true.sum() / tv.sum()


def design(n_weeks, decay=0.6):
    """Columns: intercept, TV (transformed), Search (transformed), sin, cos. Uses the LAST n_weeks."""
    X = np.column_stack([np.ones(T), hill(adstock(tv, decay), 100), hill(adstock(search, 0.1), 40),
                         np.sin(2 * np.pi * t / 52), np.cos(2 * np.pi * t / 52)])
    return X[-n_weeks:], sales[-n_weeks:]


def posterior(X, y, prior_mean, prior_sd):
    """Normal prior beta ~ N(m0, diag(sd^2)), Gaussian likelihood with known sigma.
    Posterior precision P = X'X / sigma^2 + Lambda0 ;  cov C = P^-1 ;  mean m = C (X'y / sigma^2 + Lambda0 m0)."""
    lam0 = np.diag(1.0 / np.asarray(prior_sd, float) ** 2)
    C = np.linalg.inv(X.T @ X / SIGMA ** 2 + lam0)
    m = None  # TODO: C @ (X.T @ y / SIGMA ** 2 + lam0 @ prior_mean)
    return m, C


WEAK_MEAN = np.array([500, 0, 0, 0, 0.0])
WEAK_SD = np.array([1e3, 1e3, 1e3, 1e3, 1e3])

# ---------------------------------------------------------------------------
# Part 1: more data -> narrower posterior (weak prior)
# ---------------------------------------------------------------------------
res = {}
for n in (156, 52):
    m, C = posterior(*design(n), WEAK_MEAN, WEAK_SD)
    if m is None:
        break
    res[n] = (m[1], np.sqrt(C[1, 1]))
    print(f"   {n:>3} weeks, weak prior: TV beta {m[1]:.0f} +/- {np.sqrt(C[1, 1]):.0f} (truth 120)")
if len(res) == 2:
    print(f"[{'PASS' if res[52][1] > 1.5 * res[156][1] else 'FAIL'}] Part 1 one year of data is far less informative than three")

    # -----------------------------------------------------------------------
    # Part 2: priors matter most when data are scarce (52 weeks)
    # -----------------------------------------------------------------------
    good_mean, bad_mean = WEAK_MEAN.copy(), WEAK_MEAN.copy()
    good_mean[1], bad_mean[1] = 120, 250            # informative prior from a past model / lift test vs a WRONG one
    sd = WEAK_SD.copy()
    sd[1] = 20
    good = None  # TODO: posterior(*design(52), good_mean, sd)
    bad = None   # TODO: posterior(*design(52), bad_mean, sd)
    bad156 = None  # TODO: posterior(*design(156), bad_mean, sd)
    if None not in (good, bad, bad156):
        print(f"   52 wks, good prior N(120, 20): {good[0][1]:.0f} +/- {np.sqrt(good[1][1, 1]):.0f} | "
              f"WRONG prior N(250, 20): {bad[0][1]:.0f} | wrong prior with 156 wks: {bad156[0][1]:.0f}")
        ok = abs(good[0][1] - 120) < 15 and bad[0][1] > 180 and bad156[0][1] < bad[0][1] - 30
        print(f"[{'PASS' if ok else 'FAIL'}] Part 2 a tight prior dominates scarce data, for better or WORSE; more data pushes back")
        # Q-A (answers.md): where should an informative TV prior come from, and why does Day 53 say "lift tests"?

    # -----------------------------------------------------------------------
    # Part 3: learn the transform: posterior over TV decay via the marginal likelihood (evidence)
    # -----------------------------------------------------------------------
    def log_evidence(X, y, prior_mean, prior_sd):
        S = X @ np.diag(np.asarray(prior_sd, float) ** 2) @ X.T + SIGMA ** 2 * np.eye(len(y))
        r = y - X @ prior_mean
        return -0.5 * (np.linalg.slogdet(S)[1] + r @ np.linalg.solve(S, r) + len(y) * np.log(2 * np.pi))

    prior_sd = np.array([1e3, 300, 300, 1e3, 1e3])
    logev = None  # TODO: {d: log_evidence(*design(156, d), WEAK_MEAN, prior_sd) for d in (0.2, 0.4, 0.6, 0.8)}
    if logev is not None:
        mx = max(logev.values())
        w = {d: np.exp(v - mx) for d, v in logev.items()}
        probs = {d: v / sum(w.values()) for d, v in w.items()}
        print(f"   posterior P(decay) with a flat prior over the grid: {({d: round(p, 3) for d, p in probs.items()})}")
        print(f"[{'PASS' if max(probs, key=probs.get) == 0.6 and probs[0.6] > 0.5 else 'FAIL'}] "
              "Part 3 the data favour decay 0.6, but 0.4 keeps real probability: report that uncertainty")

    # -----------------------------------------------------------------------
    # Part 4: a posterior INTERVAL for TV ROAS (what a Bayesian MMM should report)
    # -----------------------------------------------------------------------
    m, C = posterior(*design(156), WEAK_MEAN, WEAK_SD)
    draws = np.random.default_rng(0).multivariate_normal(m, C, 4000)[:, 1]
    roas = None  # TODO: draws * hill(adstock(tv, 0.6), 100).sum() / tv.sum()
    if roas is not None:
        lo, med, hi = np.percentile(roas, [5, 50, 95])
        print(f"   TV ROAS posterior: median {med:.2f}, 90% interval {lo:.2f}-{hi:.2f} | truth {TRUE_ROAS:.2f}")
        print(f"[{'PASS' if lo < TRUE_ROAS < hi and lo < 1 < hi else 'FAIL'}] Part 4 the interval covers the truth "
              "AND 1.0: we can't yet say TV pays for itself on average")
        # Q-B (answers.md): the interval spans 1.0. What experiment would you run to narrow it?
