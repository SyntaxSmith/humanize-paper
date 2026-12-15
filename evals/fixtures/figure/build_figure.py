"""Rebuild the synthetic figure and its existing caption for the figure case."""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

root = Path(__file__).resolve().parent
fig, axes = plt.subplots(1, 2, figsize=(8, 3.4), layout="constrained")
for ax, title, values, errors, ylabel in (
    (axes[0], "a  Latency", [10, 12], [1, 1.5], "Latency (ms)"),
    (axes[1], "b  Accuracy", [72, 76], [2, 3], "Accuracy (%)"),
):
    ax.errorbar([0, 1], values, yerr=errors, fmt="o", capsize=5, color="#245788")
    ax.set_xticks([0, 1], ["Baseline", "Adapter"])
    ax.set_xlim(-0.4, 1.4)
    ax.set_ylabel(ylabel)
    ax.set_title(title, loc="left")
    for x, value in enumerate(values):
        ax.annotate(str(value), (x, value), xytext=(9, 0), textcoords="offset points")
fig.suptitle("Fig. 4")
fig.savefig(root / "figure.png", dpi=150)
plt.close(fig)

caption = (
    "Fig. 4. (a) Accuracy for Baseline and Adapter. (b) Latency for the same models. "
    "Points show means over five independent training runs; error bars show 95% confidence intervals.\n"
)
(root / "caption.txt").write_text(caption, encoding="utf-8")
