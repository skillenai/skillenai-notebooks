"""Render the 2026 data science figures from the reader's underlying CSVs.

Requires matplotlib and fonttools. Pass the variable Quicksand TTF as the first argument.
"""

import csv
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont
from matplotlib.text import Text
from matplotlib.ticker import PercentFormatter

REPORT = Path(__file__).resolve().parents[1]
CYAN, BLUE, VIOLET, DEEP = "#22C1DA", "#2E7FD1", "#7A3FD1", "#3B2A9A"
INK, PAPER, MUTED, GRID = "#16233F", "#FBFCFE", "#495B79", "#DAE0EC"
plt.rcParams.update(
    {
        "figure.facecolor": PAPER,
        "axes.facecolor": PAPER,
        "text.color": INK,
        "axes.labelcolor": INK,
        "xtick.color": MUTED,
        "ytick.color": MUTED,
        "font.size": 12,
        "legend.frameon": False,
        "lines.linewidth": 2.7,
        "axes.titleweight": "bold",
        "axes.titlepad": 12,
    }
)


def read(file):
    with (REPORT / "data" / file).open(encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def chart(title, subtitle, height=6):
    fig = plt.figure(figsize=(11, height))
    fig.text(0.04, 1 - 0.27 / height, title, weight="bold", size=21, va="top")
    fig.text(0.04, 1 - 0.74 / height, subtitle, size=13, va="top", color=MUTED)
    return fig


def panel(fig, rect, axis="y"):
    ax = fig.add_axes(rect)
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, pad=7)
    ax.set_axisbelow(True)
    if axis:
        ax.grid(axis=axis, color=GRID, lw=0.9)
    return ax


def save(fig, name, note):
    h = fig.get_figheight()
    fig.text(0.04, 0.41 / h, note, va="center", color=MUTED, size=10.5, linespacing=1.4)
    ax = fig.add_axes([0.817, 0.23 / h, 0.033, 0.36 / h])
    ax.axis("off")
    ax.imshow(plt.imread(REPORT / "analysis/skillenai-stamp.png"))
    fig.text(
        0.855,
        0.41 / h,
        "Skillenai",
        color="#70747E",
        size=15,
        weight="bold",
        va="center",
    )
    # Resolve variable weights to explicit files, including all tick/legend labels.
    fig.canvas.draw()
    for label in fig.findobj(Text):
        weight = 700 if label.get_weight() == "bold" else 500
        label.get_fontproperties().set_file(str(font_dir / f"{weight}.ttf"))
    fig.savefig(REPORT / "figures" / (name + ".png"), dpi=170)
    plt.close(fig)


def trend():
    rows = [r for r in read("market/monthly-indicators.csv") if r["mobius_ds_posts"]]
    assert len(rows) == 18
    fig = chart(
        "Data Scientist postings fell, then leveled off",
        "US job ads from February 2025 to July 2026. Shading marks the final eight months.",
        7.6,
    )
    for bottom, key, title, color in [
        (
            0.55,
            "mobius_ds_per10k_all_posts",
            "Data Scientist ads per 10,000 US postings",
            BLUE,
        ),
        (
            0.16,
            "mobius_ds_share",
            "Data Scientist share of seven data and AI titles",
            VIOLET,
        ),
    ]:
        ax = panel(fig, [0.105, bottom, 0.833, 0.225])
        pct = key.endswith("share")
        y = [float(r[key]) * (100 if pct else 1) for r in rows]
        ax.axvspan(9.5, 17.6, color="#EDF0FC")
        ax.set_title(title, loc="left", fontsize=14)
        ax.plot(y, "o-", color=color, markeredgecolor=PAPER)
        ax.set_xticks(
            range(0, 18, 2),
            ["Feb 25", "Apr", "Jun", "Aug", "Oct", "Dec", "Feb 26", "Apr", "Jun"],
        )
        ax.set_xlim(-0.55, 17.6)
        if pct:
            ax.set_ylim(10, 28)
            ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
        else:
            ax.set_ylim(30, 90)
        for x in [0, 17]:
            ax.annotate(
                f"{y[x]:.1f}" + ("%" if pct else ""),
                (x, y[x]),
                xytext=(0, 10),
                textcoords="offset points",
                ha="center",
                weight="bold",
            )
    save(
        fig,
        "data-scientist-trend",
        "Source: MobiusEngine Jobs, analyzed by Skillenai. Each point covers one month.",
    )


def employers():
    data = {
        (int(r["rule"]), r["period"]): r
        for r in read("market/continuity.csv")
        if r["role"] == "ds"
    }
    fig = chart(
        "Hiring frequency changes the direction of the trend",
        "Data Scientist postings per 10,000 US ads at employers active in both periods, 2026.",
        6.3,
    )
    ax = panel(fig, [0.37, 0.2, 0.58, 0.51], "x")
    for i in range(1, 5):
        a, b = (float(data[i, k]["rate"]) for k in ["spring", "fall"])
        ax.plot([a, b], [i, i], lw=4, color=GRID)
        for v, other, c, m, l in [
            (a, b, BLUE, "o", "April–June"),
            (b, a, VIOLET, "s", "September–November"),
        ]:
            ax.scatter(
                v, i, color=c, marker=m, s=116, zorder=3, label=l if i == 1 else None
            )
            ax.text(
                v + (1.6 if v > other else -1.6),
                i,
                f"{v:.1f}",
                ha="left" if v > other else "right",
                va="center",
                weight="bold",
            )
    ax.set(xlim=(132, 197), ylim=(4.5, 0.5))
    labels = [
        "1+ month per period",
        "2+ months per period",
        "All 3 months per period",
        "All 8 months",
    ]
    ax.set_yticks(
        range(1, 5),
        [
            f"{label}  ·  {int(data[i, 'spring']['names']):,}"
            for i, label in enumerate(labels, 1)
        ],
    )
    fig.legend(loc="upper right", bbox_to_anchor=(0.96, 0.828), ncol=2)
    fig.text(0.04, 0.757, "Activity in any role  ·  employers", weight="bold")
    save(
        fig,
        "continuity",
        "Source: Skillenai US job index. Groups overlap. The last group also advertised in July and August.",
    )


def transitions():
    rows = read("careers/transitions.csv")
    fig = chart(
        "Two career paths grew at different speeds",
        "Share of recorded moves out of each role, January–July of each year.",
    )
    for x, origin, key, label, color in [
        (0.09, "data scientist", "AI", "Data Scientist to AI Engineer", BLUE),
        (0.57, "data analyst", "AE", "Data Analyst to Analytics Engineer", VIOLET),
    ]:
        group = [r for r in rows if r["sample"] == "all" and r["origin"] == origin]
        ax = panel(fig, [x, 0.215, 0.375, 0.48])
        years = [int(r["year"]) for r in group]
        y = [100 * int(r[key]) / int(r["total"]) for r in group]
        ax.plot(years, y, "o-", color=color, markeredgecolor=PAPER)
        ax.set_title(label, fontsize=13.5, loc="left")
        ax.set_xticks(years, years, fontsize=10.5)
        ax.set(xlim=(2018.75, 2025.45), ylim=(-0.35, 10))
        ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
        ax.text(2025, y[-1] + 0.6, f"{y[-1]:.1f}%", ha="center", weight="bold")
    save(
        fig,
        "transitions",
        "Source: Skillenai career histories. Includes internal moves and excludes unknown destinations.",
    )


def specialties():
    rows = read("work/monthly-counts.csv")
    windows = [range(4, 7), range(7, 9), range(9, 12)]
    fig = chart(
        "What changed under each job title?",
        "Ads per 10,000 postings at 2,005 US employers in 2026. Totals cover all three titles.",
        7.6,
    )
    for j, (field, title) in enumerate(
        [
            ("ML production", "Production ML"),
            ("Deep learning", "Deep learning"),
            ("product", "Product experiments"),
        ]
    ):
        ax = panel(fig, [0.075 + 0.315 * j, 0.16, 0.28, 0.53])
        ax.set_title(title, fontsize=14)
        totals = [0.0] * 3
        for role, label, c, ink in [
            ("DS", "Data Scientist", DEEP, "white"),
            ("MLE", "ML Engineer", BLUE, "white"),
            ("AIE", "AI Engineer", CYAN, INK),
        ]:
            rates = []
            for months in windows:
                group = [r for r in rows if r["r"] == role and int(r["m"]) in months]
                assert len(group) == len(months)
                rates.append(
                    10000
                    * sum(int(r[field]) for r in group)
                    / sum(float(r["denominator"]) for r in group)
                )
            ax.bar(
                range(3),
                rates,
                bottom=totals,
                width=0.76,
                color=c,
                label=label if not j else None,
            )
            for i, v in enumerate(rates):
                ax.text(
                    i,
                    totals[i] + v / 2,
                    f"{v:.1f}",
                    ha="center",
                    va="center",
                    color=ink,
                    size=9 if v < 4 else 10.5,
                    weight="bold",
                )
                totals[i] += v
        for i, total in enumerate(totals):
            ax.text(i, total + 2, f"{total:.1f}", ha="center", weight="bold")
        ax.set_xticks(range(3), ["Apr–Jun", "Jul–Aug", "Sep–Nov"], fontsize=10.5)
        ax.set_yticks([0, 25, 50, 75, 100])
        if j:
            ax.tick_params(labelleft=False)
    fig.legend(loc="upper center", bbox_to_anchor=(0.5, 0.835), ncol=3)
    save(
        fig,
        "work-by-title",
        "Source: Skillenai, Greenhouse and Ashby. Work categories overlap.\nML and deep learning require two signals. Product experiments require product context.",
    )


def skills():
    fig = chart(
        "Data Scientist skills and employer mix",
        "Read each column separately. Career histories and job ads differ in coverage and detail.",
        8.65,
    )
    for j, (file, title) in enumerate(
        [
            ("profiles-jan-jul", "Career starts  ·  Jan–Jul each year"),
            ("postings-2026", "US postings  ·  2026"),
        ]
    ):
        rows = read("skills/" + file + ".csv")
        fig.text(0.075 + j * 0.485, 0.825, title, weight="bold", fontsize=15)
        ticks = (
            ["Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov"]
            if j
            else [r["y"] for r in rows]
        )
        for bottom, series, maximum in [
            (
                0.535,
                [
                    ("exp", "Experimentation"),
                    ("ab", "A/B tests"),
                    ("gen", "GenAI or agents"),
                ],
                55 if j else 28,
            ),
            (
                0.15,
                [("big_tech", "Big Tech"), ("platforms", "Consumer platforms")],
                18 if j else 8,
            ),
        ]:
            ax = panel(fig, [0.075 + 0.485 * j, bottom, 0.405, 0.215])
            if j:
                ax.axvspan(-0.3, 0.38, color="#EDF0FC")
            for (key, label), color, marker in zip(series, [VIOLET, CYAN, BLUE], "os^"):
                ax.plot(
                    [float(r[key + "_pct"]) for r in rows],
                    marker=marker,
                    color=color,
                    markeredgecolor=PAPER,
                    label=label,
                )
            ax.set_xticks(range(len(rows)), ticks, fontsize=10)
            ax.set(xlim=(-0.3, 8.3), ylim=(0, maximum))
            ax.yaxis.set_major_formatter(PercentFormatter(100, decimals=0))
            ax.legend(
                loc="lower left",
                bbox_to_anchor=(-0.02, 1.02),
                ncol=len(series),
                fontsize=10.5,
                columnspacing=0.85,
                handlelength=1.35,
                handletextpad=0.4,
                borderaxespad=0,
            )
            if bottom < 0.2:
                fig.text(
                    0.075 + 0.485 * j,
                    0.423,
                    "Employer share of all " + ("ads" if j else "starts"),
                    weight="bold",
                    size=14,
                )
    save(
        fig,
        "ds-skills",
        "Source: Skillenai. Skill shares use descriptions of at least 100 characters.\nEmployer shares include roles without descriptions. March includes the initial backlog.",
    )


def applied():
    rows = sorted(
        read("applied-ai/work-by-title.csv"), key=lambda r: -float(r["share"])
    )
    labels = {
        "Applied AI variant": "Other Applied AI titles",
        "AIE": "Other AI Engineers",
        "AS": "Applied Scientist",
        "FDE": "Forward Deployed Engineer",
        "MLE": "ML Engineer",
        "DS": "Data Scientist",
    }
    fig = chart(
        "Where to find applied AI work",
        "US ads for model evaluation or agent prototyping without explicit training language, April–November 2026.",
        6.95,
    )
    for x, key, label, color in [
        (0.29, "share", "Match rate by title", BLUE),
        (0.69, "focus", "Matching ads", VIOLET),
    ]:
        ax = panel(fig, [x, 0.17, 0.33 if key == "share" else 0.275, 0.56], None)
        y = [float(r[key]) for r in rows]
        ax.barh(range(7), y, color=color, height=0.56)
        ax.set_title(label, loc="left", fontsize=14)
        ax.set_yticks(
            range(7),
            [labels.get(r["r"], r["r"]) for r in rows] if key == "share" else [],
        )
        ax.set(xticks=[], ylim=(6.6, -0.6), xlim=(0, 1.26 * max(y)))
        for i, v in enumerate(y):
            ax.text(
                v + 0.035 * max(y),
                i,
                f"{v:.1%}" if key == "share" else str(int(v)),
                weight="bold",
                va="center",
            )
    save(
        fig,
        "applied-ai",
        "Source: Skillenai US job index. Each of 13,624 descriptions belongs to one group.\nRates use the title’s own description count. Repeat ads are included.",
    )


if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        font_dir = Path(tmp)
        font = TTFont(sys.argv[1])
        for weight in (500, 700):
            instantiateVariableFont(font, {"wght": weight}).save(
                font_dir / f"{weight}.ttf"
            )
        for render in [trend, employers, transitions, specialties, skills, applied]:
            render()
