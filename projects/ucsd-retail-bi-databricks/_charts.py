"""Generate the charts for the Retail BI on Databricks project page.

Data: CSV snapshot of the team's Gold-layer dashboard queries (group_06.gold,
Dunnhumby "The Complete Journey", a public dataset), copied into _data/.

Run:  /opt/anaconda3/bin/python projects/ucsd-retail-bi-databricks/_charts.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

OUT = Path(__file__).parent
DATA = OUT / "_data"
ACCENT = "#2780e3"
DARK = "#343a40"
GREY = "#adb5bd"
UP = "#2a9d8f"
DOWN = "#e76f51"

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.size": 10,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#6c757d",
    "axes.labelcolor": DARK,
    "xtick.color": DARK,
    "ytick.color": DARK,
    "svg.fonttype": "none",
})


def weekly_revenue():
    w = pd.read_csv(DATA / "ds_weekly.csv").sort_values("week_no")
    fig, ax = plt.subplots(figsize=(8, 3.4))
    ax.axvspan(1, 18, color=GREY, alpha=0.18, lw=0)
    ax.axvspan(19, 48, color=ACCENT, alpha=0.12, lw=0)
    ax.axvspan(71, 100, color="#f4a261", alpha=0.18, lw=0)
    ax.plot(w.week_no, w.revenue / 1000, color=DARK, lw=1.6)
    top = (w.revenue / 1000).max() * 1.08
    for x, label in [(9.5, "Panel ramp-up\nW1–18"), (33.5, "Y1\nW19–48"), (85.5, "Y2\nW71–100")]:
        ax.text(x, top, label, ha="center", va="top", fontsize=9, color=DARK)
    ax.set_ylim(0, top * 1.05)
    ax.set_xlim(1, 102)
    ax.set_xlabel("Week (relative; the data has no calendar dates)")
    ax.set_ylabel("Merchandise revenue ($K / week)")
    fig.tight_layout()
    fig.savefig(OUT / "weekly_revenue.svg")
    plt.close(fig)


def direction_drivers():
    hh = pd.read_csv(DATA / "ds_hh.csv")
    g = hh.groupby("migration_direction")[["revenue_y1", "revenue_y2", "trips_y1", "trips_y2"]].sum()
    n = hh.migration_direction.value_counts()
    trips = g.trips_y2 / g.trips_y1 - 1
    basket = (g.revenue_y2 / g.trips_y2) / (g.revenue_y1 / g.trips_y1) - 1
    order = ["UP", "SAME", "DOWN"]
    labels = [f"{d}\n({n[d]:,} households)" for d in order]

    fig, ax = plt.subplots(figsize=(8, 3.2))
    y = range(len(order))
    h = 0.36
    b1 = ax.barh([i - h / 2 for i in y], [trips[d] * 100 for d in order], h, color=ACCENT, label="Trips per household")
    b2 = ax.barh([i + h / 2 for i in y], [basket[d] * 100 for d in order], h, color=GREY, label="Basket value")
    for bars in (b1, b2):
        for b in bars:
            v = b.get_width()
            ax.text(v + (2 if v >= 0 else -2), b.get_y() + b.get_height() / 2, f"{v:+.0f}%",
                    va="center", ha="left" if v >= 0 else "right", fontsize=9, color=DARK)
    ax.axvline(0, color="#6c757d", lw=0.8)
    ax.set_yticks(list(y), labels)
    ax.invert_yaxis()
    ax.set_xlim(-70, 105)
    ax.set_xlabel("Change from Y1 to Y2 (%)")
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(OUT / "direction_drivers.svg")
    plt.close(fig)


def early_warning():
    s = pd.read_csv(DATA / "ds_ew_summary.csv")
    s = s[s.tier_y1 != "G1 <$10"].sort_values("tier_sort")  # G1 cannot move down
    tiers = list(dict.fromkeys(s.tier_y1))
    names = ["All eligible" if t == "All eligible" else f"Y1 {t}" for t in tiers]
    flagged = [s[(s.tier_y1 == t) & (s.ew_group == "Flagged")].pct_moved_down.iloc[0] * 100 for t in tiers]
    nflag = [s[(s.tier_y1 == t) & (s.ew_group == "Not flagged")].pct_moved_down.iloc[0] * 100 for t in tiers]

    fig, ax = plt.subplots(figsize=(8, 3.4))
    y = range(len(tiers))
    h = 0.36
    b1 = ax.barh([i - h / 2 for i in y], flagged, h, color=DOWN, label="Flagged (early-warning)")
    b2 = ax.barh([i + h / 2 for i in y], nflag, h, color=GREY, label="Not flagged")
    for bars in (b1, b2):
        for b in bars:
            ax.text(b.get_width() + 1, b.get_y() + b.get_height() / 2, f"{b.get_width():.0f}%",
                    va="center", fontsize=9, color=DARK)
    ax.set_yticks(list(y), names)
    ax.invert_yaxis()
    ax.set_xlim(0, 80)
    ax.set_xlabel("Households that moved DOWN a spending tier in Y2 (%)")
    ax.legend(frameon=False, loc="lower right")
    fig.tight_layout()
    fig.savefig(OUT / "early_warning.svg")
    plt.close(fig)


if __name__ == "__main__":
    weekly_revenue()
    direction_drivers()
    early_warning()
