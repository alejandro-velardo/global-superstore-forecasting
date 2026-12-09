"""Report style ("soft rounded"): colours, titles, rounded bars and LaTeX tables shared by notebooks 03 and 04.

Use:
    from superstore.viz.report_style import COLORS, apply_style, title, rounded_barh, save_table
    from superstore.viz.plots import save_fig     # figures: save_fig(fig, "name", fmt="png")
    apply_style()
"""

from __future__ import annotations

import matplotlib as mpl
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import FancyBboxPatch

from superstore.config import FIGURES_DIR

# One colour per role, always used with the same meaning in every figure
COLORS = {
    "main": "#6c8ebf",      # the model or variable we talk about
    "accent": "#f28482",    # the highlighted result (best model, losses, key variable)
    "base": "#d9d9e3",      # baseline / reference
    "ink": "#2b2d42",       # real data and text
    "muted": "#6c6f7f",     # secondary text, axes
    "light": "#e3e3ea",     # background series (e.g. training years)
}
# Light-to-dark ramp of the main colour, for ordered series such as years
RAMP = ["#c9d6ea", "#9fb6dc", "#6c8ebf", "#3d5f93"]
# Diverging colour map for correlations: coral (negative) - grey (0) - blue (positive)
DIVERGING = LinearSegmentedColormap.from_list("soft_div", ["#e5645f", "#f5c4c0", "#f4f4f6", "#b5c8e4", "#3d5f93"])

TABLES_DIR = FIGURES_DIR.parent / "tables"


def apply_style() -> None:
    """Set the matplotlib defaults of the report style."""
    mpl.rcdefaults()
    plt.rcParams.update({
        "font.family": "sans-serif",
        "font.sans-serif": ["Segoe UI", "Helvetica", "Arial", "DejaVu Sans"],
        "font.size": 10.5,
        "figure.dpi": 110, "savefig.dpi": 300, "savefig.bbox": "tight",
        "axes.axisbelow": True, "axes.grid": True, "axes.grid.axis": "y",
        "grid.color": "#eeeeee", "grid.linewidth": 1,
        "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
        "axes.edgecolor": "#cccccc",
        "axes.titlelocation": "left", "axes.titleweight": "bold", "axes.titlesize": 12.5,
        "axes.titlecolor": COLORS["ink"], "text.color": COLORS["ink"],
        "axes.labelcolor": COLORS["muted"], "xtick.color": COLORS["muted"], "ytick.color": COLORS["muted"],
        "xtick.major.size": 0, "ytick.major.size": 0,
        "legend.frameon": False, "legend.fontsize": 9.5,
        "lines.linewidth": 2.2, "lines.markersize": 5.5,
    })


def title(ax: plt.Axes, main: str, sub: str = "") -> None:
    """Bold title with the message of the figure and, below it, a grey subtitle saying what is shown."""
    ax.set_title(main, pad=24 if sub else 10)
    if sub:
        ax.text(0, 1.02, sub, transform=ax.transAxes, color="#7a7a7a", fontsize=9.5, va="bottom")


def rounded_barh(ax: plt.Axes, labels, values, colors, fmt: str = "{:.3f}", height: float = 0.62) -> None:
    """Horizontal bars with rounded ends and the value written at the end of each bar (first label on top)."""
    labels, values = list(labels)[::-1], np.asarray(values, dtype=float)[::-1]
    colors = list(colors)[::-1]
    xmax = values.max() * 1.15
    ax.set_xlim(0, xmax)
    ax.set_ylim(-0.6, len(values) - 0.4)
    fig_w, fig_h = ax.figure.get_size_inches()
    bbox = ax.get_position()
    # keep the corners round whatever the scale of the x axis
    aspect = (len(values) / (bbox.height * fig_h)) / (xmax / (bbox.width * fig_w))
    for y, (v, c) in enumerate(zip(values, colors)):
        ax.add_patch(FancyBboxPatch((0, y - height / 2), v, height, linewidth=0, facecolor=c,
                                    boxstyle=f"round,pad=0,rounding_size={min(0.012 * xmax, v / 2)}",   # tiny bars: smaller corners
                                    mutation_aspect=aspect))
        ax.text(v + 0.012 * xmax, y, fmt.format(v), va="center", fontsize=9.5, fontweight="bold",
                color=COLORS["ink"])
    ax.set_yticks(range(len(values)), labels)
    ax.grid(axis="y", visible=False)
    ax.grid(axis="x", visible=True)


def _cell(v, decimals: int) -> str:
    if isinstance(v, (int, np.integer)):
        return str(v)
    if isinstance(v, (float, np.floating)):
        if np.isnan(v):
            return "--"
        return f"{(0.0 if round(v, decimals) == 0 else v):,.{decimals}f}"     # no "-0.000"
    s = str(v).replace("&", r"\&").replace("%", r"\%").replace("_", r"\_")
    return s.replace("<", "$<$").replace(">", "$>$")


def save_table(df: pd.DataFrame, name: str, caption: str, label: str, decimals=2,
               best: dict | None = None, index: bool = True, note: str = "", align: str | None = None) -> None:
    """Write a booktabs LaTeX table to reports/tables/<name>.tex, ready to \\input in Overleaf.

    decimals: one number for all columns or a dict {column: decimals}.
    best: {column: "min" or "max"} -> that value is written in bold.
    align: LaTeX column alignment, e.g. "p{6cm}ll" for long text (default: first column left, the rest right).
    """
    t = df.reset_index() if index else df.copy()
    dec = {c: (decimals.get(c, 2) if isinstance(decimals, dict) else decimals) for c in t.columns}
    best = best or {}
    best_row = {c: (t[c].idxmin() if how == "min" else t[c].idxmax()) for c, how in best.items()}
    head = " & ".join(_cell(c, 0) for c in t.columns) + r" \\"
    body = []
    for i in t.index:
        cells = []
        for c in t.columns:
            s = _cell(t.at[i, c], dec[c])        # cell by cell keeps each column's type (years stay integers)
            cells.append(rf"\textbf{{{s}}}" if best_row.get(c) == i else s)
        body.append(" & ".join(cells) + r" \\")
    align = align or "l" + "r" * (len(t.columns) - 1)     # text left, numbers right
    lines = [r"\begin{table}[htbp]", r"\centering", r"\small", rf"\caption{{{caption}}}", rf"\label{{{label}}}",
             rf"\begin{{tabular}}{{{align}}}", r"\toprule", head, r"\midrule", *body, r"\bottomrule",
             r"\end{tabular}"]
    if note:
        lines.append(rf"\par\smallskip\parbox{{0.9\linewidth}}{{\footnotesize {note}}}")
    lines.append(r"\end{table}")
    TABLES_DIR.mkdir(parents=True, exist_ok=True)
    path = TABLES_DIR / f"{name}.tex"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Table saved: reports/tables/{path.name}")
