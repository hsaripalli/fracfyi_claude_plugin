---
name: operator
description: Profiles an operator, formation, field, area or frac provider, covering activity by year, completion design trends, who is active, providers, deals and production; a slash command gets a brief fixed format and an open question a full profile. Use for "tell me about Whitecap", "Tourmaline overview", "what does ARC do", "where does X operate", "tell me about the Duvernay", "Clearwater overview", "who is active in Kakwa", "Pembina Cardium summary", "/operator InPlay", "/formation Montney", "/field Pembina", "/area Kaybob", "/provider Calfrac".
---

# Operator, formation, field, area or provider profile

## Choose the mode

- **Brief**: the user typed `/operator`, `/formation`, `/field`, `/area` or `/provider`. Run the Steps and answer in the Brief answer format.
- **Full**: any other wording, such as "tell me about NuVista" or "Montney overview". Run the Steps, then the Full profile steps, and answer in the Full answer format.

## Steps

1. Call `get_search_summary(query, kind)` once, with `kind` set to operator, formation, field, area or provider (omit `kind` for a plain name and let it match all five). Never pull a list of wells and count them yourself: a search can match hundreds of thousands of wells. If nothing matches, reply in one sentence and suggest checking the spelling.
2. Use the name the data uses (the most common value in `matched_on`) for these `execute_verified_query` calls, in parallel:
   - operator: `get_operator_scorecard(operator)` and `completion_intensity(group_by=formation, operator, year_from=<this year - 2>, limit=6)`
   - formation: `top_operators_by_tonnes(formation, year=<this year>, limit=8)` and `completion_intensity(group_by=operator, formation, year_from=<this year - 2>, limit=8)`
   - provider: `top_providers_by_proppant(year=<this year>, limit=10)` and `completion_intensity(group_by=formation, provider, year_from=<this year - 2>, limit=8)`
   - field: `active_drilling_rigs(field, days=90, limit=50)` and `upcoming_frac_candidates(field, days=120, limit=50)`
   - area: nothing extra.
3. For an operator, also call `get_company_profile(company)` for its licensee entities and wells by province. It matches by name prefix: check that it did not sweep in an unrelated company with the same prefix.
4. For a provider, ignore licence and spud years: a provider only touches a well at completion.

## What the profile covers

- operator: where it works (formations, fields), how active it is now against its history, its completion design and how that has changed, who completes for it, and its production.
- formation: who is active in it now (by wells and proppant), how design has changed (stages, proppant, lateral), which fields, the providers, and its production.
- field: who operates it, which formations it targets, activity now against its history (including wells drilling and waiting on frac), design trends, and its production.
- area: who operates it, which formations and fields, activity now against its history, design trends, and its production.
- provider: its share of this year's work, which operators and formations it serves, its recent design, and how its activity has trended.
- plain name: what the search matched, activity now against its history, the main operators, formations and fields, design trends and production.

## Key figures

Start with one compact table of headline counts (matching wells, wells licensed, spud and completed in the last years, producing wells and latest-month BOE/d), then a small table of the top operators, formations, fields and providers with well counts. Nothing else before the sections.

## Brief answer format

### Summary
Two or three sentences covering the profile above. Only if the text matched more than one kind of name, say what it matched; otherwise do not mention matching at all.

### Activity and design
2 or 3 bullets: wells licensed, spud and completed in recent years against earlier ones (for a provider: wells completed), and how stages, proppant per well and lateral length have moved. Name the years you compare.

### Who and where
2 bullets: the leading operators, formations or fields and the frac providers, with their well counts. For a provider: the leading operators, formations and fields it works for, and its place in this year's provider ranking by proppant; do not list frac providers for its own wells.

### Production
One bullet: producing wells and BOE/d in the latest month, with the liquids and gas split.

### Next
One bullet naming the deeper skill that fits, only if the user would want it: `production-reconciliation` for a company's reported production, `land-position` for its Crown land, `licence-transfers` for its deals, `typecurve` for a formation's well performance, `map-it` for a map.

## Full profile steps

Run these in parallel after the Steps, using the name the data uses:

- Every kind: `completion_intensity` once per completion year for the last four years (`year_from` and `year_to` both set to that year), with the same filter as the Steps (`operator`, `formation` or `provider`; for a field or area, `formation` set to the formation it mostly targets) and `group_by` set to that filter's own kind, so each call returns one design row for the year.
- operator: `operator_production(operator, year_from=<this year - 4>)` for production by year credited to the licensee at the time, `completion_intensity(group_by=formation, operator, limit=8)` with no year filter for its all-time footprint, `get_transfers(days=3660, company)` for its deals in both directions, and `advanced_well_search(operator, year_from=<this year - 1>, limit=10)` for its newest wells.
- formation: `completion_intensity(group_by=operator, formation, limit=8)` with no year filter, and `advanced_well_search(formation, year_from=<this year - 1>, limit=10)`.
- field or area: `advanced_well_search(field or area, year_from=<this year - 1>, limit=10)`.
- provider: `completion_intensity(group_by=operator, provider, year_from=<this year - 2>, limit=8)`.
- A breakdown that no call above returns, such as design by field, needs `custom-sql`; leave it out rather than estimate it.

If a company holds no wells today because its licences moved to a buyer, say so first, then profile the package that moved: call `get_transfer_summary(from_operator, to_operator, date)` for the deal and use its formations, fields, status and production, naming who holds the wells now.

If a web search tool is available, run one search for an operator's latest reported production and cite the source and period. Say that it is a different basis from frac.fyi's wellhead volume and do not reconcile the two here.

## Full answer format

Use the Key figures tables, then these sections. Write a table only when it has at least one data row, with at most 6 columns.

### Summary
Three or four sentences: what it is, where it works, how active it is now against its history, and production now. For a company with no wells today, the first sentence says who holds its wells now.

### Footprint
A table from the all-time `completion_intensity` call (by formation for an operator, by operator for a formation or provider): wells, median lateral, median stages, proppant per well and intensity. For a field or area, the operators and formations from `get_search_summary` with their well counts. One bullet on what sets the leading rows apart.

### Completion design
A table by completion year from the four per-year `completion_intensity` calls: wells, median lateral, median stages, proppant per well and intensity. Then two or three bullets on how the design moved and who completes the wells, with well counts per provider.

### Recent wells
A table of up to 6 of the newest wells from `advanced_well_search`: licence, field, lateral, stages, intensity and IP30 when given. This is the only place the profile lists wells.

### Deals
For an operator with transfers: a table of deals in and out with counterparty, licences and months. Skip the section when there are none.

### Production
A table by year from `operator_production` (BOE/d, gas, liquids, producing wells), then the latest month. State the basis once (see Rules). Add the reported production from web search when you have it, with source and period.

### Data gaps
One or two bullets on what the data cannot show for this subject, such as provinces with no wells in the data or transfers too small to be tracked.

### Next
As in the Brief answer format.

## Rules

- Quote numbers exactly as given, with units. Never work out new percentages or totals.
- Never list individual wells, except the Recent wells table in a Full profile. For a well list, use `well-search`.
- Say "completed", never "fracked". Write thousands with commas (199,433).
- Mention once that production is raw wellhead volume for the whole well, Alberta only, and that `operator` is the current licensee, so acquired wells count under the buyer for their whole history. It is not the company's reported production.
- Never sum production over the wells a company holds today for past years. For a company's production over time, use the `operator_production` verified query (licensee at the time) or `reconcile_company_production`.
