"""Day 54 homework: multi-touch attribution (MTA) vs causal incrementality.

Run:  python learning/day54/homework.py
Fill in every TODO. Parts with unfinished TODOs are skipped.
"""
import numpy as np

print("Day 54 homework")

# 200,000 users. 30% already intend to sign up. Exposure: display and social are untargeted; email and
# SEARCH mostly reach people who already intend (searching IS a symptom of intent).
# True causal lifts in conversion probability: display +3.0 pp, social +2.0, email +1.0, search +0.5.
rng = np.random.default_rng(54)
N = 200_000
CH = ["display", "social", "email", "search"]              # typical path order: upper funnel -> search last
intent = rng.binomial(1, 0.3, N)
expo = {"display": rng.binomial(1, 0.5, N), "social": rng.binomial(1, 0.4, N),
        "email": rng.binomial(1, np.where(intent == 1, 0.6, 0.2)),
        "search": rng.binomial(1, np.where(intent == 1, 0.8, 0.1))}
LIFT = {"display": 0.03, "social": 0.02, "email": 0.01, "search": 0.005}
conv = rng.binomial(1, 0.02 + 0.25 * intent + sum(LIFT[c] * expo[c] for c in CH))
E = np.column_stack([expo[c] for c in CH])
n_touch = E.sum(1)
converted_with_touch = (conv == 1) & (n_touch > 0)

truth = {c: LIFT[c] * expo[c].sum() for c in CH}          # TRUE incremental conversions per channel
true_total = sum(truth.values())
share = lambda d: {c: round(float(v / sum(d.values())), 3) for c, v in d.items()}
print(f"   conversions: {conv.sum():,} | truly incremental from ads: {true_total:,.0f}")
print(f"   TRUE incremental share: {share(truth)}")

# ---------------------------------------------------------------------------
# Part 1: last-touch attribution (100% credit to the last channel in the path)
# ---------------------------------------------------------------------------
last_idx = np.where(n_touch > 0, len(CH) - 1 - np.argmax(E[:, ::-1], axis=1), -1)
last_touch = None  # TODO: {c: int(((last_idx == j) & converted_with_touch).sum()) for j, c in enumerate(CH)}
if last_touch is not None:
    lt = share(last_touch)
    print(f"   last-touch share: {lt}")
    ok = lt["search"] > 0.5 and share(truth)["search"] < 0.1
    print(f"[{'PASS' if ok else 'FAIL'}] Part 1 last-touch hands search >50% of credit; its true share is <10%")

# ---------------------------------------------------------------------------
# Part 2: linear attribution (equal credit to every touch in a converting path)
# ---------------------------------------------------------------------------
linear = None  # TODO: {c: float((E[converted_with_touch, j] / n_touch[converted_with_touch]).sum()) for j, c in enumerate(CH)}
if linear is not None:
    li = share(linear)
    print(f"   linear share:     {li}")
    ok = li["display"] < 0.6 * share(truth)["display"] and li["search"] > 3 * share(truth)["search"]
    print(f"[{'PASS' if ok else 'FAIL'}] Part 2 'fairer' rules still under-credit display and over-credit search")

    # -----------------------------------------------------------------------
    # Part 3: attribution hands out conversions that would have happened anyway
    # -----------------------------------------------------------------------
    attributed_total = None  # TODO: sum(linear.values())
    if attributed_total is not None:
        print(f"   conversions credited to ads by MTA: {attributed_total:,.0f} | truly incremental: {true_total:,.0f} "
              f"({attributed_total / true_total:.1f}x)")
        print(f"[{'PASS' if attributed_total > 3 * true_total else 'FAIL'}] Part 3 MTA has no counterfactual: it divides "
              "up ALL converting paths, including baseline conversions")

# ---------------------------------------------------------------------------
# Part 4: the fix: a randomized holdout (ghost-ads style) for display
# 10% of users who WOULD have been shown display ads are randomly held out.
# ---------------------------------------------------------------------------
hold = rng.binomial(1, 0.1, N) == 1
eligible = expo["display"] == 1
p_exp = 0.02 + 0.25 * intent + sum(LIFT[c] * expo[c] * (~hold if c == "display" else 1) for c in CH)
conv2 = rng.binomial(1, p_exp)
treated, control = eligible & ~hold, eligible & hold
lift_hat = None  # TODO: conv2[treated].mean() - conv2[control].mean()
if lift_hat is not None:
    se = np.sqrt(conv2[treated].var() / treated.sum() + conv2[control].var() / control.sum())
    inc = lift_hat * eligible.sum()
    print(f"   display holdout: lift {100 * lift_hat:.2f} pp (SE {100 * se:.2f}) -> {inc:,.0f} incremental conversions "
          f"| truth {truth['display']:,.0f} | last-touch said {last_touch['display'] if last_touch else 'n/a'}")
    ok = abs(lift_hat - LIFT["display"]) < 2 * se
    print(f"[{'PASS' if ok else 'FAIL'}] Part 4 randomization recovers display's true incremental effect")
    # Q-A (answers.md): the search team shows last-touch numbers and asks for display's budget. Respond.
    # Q-B (answers.md): with cookies/IDs disappearing, which measurement layers still work? (Days 46-53)
