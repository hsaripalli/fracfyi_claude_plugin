# Query catalog for frac design

Prefer verified queries to hand-written SQL: they are tested and carry the right columns, units, and joins. Call `execute_verified_query` with an id from this catalog directly; only if none fits, call `list_verified_queries` once, then fall back to `run_sql` under the rules in `schema.md`. Ask for 50–100 rows for lists and feeds; page with offset when truncated.

## Design-relevant verified queries

- `well_reservoir_evaluation(licence)` — AER evaluation plus well, frac, and audited completion context for one Alberta licence. No row means no evaluation exists.
- `well_frac_details(licence)` — frac parameters: stages, proppant tonnes, water volume, provider, sand supplier, fluid, additives, friction-reducer metrics.
- `well_frac_events(licence)` — individual chronological frac jobs/events from disclosures.
- `completion_intensity(group_by?, operator?, formation?, provider?, year_from?, year_to?, limit?)` — per-well design grouped by formation, operator, or provider: medians, P25/P75 of proppant kg/m, lateral length, stages, spacing, proppant and water per well. Horizontal fracked wells only. Use for every intensity comparison.
- `well_monthly_production(licence)` — monthly gas (e3m3), oil (m3), condensate (m3), water (m3).
- `well_cumulative_production(licence)` — lifetime cumulative volumes plus producing month count.
- `township_wells(twp, rge, mer, limit?)` — all wells in a Township–Range block; the fastest cohort seed.
- `advanced_well_search(operator?, formation?, field?, area?, provider?, year_from?, year_to?, min_stages?, limit?)` — well-level search with design fields per well; use to check what an operator actually has before concluding.
- `suggest_operators` / `suggest_formations` / `suggest_fields(query)` — confirm exact names before filtering.

## Reusable SQL recipe patterns

Adapt these to the live schema (`schema.md`); each returns source licences, units, sample size, and coverage limits:

1. **Offset reservoir comparison** — evaluations for the shortlisted licences: net pay, porosity, water saturation side by side with distance or pool-similarity basis.
2. **Stage-spacing reconstruction** — ordered `perf_events` intervals per well: derive stage count and mean spacing; flag wells where treatment records cannot be resolved into stages.
3. **Intensity vs IP90** — `completion_intensity` output joined to `well_ip` rates, normalized per completed metre, grouped into low/medium/high intensity cohorts.
4. **Intensity vs 6M/12M cumulatives** — same cohorts against cumulative production; require complete observation windows; report plateau or diminishing returns explicitly.
5. **Normalized benchmarking** — BOE, oil/condensate, and gas per completed metre and per stage across the cohort, with median and spread.
6. **Spacing and parent-child** — `wellbore` lateral geometry for lateral-to-lateral separation; production inflections around nearby frac dates; depletion indicators. State uncertainty where surveys or histories are insufficient.
