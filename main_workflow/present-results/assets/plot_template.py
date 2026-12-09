"""Plotting defaults; copy into the generated plotting script."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": [
        "Liberation Sans", "Arimo", "Nimbus Sans",
        "TeX Gyre Heros", "DejaVu Sans",
    ],
    "font.size": 7,
    "axes.labelsize": 7,
    "xtick.labelsize": 6,
    "ytick.labelsize": 6,
    "legend.fontsize": 7,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": False,
})

color_scheme = ["#f4f1de", "#e07a5f", "#3d405b", "#81b29a", "#f2cc8f"]
