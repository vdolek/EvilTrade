# Minimum account size per candidate strategy, and parallel small test accounts

- Run: 20261215T1500_Min-Account-Size-Parallel-Tests
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Q-091   Decisions: D6, D5, D1 (also D4, D3)
- Research question: What is the minimum sensible account size for each candidate active
  strategy (contract sizes, minimum fees, leverage limits, diversification, data costs), can
  several strategies be tested in parallel on small accounts of 1 000 to 5 000 CZK each, and
  what test size and scaled size should the research recommend for the user to confirm?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. Minimum sensible sizes differ by an order of magnitude per family: (a) ETF or single-stock
     rules at a zero-commission broker with fractions (Trading 212) are cost-feasible from about
     1 000 CZK, but live automation there is not permitted, so an autonomous version needs IBKR,
     where minimum commissions (about EUR 1.25 per order) and the USD 500 market-data threshold
     push the sensible size to roughly 20 000 to 50 000 CZK; (b) spot crypto at a MiCA venue is
     feasible from a few thousand CZK (tiny minimum order sizes) but fees of 0.4 % to 0.8 % a side
     dominate at that size; (c) any index-futures strategy needs at least about 100 000 to
     150 000 CZK so that one micro contract is not more than about 1x to 1.5x leverage, i.e. it is
     at or above the user's maximum; (d) options strategies do not fit at all except
     defined-risk spreads.
  2. Several parallel 1 000 to 5 000 CZK tests can validate **mechanics** (order flow, fills,
     reconciliation, tax records) and measured costs per fill, but not profitability; they do not
     help the edge question and they add trials to the trial register (D6 A1), so parallel tests
     are useful only for mechanics of strategies that have already passed the historical gate.
     Expected: only spot crypto and the Trading 212 demo/inform designs fit the user's test size;
     futures cannot be tested live at any test size.
  3. Recommendation expected: since today's earlier runs (unreviewed) found no family with a
     reachable net edge, the research should recommend **no scaled active account yet**; if the
     user wants a mechanics test anyway, one account of about 5 000 CZK (or the Trading 212 demo,
     cost 0) rather than several, and a scaled size of 50 000 CZK only for a strategy that passes
     the historical gate, with a hard loss limit.
- **Why this prior:** reviewed runs found that the 1 000 to 5 000 CZK test can only check
  mechanics (D6, U-7), that IBKR minimums bite below about 30 000 CZK per order (D4), and the
  unreviewed runs of today (20261215T0300, T1200) report one FSXE contract at about 149 000 CZK
  and IBKR data off below USD 500. Risk-of-ruin theory says that with a fixed contract size and a
  small account, one loss streak ends the test.
- **What would refute or change it:** (a) a broker accessible to a Czech resident offering
  index exposure in units much smaller than a micro future without CFD-type risk (for example
  fractional futures, nano contracts, or exchange-traded micro products in the EU), which would
  lower the futures minimum to the test size; (b) IBKR or another autonomous-API broker without
  meaningful minimum fees or data thresholds; (c) evidence that small live samples can measure
  cost per fill precisely enough in a few dozen trades, making several parallel tests clearly
  worth it; (d) evidence that parallel strategy tests do not inflate false discoveries when
  pre-registered (which would weaken my "adds trials" argument).
- **Search plan:**
  - Official contract specs and margins: Eurex FSXE / Micro-DAX, CME MES/MNQ and the newer
    "micro" or "nano" products (e.g. CME Micro Bitcoin, Coinbase Derivatives nano), IBKR margin
    pages, IBKR account minimums (margin account equity, futures permission), ESMA leverage
    limits (CFD product intervention, for comparison only).
  - Venue minimums: Trading 212 minimum order and fractional rules, Kraken Pro minimum order
    sizes, Coinmate minimums and fees, IBKR minimum commissions for ETFs and crypto.
  - Peer-reviewed or textbook sources on risk of ruin and position sizing (Kelly 1956; MacLean,
    Thorp and Ziemba on fractional Kelly), on the minimum track record length (Bailey and
    López de Prado), and on multiple testing (Harvey and Liu; deflated Sharpe ratio).
  - Statistics of measuring trading costs: how many fills are needed to estimate slippage with
    useful precision (own calculation from measured spread dispersion where available).
  - Counter-searches: "small account futures fractional EU retail", "nano futures Europe retail",
    "multiple strategies small accounts diversification benefit", evidence that small live tests
    are informative ("paper trading vs live slippage difference").
  - Benchmark: `tools/benchmark.py` grid and `--project` for the minimum size per family,
    exemption 0 for derivatives.
