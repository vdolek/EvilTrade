# Brokers that permit fully automated retail trading, and their cost per order size

- Run: 20261212T0600_Brokers-Permitting-Automated-Retail
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-049, Q-039   Decisions: D4, D1
- Research question: Which brokers open to a Czech resident explicitly permit fully automated retail trading through an API, and what is their all-in cost per order and per year for UCITS ETF orders of 2 000, 5 000, 50 000 and 100 000 CZK?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: Only a handful of brokers serving Czech residents both offer an
  official order API to retail clients and permit automated trading in their terms. Expected
  list: Interactive Brokers Ireland (TWS API, Web API; explicitly marketed for automated
  strategies), and by extension Lynx (an introducing broker whose accounts sit at IBKR Ireland,
  so the IBKR API should work, but Lynx's own terms may restrict it); Saxo (OpenAPI, but live
  retail access may need an application and the 0.15 % custody fee plus VAT hurts a
  buy-and-hold core); possibly Freedom24 (Tradernet API) and eToro (public API since 2025) with
  unclear terms or high costs. Brokers expected to be ruled out: Trading 212 (prohibits
  "Algorithmic Trading", run 20261211T1200), Degiro (prohibits automated tools, run
  20261210T0900), XTB (API off since March 2025), Fio, Revolut, Trade Republic, Scalable,
  Portu (no order API for retail). Cost: below about 50 000 CZK every API-permitting broker
  costs much more per ETF order than Trading 212 because of fixed minimums (IBKR Tiered
  EUR 1.25 plus Xetra exchange and clearing fees, i.e. about 1.5 % to 2 % of a 2 000 CZK order
  one way); at 50 000 to 100 000 CZK IBKR Tiered falls to about 0.05 % to 0.07 % one way, below
  Trading 212's 0.15 % FX per side on a CZK account. Market data: a month-end rule can use free
  end-of-day data, so the IBKR data subscription and the USD 500 data threshold need not bind.
  Expected conclusion: a fully automated bot is cost-feasible only at IBKR (or Lynx) and only
  from roughly 20 000 to 50 000 CZK; the test account must be passive or human-informed at
  Trading 212.
- Why this prior: runs 20261210T0900 and 20261210T1800 (reviewed) read IBKR, Lynx, Degiro,
  Fio, XTB and Saxo price lists and found the minimums; run 20261211T1200 (reviewed) found the
  Trading 212 prohibition; my background knowledge says IBKR openly markets its API for
  automated trading and that Saxo, eToro and Freedom24 have public APIs, but their terms for
  retail automation are unverified.
- What would refute or change it: (1) IBKR's client agreement or API terms restricting
  automated retail trading (for example requiring notification or professional status);
  (2) a broker serving Czech residents with an order API, explicit permission for automation
  and no fixed minimum per order (that would reopen full automation at test size);
  (3) IBKR Xetra exchange and clearing fees or a minimum-activity/inactivity fee materially
  larger than assumed; (4) Lynx terms forbidding API use, or Saxo minimums that rule it out.
- Search plan: official price lists, client agreements, API terms and developer pages of
  IBKR Ireland (commissions Europe incl. third-party fees, market data, customer agreement,
  API terms), Lynx (price list, API page, terms), Saxo (OpenAPI developer portal, live access
  for retail, commissions, custody), Freedom24 (fees, API), eToro (API portal and terms),
  Alpaca (EU availability), Revolut, Trade Republic, Scalable Capital, Fio e-Broker (API).
  Key terms: "algorithmic trading", "automated trading", "API", "personal use", "third-party
  application". Opposite-answer searches: "Interactive Brokers prohibits automated trading
  retail", "IBKR API account restriction small account", "zero commission broker API Europe
  automated trading allowed" (looking for a no-minimum broker that permits automation).
  Calculations with `data/` script and `tools/benchmark.py --grid`.

## TL;DR
_In progress._
