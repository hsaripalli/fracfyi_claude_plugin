---
name: typecurve
description: Builds type curves for a formation, field, operator or one well's peers in two forms - a P10/P50/P90 rate curve by months on production, or, when the user asks by vintage, a stacked chart of production by the year wells started producing. Use for "Montney type curve", "/typecurve <formation or licence>", "CNRL Alderson type curve", "type curve by vintage", "Duvernay oil type curve 2022 wells", "what does a typical Cardium well make", "P50 12-month cumulative", "compare vintages".
---

# Type curve

There are two answers. Pick one from the question:

- **Rate type curve** (the default): P10/P50/P90 rate per producing day against months on production, from `get_formation_type_curve`.
- **By vintage**: the user says "by vintage", "by year", "vintage bands", "stacked", or "each band is the wells that started producing in those years". Answer with `get_production_by_vintage`: the group's production over calendar time, stacked in bands of wells by the year they first produced.

Both tools are Alberta only. For BC or Saskatchewan, say so in one sentence.

## Steps

1. Resolve names first: `resolve_entity(name, type="company")` for an operator ("CNRL" is "Canadian Natural Resources Limited(0HE9)") and `resolve_entity(name, type="formation")` when a formation name is unsure. Pass the field as the user wrote it; it is matched loosely.
2. With a licence: call `lookup_well(licence)`. If not found, reply in one sentence and stop. Take the formation (drop a trailing FM, SD, MBR or GRP), peers spud within two years either side, completion type as the well (frac only if the well has a frac), and the fluid from the well's production (gas if gas e3m3 x 5.886 exceeds liquids m3 x 6.2898, else oil) unless the user named one.
3. Fluid: use the one the user names. If none: by vintage, use boe; for the rate type curve, run it for oil and for gas and lead with the one with more wells, naming the other.
4. Rate type curve: call `get_formation_type_curve(formation?, operator?, field?, fluid, year_from, year_to, frac_only, horizontal_only=true, max_mop=36, licence?)` once. At least one of formation, field and operator is needed. Years are spud years; with none given use the last five.
5. By vintage: call `get_production_by_vintage(operator?, field?, formation?, fluid, start_year?, band_years=2, horizontal_only)` once. Default start is ten years back. Wells that started before `start_year` are one band. If the user asks for different bands or a start year, pass them.
6. In frac.bot, the server draws the result itself: the type curve card for step 4, the stacked chart for step 5. Do not draw it again and do not copy its numbers into another chart. Elsewhere, draw it with the `charts` skill.

## Key figures

Rate type curve: a compact table first - peer group (operator, field, formation, years, well count, fluid), then P10 / P50 / P90 at months 1, 3, 6, 12, 24 and 36 (rate per producing day) and the 12-month cumulative.

By vintage: a table with one row per band - wells, peak (month and rate), latest rate and share of the latest total - then the total's peak and latest month.

## Answer format

### Read-out
Two sentences. Rate type curve: peer group and what a P50 well does (peak rate, rate at month 12, 12-month cumulative). By vintage: how much of today's production comes from the newest bands, and whether new wells are growing the total or only replacing decline.

Then one of:

### This well
With a licence: one or two bullets on where the well sits against the curve (use `vs_p50`) and what that suggests.

### Spread
Rate type curve without a licence: one or two bullets on the P10-P90 range and what drives it.

### Bands
By vintage: one bullet per band that matters - how fast it peaked and how far it has fallen since.

## Rules

- Quote numbers exactly as the tool gives them, with units: gas e3m3/d, oil (oil + condensate) m3/d, boe/d.
- One fluid per curve; never mix gas and oil on one curve.
- The rate type curve's x-axis is months on production (full producing months only), not calendar time; its values are per well. The vintage chart's x-axis is calendar months and its values are the whole band's production, not per well. Say which one you are showing.
- P10 is the high case (90th percentile of rate), P90 the low case.
- Call each tool once with the right arguments. Do not rebuild either result with `run_sql`; use `run_sql` only for something neither tool returns, and say so.
- Peer counts fall at later months. Show the count and stop where it drops below `min_wells`.
- Caveats to carry from the tool: the earliest vintage band includes wells that began before production records start, and Alberta volumes before 2022-01 leave out some oil wells.
