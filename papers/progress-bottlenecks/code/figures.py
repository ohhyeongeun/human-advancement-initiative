"""Draw the two figures from results/*.csv and the closed form in model.py."""
import csv
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from model import ROOT, beta_star

plt.rcParams.update({"font.size": 11, "axes.labelsize": 11, "axes.titlesize": 11,
    "axes.titlelocation": "left", "xtick.labelsize": 9, "ytick.labelsize": 9,
    "legend.fontsize": 10, "legend.frameon": False, "axes.spines.top": False,
    "axes.spines.right": False, "svg.hashsalt": "progress"})
STYLES = [("#1b4f72", "-", "o"), ("#b9770e", "--", "s"), ("#6c3483", ":", "^")]


def load(name):
    with open(ROOT / "results" / name) as f:
        return [{k: float(v) for k, v in r.items()} for r in csv.DictReader(f)]


def fig1():
    fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
    x = np.linspace(0, 8.4, 200)
    ys = [beta_star(1.0, v, 0.1) for v in x]
    ax.plot(x, ys, color="#1b4f72", lw=2)
    ax.set(xlabel="Evaluation noise (σ, relative to true spread s = 1)",
           ylabel="Returns to scale (β)", xlim=(0, 8.4), ylim=(0, 1.25))
    ax.set_title("Concentration needs good evaluation or strong returns to scale")
    ax.text(2.5, 0.985, "Concentrating on the top 10% yields more", fontsize=10)
    ax.text(3.6, 0.35, "Spreading over everyone yields more", fontsize=10)
    ax.text(5.7, 0.79, "break-even β*", fontsize=10, color="#1b4f72")
    for r in load("simulation.csv"):
        win = r["ratio_simulated"] > 1
        ax.plot(r["sigma"], r["beta"], "o", ms=6, mec="#333333",
                mfc="#333333" if win else "white",
                label={True: "simulated: concentration wins", False: "simulated: dispersal wins"}[win])
    h, l = ax.get_legend_handles_labels()
    d = dict(zip(l, h))
    fig.legend(d.values(), d.keys(), loc="outside lower center", ncols=2)
    return fig


def fig2():
    fig, ax = plt.subplots(figsize=(6.4, 4.2), layout="constrained")
    rows = load("flood.csv")
    for V, (c, ls, m) in zip((300, 100, 30), STYLES):
        r = [q for q in rows if q["V"] == V]
        ax.errorbar([q["M"] for q in r], [q["relative_quality"] for q in r],
                    yerr=[1.96 * q["se"] for q in r], color=c, ls=ls, marker=m, ms=5,
                    label=f"V = {V}")
    ax.set_xscale("log")
    ax.set_xticks([10, 100, 1000, 10000], ["10", "100", "1k", "10k"])
    ax.axhline(1, color="#999999", lw=1, zorder=0)
    ax.text(1300, 0.86, "random acceptance", fontsize=10, color="#555555")
    ax.set(xlabel="Number of candidates submitted (10 accepted)",
           ylabel="Mean quality of accepted items\n(random acceptance = 1)", ylim=(0.7, 4.1))
    ax.set_title("More submissions help only until verification is spread too thin")
    fig.legend(loc="outside lower center", ncols=3, title="Total verification effort")
    return fig


if __name__ == "__main__":
    (ROOT / "figures").mkdir(exist_ok=True)
    for name, f in (("fig1_threshold", fig1), ("fig2_flood", fig2)):
        fig = f()
        fig.savefig(ROOT / "figures" / f"{name}.svg", metadata={"Date": None})
        fig.savefig(ROOT / "figures" / f"{name}.pdf", metadata={"CreationDate": None})
