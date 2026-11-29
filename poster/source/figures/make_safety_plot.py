"""Generate the safety-margin figure as a vector PDF for the poster.

The figure is analytic: it shows the assumed error band, the hazard
threshold, the nominal and guarded alarm cutoffs, and the counterexample.
Font sizes are chosen so that all text is at least 26 pt on the poster.
"""
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["TeX Gyre Termes", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 27,
    "axes.labelsize": 28,
    "xtick.labelsize": 26,
    "ytick.labelsize": 26,
    "legend.fontsize": 26,
})

BOUND = 0.05
HAZARD = 0.70
GUARDED = HAZARD - BOUND

x = np.linspace(0.54, 0.83, 200)
fig, ax = plt.subplots(figsize=(12, 10.2))

ax.fill_between(x, x - BOUND, x + BOUND, color="#cfe3f1", label="Assumed error bound")
ax.add_patch(Polygon([(GUARDED, HAZARD), (HAZARD, HAZARD), (HAZARD, HAZARD + BOUND)],
                     closed=True, facecolor="#d9776a", edgecolor="none",
                     label="Unsafe nominal permits"))
ax.plot(x, x, color="#1f4e79", lw=2.6, label="Perfect prediction")
ax.axhline(HAZARD, color="#b22222", lw=2.8, label="Hazard threshold")
ax.axvline(HAZARD, color="#222222", lw=2.6, ls=":", label="Nominal cutoff (0.70)")
ax.axvline(GUARDED, color="#00703c", lw=2.8, ls="--", label="Guarded cutoff (0.65)")

ax.plot([0.68], [0.72], "o", color="#8b1a1a", ms=13)
ax.annotate("Counterexample\n(0.68, 0.72)", xy=(0.68, 0.72), xytext=(0.725, 0.785),
            arrowprops=dict(arrowstyle="-", color="#8b1a1a", lw=2), color="#8b1a1a",
            ha="left")

ax.set_xlim(0.54, 0.83)
ax.set_ylim(0.53, 0.87)
ax.set_xticks(np.arange(0.55, 0.81, 0.05))
ax.set_yticks(np.arange(0.55, 0.86, 0.05))
ax.set_xlabel(r"Predicted temperature $\hat{u}$")
ax.set_ylabel(r"True temperature $u$")
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=False,
          handlelength=1.6, columnspacing=1.2)

fig.tight_layout()
fig.savefig("safety-margin-plot.pdf", bbox_inches="tight")
