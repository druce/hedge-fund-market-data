URL: https://sec-api.io
Retrieved: 2026-12-11
Good for: product scope, coverage, delivery, operator, customer logos, MCP server

Extracted (fetch summary of the homepage, plus search-result text for the login and MCP docs pages):
- Commercial data provider for SEC EDGAR filings, operated by Data2Value GmbH (copyright line on https://sec-api.io/login). Site states it is "independent of, and not affiliated with, sponsored by, or endorsed by the U.S. Securities and Exchange Commission." Founder quoted: Dr. Jan Schroeder, describing it as "an independent data provider."
- Coverage claim: "all 1.1M SEC-regulated entities, from 1993 to present"; about 20 million filings, 100 million+ exhibits, 500+ EDGAR form types. Full-text search "since 2001". Insider trades (Forms 3/4/5) 11.4M transactions from 2003. Executive compensation from 2007. N-PORT since 2019.
- APIs: filing search (Query), full-text search, real-time stream, file download, PDF generator, XBRL-to-JSON and financial statements, section extractor (10-K/10-Q/8-K), insider trading, 13F institutional holdings, 13D/13G, Form 144, 8-K item APIs, executive compensation, directors, audit fees, subsidiaries, shares and float, N-PORT, N-CEN, N-PX, Form ADV, S-1/424B4, Form C/D, Reg A, enforcement actions, litigation releases, AAERs, SRO filings, CIK/CUSIP/ticker mapping.
- Delivery: REST (JSON, XML, text, files, PDF; up to 200 downloads/second per account claimed); websocket real-time stream ("300 ms after publication" claim); Python SDK (pip install sec-api) and TypeScript/Node SDK; MCP server; bulk datasets (490 archives as JSONL.GZ or ZIP, refreshed daily).
- MCP docs (https://sec-api.io/docs/mcp-server): remote server, nothing to install; works with Claude, ChatGPT, Claude Code, Codex, Gemini CLI; URL https://api.sec-api.io/mcp?apiKey=<key>.
- "Trusted by 1,000+ customers worldwide"; logo list includes Google, NVIDIA, OpenAI, Anthropic, Amazon, Alibaba, NASDAQ, Royal Bank of Canada, KPMG, PwC, EY, Deloitte, BlackRock, B3, Citi, Broadridge, Swissquote, Baloise, FTI Consulting, Accenture, S&P Global, Euronext. Page does not describe usage. Company claim.
- Free tier "covers every endpoint", no credit card.
