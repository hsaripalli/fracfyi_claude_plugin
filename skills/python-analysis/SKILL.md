---
name: python-analysis
description: How to analyse frac.fyi data with a Python script - load saved tool results, check them, fit declines across many wells, draw charts and save files. Use when a question needs a calculation, a fit, a statistic, a custom chart or a file that no frac.fyi tool returns directly, or when the user asks for Python on frac.fyi data.
---

# Python analysis

Use a frac.fyi tool when one already gives the answer (`run_dca` for one well, `get_formation_type_curve` for a type curve). Write Python for the rest: many wells at once, custom fits, statistics, joined data, files.

## Steps

1. Get the data with frac.fyi tools first. Ask for exactly the wells and months you need.
2. Load the saved result in the script. Never type a series of numbers into the code.
3. Print the shape, columns, date range and count of missing values before you calculate anything. Look at the real field names, do not guess them.
4. Calculate, then print the numbers you will quote. Quote only printed numbers.
5. Save charts and files to the output folder and name them in the answer.

If a script fails, read the last line of the error, fix that cause and run it again. After three failures, stop and say what does not work.

## Data rules

- Production is raw wellhead volume, 100% of each well.
- A well rate is volume per producing day: `volume / (hours / 24)`. Skip months with no hours.
- A group total is volume per calendar day.
- The first month is usually partial, and the latest month may not be fully reported. Leave both out of a fit and say so.
- An empty string or a null is missing, not zero. Use `pd.to_numeric(column, errors="coerce")`.

## Decline fits

- Arps: `q(t) = qi / (1 + b * Di * t) ** (1 / b)`, exponential when `b` is close to 0. Fit from the peak month onward, on months since the peak.
- Bounds for shale and tight wells: `qi` from 0.5 to 2 times the peak, `b` from 0 to 1.5, `Di` above 0. Fit the log of the rate so late months count too.
- Switch to exponential at a terminal decline (state it, 8% a year unless the user gives one) before you total an EUR. State the economic limit and the forecast length.
- Need at least 6 usable months. List the wells you left out and why.
- For many wells, print one row per well: licence, months used, qi, b, Di, EUR, and R squared.

## Charts

Follow `plot-theme` for style and colours and `charts` for axes and units. One idea per chart, one PNG.

- frac.bot's `run_python` already sets the engineering style (white background, closed axes, grid, 200 dpi). Do not restyle it. Elsewhere, set it from `plot-theme`.
- Place legends with `place_legend(ax)` from `check_overlap`.
- Draw every decline with `decline_plot` or `plot_run_dca` from `decline_plot`: rate over cumulative production. The code and its arguments are in the `dca` skill, `scripts/decline_plot.py`.
- Look at the saved image and fix what is hard to read. Save the fix under the same file name.
