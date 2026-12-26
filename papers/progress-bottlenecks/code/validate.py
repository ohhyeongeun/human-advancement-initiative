"""Test the paper's model against real peer-review records.

  python code/validate.py path/to/iclr26v1.parquet

The parquet file is from https://github.com/berenslab/iclr-dataset (MIT licence).
data/iclr2018_citations.csv holds a random sample of 225 ICLR 2018 submissions with
three or more reviews: mean score, and OpenAlex citations on 2026-12-26 (blank = no match).
"""
import csv
import math
import pathlib
import sys
from statistics import NormalDist

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

from decide import beta_star, decide, gain, icc, pooled

ROOT = pathlib.Path(__file__).resolve().parent.parent
N = NormalDist()


def formula_gain(rho, s, q):
    return N.cdf(rho * s - N.inv_cdf(1 - q)) / q


def by_year(path, rng):
    d = pd.read_parquet(path, columns=["year", "scores"])
    rows, held = [], []
    for year, g in d.groupby("year"):
        x = [np.array(list(v), float) for v in g.scores if v is not None and len(v) >= 2]
        if len(x) < 50:
            continue
        r = icc(x)
        boot = [icc([x[i] for i in rng.integers(0, len(x), len(x))]) for _ in range(100)]
        k = np.mean([len(v) for v in x])
        rows.append([year, len(g), sum(map(len, x)), k, r, *np.quantile(boot, [.025, .975]), pooled(r, k)])
        y = [v for v in x if len(v) >= 3]
        for m in (1, 2):              # choose with m reviewers, judge with another one
            for q in (0.1, 0.3):
                got = []
                for _ in range(30):
                    p = np.array([rng.permutation(v)[:m + 1] for v in y])
                    pick = p[:, :m].mean(1) + 1e-6 * rng.random(len(p))
                    h = (p[:, m] - p[:, m].mean()) / p[:, m].std()
                    got.append(h[np.argsort(-pick)[:round(q * len(p))]].mean())
                want = r * math.sqrt(m / (1 + (m - 1) * r)) * N.pdf(N.inv_cdf(1 - q)) / q
                held.append([year, m, q, want, np.mean(got)])
    return (pd.DataFrame(rows, columns="year submissions reviews reviews_per_paper icc icc_lo icc_hi mean_reliability".split()),
            pd.DataFrame(held, columns="year reviewers q predicted observed".split()))


def citations():
    d = pd.read_csv(ROOT / "data" / "iclr2018_citations.csv").dropna()
    s, c = d.mean_score.to_numpy(), d.citations.to_numpy(float)
    y = np.log1p(c)
    rho = np.corrcoef(s, y)[0, 1]
    rows = []
    for q in (0.1, 0.2, 0.33):
        r = decide(s, c, q, (0.5, 0.9))
        f = formula_gain(rho, y.std(), q)
        rows.append([q, r["k"], r["gain"], *r["gain_ci"], f, r["beta_star"], *r["beta_star_ci"], beta_star(f, q), r["verdict"]])
    return len(d), rho, pd.DataFrame(rows, columns="q k gain gain_lo gain_hi formula_gain beta_star beta_lo beta_hi formula_beta_star verdict".split())


def world(n, kind, rng, s=1.2, rho=0.58):
    a = rng.standard_normal(n)
    v = np.exp(s * (rho * a + math.sqrt(1 - rho ** 2) * rng.standard_normal(n)))
    if kind == "hits missed by scores":     # 2% of candidates carry half of all value
        v += (rng.random(n) < .02) * math.exp(s * s / 2) / .02 * rng.lognormal(-.125, .5, n)
    if kind == "scores are useless":
        v = np.exp(s * rng.standard_normal(n))
    return a, v


def stress(rng, reps=400, q=0.1):
    rows = []
    for kind in ("formula holds", "hits missed by scores", "scores are useless"):
        truth = gain(*world(4_000_000, kind, np.random.default_rng(5)), 400_000)
        for n in (100, 300, 1000):
            c = np.zeros(4)
            for i in range(reps):
                a, v = world(n, kind, rng)
                beta = rng.uniform(.3, 1)
                right = "concentrate" if beta > beta_star(truth, q) else "spread"
                r = decide(a, v, q, (beta - .1, beta + .1), reps=400, seed=i)
                ly = np.log(v)
                f = beta_star(formula_gain(np.corrcoef(a, ly)[0, 1], ly.std(), q), q)
                c += [r["verdict"] not in ("undecided", right), r["verdict"] == "undecided",
                      ("concentrate" if beta > f else "spread") != right,
                      r["gain_ci"][0] <= truth <= r["gain_ci"][1]]
            rows.append([kind, n, truth, *(c / reps)])
    return pd.DataFrame(rows, columns="world past_records true_gain tool_wrong tool_undecided formula_wrong interval_coverage".split())


def figure(years, cites, n):
    plt.rcParams.update({"font.size": 11, "axes.titlesize": 11, "axes.titlelocation": "left", "legend.frameon": False,
                         "axes.spines.top": False, "axes.spines.right": False, "svg.hashsalt": "progress"})
    fig, (a, b) = plt.subplots(1, 2, figsize=(10.5, 4.4), layout="constrained")
    a.plot(years.submissions, years.mean_reliability, "o-", color="#1b4f72", label="mean of all reviews")
    a.errorbar(years.submissions, years.icc, yerr=[years.icc - years.icc_lo, years.icc_hi - years.icc], fmt="s--",
               color="#b9770e", label="one review (95% interval)")
    for i in (0, len(years) - 1):
        a.annotate(str(years.year[i]), (years.submissions[i], years.mean_reliability[i]), xytext=(0, 9),
                   textcoords="offset points", ha="center", fontsize=9)
    a.set_xscale("log")
    a.set_xticks([500, 1000, 2000, 5000, 10000], ["500", "1k", "2k", "5k", "10k"])
    a.minorticks_off()
    a.set(ylim=(0, 1), xlabel="ICLR submissions in the year", ylabel="Reliability of scores")
    a.set_title("Pooled reliability held as submissions grew")
    a.legend(loc="lower left")
    x = np.arange(len(cites))
    b.errorbar(x - .08, cites.gain, yerr=[cites.gain - cites.gain_lo, cites.gain_hi - cites.gain], fmt="o",
               color="#1b4f72", capsize=3, label="observed (95% interval)")
    b.plot(x + .08, cites.formula_gain, "D", color="#a93226", label="paper's formula")
    b.axhline(1, color="#999999", lw=1, zorder=0)
    b.set_xticks(x, [f"{q:.0%}" for q in cites.q])
    b.set(xlim=(-.5, 2.5), ylim=(0, 6), xlabel="Top fraction chosen by review score",
          ylabel="Citations per chosen paper\n(all papers = 1)")
    b.set_title(f"The formula overstates the gain (ICLR 2018, n = {n})")
    b.legend(loc="upper right")
    return fig


def main():
    rng = np.random.default_rng(20261226)
    years, held = by_year(sys.argv[1], rng)
    n, rho, cites = citations()
    sim = stress(rng)
    for name, d in (("iclr_reliability", years), ("iclr_heldout", held), ("iclr_citation_gain", cites), ("tool_stress_test", sim)):
        d.round(4).to_csv(ROOT / "results" / f"{name}.csv", index=False, lineterminator="\n")
        print(name, "\n", d.round(3).to_string(index=False), "\n")
    held["ratio"] = held.observed / held.predicted
    print(held.groupby(["reviewers", "q"]).ratio.agg(["mean", "min", "max"]).round(3))
    print("matched", n, "correlation of score with log citations", round(rho, 3))
    fig = figure(years, cites, n)
    fig.savefig(ROOT / "figures" / "fig3_validation.svg", metadata={"Date": None})
    fig.savefig(ROOT / "figures" / "fig3_validation.pdf", metadata={"CreationDate": None})
    return fig


if __name__ == "__main__":
    main()
