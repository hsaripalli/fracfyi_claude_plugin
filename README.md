# frac.fyi plugin for Claude

Western Canadian (Alberta, British Columbia, Saskatchewan) oil and gas intelligence from [frac.fyi](https://frac.fyi): wells, frac completions, production and decline curves, licence transfers and Crown land.

The plugin adds skills that turn the frac.fyi MCP server's tools (`https://mcp.frac.fyi/mcp`) into analyst workflows. In Claude Code it connects the server too; on claude.ai, add the server as a connector (below).

## Install (Claude Code)

```
/plugin marketplace add hsaripalli/fracfyi_claude_plugin
/plugin install fracfyi@fracfyi
```

The first time, run `/mcp`, pick `plugin:fracfyi:fracfyi` and sign in to frac.fyi.

## claude.ai, Claude Desktop and Cowork: add the connector

The plugin brings its skills, but not the MCP server they call. Without it, a skill like `well` has no tools to run and Claude will say frac.fyi isn't connected. Add the server once:

1. Settings → Connectors → **Add custom connector**.
2. Name `frac.fyi`, URL `https://mcp.frac.fyi/mcp`.
3. Click **Connect** and sign in to frac.fyi.

Then start a new chat. The frac.fyi tools appear alongside the skills.

## Skills

| Area | Skills |
|---|---|
| Wells | identify-entity, well, well-search, well-comparison, map-it |
| Pads and offsets | pad, offset-benchmarking, area-scout, well-spacing |
| Production | dca, typecurve, production-reconciliation |
| Completions | completion-design, frac-design, planned-completion, proppant-logistics, completion-trends, cycle-times, frac-market-share, frac-supply-chain |
| Market | market-pulse, operator, company-research, licence-transfers |
| Crown land | crown-land-sales, upcoming-land-sales, township-land, land-position, land-buyers, lease-lookup, expiring-leases |
| Power users | verified-queries, custom-sql |
| Charts and reports | charts, report-artifact, plot-theme, ui-ux-design |

## Example prompts

- `0514937`
- `Pad summary for 06-21-031-17W4`
- `Montney gas type curve for 2023 wells in Kakwa`
- `Who bought the most Crown land this year, and who holds it now?`
- `What did InPlay buy from Sifton?`

## Data and privacy

The skills send requests only to the frac.fyi MCP server, with one exception. The `company-research` skill uses the client's own web search and fetch tools, when they're enabled, to look up companies in public sources: company websites and news releases, SEDAR+ and EDGAR filings, regulator sites (AER, BC Energy Regulator, Saskatchewan Ministry of Energy and Resources), corporate registries such as OpenCorporates, trade press, and public profiles of company management. Those searches contain company names and the people named in public sources. No skill stores data.

frac.fyi logs each connector request (account ID, tool, time, duration and status) for about 7 days and does not log request contents. See the [privacy policy](https://frac.fyi/privacy).

## Data notes

Production is raw wellhead volume for 100% of each well, not a company's reported production. Rates are per producing day. `operator` is the current licensee. Missing values are not zero.
