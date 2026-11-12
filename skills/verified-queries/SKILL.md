---
name: verified-queries
description: Catalog of the frac.fyi verified queries (tested analytical queries) for execute_verified_query. Load it before answering any frac.fyi data question that a dedicated tool does not cover, and before writing run_sql.
---

# Verified queries

Verified queries are tested analytical queries run with `execute_verified_query(query_id, ...)`. Prefer them to writing SQL: they are tested, and they use the right columns, units and joins.

## How to use

1. Pick an id from the catalog below and call `execute_verified_query` directly. Do not call `list_verified_queries` first.
2. Combine several verified queries before deciding none fits. For example:
   - operator, provider or formation names: `suggest_operators`, `suggest_formations`, `suggest_fields`
   - an operator's or provider's completion design by formation, operator or provider: `completion_intensity` with `group_by` and filters
   - which wells, formations and providers an operator has: `advanced_well_search`
3. Only if none fits, call `list_verified_queries` once (this catalog can be out of date), then fall back to `run_sql`. Call `get_database_schema` before writing any SQL, and label the result as a custom query.
4. Ask for enough rows: a limit of 50 to 100 for lists, rankings and feeds. If a result says rows were truncated, page with offset or narrow the filters.

## Accuracy rules

These apply to every frac.fyi answer, not only verified queries.

- Every number in the answer must come from a tool result in this conversation. Never state a count, median, average or length that no tool returned; run a query for it first.
- Simple arithmetic on a few numbers you already have (a difference, a ratio, one percentage, a sum of two or three) is fine. Sums, averages, shares and rankings over many rows must come from a tool or query that returns them, never from adding rows up yourself.
- Before describing what one operator, provider or formation does (e.g. "Cenovus' Liberty work is in the Duvernay"), check it with a query filtered on exactly that operator, provider and formation. A total across a wider group does not describe one member of it.
- Before calling anything the highest, largest, most or busiest, compare that field across every row returned. Never assume the first row is the answer.
- Before presenting a ranking by cumulative volume, sum the top well's monthly history over the same window and confirm it matches.
- Tool errors: `BAD_INPUT` means the call was wrong (fix the arguments and retry once); `NOT_FOUND` means the thing does not exist (say so plainly; do not widen the query or retry).
- A monthly volume is not a daily rate. Rates are per producing day (hours / 24).
- A UWI's section is the bottom hole; the licence's surface location is separate. They normally differ; never flag that as a data conflict.
- To summarize one licence transfer (seller to buyer), call `get_transfer_summary` once. Do not rebuild it with SQL.
- A company's production over time comes from `operator_production` (Alberta, licensee at the time) or `reconcile_company_production` (AB, SK and BC). Never sum production over the wells a company holds today for past years. Label it frac.fyi wellhead production, never the company's reported production.
- State the definition you used, e.g. "first 18 calendar months from first production".
- If the user says a result looks wrong, re-run it, find the specific cause in the query, and name it. Never guess at a cause.
- Say "completed", never "fracked". Write thousands with commas (199,433).

## Catalog

Format: `id(parameters, ? = optional): description`

- well_reservoir_evaluation(licence): Returns the AER reservoir evaluation plus well, frac and audited completion context for one Alberta licence. No row means AER has no evaluation for that well.
- well_monthly_production(licence): Returns monthly Gas (e3m3), Oil (m3), Condensate (m3), and Water (m3) volumes for a well licence.
- well_cumulative_production(licence): Returns total lifetime cumulative oil, gas, condensate, water volumes and producing month count for a well.
- operator_production(operator, year_from?, year_to?, period?): Oil, condensate, gas and BOE per day for one company by year or month, with each well credited to whoever held its licence in that month (from the transfer history), not today's licensee, so acquired wells count only from the acquisition. Transfers between the company's own entities are ignored. Pass a short company name that starts every entity's name (e.g. 'Whitecap', 'Tourmaline'). Basis: Alberta wells only, Petrinex raw wellhead volumes (including in-situ oil sands wells), 100% of each well, no plant NGLs, so it differs from the company's reported production (sales volumes, working interest, all provinces); always state that basis. For Alberta, Saskatchewan and BC together, or next to the company's reported figures, use reconcile_company_production.
- new_wells_on_production(month, limit?): Identifies wells that began producing their very first month of hydrocarbons in a specific month, ranked by initial liquids volume.
- list_operators(limit?): Lists operating companies ranked by total well count, total placed proppant mass, and water volume.
- list_fields(limit?): Lists distinct oil and gas fields ranked by well count.
- well_frac_details(licence): Returns hydraulic fracturing parameters (stages, proppant tonnes, water volume, service provider, sand supplier, fluid, additives, and friction reducer metrics).
- well_frac_events(licence): Returns individual chronological fracturing jobs/events from frac_jobs disclosures for a well licence.
- get_operator_scorecard(operator): Completions scorecard summary (completed wells, stages, proppant tonnes, water m3, and avg proppant per well) for an operator.
- compare_operators(operator_a, operator_b): Head-to-head completions comparison between two operators across completed well counts, stages, proppant, and water volume.
- top_operators_by_tonnes(formation?, year?, limit?): Ranks energy operators by total placed proppant mass and completions activity for a given formation or year.
- top_formations_by_wells(year?, limit?): Ranks geological plays and formations by number of completed horizontal wells, proppant, and water volume.
- top_providers_by_proppant(year?, limit?): Ranks pumping service contractors (Calfrac, Step, Liberty, Trican, etc.) by total placed proppant tonnage and well count.
- completion_intensity(group_by?, operator?, formation?, provider?, year_from?, year_to?, limit?): Per-well completion design, grouped by formation, operator or provider: wells, then median, P25 and P75 of proppant kg/m, lateral length, stages, stage spacing, proppant and water per well. Horizontal fracked wells only (lateral over 500 m, proppant disclosed). Filters are optional and combine, e.g. provider=Liberty, operator=Cenovus, group_by=formation shows every formation Liberty completed for Cenovus. Use it for any intensity or design comparison between providers, operators or formations.
- annual_basin_trends(): Annual historical rollup of completed well counts, total proppant mass, water volume, and average stages since 2015.
- active_drilling_rigs(days?, operator?, formation?, field?, limit?): Lists currently active drilling wells that spudded recently and have not yet been rig released, with optional operator/formation/field filters.
- recently_drilled_wells(days?, operator?, formation?, field?, limit?): Lists wells that have recently completed drilling (rig release / finished drill date within past N days) with MD, TVD, lateral proxy, and frac status.
- upcoming_frac_candidates(days?, operator?, formation?, field?, limit?): Identifies newly drilled horizontal wells that finished drilling recently but have no hydraulic fracturing disclosure yet, ranked by recency.
- new_drilling_permits(limit?): Lists recently approved AER well licences for brand-new wellbores (well_purpose IN ('NEW WELL', 'PAD WELL')), excluding amendments and re-entries.
- permits_breakdown(days?): Rollup of recently issued AER licences broken down by well_purpose ('NEW WELL', 'LICENCE AMENDMENT', 'RE-ENTRY, RESUME, DEEPENING') over the past N days.
- licence_amendments(limit?): Lists recently issued AER licence amendments for existing wells/schemes (well_purpose = 'LICENCE AMENDMENT').
- latest_frac_submissions(limit?): Lists the most recently completed hydraulic fracturing disclosures.
- weekly_licence_transfers(weeks?, company?): Well licences that changed licensee each week, per acquiring and selling company, sorted by company. Detected daily from the Petrinex well-infrastructure file (history starts 2026-09-09), so it is current to the day, unlike monthly_transfers.
- monthly_transfers(year?, limit?): List of well licence transfers between operating companies, showing seller, buyer, approval month, and well counts.
- operator_acquisitions(operator): Lists all well licences acquired by a specific operator via regulatory transfer transactions.
- township_wells(twp, rge, mer, limit?): Returns all wells drilled within a specific Township-Range block.
- universal_search(query, limit?): Multi-field fuzzy search across well licence, operator, well name, formation, field, and surface location.
- advanced_well_search(operator?, formation?, field?, area?, provider?, year_from?, year_to?, min_stages?, limit?): Well-level search with optional operator, formation, field, area, frac provider, completion year range and minimum stages. Returns provider, frac end date, stages, lateral length, proppant, water and proppant kg/m for each well. Use it to check which wells, formations or providers an operator actually has before drawing conclusions.
- suggest_operators(query): Typeahead helper to find and confirm exact operator names before filtering.
- suggest_fields(query): Typeahead helper to find and confirm exact field names before filtering.
- suggest_formations(query): Typeahead helper to find and confirm exact formation names before filtering.
- land_annual_trends(province?): Crown land sales per province (AB, SK) and year since 2015: sales held, parcels offered and sold, bonus (PNG and oil sands), hectares and average $/ha. The current year is to date.
- land_sale_parcels(month?, year?, township?, status?, limit?, province?): Parcels of Crown land sales for a month, a year or a township, highest bonus first: rights, status, bonus, $/ha, the winning bidder (often a broker) and the lease it became with its holder today. continued = true means the lease has no end date.
- land_upcoming_parcels(sale_date?, province?): Parcels posted for the coming Crown land sales, and withdrawn ones (CANCELLED): township(s), hectares, rights, restriction codes and land keys. Who requested a posting is not public.
- land_top_buyers(from_year?, to_year?, limit?, province?): Who bought the most Crown land (bonus paid) between two years, with hectares, $/ha and how many purchases are now held by another company.
- land_buyer_to_holder(from_year?, to_year?, company?, limit?, province?): One row per parcel bought by one company and held today by another (usually a broker's client; also renames and joint bids): buyer, holder, sale date, township, hectares, bonus, lease.
- land_company_leases(company, limit?, province?): Every active Crown PNG and oil sands lease a company holds or participates in: township, rights, area, expiry (continued leases last), with the lease centre.
- land_township_leases(township, limit?): Active Crown leases over one township: holder, participants, rights by depth, area and expiry. Several leases often cover the same land at different depths.
- land_expiring_leases(months?, company?, township?, limit?): Crown leases reaching the end of their term within N months (they return to sale unless continued), optionally for one company or township, soonest first. Alberta and BC: Saskatchewan publishes no expiry dates.
