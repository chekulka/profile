"""Day 23 homework: Bayesian A/B testing: what 'probability to beat control' really means.

Run:  python learning/day23/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import numpy as np
from scipy import stats

rng = np.random.default_rng(23)
print("Day 23 homework")


def check(name, got, expected, tol):
    ok = got is not None and abs(float(got) - float(expected)) <= tol
    print(f"[{'PASS' if ok else 'FAIL'}] {name}: got {got}, expected ~{expected}")
    return ok


# ---------------------------------------------------------------------------
# Part 1: Beta-Binomial posteriors and P(B > A)
# ---------------------------------------------------------------------------
# Control: 1,000 conversions / 10,000. Treatment: 1,060 / 10,000. Prior Beta(1, 1) (flat).
na, ca, nb, cb = 10_000, 1_000, 10_000, 1_060
DRAWS = 400_000

post_a = None  # TODO: rng.beta(1 + ca, 1 + na - ca, DRAWS)   (posterior samples of A's rate)
post_b = None  # TODO: same for B
if post_a is not None and post_b is not None:
    p_b_beats_a = None  # TODO: share of draws where post_b > post_a
    if p_b_beats_a is not None:
        pa, pb = ca / na, cb / nb
        z = (pb - pa) / np.sqrt(pa * (1 - pa) / na + pb * (1 - pb) / nb)
        one_sided_p = stats.norm.sf(z)
        print(f"   P(B > A) = {p_b_beats_a:.3f} | 1 - one-sided p-value = {1 - one_sided_p:.3f}")
        check("Part 1 with a flat prior, P(B>A) is about 1 - one-sided p", p_b_beats_a, 1 - one_sided_p, 0.005)
        # Q-A (answers.md): P(B>A) = 0.92. A VP says "so there's a 92% chance B is
        # better: ship it". What's right and what's missing? (Hint: how MUCH better? Two-sided
        # vs one-sided? What prior did we assume?)

        # -------------------------------------------------------------------
        # Part 2: expected loss, a decision rule that weighs HOW MUCH you could lose
        # -------------------------------------------------------------------
        loss_if_ship_b = None  # TODO: mean of max(post_a - post_b, 0)  (expected shortfall if B is worse)
        loss_if_keep_a = np.maximum(post_b - post_a, 0).mean()
        if loss_if_ship_b is not None:
            print(f"   expected loss: ship B {loss_if_ship_b:.5f} | keep A {loss_if_keep_a:.5f} (in rate units; 0.0005 = 0.05 pp)")
            threshold = 0.0005   # we accept risking at most 0.0005 (0.05 percentage points) of conversion rate
            decision = "ship B" if loss_if_ship_b < threshold else "keep testing"
            print(f"   decision with a 0.0005 loss threshold: {decision}")
            print(f"[{'PASS' if loss_if_ship_b < loss_if_keep_a and decision == 'ship B' else 'FAIL'}] "
                  "Part 2 expected-loss decision")


# ---------------------------------------------------------------------------
# Part 3: is a Bayesian test immune to peeking? (A/A: both arms convert at 10%)
# ---------------------------------------------------------------------------
def prob_b_better(c_a, c_b, n):
    """Normal approximation to the Beta posteriors (fast, accurate at these sizes)."""
    pa, pb = (c_a + 1) / (n + 2), (c_b + 1) / (n + 2)
    return stats.norm.cdf((pb - pa) / np.sqrt(pa * (1 - pa) / n + pb * (1 - pb) / n))


SIMS, DAYS, PER_DAY = 3000, 28, 500
declared_peek = declared_once = 0
for _ in range(SIMS):
    a = rng.binomial(PER_DAY, 0.10, DAYS).cumsum()
    b = rng.binomial(PER_DAY, 0.10, DAYS).cumsum()
    n = PER_DAY * np.arange(1, DAYS + 1)
    prob = prob_b_better(a, b, n)
    winner = None  # TODO: boolean array, True on days where prob > 0.95 OR prob < 0.05 (a "winner" is declared)
    if winner is None:
        declared_peek = None
        break
    declared_peek += winner.any()
    declared_once += winner[-1]
if declared_peek is not None:
    rate_peek, rate_once = declared_peek / SIMS, declared_once / SIMS
    print(f"   A/A 'winner declared': one look at day 28 {rate_once:.2f} | checking daily {rate_peek:.2f}")
    check("Part 3a one look with a 95% threshold either way ~ 10%", rate_once, 0.10, 0.02)
    print(f"[{'PASS' if rate_peek > 0.35 else 'FAIL'}] Part 3b daily peeking with a Bayesian rule still inflates false winners")
    # Q-B (answers.md): why does a single look give about 10%, not 5%? (Hint: you
    # declare a winner on EITHER side.) Why doesn't "Bayesian" protect you from
    # peeking here? What would?
