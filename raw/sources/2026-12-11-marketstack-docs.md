URL: https://docs.apilayer.com/marketstack/docs/api-endpoints-v1/
Retrieved: 2026-12-11
Good for: endpoints, history, intraday limits, formats, absence of SDK/MCP

- Endpoints: eod (/latest, /date), intraday (/latest, /date), splits, dividends, tickers, exchanges, currencies, timezones.
- EOD: raw and adjusted OHLCV, split factor, dividend. Intraday: OHLC, last, volume. Indices via INDX MIC (750+).
- EOD history up to 30 years (per this page); intraday limited to last 10,000 entries per interval.
- Intraday intervals 1min to 24hour; intervals under 15 minutes require Professional plan or higher.
- Page states no data delay. No fundamentals on this page. JSON only. No SDK or MCP mentioned (plain HTTP examples).
- Page marks this v1 as legacy, "being deprecated for use after June 30th, 2025"; new integrations should use v2.
