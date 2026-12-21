"""Render the employer and career figures from public counts."""
import csv
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter

ROOT = Path(__file__).resolve().parents[1]
ink, teal, blue, rust = "#192f46", "#007870", "#3162ab", "#b6491d"
plt.rcParams.update({"text.color": ink, "axes.labelcolor": ink,
                     "xtick.color": ink, "ytick.color": ink, "font.size": 12})


def read(name):
    with (ROOT / "data" / name).open(encoding="utf-8") as f:
        return list(csv.DictReader(f))


def save(fig, name, title, subtitle, source):
    fig.text(.04, .92, title, weight="bold", size=19)
    fig.text(.04, .85, subtitle, size=12)
    fig.text(.04, .04, source, size=10)
    fig.savefig(ROOT / "figures" / (name + ".png"), dpi=155)
    plt.close(fig)


def style(ax, axis):
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=8)
    ax.grid(axis=axis, color="#e5edf1")
    ax.set_axisbelow(True)


panel = {(int(x["rule"]), x["period"]): float(x["rate"])
         for x in read("market/continuity.csv") if x["role"] == "ds"}
fig, ax = plt.subplots(figsize=(11, 5.3))
fig.subplots_adjust(top=.77, left=.36, right=.96, bottom=.2)
style(ax, "x")
for i in range(1, 5):
    a, b = panel[i, "spring"], panel[i, "fall"]
    ax.plot([a, b], [i, i], color="#bccbd6", lw=4)
    for v, other, color in [(a, b, blue), (b, a, rust)]:
        ax.scatter(v, i, s=110, color=color, zorder=3)
        ax.text(v + (2 if v > other else -2), i, f"{v:.1f}", color=color,
                ha="left" if v > other else "right", va="center", weight="bold")
ax.set(xlim=(132, 197), ylim=(4.5, .5), xlabel="Data Scientist ads per 10,000 ads")
ax.set_yticks(range(1, 5), ["≥1 month each period  ·  2,132", "≥2 months each  ·  867",
                          "All 3 months each  ·  186", "All 8 months  ·  168"])
fig.text(.67, .85, "● Apr–Jun", color=blue, weight="bold")
fig.text(.82, .85, "● Sep–Nov", color=rust, weight="bold")
save(fig, "continuity", "Hiring frequency changes the direction of the trend",
     "Employer activity in any role  ·  number of employer names",
     "Skillenai   /   US ads, 2026   /   Nested samples. The last group was active in July and August too.")

moves = read("careers/transitions.csv")
fig, axes = plt.subplots(1, 2, figsize=(11, 5.3), sharey=True)
fig.subplots_adjust(left=.08, right=.94, top=.7, bottom=.19, wspace=.21)
for ax, (origin, code, name, color) in zip(axes, [
        ("data scientist", "AI", "Data Scientist → AI Engineer", teal),
        ("data analyst", "AE", "Data Analyst → Analytics Engineer", blue)]):
    rows = sorted((r for r in moves if r["sample"] == "all" and r["origin"] == origin),
                  key=lambda r: r["year"])
    years = [int(r["year"]) for r in rows]
    rates = [100 * int(r[code]) / int(r["total"]) for r in rows]
    style(ax, "y")
    ax.plot(years, rates, "o-", lw=2.7, color=color)
    ax.set_title(name, loc="left", color=ink, weight="bold", pad=14, size=13)
    ax.set(ylim=(-.4, 10), xlim=(2018.8, 2025.6))
    ax.set_xticks(years, [str(y) for y in years], fontsize=10)
    ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
    ax.text(2025, rates[-1]+.65, f"{rates[-1]:.1f}%", color=color, ha="center", weight="bold")
save(fig, "transitions", "Two adjacent career paths grew at different speeds",
     "Share of observed changes out of each title, January–July of each year",
     "Skillenai   /   US tech-focused profiles   /   Includes internal moves. People without a recorded change are excluded.")
