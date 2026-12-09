"""Per-class F1, baseline vs tuned XGBoost (values from the PA5 classification reports).

Run:  /opt/anaconda3/bin/python projects/ucsd-sagemaker-ml-pipeline/_charts.py
"""
from pathlib import Path

import matplotlib.pyplot as plt

OUT = Path(__file__).parent
ACCENT = "#2780e3"
DARK = "#343a40"
GREY = "#adb5bd"

plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 10,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#6c757d", "axes.labelcolor": DARK,
    "xtick.color": DARK, "ytick.color": DARK, "svg.fonttype": "none",
})

classes = ["Low income\n(64% of people)", "Medium income\n(28%)", "High income\n(8%)"]
baseline = [0.78, 0.00, 0.00]   # max_depth = 1
tuned = [0.84, 0.56, 0.26]      # best tuning job, max_depth = 8

fig, ax = plt.subplots(figsize=(8, 3.4))
x = range(len(classes))
w = 0.36
b1 = ax.bar([i - w / 2 for i in x], baseline, w, color=GREY, label="Baseline (depth 1) · accuracy 0.64")
b2 = ax.bar([i + w / 2 for i in x], tuned, w, color=ACCENT, label="Tuned (depth 8) · accuracy 0.73")
for bars in (b1, b2):
    for b in bars:
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.02, f"{b.get_height():.2f}",
                ha="center", fontsize=9, color=DARK)
ax.set_xticks(list(x), classes)
ax.set_ylim(0, 1)
ax.set_ylabel("F1 score on test set")
ax.legend(frameon=False, loc="upper right")
fig.tight_layout()
fig.savefig(OUT / "f1_by_class.svg")
