---
name: charts
description: Rules for drawing a chart from frac.fyi data and checking it before answering - which kind of chart fits the question, which tool draws it, colors, stacked charts, axes and units, and the read-back check. Use whenever an answer includes a chart, plot or graph (production over time, stacked bands, crossplots, rankings), and when the user says a chart looks wrong.
---

# Charts

## Pick the kind

Decide what the reader has to do with the numbers, then pick:

| The reader wants to | Draw |
| --- | --- |
| Know one or two values | No chart. Write the numbers. |
| See a change over time | Line. Bars when each period is a total, such as wells per year. |
| Rank wells, operators or formations | Horizontal bars in one color, largest first |
| Compare one well or company with its peers | The same chart with the subject in color and all peers in grey |
| See if two measures move together | Scatter, one point per well, with the number of wells in the subtitle |
| See the spread of a group | P10, P50 and P90, or a histogram. Never the average alone. |
| See the parts of a total | Ranked bars. Stacked only when the total matters too. |
| Look up exact values, or compare many measures | A table |

Do not draw a pie, a donut, a gauge, a 3D chart or a chart with one bar.

## Pick the tool

1. A tool that draws its own chart comes first: `run_dca` (decline curve), `get_formation_type_curve` (type curve card), `get_production_by_vintage` (stacked vintage chart), the map tools. In frac.bot the server draws these; never draw them again.
2. In frac.bot, data still in the database: `plot_sql`. The query runs on the server and the rows go straight to the chart, so no number passes through you.
3. In frac.bot, a few numbers you already have (under about 30): `render_echart`.
4. Elsewhere, in this order: the client's own chart tool, a Python script that loads the tool result (`python-analysis`, `plot-theme`), or an HTML page (`report-artifact`).

Never type a long series of numbers into a chart by hand. If a chart needs more than about 30 values, use `plot_sql` in frac.bot; elsewhere, get the rows with one tool call, grouped to what the chart shows, and load them in the code.

## Build it right

- One row per x value per series. Monthly data: GROUP BY the month (and the series column) in the SQL.
- Time axis: x is the month as 'YYYY-MM'. Months on production or other numbers: a value axis.
- Stacked chart (bands that add up to a total): give every series the same `stack` name, put the band in `group_column` with `plot_sql`, and use a linear axis. Every band needs a value in every month; use 0 before a band starts, never leave it out. frac.bot fills missing months with 0, but say in the answer that a band is zero before it starts.
- Name every y axis with its unit: "e3m3/d", "m3/d", "boe/d", "t", "m". Never put two units on one axis.
- Different units get one chart each, one above the other. Use two y axes only for the fluids of one well or one group. Never use them to suggest that two measures move together, because the scales decide how that looks.
- Bars start at zero. A line may start higher, and then the answer says so when the change looks larger than it is.
- At most 8 series. Combine the smallest into "Other", or show the top ones and say how many are left out.
- Rates: per producing day for a well (volume / (hours / 24)); per calendar day for a group total (volume / days in the month). Say which.
- Title: what and where, no units ("CNRL Alderson Basal Quartz gas by vintage"). Subtitle: the basis (wells, years, filters).

## Color

The app and the frac.bot files set the colors. Set them yourself only when you write the drawing code, for example in matplotlib or an .html file.

- Fluids keep their color in every chart: oil green `#137a52`, gas orange `#c4471d`, water blue `#1f5fd1`, condensate amber `#9a6b00`.
- Other series, in this order: orange `#c4471d`, blue `#1f5fd1`, green `#137a52`. About 1 in 12 men has trouble telling red from green, and these three still look different to them. No fourth color does.
- With four or more series, do not rely on color. Use the best of these: the subject in color and the others grey, one small chart per series on the same scale, a table, or a name written next to each line.
- A well, company or formation keeps its color in every chart of the answer, also when a filter leaves others out.
- Bars of one measure are all one color. Do not make longer bars darker.
- Low to high on a map or grid: light to dark in one color. Above and below a middle value: orange and blue with light grey between. Never a rainbow.
- Dashed means a forecast, a limit or a benchmark. Red means that something is wrong, never a series.

## Check before answering

In frac.bot every chart tool returns `chart_check`: for each series its points, first, last, max and min, and for a stack its largest and last total. Elsewhere, work out the same figures from the rows you plotted. Before writing the answer:

1. Each series has the number of points you expect (months in the range, wells in the group). A series with far fewer points is missing data or was cut.
2. The numbers you quote (peaks, latest values, totals) match `chart_check`. Quote them from there, not from memory.
3. For a stack, the total you describe matches `max_total` and `last_total`.
4. Read any `warnings` and fix them: name the axis, combine groups, or say what is left out.

If a check fails, fix the query or arguments and draw again once. If it still fails, say what is wrong instead of presenting the chart as correct.

## When the user says a chart looks wrong

Find the cause in the data and the arguments (rows per x, missing months, stack names, axis type, units) by running a query, and fix it. Do not guess at how the chart was drawn, and do not explain a fault you have not checked.
