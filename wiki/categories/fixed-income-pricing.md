---
name: Fixed Income Pricing & Trade Data
slug: fixed-income-pricing
cluster: credit-fixed-income
csv_label: Fixed Income Pricing & Trade Data
vendor_count: 9
last_verified: 2026-12-11
---

## Definition

Evaluated bond prices, dealer quotes, and post-trade reporting (TRACE, EMMA) for corporates, munis and structured products.

## Landscape

| Vendor | One-liner | Status | Direct? | Via | Rating |
|---|---|---|---|---|---|
| [Bloomberg BVAL](../vendors/bloomberg-bval.md) | Evaluated-pricing service for fixed income and OTC derivatives, run by Bloomberg as a product of Bloomberg | subsidiary | true | [Bloomberg](../vendors/bloomberg.md) | 5 |
| [ICE Pricing & Reference Data](../vendors/ice-pricing-reference-data.md) | Evaluated-pricing service for fixed income, giving end-of-day and intraday (Continuous Evaluated Pricing,… | subsidiary | true | — | 4 |
| [LSEG Pricing Service](../vendors/lseg-pricing-service.md) | Evaluated-pricing service for fixed income, derivatives and bank loans, sold by LSEG (formerly the Refinitiv… | subsidiary | true | [LSEG](../vendors/lseg.md) | 4 |
| [FINRA TRACE](../vendors/finra-trace.md) | Post-trade reporting and dissemination system for over-the-counter US bond trades, run by FINRA, the… | public-good | true | [CRSP / WRDS](../vendors/crsp-wrds.md) | 3 |
| [MarketAxess CP+](../vendors/marketaxess-cp.md) | Algorithmic bond-pricing engine from MarketAxess that produces real-time two-sided prices for corporate,… | subsidiary | true | [FactSet](../vendors/factset.md), [S&P Global](../vendors/sp-global.md) | 3 |
| [MSRB EMMA](../vendors/msrb-emma.md) | Public repository and data service for US municipal securities, run by the Municipal Securities Rulemaking… | public-good | true | — | 3 |
| [S&P Global Evaluated Bond Pricing](../vendors/sp-global-evaluated-bond-pricing.md) | Evaluated-pricing service for corporate, sovereign, agency, municipal and securitized bonds, sold by S&P… | subsidiary | true | — | 3 |
| [SOLVE](../vendors/solve.md) | Parsed dealer-quote and dealer-run dataset for fixed income, covering corporate bonds, municipals, loans,… | independent | true | — | 3 |
| [Tradeweb Ai-Price](../vendors/tradeweb-ai-price.md) | Machine-learning evaluated-pricing service for US corporate and municipal bonds, run by Tradeweb Markets | public | true | — | 3 |

## Aggregator vs direct

As of 2026-12-11, every pricing service in this category can be licensed direct from its source. Through an aggregator, the picture is narrower:

- **The four evaluated pricers are each tied to a house platform.** [Bloomberg BVAL](../vendors/bloomberg-bval.md) is sold through Bloomberg ([Bloomberg](../vendors/bloomberg.md)). [LSEG Pricing Service](../vendors/lseg-pricing-service.md) is sold through LSEG ([LSEG](../vendors/lseg.md)). [ICE Pricing & Reference Data](../vendors/ice-pricing-reference-data.md) and [S&P Global Evaluated Bond Pricing](../vendors/sp-global-evaluated-bond-pricing.md) are sold through their owners' own data businesses. The pilot sourced no cross-distribution of one house's evaluated prices through another's terminal.
- **Algorithmic and pre-trade data travels further.** [MarketAxess CP+](../vendors/marketaxess-cp.md) is distributed via [FactSet](../vendors/factset.md). [S&P Global](../vendors/sp-global.md) agreed to integrate it into S&P's evaluated pricing (release of 2024-10-31); the go-live is unconfirmed. [Tradeweb Ai-Price](../vendors/tradeweb-ai-price.md) and [SOLVE](../vendors/solve.md) are sold direct, and the pilot found no aggregator listing for either.
- **Regulatory trade data is direct and cheap.** [FINRA TRACE](../vendors/finra-trace.md) and [MSRB EMMA](../vendors/msrb-emma.md) sell feeds and historical files under their own agreements, at fees far below terminal pricing (TRACE real-time feed $1,500/month; EMMA real-time trade feed $11,000/year, per their pages). Most funds receive them embedded in terminals and pricing services. TRACE history is also on WRDS ([CRSP / WRDS](../vendors/crsp-wrds.md)).
- No Snowflake or Databricks Marketplace listing was sourced for any vendor in this category.

## How to evaluate

1. **Coverage that matches your book.** Counts are not comparable across vendors. Every vendor page records conflicting figures by source and date, so test on your own CUSIP/ISIN list.
2. **Transparency per price.** Ask how each price is graded and which inputs it used: BVAL Score ([Bloomberg BVAL](../vendors/bloomberg-bval.md)), input disclosure, and single-quote fallbacks. The 2023 SEC order against Bloomberg over undisclosed single-broker-quote prices shows why this matters.
3. **Timing.** End of day versus intraday versus real-time. ICE CEP and CP+ are sourced as intraday or real-time; Ai-Price's refresh interval is unverified. Check the interval against your NAV and risk timetable.
4. **Licence scope.** Check display vs non-display use and redistribution, and, for AI work, whether prices may feed LLM or agent workflows. Every page in this category has `ai_use_terms: unverified`, so this is a negotiation point.
5. **Regulatory fit.** Look for valuation-support packages, such as the Rule 2a-5 materials (sourced for [LSEG Pricing Service](../vendors/lseg-pricing-service.md)), and for SOC 1 reports.

## Adjacent categories

- [CDS, Loans & Ratings Data](cds-loans-ratings.md)

## Flags

- **Rating cap (pilot, 2026-12-11):** the `hf_traction: unverified` cap holds FINRA TRACE and MSRB EMMA, the sources of record for US bond and muni prints, at 3. No cached source names a hedge-fund subscriber. The curator to decide whether to source adoption or amend the rule for public-good sources.
- **Coverage counts conflict** on most pages (for example ICE 2.5M / 2.9M / ~3M; S&P 1.2M vs 2.9M; CP+ 290k vs 40k). None are reconciled.
- **AI-use terms** are unverified for every vendor in the category.
- The seed "SolveBlock" term is unconfirmed: see [SOLVE](../vendors/solve.md).
