"""Decline plot in engineering style: rate on a log axis over cumulative production, sharing the time axis.

    from decline_plot import decline_plot, plot_run_dca
    plot_run_dca(result, "/workspace/out/0514937-dca.png")   # a run_dca result with series=true
"""

from datetime import date

import matplotlib.pyplot as plt
import numpy as np
from check_overlap import place_legend
from matplotlib.ticker import FuncFormatter

ACTUAL, FIT, LIMIT, INK, GRID = "#1a1a1a", "#dc2626", "#d97706", "#1a1a1a", "#e5e5e5"


def decline_plot(path, title, actual, curve, cumulative, cumulative_curve, *, eur, rate_label, cumulative_label,
                 economic_limit=None, parameters=(), band=None):
    """Draw and save one decline plot.

    actual, curve, cumulative, cumulative_curve: (times, values) pairs. Times are dates or months, the same in all.
    band: (times, low, high) for the P90 to P10 range. parameters: lines of text for the box, e.g. "b = 0.92".
    """
    fig, (top, bottom) = plt.subplots(2, 1, sharex=True, figsize=(10, 8), height_ratios=[3, 2])

    if band:
        top.fill_between(*band, color=FIT, alpha=0.15, linewidth=0, label="P90 to P10")
    top.plot(*actual, "o", color=ACTUAL, markersize=4, label="Actual")
    top.plot(*curve, color=FIT, label="Fit and forecast")
    rates = np.concatenate([np.asarray(values, dtype=float) for values in (actual[1], curve[1])])
    rates = rates[rates > 0]
    low = min(rates.min(), economic_limit or np.inf)
    if economic_limit:
        top.axhline(economic_limit, color=LIMIT, linestyle="--", label=f"Economic limit, {economic_limit:g}")
    top.set_yscale("log")
    top.set_ylim(low / 2, rates.max() * 2)
    top.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:g}"))
    top.grid(which="minor", axis="y", linewidth=0.4)
    top.set_ylabel(rate_label)
    top.set_title(title)
    if parameters:
        box = {"facecolor": "white", "edgecolor": GRID, "boxstyle": "square,pad=0.6"}
        top.text(0.985, 0.955, "\n".join(parameters), transform=top.transAxes, ha="right", va="top", bbox=box,
                 multialignment="left", fontsize=10, linespacing=1.5)
    place_legend(top)

    bottom.plot(*cumulative, "o", color=ACTUAL, markersize=4, label="Actual")
    bottom.plot(*cumulative_curve, color=FIT, label="Forecast")
    bottom.axhline(eur, color=INK, linestyle="--", linewidth=1.2, label=f"EUR, {eur:,.0f}")
    bottom.set_ylim(0, eur * 1.15)
    bottom.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:,.0f}"))
    bottom.set_ylabel(cumulative_label)
    place_legend(bottom)
    fig.align_ylabels()
    fig.savefig(path)
    return fig


def plot_run_dca(result, path, years=10):
    """Draw a frac.fyi run_dca result (called with series=true) without changing its numbers."""
    def month(row):
        return date.fromisoformat(f"{row['month']}-01")

    series, model, eur = result["series"], result["deterministic_model"], result["probabilistic_EUR"]
    history = series["history"]
    tested = [row for row in history if row["rate"]]
    forecast = series["forecast"][: years * 12]
    curve = [(month(row), row["rate"]) for row in series["fit"]] + [(month(row), row["p50"]) for row in forecast]
    produced = np.cumsum([row["volume"] or 0 for row in history])
    monthly = np.array([row["p50"] for row in forecast]) * series["days_per_month"] * result["current"]["uptime"]
    unit, months = result["unit"], [month(row) for row in forecast]
    return decline_plot(
        path,
        f"Decline curve, well {result['licence']}, {result['fluid']}",
        ([month(row) for row in tested], [row["rate"] for row in tested]),
        tuple(zip(*curve)),
        ([month(row) for row in history], produced),
        ([month(history[-1]), *months], np.concatenate([[produced[-1]], produced[-1] + np.cumsum(monthly)])),
        eur=eur["P50_EUR"],
        rate_label=f"{result['fluid'].capitalize()} rate ({result['rate_unit']})",
        cumulative_label=f"Cumulative {result['fluid']} ({unit})",
        economic_limit=model["economic_limit"],
        parameters=(
            f"qi = {model['initial_rate_qi']:,.1f} {result['rate_unit']}",
            f"Di = {model['initial_decline_effective_annual']:.0%} per year, effective",
            f"b = {model['b_factor']:.2f}, R² = {model['R2']:.2f}",
            f"EUR P90 / P50 / P10 = {eur['P90_EUR']:,.0f} / {eur['P50_EUR']:,.0f} / {eur['P10_EUR']:,.0f} {unit}",
        ),
        band=(months, [row["p90"] for row in forecast], [row["p10"] for row in forecast]),
    )
