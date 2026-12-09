"""Card thumbnails (16:9) for project pages that have no chart of their own.

Each one redraws the illustrative framework already shown on that page.
None of them shows real or confidential data.

Run:  /opt/anaconda3/bin/python projects/_thumbnails.py
"""
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).parent
ACCENT = "#2780e3"
TINT = "#eaf3fd"
DARK = "#212529"
MUTED = "#6c757d"
LINE = "#ced4da"

plt.rcParams.update({"font.family": "sans-serif", "svg.fonttype": "none"})


def canvas():
    fig = plt.figure(figsize=(8, 4.5))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, 16)
    ax.set_ylim(0, 9)
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, title, sub=None, accent=False, fs=12):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.25",
                                fc=ACCENT if accent else TINT, ec=ACCENT if accent else LINE, lw=1.2))
    col = "white" if accent else DARK
    ty = y + h / 2 + (0.28 if sub else 0)
    ax.text(x + w / 2, ty, title, ha="center", va="center", fontsize=fs, fontweight="bold", color=col, wrap=True)
    if sub:
        ax.text(x + w / 2, y + h / 2 - 0.42, sub, ha="center", va="center", fontsize=9,
                color="white" if accent else MUTED)


def arrow(ax, x1, y1, x2, y2):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle="-|>", mutation_scale=14, color=MUTED, lw=1.3))


def heading(ax, text):
    ax.text(0.7, 8.2, text, fontsize=15, fontweight="bold", color=DARK, va="center")


def footer(ax, text="Illustrative framework · no confidential data"):
    ax.text(15.3, 0.45, text, fontsize=8.5, color=MUTED, ha="right", va="center", style="italic")


def save(fig, slug):
    fig.savefig(ROOT / slug / "thumb.svg")
    plt.close(fig)


def chain(ax, labels, y=4.3, h=1.9, accent_idx=None):
    n = len(labels)
    gap = 0.45
    w = (14.6 - gap * (n - 1)) / n
    for i, (t, s) in enumerate(labels):
        x = 0.7 + i * (w + gap)
        box(ax, x, y, w, h, t, s, accent=(i == accent_idx), fs=11 if n > 4 else 12)
        if i < n - 1:
            arrow(ax, x + w + 0.03, y + h / 2, x + w + gap - 0.03, y + h / 2)


# LINE OA: lifecycle stages a pricing option is judged against
fig, ax = canvas()
heading(ax, "Judging pricing across the customer lifecycle")
chain(ax, [("Adoption", "who is joining?"), ("Activation", "early value"),
           ("Paid conversion", "worth paying?"), ("Expansion", "growth over time")], y=4.6)
for i, (t, c) in enumerate([("A · Simple price change", 0), ("B · Segment-targeted offer", 1), ("C · Packaging redesign", 2)]):
    box(ax, 0.7 + i * 4.95, 1.4, 4.7, 1.3, t, None, fs=10.5)
ax.text(0.7, 3.25, "Pricing scenarios compared on conversion, revenue and complexity", fontsize=10, color=MUTED)
footer(ax)
save(fig, "line-oa-lifecycle-pricing")

# Custom ad pricing: three-stage framework
fig, ax = canvas()
heading(ax, "Structured pricing for customized ad packages")
chain(ax, [("Customer value", "needs & priorities"), ("Scenario evaluation", "options & trade-offs"),
           ("Recommendation", "best fit to objectives")], y=4.0, h=2.3, accent_idx=2)
ax.text(8, 2.2, "Quote turnaround: weeks  →  minutes", ha="center", fontsize=15, fontweight="bold", color=DARK)
footer(ax)
save(fig, "line-custom-ad-pricing")

# Promotion diagnostic: four hypotheses
fig, ax = canvas()
heading(ax, "Promotion diagnostic: four hypotheses to test")
items = [("Audience fit", "adoption by segment"), ("Offer design", "response by offer type"),
         ("Timing", "results by period"), ("Channel execution", "results by sales channel")]
for i, (t, s) in enumerate(items):
    r, c = divmod(i, 2)
    box(ax, 0.7 + c * 7.4, 4.3 - r * 2.55, 7.0, 2.2, t, s)
footer(ax)
save(fig, "line-promo-package-redesign")

# Ad targeting: A/B test design
fig, ax = canvas()
heading(ax, "Validating an ML targeting model with an A/B test")
box(ax, 0.7, 3.4, 3.0, 2.0, "Pilot audience", "eligible users")
box(ax, 4.5, 3.4, 2.6, 2.0, "Random", "assignment")
box(ax, 7.9, 5.0, 3.6, 1.7, "Control", "existing targeting")
box(ax, 7.9, 2.1, 3.6, 1.7, "Treatment", "model-based segments", accent=True)
box(ax, 12.3, 3.4, 3.0, 2.0, "Compare", "→ scale-up decision")
arrow(ax, 3.75, 4.4, 4.45, 4.4)
arrow(ax, 7.15, 4.7, 7.85, 5.8)
arrow(ax, 7.15, 4.1, 7.85, 3.0)
arrow(ax, 11.55, 5.8, 12.25, 4.7)
arrow(ax, 11.55, 3.0, 12.25, 4.1)
footer(ax)
save(fig, "line-ad-targeting-experiment")

# KPI reporting: before / after
fig, ax = canvas()
heading(ax, "From manual weekly reports to a live KPI view")
ax.text(0.7, 7.1, "Before", fontsize=11, fontweight="bold", color=MUTED)
chain_y = 5.2
for i, t in enumerate(["Extract by hand", "Reformat in Excel", "Static report, weekly"]):
    box(ax, 0.7 + i * 5.0, chain_y, 4.5, 1.5, t, None, fs=11)
    if i < 2:
        arrow(ax, 5.25 + i * 5.0, chain_y + 0.75, 5.65 + i * 5.0, chain_y + 0.75)
ax.text(0.7, 4.2, "After", fontsize=11, fontweight="bold", color=ACCENT)
for i, t in enumerate(["Automated SQL pipelines", "KPI logic defined once", "Live Tableau dashboard"]):
    box(ax, 0.7 + i * 5.0, 2.3, 4.5, 1.5, t, None, accent=(i == 2), fs=11)
    if i < 2:
        arrow(ax, 5.25 + i * 5.0, 3.05, 5.65 + i * 5.0, 3.05)
footer(ax, "Illustrative · ~20 team-hours saved a month")
save(fig, "line-kpi-reporting-automation")

# Fan CRM: modeling pipeline
fig, ax = canvas()
heading(ax, "From fan data to CRM prioritization")
chain(ax, [("Data prep", "snapshot-aligned"), ("Time split", "rolling origin"), ("XGBoost", "vs baselines"),
           ("SHAP", "why each score"), ("CRM", "who to contact")], y=3.6, h=2.2, accent_idx=2)
footer(ax, "Illustrative pipeline · no client data")
save(fig, "ucsd-fan-crm-analytics")
