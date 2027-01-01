---
name: ui-ux-design
description: The frac.fyi page design. Use for every artifact, dashboard, report or HTML view that shows frac.fyi data. Covers editorial typography (Inter / SF Pro + tabular-nums), strict light/dark semantic tokens, KPI metric tiles, visible caveat callouts, and interactive HTML/SVG/Chart.js artifacts; static matplotlib plots follow the plot-style rule in `plot-theme`.
---

# UI/UX and Visual Design System

Always load and follow this skill alongside `plot-theme` whenever you create an artifact, dashboard, visual report, or chart of frac.fyi data.

## 1. Artifact Format: Interactive HTML First

- **When asked for an artifact, dashboard, or visual report:** Build a self-contained, interactive `.html` file in the workspace. When asked for a chart - or when the plot-style answer is engineering - build a single publication-style `matplotlib` PNG per the plot-style rule in `plot-theme` instead, and never emit both unasked.
- Load `Inter` from Google Fonts (`https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap`) with fallback `-apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", sans-serif`.
- Use SVG, Canvas, Chart.js, or Plotly for interactive charts with hover tooltips, responsive grids, and a built-in Light / Dark theme toggle.
- **When static PNG output is explicitly requested (or needed alongside an artifact):** Never rely on bare `DejaVu Sans` defaults. Configure `matplotlib` to use `"Inter"`, `"SF Pro Display"`, or `"Helvetica Neue"` on macOS, and strictly apply the semantic token palette below.

## 2. Semantic Color Tokens (Light & Dark)

Reuse these exact tokens across HTML artifacts and SVG diagrams—never invent one-off hex literals. Series colors in charts come from `charts`, not from this table:

| Token            | Light Mode  | Dark Mode   | Usage                                      |
| ---------------- | ----------- | ----------- | ------------------------------------------ |
| `bg-canvas`      | `#ffffff`   | `#0b0b0c`   | Page / figure background                   |
| `bg-surface`     | `#f8f8fa`   | `#141417`   | KPI cards, callout blocks, table headers   |
| `border-subtle`  | `#e5e5e5`   | `#2a2a2c`   | Card borders, grid lines, dividers         |
| `text-primary`   | `#1a1a1a`   | `#e8e8e8`   | Titles, primary values, axis labels        |
| `text-secondary` | `#52525b`   | `#a1a1aa`   | Subtitles, column headers, axis ticks      |
| `text-muted`     | `#71717a`   | `#71717a`   | Captions, units, secondary metadata        |
| `accent-blue`    | `#2563eb`   | `#3b82f6`   | Links, active indicators                   |
| `accent-emerald` | `#16a34a`   | `#22c55e`   | Positive delta                             |
| `accent-amber`   | `#d97706`   | `#f59e0b`   | Warning callouts, reporting-lag banners    |
| `accent-red`     | `#dc2626`   | `#ef4444`   | Negative delta, errors                     |

## 3. Typography & Hierarchy

- **Font weights:** `400` for body prose and table cells, `500` for section labels and column headers, `600` for headline KPI numbers and panel titles.
- **Numeric alignment:** Always set `font-variant-numeric: tabular-nums` on KPI metrics, tables, axes, and deltas, and right-align numeric table columns.
- **Scale:**
  - Document title: `20px–24px`, weight `600`, tracking `-0.02em`
  - KPI headline metric: `24px–28px`, weight `600`, tracking `-0.025em`, `tabular-nums`
  - Section / panel header: `13px–14px`, weight `600`, tracking `-0.01em`
  - Body / table cells: `13px`, weight `400`, line-height `1.5`
  - Uppercase micro-labels: `11px`, weight `600`, uppercase, tracking `0.04em`, `text-secondary`

## 4. Layout & Data Presentation

- **Executive structure:** Start with a clean header (title, effective date range, data source badge), followed by a single row of 3–5 compact KPI `Metric` tiles, a prominent hero chart or 2-column grid, and a structured summary table.
- **Caveats & reporting lag:** Never bury critical data caveats (such as Petrinex reporting lag, partial production months, or undisclosed frac fluids) in tiny grey footnotes. Render them in a visible `Callout` banner (`bg-surface` with a `3px` `accent-amber` left border) directly beside or above the affected data.
- **No clutter:** Avoid double borders, heavy drop shadows, rotated tick labels, or 4-panel cramped mini-charts when 1 hero chart + KPI row tells the story more clearly.
