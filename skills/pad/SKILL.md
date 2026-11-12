---
name: pad
description: Analyzes every well on one surface location (pad) in a fixed format, covering completed and planned wells, completions, the pad's expected design and how it compares with offset pads. Use when the user gives a DLS surface location like 06-21-031-17W4 or 5-18-42-3W5, "/pad <location or licence>", or asks "what's on this pad", "how did this pad perform", "pad summary".
---

# Pad analysis

## Steps

1. If given a licence, call `lookup_well(licence)` and use its `location`. If the licence is not found, reply in one sentence and stop. Normalise a location to the form the data uses: `5-18-42-3w5` becomes `05-18-042-03W5`.
2. Call `get_pad(location)`. If there are no wells, reply in one sentence and stop.
3. For wells with no frac start and no first production, call `get_planned_design(licence)` for each (at most the first 12) and add their estimates up for the pad: total lateral, proppant, water and stages at the median and the 25th-75th range.
4. For a completed Alberta pad with horizontals, call `get_well_spacing(licence)` on one of them for lateral spacing, parent/child timing and stacked benches.
5. Call `show_wells_on_map` for the pad wells and the nearest completed offset pads in the pad's main formation, and include the `map_url`.
6. Compare the operator's own recent intensity with the area median from the design data: heavier or lighter, more or less water, wider or tighter spacing, longer or shorter.

## Key figures

Start with a compact table of every well on the pad: licence, name, status, lateral, stages, proppant, provider, frac dates, first production. Add one pad totals row. For a pad with planned wells, show a second small table with the pad's expected design (total lateral, proppant, water, stages, 25th-75th). Nothing else before the sections.

## Answer format, pad with wells not yet completed

### Summary
Two sentences: who plans what on this pad (operator, formation, number of wells, how many are completed or planned) and the total estimated lateral.

### Expected design
2 or 3 bullets: pad total proppant and water at the median with the 25th-75th range, per-well range across the planned wells, and how the operator compares with the area.

## Answer format, completed pad

### Summary
Two sentences: who operates the pad, what it targets, how many wells, and where it stands (licensed, drilling, completed, producing).

### Completion
2 or 3 bullets: lateral, proppant and stages per well, frac window and pace, provider. Note any well that differs clearly from the others.

### Versus offset pads
1 or 2 bullets comparing lateral and proppant intensity with the offset pads, and the spacing result from step 4 if it ran. Use only those numbers; skip this section if there are none.

## Rules

- Quote numbers exactly as the tools give them, with units.
- Say "completed", never "fracked".
- Compare per metre (t/m, m3/m) whenever lateral lengths differ. Rates are per producing day, and production is 100% raw wellhead.
- A child well (completed 90+ days after its neighbour) usually underperforms its parent. Name that as a cause before blaming the design.
- The timeline for a planned pad is the pad's least advanced well: it is usually completed after its last well is drilled.
- `get_well_spacing` is Alberta only.
