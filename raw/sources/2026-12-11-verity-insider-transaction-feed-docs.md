URL: https://feeds-techdocs.insiderscore.com/insider_transaction_feed/insider_transaction_feed.html
Retrieved: 2026-12-11
Good for: delivery (daily files), history depth, point-in-time, fields, scoring of VerityData insider feed

Insider Transaction Feed documentation (VerityData / InsiderScore tech docs). Updated daily via two files (inserts, and edits to previously disclosed transactions). Standard database runs from December 2003 to current. Point-in-time samples go back to 2009 (files dated back to 2004); transaction-field accuracy reliable from 2009-01-01, company-field accuracy from 2010-05-01. Point-in-time data is a "delta" file combining inserts and edits with an "as of" column showing when each row would have been available; a single file with all deltas for the sample timeframe is available. Some fields (sector, mcap, insider_iq, score) are not point-in-time accurate.
Fields: ticker, CUSIP, company, sector, market cap; insider name, CIK, title, age; filing/transaction dates, code, shares, value, price, shares owned, percent change; 10b5-1 plan details; option details; flags (departing, short swing, margin, Form 4/A); txnid, edit action, as-of date.
Score: "Verity's proprietary transaction score ranging from +4 (most positive) to -4"; 10b5-1 transactions are not scored.
Coverage: open-market purchases (P), open-market sells (S), option exercise-and-sell (M); base file excludes plain Exercise transactions. Documentation navigation lists an API and an MCP connector, but the page does not describe them.
