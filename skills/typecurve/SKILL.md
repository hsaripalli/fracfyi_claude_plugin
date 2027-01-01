---
name: typecurve
description: Builds type curves for a formation, field, operator, township area or one well's peers in two forms - a P10/P50/P90 rate curve by months on production, or, when the user asks by vintage, a stacked chart of production by the year wells started producing. Use for "Montney type curve", "/typecurve <formation or licence>", "CNRL Alderson type curve", "type curve by vintage", "Duvernay oil type curve 2022 wells", "what does a typical Cardium well make", "P50 12-month cumulative", "compare vintages".
---

# Type curve

There are three answers. Pick one from the question, and when it does not say which ("type curve by vintage" can mean the second or third), ask:

- **Rate type curve** (for a plain "type curve"): P10/P50/P90 rate per producing day against months on production, from `get_formation_type_curve`.
- **Rate type curves per vintage**: the user wants P10/P50/P90 curves compared across vintages, or a type curve in BOE. Answer with `execute_verified_query('vintage_type_curves', {fluid, operator?, formation?, field?, start_year?, band_years?})`, one curve per band of first-production years, on the same rules as `get_formation_type_curve`; add `vintage_ip_summary` (same filters) for IP90 and 12-month cumulative BOE by vintage. Draw the P50 per vintage with the `charts` skill (lines, months on production on x).
- **By vintage**: the user says "by vintage", "by year", "vintage bands", "stacked", or "each band is the wells that started producing in those years". Answer with `get_production_by_vintage`: the group's production over calendar time, stacked in bands of wells by the year they first produced.

All three are Alberta only. For BC or Saskatchewan, say so in one sentence.

## Scope

A type curve's peer group can be any mix of operator, formation, field, township area (`area`: one township such as `042-03W5`, or a block such as `040-01W5:044-05W5`) and years, or one well's peers from a licence. Before calling either tool, check that the question fixes:

- the scope: at least one of operator, formation, field, area, pad or pool (a licence or a pad fixes it);
- the years: spud years for the rate curve, the first vintage year for the by-vintage chart;
- the fluid, unless step 3's default applies.

If the scope or years are missing, or an operator name matches several companies, do not pick them yourself. Where the client has an `ask_user` tool, call it once with every missing piece (up to 4 questions), the recommended choice first and marked "(Recommended)", and stop; elsewhere ask the same questions in one short message. Ground the options in data: for an operator with no formation, offer its formations with the most horizontal wells (`execute_verified_query('operator_formation_mix', {operator})`); for years, offer the last five years, the last ten and all years. Skip the question only when this question says it, the user's answers to the questions you just asked give it, or the user asked you to pick. Earlier questions in the chat do not settle a new one.

## Steps

1. Resolve names first: `resolve_entity(name, type="company")` for an operator ("CNRL" is "Canadian Natural Resources Limited(0HE9)") and `resolve_entity(name, type="formation")` when a formation name is unsure. Pass the field as the user wrote it; it is matched loosely.
2. With a licence: call `lookup_well(licence)`. If not found, reply in one sentence and stop. Take the formation (drop a trailing FM, SD, MBR or GRP), pass the licence alone so the peers are its offsets (its formation within 20 km, any year), completion type as the well (frac only if the well has a frac), and the fluid from the well's production (gas if gas e3m3 x 5.886 exceeds liquids m3 x 6.2898, else oil) unless the user named one.
3. Fluid: use the one the user names. If none: by vintage, use boe; for the rate type curve, run it for oil and for gas and lead with the one with more wells, naming the other.
4. Rate type curve: call `get_formation_type_curve(formation?, operator?, field?, area?, pad?, pool?, fluid, year_from, year_to, frac_only, horizontal_only=true, max_mop=60, licence?)` once. At least one of formation, field, operator, area, pad, pool and licence is needed. A licence or pad given alone goes in alone: the tool picks its offsets (its formation within 20 km; for a pad whose own wells have too little production) and says so in the result. Do not add a formation or field to it. Years are spud years; if the user chose "you pick", use the last five, but leave them out for a licence or pad alone.
   Build one peer group. Do not run alternative peer groups (all fields, one field, another formation) unless the user asks; name a narrower one in a sentence if it matters.
5. By vintage: call `get_production_by_vintage(operator?, field?, formation?, area?, fluid, start_year?, band_years=2, horizontal_only)` once. Default start is ten years back. Wells that started before `start_year` are one band. If the user asks for different bands or a start year, pass them.
6. In frac.bot, the server draws the result itself: the type curve card for step 4, the stacked chart for step 5. Do not draw it again and do not copy its numbers into another chart. Elsewhere, draw it with the `charts` skill.

## Key figures

Rate type curve: a compact table first - peer group (operator, field, formation, area, years, well count, fluid), then P10 / P50 / P90 at months 1, 3, 6, 12, 24 and 36 (rate per producing day) and the 12-month cumulative.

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
