---
name: plot-theme
description: The frac.fyi plot style. Use whenever you draw a chart, plot or graph of frac.fyi data yourself (matplotlib, plotly, d3, Recharts, HTML/SVG artifacts, PNG output). Plots use a light (white) theme only.
---

# Plot Theme: light

Every plot uses the light theme. Do not produce dark variants.

## Palette

| Token      | Value     |
| ---------- | --------- |
| background | `#ffffff` |
| text/axes  | `#1a1a1a` |
| grid       | `#e5e5e5` |

Series colors, in this order: `#c4471d`, `#1f5fd1`, `#137a52`. These three stay apart for color-blind readers. Fluids have their own colors, and four or more series need more than color: see `charts`.

## Image output (matplotlib, plotly, PNG)

- Set `figure.facecolor`, `axes.facecolor`, `savefig.facecolor`, text, spine, and grid colors from the palette above.
- Never rely on a transparent background. Always paint an opaque white background and save with `transparent=False`.
- Save at least `dpi=200` and at least 1600 px wide so the image is readable when the viewer fits it to the panel width.
- Save a single file, for example `name.png`.

## Engineering style (default)

- Plot area closed on all four sides, ticks pointing in on every side, light grid behind the data. No grid on heat maps, and none along the bars of a bar chart.
- Quantity and unit on every axis, for example `Gas rate (e3m3/d)`. Metric oilfield units unless the user asks for others.
- Measured data as markers, fits and forecasts as lines, limits and benchmarks as dashed lines with a label.
- Rates of decline on a log axis. No shadows, gradients, 3D or decoration.
- A title that says what is plotted and for which well or group. Findings go in the answer.

## No overlapping labels (required, every plot)

No text may sit on plotted data, on other text, or off the figure edge. That covers titles, axis and tick labels, annotations, `fig.text`, KPI boxes and legends, over lines, markers, fills and bars. Do not rely on looking at the image. Check it in code before saving.

For matplotlib, use the tested checker in this skill folder, `check_overlap.py`. frac.bot's `run_python` already has it. Elsewhere, put this folder on `sys.path` first.

```python
from check_overlap import assert_no_overlaps, place_legend

place_legend(ax)          # use instead of ax.legend(...): first spot clear of data and text, else outside the axes
...
assert_no_overlaps(fig)   # raises listing every collision
fig.savefig(...)
```

When it raises, fix each listed collision and run it again until it passes. Common fixes:

- Add headroom with `set_ylim` so labels sit above the data.
- Move or shorten the annotation.
- Increase tick `pad` or reduce the number of ticks.
- Widen the margins with `subplots_adjust`.

Then open the saved image and look at it: crowded ticks, a legend far from its lines, empty space and unreadable text are not caught by the checker.

Never silence it by deleting the label. Shading that is meant to sit behind labels, such as an `axvspan` band, is exempt only when marked with `.set_gid("background")`.

For Plotly, HTML or SVG, there is no checker, so after rendering, compare the bounding boxes of the text elements against the data marks and each other (in the browser via `getBBox()`, or in Plotly by inspecting the rendered image), and move anything that collides.

## HTML / SVG / web artifacts

- Define colors as CSS variables on `:root` using the light palette. Charts read their colors from the variables, never hard-coded hex values.

## Other design skills

When canvas-design, brand-guidelines, or web-artifacts-builder is also in play, apply this rule to the plots they produce. A brand palette supplies the series colors; the background stays white.
