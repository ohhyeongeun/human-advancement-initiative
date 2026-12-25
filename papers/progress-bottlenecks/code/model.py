"""Selection, returns to scale and verification: a minimal allocation model.

Approach i has quality theta_i = exp(s*Z_i). A funder with budget M gives it to
either all M approaches (dispersal) or the top k by a noisy signal
y_i = log(theta_i) + sigma*e_i (concentration). Funding x yields theta * x**beta.

Large-M result (q = k/M, rho = s/sqrt(s^2+sigma^2), z = Phi^-1(1-q)):
    selection gain  G = E[theta | selected]/E[theta] = Phi(rho*s - z)/q
    concentration beats dispersal  iff  beta > beta* = 1 - ln(G)/ln(1/q)
"""
import csv, math, pathlib
from statistics import NormalDist
import numpy as np

N = NormalDist()
ROOT = pathlib.Path(__file__).resolve().parent.parent


def gain(s, sigma, q):
    rho = s / math.sqrt(s * s + sigma * sigma)
    return N.cdf(rho * s - N.inv_cdf(1 - q)) / q


def beta_star(s, sigma, q):
    return 1 - math.log(gain(s, sigma, q)) / math.log(1 / q)


def simulate(s, sigma, M, k, beta, reps, rng):
    """Mean output of concentration divided by mean output of dispersal, and its SE."""
    lt = s * rng.standard_normal((reps, M))
    y = lt + sigma * rng.standard_normal((reps, M))
    theta = np.exp(lt)
    top = np.argpartition(-y, k - 1, axis=1)[:, :k]
    conc = np.take_along_axis(theta, top, 1).sum(1) * (M / k) ** beta
    disp = theta.sum(1)
    r = conc.mean() / disp.mean()
    se = (conc - r * disp).std(ddof=1) / math.sqrt(reps) / disp.mean()
    return r, se


def flood(s, V, k, M, reps, rng):
    """Mean quality of k accepted items when fixed verification effort V is
    spread evenly over M candidates (signal variance M/V)."""
    lt = s * rng.standard_normal((reps, M))
    y = lt + math.sqrt(M / V) * rng.standard_normal((reps, M))
    top = np.argpartition(-y, k - 1, axis=1)[:, :k]
    v = np.exp(np.take_along_axis(lt, top, 1)).mean(1) / math.exp(s * s / 2)
    return v.mean(), v.std(ddof=1) / math.sqrt(reps)


def write(name, header, rows):
    p = ROOT / "results" / name
    p.parent.mkdir(exist_ok=True)
    with open(p, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header)
        w.writerows([[round(x, 4) if isinstance(x, float) else x for x in r] for r in rows])


def main():
    rng = np.random.default_rng(20261225)
    M, k = 1000, 100
    q = k / M
    rows = []
    for s in (0.5, 1.0, 1.5):
        for sigma in (0.0, 0.5, 1.0, 2.0, 4.0, 8.0):
            rows.append([s, sigma, gain(s, sigma, q), beta_star(s, sigma, q)])
    write("threshold.csv", ["s", "sigma", "gain", "beta_star"], rows)

    rows = []
    for sigma in (0.5, 2.0, 8.0):
        for beta in (0.3, 0.5, 0.7, 0.9, 1.0, 1.1):
            r, se = simulate(1.0, sigma, M, k, beta, 4000, rng)
            rows.append([sigma, beta, gain(1.0, sigma, q) * (1 / q) ** (beta - 1), r, se])
    write("simulation.csv", ["sigma", "beta", "ratio_formula", "ratio_simulated", "se"], rows)

    rows = []
    for V in (30, 100, 300):
        for m in (10, 20, 40, 80, 160, 320, 640, 1280, 2560, 5120, 10240):
            v, se = flood(1.0, V, 10, m, 4000, rng)
            rows.append([V, m, v, se])
    write("flood.csv", ["V", "M", "relative_quality", "se"], rows)


if __name__ == "__main__":
    main()
