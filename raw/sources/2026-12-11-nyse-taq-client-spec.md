URL: https://www.nyse.com/publicdocs/nyse/data/Daily_TAQ_Client_Spec_v3.3.pdf
Retrieved: 2026-12-11
Good for: delivery method, file timing, timestamp precision (spec v3.3 dated May 20, 2020; may be superseded)
Also: https://www.nyse.com/market-data/historical (product list page, fetched 2026-12-11; lists Daily TAQ, exchange TAQ products, "NYSE Historical data now available via AWS Cloud"; no customer or licence text on the page) and https://wrds-www.wharton.upenn.edu/pages/about/data-vendors/nyse-trade-and-quote-taq/ (WRDS lists "Trade & Quote Daily Product" 09/10/2003 - present and millisecond TAQ products taqm_2003..taqm_2026; pricing questions go to datasales@nyse.com).

Spec v3.3, May 20, 2020:
- Data "derived from the output of the CTA and UTP SIPs (Tape A, Tape B, and Tape C)". "The SIP data is published between 4:00am-8:00pm every trading day."
- "The NYSE Daily TAQ archive goes back to 1993."
- "Customers can obtain a license to access specified months of historical data, or a license for ongoing access to the current Daily TAQ files. SFTP protocol is required for file transport."
- "The Daily TAQ files can be downloaded via SFTP on the NYSE Managed File Transfer (MFT) Site". "All Daily TAQ files are compressed using gzip."
- Typical availability (US Eastern, estimates): Trades 8:30 PM (deadline 9:00 PM); Quotes 9:00 PM (deadline 2:00 AM); NBBO 8:30 PM (deadline 11:00 PM). Quotes ~17 GB compressed, ~682 MM records/day; Trades ~649 MB, ~25 MM records.
- Historical dates: Master/Trades/Quotes 1/1/1993-; NBBO 9/10/2003-; LULD files 4/8/2013-; CTA/UTP Admin 2/28/2011-.
- Timestamps: UTP nanoseconds from October 24, 2016; CTA microseconds from that date, nanoseconds from September 18, 2017.
