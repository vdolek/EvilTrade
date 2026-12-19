# Quote archive (run 20261219T0900_Bot-Operational-Core-Build-or-Defer)

All accessed 2026-12-19 (Europe/Prague morning) from the raw HTML, Markdown or PDF text with curl
and pdftotext, not from a tool summary. Short excerpts for verification (fair quotation).

**[1] Interactive Brokers, Client Portal User Guide, "About Paper Trading Accounts" (last updated October 22, 2026)**
https://www.ibkrguides.com/clientportal/aboutpapertradingaccounts.htm — "How Paper Trading Accounts Work" and "Limitations".
> "A paper trading account will not be opened until your account has been funded."
> "Trades entered into a paper trading account will not actually execute on any exchange or settle at a clearing house. However, the simulated price of the executions will be determined by real market prices and sizes."
> "Trading permissions, market data subscriptions, base currency, and other account configurations are the same as specified for your regular account."
> "All paper trading accounts start with USD 1,000,000 of paper trading Equity with Loan Value … You may reset your paper cash equity at any time in Client Portal to up to five times your production account's value."
> "Paper Accounts may be closed due to inactivity."
> Limitations: "Fills are simulated from the top of the book; no deep book access." "Stops and other complex order types are always simulated in paper trading, which may result in slightly different behavior from a production account." "The trade simulator will reject the remainder of any exchange-directed market order that partially executes." "Only existing clients can request a Paper Trading Account."
Rows #1, #2, #3.

**[2] Interactive Brokers, TWS API documentation, "TWS API Limitations" (served Markdown)**
https://interactivebrokers.com/docs/tws-api/doc/notes-limitations/tws-api-limitations.md — section "Paper Trading".
> "If your regular trading account has been approved and funded, you can use your Account Management page to open a Paper Trading Account …"
> "Please be aware that the Paper Trading Environment relies on more simulated technologies than the Live trading environment. As a result, certain behavior such as order execution may vary"
Row #4.

**[3] Interactive Brokers, Web API documentation, "Trading Access for Individuals" (served Markdown)**
https://www.interactivebrokers.com/docs/web-api/trading/getting-started/trading-access-for-individuals.md — whole page.
> "Whether accessing a live account or its associated simulated paper account, the live account must be fully open and funded. The live account must also be of the "IBKR Pro" type."
Row #4.

**[4] Trading 212 Public API (v0) reference, "Key Concepts" / General Information and Rate Limiting**
https://docs.trading212.com/api/section/general-information/key-concepts — "General Information", "API Environments", "API Limitations", "Function-Specific Limits".
> "This API is currently in beta and is under active development."
> "Paper Trading (Demo): https://demo.trading212.com/api/v0 Live Trading (Real Money): https://live.trading212.com/api/v0"
> "Order execution: Orders can be executed only in the primary account currency Multi-currency: Multi-currency accounts are not currently supported through the API. Meaning your account, position and result values in the responses will be in the primary account currency."
> "there is a maximum of 50 pending orders allowed per ticker, per account."
Rows #5, #6.

**[5] Trading 212 Public API reference, "Place a Market order"**
https://docs.trading212.com/api/orders/placemarketorder — request description.
> "Important: In this beta version, this endpoint is not idempotent . Sending the same request multiple times may result in duplicate orders. Rate limit: 50 req / 1m0s"
> "If placed when the market is closed, the order will be queued to execute when the market next opens."
Row #6.

**[6] Trading 212 Public API reference, "Orders" and "Place a Limit order"**
https://docs.trading212.com/api/orders/placelimitorder and https://docs.trading212.com/api/orders
> Limit: "Important: In this beta version, this endpoint is not idempotent . Sending the same request multiple times may result in duplicate orders. Rate limit: 1 req / 2s"
> Orders list: "Retrieves a list of all orders that are currently active … Rate limit: 1 req / 5s"; "The API currently only supports placing orders by QUANTITY."
Row #6.

**[7] Commission Delegated Regulation (EU) 2017/589 (RTS 6), text "as adopted by EU", legislation.gov.uk (third-party copy; EUR-Lex original refused the request, search log #9)**
https://www.legislation.gov.uk/eur/2017/589/article/{5,7,8,12,15,17}/adopted
> Art. 7(1): "testing … is undertaken in an environment that is separated from its production environment and that is used specifically for the testing and development of algorithmic trading systems and trading algorithms."
> Art. 8: "Before deployment of a trading algorithm, an investment firm shall set predefined limits on: (a) the number of financial instruments being traded; (b) the price, value and numbers of orders; (c) the strategy positions; and (d) the number of trading venues to which orders are sent."
> Art. 12(1): "An investment firm shall be able to cancel immediately, as an emergency measure, any or all of its unexecuted orders … (‘kill functionality’)."
> Art. 15(1): "(a) price collars … (b) maximum order values … (c) maximum order volumes … (d) maximum messages limits"; 15(3): "After a pre-determined number of repeated executions, the trading system shall be automatically disabled until re-enabled by a designated staff member."
> Art. 17(3): "The investment firm shall reconcile its own electronic trading logs with information about its outstanding orders and risk exposures as provided by … its brokers …"
Row #7.

**[8] Financial Conduct Authority, "Algorithmic Trading Compliance in Wholesale Markets", February 2018 (cover: "November 2026 update: This review is historical")**
https://www.fca.org.uk/publication/multi-firm-reviews/algorithmic-trading-compliance-wholesale-markets.pdf — para. 3.8 (p. 13) and the "Poor practice" box after para. 6.12.
> 3.8: "Well defined and understood deployment procedures are critical to reduce the risks of errors in algorithmic trading, such as those faced by Knight Capital Group in 2012."
> Poor practice: "Firms who conduct basic testing of their algorithmic trading strategies which only assess operational efficiency and focus on considerations such as their performance against certain benchmarks or the profit and loss of the strategy."
Row #8.

**[9] U.S. SEC, In the Matter of Knight Capital Americas LLC, Release No. 34-70694, 16 October 2013**
https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf — paras. 14, 15, 16, 26, 27.
> 14: "Knight did not retest the Power Peg code after moving the cumulative quantity function to determine whether Power Peg would still function correctly if called."
> 15: "Knight did not have a second technician review this deployment … Knight had no written procedures that required such a review."
> 16: "this server continuously sent child orders, in rapid sequence, for each incoming parent order without regard to the number of share executions Knight had already received"
> 27: "Knight did not have supervisory procedures concerning incident response."
Row #9.

**[10] Yuan, D. et al., "Simple Testing Can Prevent Most Critical Failures: An Analysis of Production Failures in Distributed Data-Intensive Systems", 11th USENIX OSDI, 2014**
https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-yuan.pdf — section 1 (p. 1–2) and Table 4.
> "almost all (92%) of the catastrophic system failures are the result of incorrect handling of non-fatal errors explicitly signaled in software."
> "in 58% of the catastrophic failures, the underlying faults could easily have been detected through simple testing of error handling code."
> "that 77% of the failures can be reproduced by a unit test." ; "We studied 198 randomly sampled, real world failures reported on five popular distributed data-analytic and storage systems"
Row #10.

**[11] Yu, X. et al., "Can AI Make Money in Crypto? Measuring the Gap from Backtests to Real Markets", arXiv:2609.34510v1, 28 Sep 2026**
https://arxiv.org/pdf/2609.34510 — section 4.3 "Backtest, paper and live trading comparison", "Live execution discrepancies", section 4.4.
> "Three of the four methods achieve lower cumulative returns in live trading, with the paper-to-live return gap reaching 6.38 pp."
> "the average price difference increases from approximately 0.31‰ in paper trading to 1.86‰ in live trading, an increase of nearly 6×."
> "none of the deployed methods outperforms the market, and all exhibit negative alpha."
Row #11.

**[12] López de Prado, M., "The 10 Reasons Most Machine Learning Funds Fail", version of 27 January 2018 (third-party copy hosted by GARP; original SSRN abstract 3104816)**
https://www.garp.org/hubfs/Whitepapers/a1Z1W0000054x6lUAA.pdf — "Solution #1: The meta-strategy paradigm", p. 4.
> "If you have been asked to develop ML strategies on your own, the odds are stacked against you. It takes almost as much effort to produce one true investment strategy as to produce a hundred, and the complexities are overwhelming: data curation and processing, HPC infrastructure, software development, feature analysis, execution simulators, backtesting, etc."
Row #12.

**[13] Own: prototype and tests** — `core_prototype/core.py`, `core_prototype/test_core.py`, output in `core_prototype/test_output.txt`. Row #13.

**[14] Own: effort estimate** — `effort.md`. Row #14.

Perspective only (not in Key findings, practitioner opinion): Longmore, K., "Don't Over-Engineer your Trading Business… Make Money Instead", Robot Wealth, 14 June 2025, https://robotwealth.com/dont-over-engineer-your-trading-business-make-money-instead/
> "Do not build technology you don't need yet! … The problem is painfully simple: you don't know what you need until you start trading."
