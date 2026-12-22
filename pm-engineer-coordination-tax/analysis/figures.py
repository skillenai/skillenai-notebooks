"""Render the coordination tax figures from the reader's underlying CSVs.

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


def staffing():
    rows = [r for r in read("staffing.csv") if r["source"] == "Combined"]
    fig = chart("Who helps engineers plan and deliver software?", "Number of people in each role per 100 software engineers in the US profile sample", 7)
    ax = panel(fig, [.22,.16,.69,.59], "x")
    ax.set_xlim(0,27)
    ax.set_ylim(-.55,6.55)
    for i, r in enumerate(rows[::-1]):
        for key,offset,color in [("pm",.19,VIOLET),("tpm",-.19,BLUE)]:
            value = 100 * int(r[key]) / int(r["swe"])
            ax.barh(i+offset,value,height=.31,color=color)
            ax.text(value+.28,i+offset,f"{value:.1f}",va="center",weight="bold",size=10)
    ax.set_yticks(range(7),[r["company"] for r in rows[::-1]])
    fig.text(.22,.79,"Product managers",color=VIOLET,weight="bold")
    fig.text(.50,.79,"Technical program managers",color=BLUE,weight="bold")
    save(fig,"staffing","Source: Skillenai analysis of US tech profiles, July–September 2026 snapshots.\nCounts reflect selected titles in the sample. Reporting lines are unknown.")

def agency():
    fig = chart("Which phrases appear in software engineering ads?", "Share of software engineer ads mentioning each phrase, September 1 to December 21, 2026", 6.6)
    rows = read("postings.csv")
    for j, (name,n) in enumerate([("Anthropic",160),("OpenAI",284),("Other employers",53784)]):
        x=.27+j*.23
        fig.text(x,.766,name,weight="bold",size=14)
        fig.text(x,.718,f"{n:,} ads",color=MUTED)
        for i,(key,label) in enumerate([("zero","Zero to one"),("agency","High agency"),("ambiguity","Navigate ambiguity"),("ownership","Ownership")]):
            y=.60-.134*i
            if not j:
                fig.text(.04,y,label,va="center",weight="bold")
            val=sum(int(r[key]) for r in rows if r["employer"]==name)/n
            ax=panel(fig,[x,y-.018,.157,.036],None)
            ax.axis("off")
            ax.set_xlim(0,.40)
            ax.barh(0,.40,color=GRID)
            ax.barh(0,val,color=VIOLET if i<2 else BLUE)
            fig.text(x+.166,y,f"{val:.1%}",va="center",size=11,weight="bold")
    save(fig,"agency","Source: Skillenai job index. All bars run from 0% to 40%. Phrases can overlap.\nNavigate ambiguity includes navigating ambiguity. Repeated ads count.")

def capacity():
    fig=chart("How many improvements reach customers?", "The engineer can build ten improvements a week with AI, up from one. Each needs approval.")
    ax=panel(fig,[.29,.21,.62,.50],None)
    rows=[r for r in read("capacity.csv") if int(r["build_capacity"])==10]
    for i,r in enumerate(rows):
        n=int(r["shipped"])
        for k in range(10):
            ax.barh(i,.93,left=k,height=.56,color=DEEP if k==0 else CYAN if k<n else GRID)
        ax.text(10.2,i,f"{float(r['unused_gain_pct']):.0f}%",va="center",weight="bold")
    ax.set_yticks(range(4),[f"Approves {r['downstream_capacity']} per week" for r in rows])
    ax.set_xticks([])
    fig.text(.29,.756,"Before AI",color=DEEP,weight="bold")
    fig.text(.43,.756,"Extra delivered",color="#00788A",weight="bold")
    fig.text(.63,.756,"Unused",color=MUTED,weight="bold")
    fig.text(.86,.756,"Lost share",weight="bold")
    save(fig,"capacity","Illustrative model. Each block represents one possible improvement per week.\nThe percentage shows how many of the nine extra improvements go unused.")

if __name__ == "__main__":
    with TemporaryDirectory() as tmp:
        font_dir = Path(tmp)
        font = TTFont(sys.argv[1])
        for weight in (500, 700):
            instantiateVariableFont(font, {"wght": weight}).save(font_dir / f"{weight}.ttf")
        staffing()
        agency()
        capacity()
