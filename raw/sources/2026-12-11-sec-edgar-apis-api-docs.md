URL: https://www.sec.gov/search-filings/edgar-application-programming-interfaces
Retrieved: 2026-12-11
Good for: API list, latency, authentication, bulk files, submissions history depth

APIs on data.sec.gov: Submissions (filing history per company), XBRL companyconcept (one company, one concept), XBRL companyfacts (all concepts for a company), XBRL frames (one fact per reporting entity for a calendar period).

"The JSON structures are updated throughout the day, in real time, as submissions are disseminated." Submissions API: typical processing delay of less than a second. XBRL APIs: typical processing delay of under a minute. Delays may be longer during peak filing times.

"These APIs do not require any authentication or API keys to access."

Bulk: "The most efficient means to fetch large amounts of API data is the bulk archive ZIP files, which are recompiled nightly" (companyfacts.zip, submissions.zip; about 3:00 a.m. ET).

Submissions data holds "at least one year's of filing or to 1,000 (whichever is more) of the most recent filings"; older filings are split into additional JSON files.

data.sec.gov does not support CORS. The SEC cannot provide technical support for developing or debugging scripted downloading. Automated access must comply with SEC.gov's Privacy and Security Policy.
