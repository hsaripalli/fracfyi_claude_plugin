---
name: operator
description: Profiles an operator, formation, field, area or frac provider in a fixed format, covering activity by year, completion design trends, who is active, providers and production. Use for "tell me about Whitecap", "Tourmaline overview", "what does ARC do", "where does X operate", "tell me about the Duvernay", "Clearwater overview", "who is active in Kakwa", "Pembina Cardium summary", "/operator InPlay", "/formation Montney", "/field Pembina", "/area Kaybob", "/provider Calfrac".
---

# Operator, formation, field, area or provider profile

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

## Answer format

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

## Rules

- Quote numbers exactly as given, with units. Never work out new percentages or totals.
- Never list individual wells. For a well list, use `well-search`.
- Say "completed", never "fracked". Write thousands with commas (199,433).
- Mention once that production is raw wellhead volume for the whole well, Alberta only, and that `operator` is the current licensee, so acquired wells count under the buyer for their whole history. It is not the company's reported production.
- Never sum production over the wells a company holds today for past years. For a company's production over time, use the `operator_production` verified query (licensee at the time) or `reconcile_company_production`.
