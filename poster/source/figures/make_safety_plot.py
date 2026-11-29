"""Generate the safety-margin figure as a vector PDF for the poster.

The figure is analytic: it shows the assumed error band, the hazard
threshold, the nominal and guarded alarm cutoffs, and the counterexample.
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
    "font.size": 20,
    "axes.labelsize": 22,
    "axes.titlesize": 22,
})

BOUND = 0.05
HAZARD = 0.70
GUARDED = HAZARD - BOUND

x = np.linspace(0.54, 0.83, 200)
fig, ax = plt.subplots(figsize=(10.5, 7.6))

ax.fill_between(x, x - BOUND, x + BOUND, color="#cfe3f1", label="Assumed error bound")
ax.add_patch(Polygon([(GUARDED, HAZARD), (HAZARD, HAZARD), (HAZARD, HAZARD + BOUND)],
                     closed=True, facecolor="#d9776a", edgecolor="none",
                     label="Unsafe nominal permits"))
ax.plot(x, x, color="#1f4e79", lw=2.2, label="Perfect prediction")
ax.axhline(HAZARD, color="#b22222", lw=2.4, label="Hazard threshold")
ax.axvline(HAZARD, color="#222222", lw=2.2, ls=":", label="Nominal cutoff")
ax.axvline(GUARDED, color="#00703c", lw=2.4, ls="--", label="Guarded cutoff")

ax.plot([0.68], [0.72], "o", color="#8b1a1a", ms=10)
ax.annotate("Counterexample\n(0.68, 0.72)", xy=(0.68, 0.72), xytext=(0.735, 0.775),
            arrowprops=dict(arrowstyle="-", color="#8b1a1a", lw=1.6), color="#8b1a1a",
            fontsize=20, ha="left")

ax.set_xlim(0.54, 0.83)
ax.set_ylim(0.53, 0.87)
ax.set_xticks(np.arange(0.55, 0.81, 0.05))
ax.set_yticks(np.arange(0.55, 0.86, 0.05))
ax.set_xlabel(r"Predicted normalized temperature $\hat{u}$")
ax.set_ylabel(r"True normalized temperature $u$")
ax.set_title("Permitting operation with a bounded prediction error", fontweight="bold")
ax.legend(loc="upper left", fontsize=17, frameon=True, framealpha=0.95)
for spine in ("top", "right"):
    ax.spines[spine].set_visible(False)

fig.tight_layout()
fig.savefig("safety-margin-plot.pdf")
