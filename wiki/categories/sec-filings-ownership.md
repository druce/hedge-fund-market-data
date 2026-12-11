---
name: SEC Filings, Ownership & Regulatory Data
slug: sec-filings-ownership
cluster: fundamentals-filings
csv_label: SEC Filings, Ownership & Regulatory Data
vendor_count: 13
last_verified: 2026-12-11
---

## Definition

Filings search and APIs, XBRL, 13F/insider ownership, and filing-derived analytics.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [SEC EDGAR APIs](../vendors/sec-edgar-apis.md) | Free JSON and bulk-file APIs on data.sec.gov that expose US public-company filing history and XBRL financial… | public-good | true | — | 4 |
| [Audit Analytics](../vendors/audit-analytics.md) | Database of audit, accounting-quality and regulatory-disclosure data on public companies, built from SEC and… | acquired | true | [CRSP / WRDS](../vendors/crsp-wrds.md) | 3 |
| [BamSEC](../vendors/bamsec.md) | Self-serve search and workflow tool for SEC filings and earnings-call transcripts, owned by AlphaSense since… | acquired | true | — | 3 |
| [Calcbench](../vendors/calcbench.md) | Platform that turns SEC XBRL filings and earnings releases into standardized, as-reported financial data and… | independent | true | — | 3 |
| [Fintel](../vendors/fintel.md) | Web platform and API for US-equity ownership data: 13F institutional holdings, insider transactions, short… | independent | true | — | 3 |
| [Intelligize](../vendors/intelligize.md) | SEC-filings research and disclosure-analytics platform, sold by LexisNexis to public companies, law firms and… | subsidiary | true | — | 3 |
| [sec-api.io](../vendors/sec-api-io.md) | Commercial API and data service that parses and serves SEC EDGAR filings and ownership data as structured… | independent | true | — | 3 |
| [Verity](../vendors/verity.md) | Insider-transaction and ownership dataset plus buy-side research management system (VerityData and… | acquired | true | — | 3 |
| [WhaleWisdom](../vendors/whalewisdom.md) | Web platform, API and file feed for 13F institutional holdings, built to track and replicate what large money… | independent | true | — | 3 |
| [2iQ Research](../vendors/2iq-research.md) | Global insider-transaction data feed and analytics provider, founded in 2002 in Frankfurt (company claim) | independent | true | [CRSP / WRDS](../vendors/crsp-wrds.md) | 2 |
| [Captide](../vendors/captide.md) | API platform that converts global corporate filings, transcripts and disclosures into LLM-ready Markdown and… | acquired-pending | unverified | — | 2 |
| [Last10K](../vendors/last10k.md) | Web tool for reading SEC filings (10-K, 10-Q, 8-K) with sentiment screens, filing comparisons and downloads,… | unverified | true | — | 2 |
| [XBRL US API](../vendors/xbrl-us-api.md) | Set of API endpoints for querying as-filed XBRL financial data, run by XBRL US, a not-for-profit consortium… | public-good | true | — | 2 |

## Aggregator vs direct

As of 2026-12-11, every vendor in this category is sold direct (`direct: true`), except [Captide](../vendors/captide.md), whose direct status is unverified after its acquisition. Aggregator carriage is thin:

- **WRDS is the only sourced reseller route.** [Audit Analytics](../vendors/audit-analytics.md) (audit fees, restatements) and [2iq Research](../vendors/2iq-research.md) (insider transactions) are both listed through [CRSP / WRDS](../vendors/crsp-wrds.md), mainly an academic channel. [Calcbench](../vendors/calcbench.md) is also distributed on WRDS, but its page does not count that as a confirmed reseller route. 2iq also appears on AWS Data Exchange via BattleFin. Its site lists Bloomberg, FactSet and others as partners, but only WRDS and AWS/BattleFin are evidenced.
- **Free primary sources.** Raw filings and as-filed XBRL come free from [SEC EDGAR APIs](../vendors/sec-edgar-apis.md) (no key, about 10 requests per second). [XBRL US API](../vendors/xbrl-us-api.md) is a membership-gated database whose access grant is for private, non-commercial R&D. Commercial vendors here sell parsing, search, alerts and history on top of EDGAR. [sec-api.io](../vendors/sec-api-io.md) sells parsed structure and a push stream, not new data.
- **Bundled inside a platform.** [BamSEC](../vendors/bamsec.md) is a sub-product of [AlphaSense](../vendors/alphasense.md) with no documented API. Its page does not describe a standalone data licence. [Intelligize](../vendors/intelligize.md) is published by LexisNexis ([RELX](../vendors/relx.md)) and is not shown on Bloomberg, FactSet, LSEG or S&P Global in any cached source.
- **No aggregator found.** The pages show no Bloomberg, FactSet, LSEG, S&P, Snowflake or Databricks listing for [Fintel](../vendors/fintel.md), [WhaleWisdom](../vendors/whalewisdom.md), [Verity](../vendors/verity.md), [Last10K](../vendors/last10k.md) or [Captide](../vendors/captide.md). Ownership and insider data (13F, Forms 3/4/5) is bought direct from these specialists or rebuilt from EDGAR.

## How to evaluate

1. **Price the value added over free EDGAR.** Most products repackage public filings, so decide what you are paying for. [sec-api.io](../vendors/sec-api-io.md) is $49/month (Personal) or $199/month (Business, internal use only), and claims a websocket stream about 300 ms after publication. [Calcbench](../vendors/calcbench.md) adds standardization and footnote search over XBRL. [SEC EDGAR APIs](../vendors/sec-edgar-apis.md) is the free baseline.
2. **Test point-in-time handling and amendment treatment.** Most pages record this as `unverified` or `partial`. [Verity](../vendors/verity.md) offers a point-in-time delta file with an "as of" column, but some fields (sector, market cap, score) are not point-in-time accurate. [Fintel](../vendors/fintel.md) warns that historical screens use today's listing universe. 13F data is quarterly and lagged ([WhaleWisdom](../vendors/whalewisdom.md)).
3. **Match the data type and geography.** Ownership and insider coverage differs: 13F-only US filers ([WhaleWisdom](../vendors/whalewisdom.md)); US ownership, short interest and borrow ([Fintel](../vendors/fintel.md)); insider transactions from 2003 with a +4 to -4 score ([Verity](../vendors/verity.md)); a global insider feed claiming 60,000+ stocks ([2iq Research](../vendors/2iq-research.md)); audit and accounting-quality data ([Audit Analytics](../vendors/audit-analytics.md)).
4. **Check licence scope and delivery.** Entry plans can be internal-use only, with redistribution reserved for an Enterprise tier ([sec-api.io](../vendors/sec-api-io.md)). [Calcbench](../vendors/calcbench.md) API access is not in the standard subscription. [Last10K](../vendors/last10k.md) terms bar automated access, so it suits reading, not pipelines. [BamSEC](../vendors/bamsec.md) has no documented API.
5. **Ask about AI readiness and licence terms.** [sec-api.io](../vendors/sec-api-io.md) and [Fintel](../vendors/fintel.md) run MCP servers. [Captide](../vendors/captide.md) outputs LLM-ready Markdown, and says it does not train on usage data (company statement). [Intelligize](../vendors/intelligize.md) says responses are not used to train third-party models. Licence terms for customer LLM use are `unverified` on most pages, so get them in writing.

## Adjacent categories

- [Fundamentals & Estimates](fundamentals-estimates.md)

## Flags

- **Pending deal:** [Captide](../vendors/captide.md) is `acquired-pending`. Model ML announced the acquisition 2026-02-12, with no close date or terms. `verify_after` is 2027-03-11. Whether it stays a standalone API is unverified. A pulse2.com article dates the announcement 2026-02-17.
- **Deals without a close notice:** [Verity](../vendors/verity.md) is `acquired` on the strength of TMX's 2025-10-01 "has acquired" release, with no close date. The Ideagen purchase of [Audit Analytics](../vendors/audit-analytics.md) has no primary completion notice opened, and its price differs by source ($44.9m plus $5m earnout, about $50m, GBP 36m). [Intelligize](../vendors/intelligize.md) is `subsidiary` of RELX on the evidence of a trademark footer. No page says so outright.
- **Verity parent mapping:** the page sets `parent_page: tmx-group` while the curator's parent map left Verity unmapped. Confirm ([Verity](../vendors/verity.md)).
- **Ratings evidence gaps:** `hf_traction` is unverified or unnamed for all 13 vendors. No hedge fund is named. [BamSEC](../vendors/bamsec.md) logos are PE firms, sovereign wealth and banks. [sec-api.io](../vendors/sec-api-io.md) lists BlackRock, Citi, RBC and Euronext (company claim, use unstated). [Captide](../vendors/captide.md) names only banks. [SEC EDGAR APIs](../vendors/sec-edgar-apis.md) is rated 4 on source-of-record status, not on documented fund use.
- **Unsourced ownership:** [Fintel](../vendors/fintel.md), [WhaleWisdom](../vendors/whalewisdom.md), [2iq Research](../vendors/2iq-research.md), [sec-api.io](../vendors/sec-api-io.md) and [Last10K](../vendors/last10k.md) have no ownership sourced. Last10K stays `status: unverified`. Calcbench's HQ conflicts between aggregator profiles ([Calcbench](../vendors/calcbench.md)).
- **Conflicting figures:** [2iq Research](../vendors/2iq-research.md) WRDS history from 1988 against an AWS average of 12 years and origination in 2013. [Captide](../vendors/captide.md) coverage differs by date (2.5M+ documents, 2.5M+ filings, 7.5M+ files). The [XBRL US API](../vendors/xbrl-us-api.md) page lists access for Sole Practitioners while the grant text excludes them, and its commercial-use terms are unclear.
- **AI-use terms:** `unverified` for all vendors except [Intelligize](../vendors/intelligize.md) (restricted; vendor says no third-party model training), [Last10K](../vendors/last10k.md) (restricted; terms bar automated access, AI not named) and [Captide](../vendors/captide.md) (no-training company statement). Terms pages for [sec-api.io](../vendors/sec-api-io.md) (404) and [WhaleWisdom](../vendors/whalewisdom.md) (404) could not be retrieved.
- **Weakly sourced pages:** [Audit Analytics](../vendors/audit-analytics.md) delivery and history rest on search summaries because vendor pages returned 403/404. [Verity](../vendors/verity.md) pricing and terms are unverified (403).
- **Possible mis-categorisation:** [Captide](../vendors/captide.md) is a filings-to-LLM API and its page compares it to Daloopa and Financial Datasets. [research-qa](../categories/research-qa.md) or [fundamentals-estimates](../categories/fundamentals-estimates.md) could fit as secondary categories. [Intelligize](../vendors/intelligize.md) is aimed at disclosure drafting and deal precedent, and [Audit Analytics](../vendors/audit-analytics.md) is accounting-quality data, but both fit the category definition as filing-derived analytics. [Calcbench](../vendors/calcbench.md) could carry [fundamentals-estimates](../categories/fundamentals-estimates.md) as a secondary category.
- **Category size:** 13 vendors, under the <20 guideline. No subcategories are defined.
