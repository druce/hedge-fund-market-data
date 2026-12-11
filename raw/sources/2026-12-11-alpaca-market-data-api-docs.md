URL: https://docs.alpaca.markets/docs/about-market-data-api
Retrieved: 2026-12-11
Good for: plans, prices, feeds, history depth, rate limits, delivery, SDKs

Paraphrase of the Alpaca "About Market Data API" docs page, plus the product page https://alpaca.markets/data.

- Trading API Basic (free): US stocks and ETFs limited to the IEX exchange; options on the indicative feed. Historical data limited to the latest 15 minutes. Limits: 30 WebSocket symbols (equities), 200 option quotes, 200 historical calls/min.
- Algo Trader Plus ($99/month): all US stock exchanges; options on the OPRA feed. No historical restriction. Unlimited equity WebSocket symbols, 1,000 option quotes, 10,000 historical calls/min.
- Broker API plans: Standard (equities included; options +$1,000/mo, 1,000 RPM), StandardPlus3000 ($500/mo, 3,000 RPM), StandardPlus5000 ($1,000/mo, options included), StandardPlus10000 ($2,000/mo, 10,000 RPM, 10 stream connections). Broker Standard plans are "real time IEX or 15 mins delayed SIP."
- Sources: stock data from CTA (NYSE) and UTP (Nasdaq); options from OPRA.
- Historical equities data goes back to 2016 on both Trading API plans.
- Latency figures: not stated. Point-in-time: not stated.
- Delivery: HTTP REST and WebSocket streaming. Official SDKs for Python (alpaca-py), Go, NodeJS, C#. Postman workspace.
- Auth: Trading API key ID/secret headers; Broker API OAuth client credentials.

Product page (alpaca.markets/data): coverage for Broker API includes US stocks (incl. 24/5), global stocks, options, crypto, FX, fixed income, news; Trading API includes US stocks, options, crypto, news. Futures, fundamentals, corporate filings, economic announcements, sentiment indicators listed "coming soon". Pitched to fintechs, broker-dealers, digital wallets, crypto exchanges, robo advisors. No named customers. Integrations listed: Claude, OpenAI, Cursor, VS Code, Gemini, Postman.
