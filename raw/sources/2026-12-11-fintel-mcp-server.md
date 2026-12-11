URL: https://mcp.fintel.io/
Retrieved: 2026-12-11
Good for: data coverage, delivery (MCP, REST API), auth, metering, point-in-time caveat

Fintel MCP Server page (fetched 2026-12-11; page footer "© 2026 Fintel Financial. All rights reserved."):
- Workbench: multi-factor stock screening engine over a covered equity universe, via MCP (Streamable HTTP at https://mcp.fintel.io/mcp) and a REST API "with the same underlying data".
- Tools named: get_screening_capabilities, list_data_definitions, get_data_definition, validate_screen, run_screen, create_screen. Live catalog per account includes watchlists, alerts, team collaboration.
- Data: fundamentals and ratios; options-derived metrics for eligible US listings (put/call OI ratio, implied volatility, modeled gamma exposure, options premium flow); security master and identifier lookup (ticker, CUSIP, ISIN, FIGI); end-of-day price bars; institutional ownership and 13F-derived data; insider transactions from Forms 3, 4, 5; short interest, borrow rates, short volume, fails-to-deliver (some depend on account-level availability).
- Auth: OAuth 2.0 (sign-in at fintel.io) or API key in X-API-KEY header.
- Entitlements: account entitlements determine tool access; successful tool calls consume MCP credits; usage metered for production use; quota_exceeded results report remaining allowance.
- Caveat: for historical screens, Workbench "uses today's listing universe and cannot guarantee which data was published by the evaluation date."
- No separate terms-of-service document on the page; links to API docs, OpenAPI spec, support contact.
