# Schema reference for frac design

Tables below are the design-relevant subset. Column names drift: call `get_database_schema` once per session and follow its querying rules, column formats, and lateral-length rules. Never guess a column that the live schema does not confirm.

## Tables

| Table | Purpose |
|---|---|
| `all_wells` | Well master: licence, operator, formation, depths, lateral length. Covers AB, BC, SK — always filter by `jurisdiction`. |
| `wellbore` | Directional surveys and lateral geometry for spacing work. |
| `perf_wells` | Well-level completion summaries: stage spacing, completion type, cluster summaries. |
| `perf_events` | Individual perforation and treatment intervals for stage-spacing reconstruction. |
| `frac_jobs` | Disclosed frac jobs: stages, proppant tonnage, water volume, provider (`frac_jobs.frac_service_provider`), fluids. |
| `reservoir_evaluation` | AER evaluations: net pay, porosity, water saturation, reservoir properties. |
| `production` | Monthly oil, gas, condensate, water. Join on `jurisdiction` and `well_key`; filter wells first, never scan it whole. |
| `well_ip` | Initial rates IP30/IP90/IP180 on producing hours, plus 12-month cumulative BOE. Use for every initial-rate question. |

## Verified join and filter rules (from `custom-sql`)

- Months are `'YYYY-MM'` strings; convert with `strptime(month, '%Y-%m')` before date math.
- Filter wells first, then join `production`. Never scan all of `production`.
- `all_wells` spans jurisdictions — filter by `jurisdiction` and join `production` on `jurisdiction` plus `well_key`.
- Use `well_ip` for any initial-production question.
- Missing values are `''` or NULL: wrap with `NULLIF(col, '')`, exclude from averages, never coalesce to 0.
- Resolve company names with `resolve_entity` / exact `operator_names` matches where available; never `LIKE '%user text%'`.
- Write DuckDB SQL, not SQLite. Read-only queries only.
