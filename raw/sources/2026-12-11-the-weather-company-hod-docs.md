URL: https://developer.weather.com/docs/history-on-demand-package
Retrieved: 2026-12-11
Good for: History on Demand data coverage, history depth, formats

- gCOD historical data starts June 2015; AgE data starts March 2020. Each query can span up to 5 years.
- Global coverage, 33 million+ grid points, about 4 km gridded, hourly.
- gCOD has 40+ variables (temperature, precipitation, wind, humidity, driving difficulty index). AgE: reference evapotranspiration and global horizontal irradiance.
- Delivery: HoD Direct returns results synchronously in the API response with paging; a Historical Data for Analytical Tooling API returns paged CSV pre-aggregated by daily period (average/max/min across 7 daily periods for 11 weather products). Output JSON, CSV, Parquet.
- Page states no pricing or usage terms. Page lists energy, agriculture, insurance and financial services as use cases (per search summary of the page).
