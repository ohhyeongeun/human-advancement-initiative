"""Should we concentrate funding on the top-scored fraction, or spread it evenly?

Works from your own past records, not from a distributional formula.

  python decide.py outcome past.csv --select 0.1 --beta 0.5 0.9
      past.csv needs columns score,outcome: one row per PAST candidate,
      including the rejected ones, with an outcome that can be added up.
  python decide.py reviews reviews.csv --candidates 500 --capacity 1500
      reviews.csv needs columns candidate,score: one row per single review.

--beta is a range for returns to scale: funding x yields quality * x**beta.
"""
import argparse
import csv
import math
import sys

import numpy as np

MIN_SELECTED = 10


def gain(score, outcome, k):
    """Mean outcome of the k top-scored rows over the overall mean.
    Ties at the cut-off share the remaining places equally."""
    order = np.sort(score)[::-1]
    cut = order[k - 1]
    above, tied = score > cut, score == cut
    top = outcome[above].sum() + outcome[tied].mean() * (k - above.sum())
    return top / k / outcome.mean()


def beta_star(g, q):
    """Returns to scale above which concentrating on the top q beats spreading."""
    return math.inf if g <= 0 else 1 - math.log(g) / math.log(1 / q)


def decide(score, outcome, q, beta, reps=2000, level=0.95, seed=0):
    score, outcome = np.asarray(score, float), np.asarray(outcome, float)
    n = len(score)
    if len(outcome) != n:
        raise ValueError("score and outcome differ in length")
    if not (np.isfinite(score).all() and np.isfinite(outcome).all()):
        raise ValueError("missing or non-numeric values: fill them in or drop them on purpose")
    if (outcome < 0).any() or outcome.sum() == 0:
        raise ValueError("outcomes must be zero or positive, and not all zero")
    if not 0 < q < 1:
        raise ValueError("the selected fraction must lie between 0 and 1")
    if beta[0] > beta[1]:
        raise ValueError("give the beta range as LOW HIGH")
    k = round(q * n)
    if k < MIN_SELECTED:
        raise ValueError(f"only {k} past candidates in the top {q:.0%}; need {MIN_SELECTED} or more")
    rng = np.random.default_rng(seed)
    boot = []
    while len(boot) < reps:
        i = rng.integers(0, n, n)
        if outcome[i].sum() > 0:
            boot.append(gain(score[i], outcome[i], k))
    tail = (1 - level) / 2
    g_lo, g_hi = np.quantile(boot, [tail, 1 - tail])
    g = gain(score, outcome, k)
    b, b_lo, b_hi = beta_star(g, q), beta_star(g_hi, q), beta_star(g_lo, q)
    if beta[0] > b_hi:
        verdict = "concentrate"
    elif beta[1] < b_lo:
        verdict = "spread"
    else:
        verdict = "undecided"
    return {"n": n, "k": k, "gain": g, "gain_ci": (g_lo, g_hi), "beta_star": b,
            "beta_star_ci": (b_lo, b_hi), "verdict": verdict,
            "top_outcome_share": outcome.max() / outcome.sum()}


def icc(groups):
    """Reliability of ONE review: one-way random-effects intraclass correlation."""
    groups = [np.asarray(x, float) for x in groups if len(x) >= 2]
    if len(groups) < 2:
        raise ValueError("need two or more candidates with at least two reviews each")
    k = np.array([len(x) for x in groups])
    m = np.array([x.mean() for x in groups])
    N, J = k.sum(), len(groups)
    within = sum(((x - x.mean()) ** 2).sum() for x in groups) / (N - J)
    between = (k * (m - (k * m).sum() / N) ** 2).sum() / (J - 1)
    n0 = (N - (k ** 2).sum() / N) / (J - 1)
    a = max((between - within) / n0, 0.0)
    if a + within == 0:
        raise ValueError("all scores are identical")
    return a / (a + within)


def pooled(r, m):
    """Spearman-Brown: reliability of the mean of m reviews."""
    return m * r / (1 + (m - 1) * r)


def read(path, columns):
    with open(path, newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        raise ValueError(f"{path} has no rows")
    absent = [c for c in columns if c not in rows[0]]
    if absent:
        raise ValueError(f"{path} lacks the column(s) {', '.join(absent)}")
    return rows


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="mode", required=True)
    a = sub.add_parser("outcome", help="concentrate, spread or undecided")
    a.add_argument("csv")
    a.add_argument("--select", type=float, required=True, help="fraction to fund, such as 0.1")
    a.add_argument("--beta", type=float, nargs=2, required=True, metavar=("LOW", "HIGH"))
    b = sub.add_parser("reviews", help="how reliable the reviews are at a given intake")
    b.add_argument("csv")
    b.add_argument("--candidates", type=int, required=True)
    b.add_argument("--capacity", type=int, required=True, help="reviews you can afford in all")
    o = p.parse_args(argv)
    try:
        if o.mode == "outcome":
            rows = read(o.csv, ["score", "outcome"])
            r = decide([float(x["score"]) for x in rows], [float(x["outcome"]) for x in rows],
                       o.select, o.beta)
            print(f"past candidates: {r['n']}, top {o.select:.0%} = {r['k']}")
            print(f"selection gain: {r['gain']:.2f} (95% interval {r['gain_ci'][0]:.2f} to {r['gain_ci'][1]:.2f})")
            print(f"break-even beta: {r['beta_star']:.2f} ({r['beta_star_ci'][0]:.2f} to {r['beta_star_ci'][1]:.2f}); "
                  f"yours: {o.beta[0]:.2f} to {o.beta[1]:.2f}")
            print(f"VERDICT: {r['verdict']}")
            if r["verdict"] == "undecided":
                print("The records do not settle it. Fund in stages, or narrow beta or collect more outcomes.")
            if r["top_outcome_share"] > 0.1:
                print(f"WARNING: one candidate holds {r['top_outcome_share']:.0%} of all outcome; "
                      "the interval may be too narrow.")
        else:
            groups = {}
            for x in read(o.csv, ["candidate", "score"]):
                groups.setdefault(x["candidate"], []).append(float(x["score"]))
            r = icc(groups.values())
            m = o.capacity / o.candidates
            print(f"reliability of one review: {r:.2f}")
            print(f"reviews per candidate: {m:.1f}")
            if m < 1:
                print("Capacity is below one review per candidate: limit intake or screen first.")
            else:
                print(f"reliability of the mean score: {pooled(r, m):.2f}")
            print("This measures agreement between reviewers, not whether they pick what later succeeds.")
    except (ValueError, OSError) as e:
        sys.exit(f"error: {e}")


if __name__ == "__main__":
    main()
