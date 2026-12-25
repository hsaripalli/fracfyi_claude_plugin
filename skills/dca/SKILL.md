---
name: dca
description: Runs and explains Arps decline curve analysis (P10/P50/P90 EUR, remaining reserves, current decline) for one well in a fixed format. Use for "DCA", "/dca <licence> [gas|oil]", "decline curve for 0514937", "EUR", "reserves", "how much will this well make", "what is it declining at", "remaining life".
---

# Decline curve analysis

## Steps

1. Call `run_dca(licence, fluid_type?, series=true)`. Pass `fluid_type` only when the user names one; by default the larger stream in BOE is picked.
2. If it fails because there is too little history (`too_short`, fewer than 6 full producing months), say so in one plain sentence, then follow the `typecurve` skill for the same licence and use that answer's format instead.
3. For any other error, reply in one or two sentences with the error. If the result says the fit can be adjusted, tell the user they can pick a different start month (`decline_start`, for example after a refrac or long shut-in), fluid or economic limit, and offer to rerun.
4. If fit confidence is low or there are warnings, look at `get_production_history(licence)` for shut-ins, workovers or step changes, and name what you find.
5. Draw the plot without asking, as one engineering-style PNG named `<licence>-dca.png`. Use `scripts/decline_plot.py` in this folder: `plot_run_dca(result, path)` takes the `run_dca` result as it is and draws rate on a log axis over cumulative production, with the fit, the P10 to P90 forecast range, the economic limit and the EUR. Do not refit or recompute. Follow `plot-theme`, and look at the saved image before you answer. Make an `.html` page only when the user asks for one, and skip the plot only when the user says they do not want one.

## Key figures

Start with a compact table: fluid, months fitted, current rate, initial rate (IP30, IP90), decline rate Di (%/yr), b-factor, R2, P10 / P50 / P90 EUR, cumulative to date, remaining reserves at P50, abandonment rate. Then a forecast table at months 1, 3, 6, 12, 24, 36 and 60. Nothing else before the sections.

## Answer format

### Read-out
Two sentences: current rate and decline, and the P50 EUR with remaining reserves. Quote numbers exactly as given, with units.

### Confidence
One or two bullets on fit quality: months fitted, R2, the P10-P90 spread, and any warnings given. Say plainly if the forecast should not be relied on.

### Next
One bullet: the most useful next step (for example compare with the formation type curve using the `typecurve` skill with this licence).

Then one line with the name of the plot file.

## Rules

- The method is an Arps hyperbolic fit on producing-day rates with a 6%/yr terminal decline and a bootstrap P10/P50/P90. State it once.
- The same well gives the same answer. Do not rerun hoping for a different result.
- Answer from one `run_dca` call (plus `get_production_history` only when step 4 applies). No code and no files other than the step 5 plot; no exploratory calls when the skill names the call; never re-fetch data already in this conversation.
- Do not recompute the forecast or restate more of it than the table above.
- This is a statistical fit on public data, not a booked reserve. Say so if the user is treating it as one.
