---
name: CDS, Loans & Ratings Data
slug: cds-loans-ratings
cluster: credit-fixed-income
csv_label: CDS, Loans & Ratings Data
vendor_count: 11
last_verified: 2026-12-11
---

## Definition

CDS pricing, leveraged-loan pricing and news, credit ratings feeds, distressed/credit intelligence and structured-credit cash-flow models.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Fitch Solutions ratings data](../vendors/fitch-solutions-ratings-data.md) | Licensed credit-ratings dataset from Fitch Ratings, sold by Fitch Solutions, the data and analytics arm of… | subsidiary | true | [FactSet](../vendors/factset.md) | 4 |
| [Intex](../vendors/intex.md) | Cashflow-model and analytics provider for securitized debt (RMBS, ABS, CMBS, CLO), selling deal models… | independent | true | — | 4 |
| [LSTA loan market data](../vendors/lsta-loan-market-data.md) | Trade-association publisher of syndicated-loan market statistics: secondary trading and settlement data,… | public-good | true | — | 4 |
| [Moody's ratings data](../vendors/moodys-ratings-data.md) | Credit-ratings data licence for Moody's Ratings (the former Moody's Investors Service) opinions on… | subsidiary | true | [S&P Global](../vendors/sp-global.md), [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [Morningstar DBRS](../vendors/morningstar-dbrs.md) | Credit rating agency and ratings-data product line, sold by Morningstar as its Morningstar Credit segment,… | subsidiary | unverified | — | 4 |
| [Octus](../vendors/octus.md) | Credit-intelligence service covering leveraged loans, high-yield bonds, private and distressed credit: news,… | acquired-pending | unverified | — | 4 |
| [S&P Global CDS pricing](../vendors/sp-global-cds-pricing.md) | Independent CDS pricing and liquidity service covering single names, credit indices, tranches, options and… | subsidiary | true | — | 4 |
| [S&P Global loan pricing](../vendors/sp-global-loan-pricing.md) | Loan-pricing service giving bid-offer composite and evaluated prices, liquidity measures and analytics for… | subsidiary | true | — | 4 |
| [S&P Global Ratings data](../vendors/sp-global-ratings-data.md) | Credit-ratings dataset covering issuer- and security-level ratings from S&P Global Ratings, sold as… | subsidiary | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 4 |
| [Moody's EDF-X](../vendors/moodys-edf-x.md) | Probability-of-default platform from Moody's Analytics that pre-calculates default measures (Expected Default… | subsidiary | true | [Snowflake Marketplace](../vendors/snowflake-marketplace.md) | 3 |
| [Trepp](../vendors/trepp.md) | Data, analytics and software provider for commercial mortgage-backed securities (CMBS), commercial real… | acquired-pending | unverified | — | 3 |

## Aggregator vs direct

As of 2026-12-11, all eight vendors in this category sell direct; [Octus](../vendors/octus.md) is the one exception on the register, with `direct: unverified` (its page says it is sold directly, but the flag is not confirmed). Third-party distribution is narrower than for evaluated bond pricing:

- **Ratings are the most bundled dataset.** [Moody's ratings data](../vendors/moodys-ratings-data.md) is offered on [Snowflake Marketplace](../vendors/snowflake-marketplace.md) (Moody's release of 2026-11-24). Its page also records historical redistribution through [S&P Global](../vendors/sp-global.md)'s Capital IQ Xpressfeed (2014) and Morningstar (2013), neither re-verified. [S&P Global Ratings data](../vendors/sp-global-ratings-data.md) is sold direct and named among S&P datasets on Snowflake Marketplace (2025-11-18 release). [Fitch Solutions ratings data](../vendors/fitch-solutions-ratings-data.md) is sold direct and integrated into [FactSet](../vendors/factset.md) workstations (2013 report; current availability not rechecked).
- **S&P loan and CDS pricing are direct S&P products with no confirmed third-party route.** [S&P Global loan pricing](../vendors/sp-global-loan-pricing.md) is also delivered inside Capital IQ Pro and lists an S&P Global Marketplace dataset, but only the title was readable. [S&P Global CDS pricing](../vendors/sp-global-cds-pricing.md) is listed on S&P's own marketplace; a Snowflake release (2024-10-09) appears only in search snippets, so no Snowflake channel is recorded.
- **Structured-credit and loan-market data travels as an embedded engine or direct publication.** [Intex](../vendors/intex.md) is embedded in Aladdin, [FactSet](../vendors/factset.md), MSCI, ICE and others, but the page records this as integration, not resale, so no aggregator route is set. [LSTA loan market data](../vendors/lsta-loan-market-data.md) is published by the trade association; no API, feed or marketplace listing was found.
- **Credit intelligence has a Snowflake and Databricks route, unconfirmed.** [Octus](../vendors/octus.md) offers Snowflake and Databricks data shares, REST APIs and an MCP connector. Whether it is a marketplace listing, as opposed to direct shares, was not confirmed. [LSEG](../vendors/lseg.md) agreed to acquire it (announced 2026-10-22; not closed), which could change distribution.
- No Databricks Marketplace listing, WRDS or Nasdaq Data Link route was sourced for any vendor here.

## How to evaluate

1. **Match the dataset to the job.** Ratings ([Moody's ratings data](../vendors/moodys-ratings-data.md), [S&P Global Ratings data](../vendors/sp-global-ratings-data.md), [Fitch Solutions ratings data](../vendors/fitch-solutions-ratings-data.md)) are reference inputs. Pricing ([S&P Global CDS pricing](../vendors/sp-global-cds-pricing.md), [S&P Global loan pricing](../vendors/sp-global-loan-pricing.md)) is for marks and trading. [Intex](../vendors/intex.md) models deal cashflows, and [Octus](../vendors/octus.md) is news and analysis. These are not substitutes, so budget each separately.
2. **Check whether you already receive it bundled.** Many buyers get ratings through a terminal or reference-data feed. [Moody's ratings data](../vendors/moodys-ratings-data.md) says to buy direct for Snowflake-native workflows or regulatory attributes, and via a vendor when ratings are a minor input. Check Intex and rating-agency entitlements in your [FactSet](../vendors/factset.md) contract before buying direct.
3. **History and delivery format.** Test history depth against your backtests: S&P CDS history runs from 2001 for single names, 2004 for indices (company brochure, [S&P Global CDS pricing](../vendors/sp-global-cds-pricing.md)). S&P ratings packages go back to 1922 (2012 company claim, [S&P Global Ratings data](../vendors/sp-global-ratings-data.md)). History for Moody's, Fitch, Intex and LSTA is unverified. Point-in-time handling is `unverified` on every page.
4. **Latency and coverage claims.** [S&P Global CDS pricing](../vendors/sp-global-cds-pricing.md) lists EOD through live feeds, and [S&P Global loan pricing](../vendors/sp-global-loan-pricing.md) is intraday. [LSTA loan market data](../vendors/lsta-loan-market-data.md) is periodic or EOD, with quarter-end indicative prices. Counts are company claims and conflict on some pages (loan pricing: 6,000, 6,700 and 8,000+), so test on your own names.
5. **Licence scope and AI use.** Moody's terms (2024-10) bar copying, redistribution and storage without consent and do not address AI. Fitch's Nexus MCP is for clients with existing entitlements, and an unverified third-party claim says Fitch's terms bar AI input. S&P ratings are on the AI Data Portal (from 2026-09-28) with no AI licence terms stated. Octus's MCP connector terms are unverified. Treat AI rights as a negotiation point.

## Adjacent categories

- [Fixed Income Pricing & Trade Data](fixed-income-pricing.md)

## Flags

- **Pending deal, Octus (as of 2026-12-11):** [LSEG](../vendors/lseg.md) agreed to acquire [Octus](../vendors/octus.md) for $3.535B cash (announced 2026-10-22; close expected H1 2027; `verify_after: 2027-07-01`). Status is `acquired-pending`. The page notes that the LSEG parent page does not yet list it.
- **Pending deal, Trepp:** Fitch Group announced an agreement on 2026-04-30 to acquire Trepp into Fitch Solutions (about USD 1 billion per Baker McKenzie). It expected a Q2 2026 close, but searches on 2026-12-11 found no closing announcement. Treat as agreed, not closed ([Fitch Solutions ratings data](../vendors/fitch-solutions-ratings-data.md)).
- **Ratings evidence:** all eight vendors are rated 4. `hf_traction` is `unverified` on seven of the eight pages, and [Octus](../vendors/octus.md) cites only the acquirer's statement of hedge-fund use, with no named funds. Per the rubric, `hf_traction: unverified` caps the rating at 3, so the 4s on these seven pages should be reviewed. [Intex](../vendors/intex.md) and [LSTA loan market data](../vendors/lsta-loan-market-data.md) rest on source-of-record or embedding status, not direct fund use.
- **AI-use terms:** unverified on [Intex](../vendors/intex.md), [LSTA loan market data](../vendors/lsta-loan-market-data.md), [Octus](../vendors/octus.md), both S&P pricing pages and [S&P Global Ratings data](../vendors/sp-global-ratings-data.md). [Moody's ratings data](../vendors/moodys-ratings-data.md) is unverified, with the terms silent on AI. [Fitch Solutions ratings data](../vendors/fitch-solutions-ratings-data.md) is negotiated, with a conflicting unverified third-party claim.
- **Conflicting figures:** [S&P Global loan pricing](../vendors/sp-global-loan-pricing.md) coverage counts differ by date (6,000 / 6,700 / 8,000+) and are not reconciled. S&P product pages returned 403 to the fetcher, so several S&P details (CDS URL, Snowflake channel, loan pricing marketplace listing) are search-snippet only.
- **Label and scope questions:** "LPC / LCD" on [S&P Global loan pricing](../vendors/sp-global-loan-pricing.md) is unresolved; LCD is not shown to be this product. "RatingsDirect" on [S&P Global Ratings data](../vendors/sp-global-ratings-data.md) is unsourced. The S&P ratings product URL in the register points to the Ratings division site, not the RatingsXpress page. Whether LSTA's `public-good` status is correct is unconfirmed.
- **Possible mis-categorisation:** [Octus](../vendors/octus.md) is mostly news, analysis and AI-assisted credit research, so it may fit [News & Sentiment](news-sentiment.md) or [Transcripts & Research Search](transcripts-research-search.md) as a secondary category. [Intex](../vendors/intex.md) is a cashflow-model engine that could also sit in [Fixed Income Pricing & Trade Data](fixed-income-pricing.md) or [Risk & Factor Models](risk-factor-models.md). These are suggestions; no page proposes them.
- **Category size:** 8 vendors, under the <20 guideline; no subcategories are defined.
