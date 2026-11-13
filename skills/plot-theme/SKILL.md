---
name: plot-theme
description: Use whenever you create a chart, plot, graph, or data visualization (matplotlib, plotly, d3, Recharts, HTML/SVG artifacts, PNG output). Plots must support both a light (white) and a dark (black) theme; default to light unless the user asks for dark.
---

# Plot Theme: Light and Dark

Every plot supports both a white and a black theme.

## Defaults

- Default to the **light** theme: white background, near-black text and axes.
- Use the **dark** theme only when the user asks for it, or when the plot will be embedded in a dark page.
- Never rely on a transparent background. Always paint an opaque background on exported PNGs.

## Palettes

| Token      | Light     | Dark      |
| ---------- | --------- | --------- |
| background | `#ffffff` | `#0b0b0c` |
| text/axes  | `#1a1a1a` | `#e8e8e8` |
| grid       | `#e5e5e5` | `#2a2a2c` |

Pick series colors that keep at least 3:1 contrast against both backgrounds (for example `#2563eb`, `#dc2626`, `#16a34a`, `#d97706`, `#7c3aed`). Do not use pure white or pure black for series.

## Image Output (matplotlib, plotly, PNG)

- Take a `theme` parameter (`"light"` or `"dark"`) in the plotting code; set `figure.facecolor`, `axes.facecolor`, `savefig.facecolor`, text, spine, and grid colors from the palette above.
- Save with `transparent=False`, at least `dpi=200`, and at least 1600 px wide so the image is crisp at full panel width.
- When the user has not specified a theme for exported PNGs, save both `name.png` (light) and `name-dark.png`.

## Plot-style rule (Python vs HTML)

Chart files come in exactly one of two styles. When the user has not chosen, ask the plot-style question before building a chart file (and only if they want a chart file at all):

- **Engineering (Python):** a publication-style `matplotlib` PNG: opaque background, `dpi=200`, at least 1600 px wide, palette above. Decline curves (`/dca`, `/typecurve`, EUR work) always use this style.
- **Dashboard (HTML):** a self-contained interactive `.html` artifact (see `report-artifact`).

One request, one deliverable: never emit the same analysis in several formats (HTML + PDF + PNG + CSV) unless the user asked for each one. A follow-up offer ("want this as a dashboard?") is one sentence, not a prebuilt file.
