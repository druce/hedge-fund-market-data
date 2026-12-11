URL: https://www.marketaux.com/documentation
Retrieved: 2026-12-11
Good for: delivery, data_types, history_depth, sentiment fields, latency statements

Endpoints: /v1/news/all (filter by entity, sentiment, language, source, date), /v1/news/similar/uuid, /v1/news/uuid/uuid, /v1/news/sources; entity stats (Standard plan and above): /v1/entity/stats/intraday, /v1/entity/stats/aggregation, /v1/entity/trending/aggregation; metadata: /v1/entity/search, /v1/entity/type/list, /v1/entity/industry/list.
Entity fields: symbol, name, exchange, country, type, industry, match_score, sentiment_score, highlights. sentiment_score is the average sentiment of the entity's highlighted text; range -1 to +1 (0 neutral). relevance_score null unless search used.
History: no overall archive length stated. Intraday stats lookback windows from published_before: minute 7 days, hour 1 month, day 3 years, week/month 5 years, quarter/year 10 years. Pagination caps at 20,000 articles per result set.
Errors: 429 rate_limit_reached (past 60 seconds), 402 usage_limit_reached.
No official SDKs; raw HTTP examples in PHP, Python, Go, JavaScript, C#, Java. No latency claims. Dates UTC.
