---
name: typecurve
description: Builds P10/P50/P90 type curves for a formation, field or vintage, or for one well's peers, and places a well on them, in a fixed format. Use for "Montney type curve", "/typecurve <formation or licence>", "Duvernay oil type curve 2022 wells", "what does a typical Cardium well make", "P50 12-month cumulative", "compare vintages".
---

# Type curve

## Steps

1. With a licence: call `lookup_well(licence)`. If not found, reply in one sentence and stop. Take the formation (drop a trailing FM, SD, MBR or GRP), peers are wells that spud within two years either side, completion type as the well (frac only if the well has a frac), and the fluid from the well's production (gas if gas e3m3 x 5.886 exceeds liquids m3 x 6.2898, else oil) unless the user named one.
2. With a formation: use the years given, or the last five years. Default fluid is gas unless named. If the name is unsure, call `resolve_entity(name, type="formation")` first.
3. If neither a formation nor a licence is given, ask for one in a single sentence.
4. Call `get_formation_type_curve(formation, fluid, year_from, year_to, frac_only, horizontal_only=true, max_mop=36, field?, licence?)`. On an error, reply in one or two sentences with it.
5. Vintage comparison: one call per `vintage_year` with the same `max_mop`, then compare the P50 curves.
6. Build a chart only if the user asks for one: P10 / P50 / P90 rate against months on production, the well overlaid if a licence was given.

## Key figures

Start with a compact table: peer group (formation, field, years, well count, fluid), then P10 / P50 / P90 at months 1, 3, 6, 12, 24 and 36 (rate per producing day) and the 12-month cumulative. Nothing else before the sections.

## Answer format

### Read-out
Two sentences: peer group (formation, years, well count) and what a P50 well does (peak rate, rate at month 12, 12-month cumulative).

With a licence, then:

### This well
One or two bullets: where the well sits against the curve (use `vs_p50`) and what that suggests.

Without a licence, then:

### Spread
One or two bullets on the P10-P90 range and what drives it.

## Rules

- Quote numbers exactly as given, with units. Gas is e3m3/d; oil is oil plus condensate in m3/d.
- One fluid per curve; never mix gas and oil wells on one curve.
- The x-axis is months on production (full producing months only), not calendar time.
- Decide the parameters, call `get_formation_type_curve` once, and write the answer from it. No code, no files, no charts unless the user explicitly asked for one; no exploratory calls (`list_verified_queries`, `get_database_schema`, `run_sql`) when the call is given here; never re-fetch data already in this conversation.
- Peer counts fall at later months. Show the count and stop where it drops below `min_wells`; raise `min_wells` if the tail is noisy and say which months were cut.
