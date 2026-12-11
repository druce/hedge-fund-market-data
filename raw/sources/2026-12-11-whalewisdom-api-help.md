URL: https://whalewisdom.com/shell/api_help
Retrieved: 2026-12-11
Good for: API mechanics, auth, rate limit, formats

- Calls are HTTP GET to https://whalewisdom.com/shell/command.
- Auth: browser session, or digital signature (api_shared_key, api_sig HMAC-SHA1 base64, timestamp); keys from user profile.
- "The API limits usage to 20 requests per minute."
- Subscribers get full quarterly 13F data; non-subscribers last 8 quarters excluding current quarter. Export command limited to 50 filers per quarter for standard subscriptions.
- Output HTML default; append .json or .csv where supported; holdings and holders are JSON/CSV only.
- Commands: quarters, stock_lookup, filer_lookup, stock_comparison, holdings_comparison, export, holdings, holders.
- No API-specific terms stated on the page.
