# Production analysis for frac design

Production is central to the recommendation, not a secondary benchmark.

## Data and metrics

- Monthly volumes from `well_monthly_production`; lifetime totals from `well_cumulative_production`.
- Initial rates from `well_ip` only (IP30/IP90/IP180 on producing hours, plus 12-month cumulative BOE).
- Derive IP90, first 6- and 12-calendar-month cumulatives, decline trends, and GOR/water-cut evolution where the history supports them.
- Require a complete observation window before comparing 6M/12M cumulatives; flag partial histories.

## Normalization

Compare offsets on: BOE per completed lateral metre; oil/condensate and gas per completed metre; production per stage; production relative to proppant and fluid intensity; IP rates normalized to lateral length. Use fluid components as well as BOE. Never confuse production per stage with the marginal productivity of adding stages.

## Cohort analysis

Group offsets into low/medium/high completion-intensity cohorts where samples allow. Analyze whether normalized production improves, plateaus, or declines with intensity — especially diminishing returns from extra proppant, fluid, stages, or clusters. Identify strongest, median, and underperforming wells with their designs; prefer matched-cohort comparisons controlling for lateral length, formation, depth, vintage, density, and maturity. Never claim causation the data cannot isolate; say so explicitly.

## Expectations for design cases

Use matched-analogue distributions as the screening baseline; statistical or decline-based forecasts only with documented inputs and validation. Never scale production with inputs automatically and never invent uplift to differentiate cases. Report the evidence-supported range and what additional data would be needed to estimate uplift.
