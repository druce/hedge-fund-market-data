URL: https://www.jentic.com/apis/fintel
Retrieved: 2026-12-11
Good for: REST endpoints, auth header, rate limits by tier (third-party listing by Jentic Technology Ltd, not Fintel)

Jentic's curated listing of the Fintel API (third party; Jentic maintains its own spec):
- Four GET endpoints keyed by ticker on https://api.fintel.io/web/v1: /ownership/{ticker} (institutional, 13F-derived), /short-interest/{ticker} (short interest, days-to-cover, stock-loan utilization), /insider-trading/{ticker} (Form 4), /options-flow/{ticker}.
- Coverage: US-listed equities, some endpoints include ADRs; no non-US global data, real-time quotes, order execution or fundamental financials (per Jentic's description).
- Auth: API key in X-API-Key header. Rate limits depend on Fintel subscription tier; over-limit returns HTTP 429.
- No prices on the page. Fintel's own OpenAPI document (api.fintel.io/openapi.json) is described as a different, internal surface; conflicts with the Jentic spec.
- Page does not describe Fintel as a company.

Search-result note (WebSearch 2026-12-11, snippet only, not opened): a comparison site lists the vendor as "Fintel Ventures LLC" with Bronze, Silver, Gold paid plans plus free public access. Unverified.
