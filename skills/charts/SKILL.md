---
name: charts
description: Rules for drawing a chart from frac.fyi data and checking it before answering - which tool draws it, stacked charts, axes and units, and the read-back check. Use whenever an answer includes a chart, plot or graph (production over time, stacked bands, crossplots, rankings), and when the user says a chart looks wrong.
---

# Charts

## Pick the tool

1. A tool that draws its own chart comes first: `run_dca` (decline curve), `get_formation_type_curve` (type curve card), `get_production_by_vintage` (stacked vintage chart), the map tools. In frac.bot the server draws these; never draw them again.
2. Data still in the database: `plot_sql`. The query runs on the server and the rows go straight to the chart, so no number passes through you.
3. A few numbers you already have (under about 30): `render_echart`.

Never type a long series of numbers into a chart by hand. If a chart needs more than about 30 values, use `plot_sql`.

## Build it right

- One row per x value per series. Monthly data: GROUP BY the month (and the series column) in the SQL.
- Time axis: x is the month as 'YYYY-MM'. Months on production or other numbers: a value axis.
- Stacked chart (bands that add up to a total): give every series the same `stack` name, put the band in `group_column` with `plot_sql`, and use a linear axis. Every band needs a value in every month; use 0 before a band starts, never leave it out. frac.bot fills missing months with 0, but say in the answer that a band is zero before it starts.
- Name every y axis with its unit: "e3m3/d", "m3/d", "boe/d", "t", "m". Put two units on two y axes, never on one.
- At most 8 series. Combine the smallest into "Other", or show the top ones and say how many are left out.
- Rates: per producing day for a well (volume / (hours / 24)); per calendar day for a group total (volume / days in the month). Say which.
- Title: what and where, no units ("CNRL Alderson Basal Quartz gas by vintage"). Subtitle: the basis (wells, years, filters).

## Check before answering

Every chart tool returns `chart_check`: for each series its points, first, last, max and min, and for a stack its largest and last total. Before writing the answer:

1. Each series has the number of points you expect (months in the range, wells in the group). A series with far fewer points is missing data or was cut.
2. The numbers you quote (peaks, latest values, totals) match `chart_check`. Quote them from there, not from memory.
3. For a stack, the total you describe matches `max_total` and `last_total`.
4. Read any `warnings` and fix them: name the axis, combine groups, or say what is left out.

If a check fails, fix the query or arguments and draw again once. If it still fails, say what is wrong instead of presenting the chart as correct.

## When the user says a chart looks wrong

Find the cause in the data and the arguments (rows per x, missing months, stack names, axis type, units) by running a query, and fix it. Do not guess at how the chart was drawn, and do not explain a fault you have not checked.
