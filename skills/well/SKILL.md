---
name: well
description: Builds a one-well report from frac.fyi (header, completion against offsets, frac provider, timeline, pad and nearest offsets) in a fixed format. Use when the user asks about a single well by licence, UWI or well name, e.g. "0514937", "/well 0514937", "tell me about 0514937", "well report for this UWI", "what is this well producing".
---

# Well report

Same question, same answer every time. Follow the steps, then write the answer in exactly the format below.

## Steps

1. Call `lookup_well(licence)` and `get_offset_wells(licence, limit=15)` together. For a UWI, call `lookup_well(uwi=...)` and use the licence it returns.
2. If `found` is false, call `suggest_entities(query=<licence without leading zeros, first 5 digits>)`, then reply with ONE short sentence plus up to 5 close well matches. Stop.
3. Call `get_planned_design(licence)` for the offset design percentiles and the operator's own norms. If it errors, continue without it.
4. Decide the case. Planned = no frac (`has_frac` is 0) and no production rows.
5. Compute, do not guess: intensity = proppant_tonnes / lateral_m (t/m), water_m3 / lateral_m (m3/m), stage spacing = lateral_m / stages (m). For each, say where it sits among the offsets (below the 25th percentile, within 25th-75th, above the 75th), quoting the percentile values.
6. If the well has coordinates and offsets, call `show_well_on_map` and include the `map_url`.

## Key figures

Start with these compact tables in this order, nothing else before the sections.

1. Header, two columns: licence, UWI, well name, current licensee, formation, field, status, surface location, bottom hole (the UWI's location, which can differ from the surface location), spud, rig release, MD/TVD, lateral, frac provider and dates, production months, cumulative gas, liquids, water and BOE. Leave out fields the data lacks. Never report the UWI location as a conflicting surface location.
2. Completion vs offsets, from `get_planned_design`: one row each for lateral (m), stages, stage spacing (m), proppant (t), proppant per metre (t/m), water (m3), water per metre (m3/m) and TVD, with columns 10th, 25th, median, 75th, 90th, the operator's median over its recent wells in the formation, and this well. Put the offset count, radius and years above it, for example "39 offsets within 25 km, completed in the last 3 years".
3. Frac provider (from `get_planned_design`): this well's provider and dates, then the operator's last-2-years provider shares and the area offsets' provider shares, each as a percentage with well counts.
4. Timeline (from `get_planned_design` timing): licensed, spud, rig release and frac dates, then a phase table (licence to spud, spud to rig release, rig release to frac) with days for this well against P25, median and P75 of recent operator wells.
5. Pad and nearest offsets (from `get_planned_design` and `get_offset_wells`): the licences on this pad, then up to 8 nearest completed offsets with licence, operator, km, lateral (m), proppant per metre (t/m), provider and completion date.

Skip a table the tools returned no data for, and say nothing about it.

## Answer format, completed or producing well

Write exactly these three sections after the tables:

### Summary
Two sentences: what this well is and where it stands today.

### Versus offsets
2 or 3 bullets comparing lateral, proppant intensity and production with the offsets. Use only the numbers from the tools.

### Worth checking
1 or 2 bullets: anything unusual, or the next analysis to run (for example a decline curve with the `dca` skill, or `well-spacing` for parent/child effects).

## Answer format, licensed but not completed

### Summary
Two sentences: what is planned (operator, formation, estimated lateral) and where it sits on its pad.

### Expected design
2 or 3 bullets: this well's proppant and water from the estimate, with the 25th-75th range, and how the operator's own intensity compares with the area. Say heavier or lighter, longer or shorter, more or less water, wider or tighter stage spacing, from the numbers.

## Rules

- Rates: a monthly volume is not a daily rate. Latest-month BOE/d = that month's BOE divided by its producing days (hours / 24). Never write a monthly total as BOE/d.
- The Summary may only use numbers that appear in the tables above it. Do not add a figure (a well count, a rate, a code) that no table shows.
- UWI location: a UWI's section (for example 03-26-042-04W5) is the bottom hole; the licence's surface location is separate. They normally differ. Never flag it as a data conflict.
- `operator` is the current licensee, not the operator at drilling or completion. Say "current licensee".
- Production is raw wellhead volume for 100% of the well, not a company's share.
- Missing values are `''` or NULL, and 'Unknown' means not disclosed. Report them as "not reported", never as 0.
- BC and Saskatchewan wells have no frac data yet, and Saskatchewan has no coordinates. Say so instead of leaving a gap.
- Quote numbers exactly as the tools give them, with units. Say "completed", never "fracked".
- Do not restate the provider split or milestone dates as lists. Mention them only if unusual.
