---
name: report-artifact
description: The single house template for every HTML report or dashboard artifact built from frac.fyi data (market pulse, well report, pad report, decline curve, type curve, licence transfers). Use whenever you build an interactive .html artifact from frac.fyi data so all reports share one layout, one chart style, and light/dark themes.
---

# Report artifact

Every HTML artifact starts from `template.html` in this folder. Copy it, replace the `DATA` object and the section markup, and keep everything else (tokens, layout, chart helper) unchanged so reports look alike.

Load `plot-theme` and `ui-ux-design` first, as for any chart.

## Layout (in this order)
1. **Header:** report title, subject (licence, pad, formation, window), data date.
2. **KPI tiles:** 3 to 6 headline numbers, each with a label, a value with units, and a delta or note.
3. **Charts:** one `<section class="chart">` per topic, each with a title and a one-line takeaway above the chart.
4. **Table:** the data behind the charts, compact, numbers right-aligned.
5. **Takeaways:** 3 to 5 bullets.
6. **Caveats:** a visible `.callout` (data lags, partial months, current licensee, working-interest vs 100%).

## Charts
Use only the helper in the template: `FracChart.line`, `FracChart.bar`, `FracChart.hbar` (ranked lists such as top operators). They draw inline SVG, follow the light/dark tokens, show a hover tooltip, and need no network. Rules:
- Label axes with units; one metric per chart; at most 5 series.
- Series colours come from `--s1` to `--s5` only. Never hard-code colours in a chart.
- Rankings use `hbar`, time series use `line`, period comparisons use `bar`.
- Decline and type curves: `line` with P10/P50/P90 as three series (`--s1` P50, dashed P10 and P90 by passing `dash: true`).

## Themes
The template follows `prefers-color-scheme` and honours `data-theme="light|dark"` on `<html>`. Do not add a theme toggle.

## After building
Save as `<subject>-<report>.html` in the workspace, and state the path in your reply. In frac.bot, add the export follow-ups (the web UI adds PDF / PPTX / XLSX buttons itself when it sees a report, so do not write those into `<followups>`).

## One deliverable, no leftovers
- Produce exactly ONE `.html` file per report. Light and dark are handled inside that file, so never write a separate dark copy (`*_dark.html`, `dark.html`).
- Build drafts, partial pages, data dumps and verification screenshots in a scratch folder (`.scratch/` in the workspace, or the system temp directory), never next to the deliverable, and delete the scratch folder before you reply.
- Only files the user should open or download may remain in the workspace root: the report, and any export they asked for (PDF, PPTX, XLSX).
