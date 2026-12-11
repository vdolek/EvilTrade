# Trading 212 Public API in practice for a Czech resident

- Run: 20261211T1200_Trading212-API-In-Practice
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-038, Q-010   Decisions: D4, D1
- Research question: Can a Czech resident run an automated low-frequency strategy (or automated passive investing) on the Trading 212 Public API: EUR primary currency, order types, fractional minimums, rate limits, terms on automation, and risk that the beta is withdrawn?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. A Czech resident can open an Invest account at the Trading 212 EU entity (Trading 212
     Markets Ltd., Cyprus, or the Bulgarian entity) and can choose EUR as the main (base)
     currency at sign-up; changing it later is restricted or requires support / a new account.
     Expected confidence medium (help-centre pages may be region-specific).
  2. The live API supports market, limit, stop and stop-limit orders on Invest accounts;
     market orders accept fractional quantities; the minimum is about EUR 1 per order (as in
     the app). Extended hours / time-in-force options are limited (DAY / GTC).
  3. Rate limits are per endpoint and low (around 1 request per second or less for order
     placement, stricter for history), which is ample for 12 or fewer round trips a year.
  4. The terms do not forbid automation through the official API; they make the client
     responsible for API-key security and give Trading 212 the right to change or withdraw
     the API at any time without notice. No explicit SLA.
  5. Withdrawal risk is real but the impact on a low-frequency or passive strategy is small,
     because the fallback (manual orders or a built-in "pie" / recurring investment) costs
     the same.
- Why this prior: runs 20261210T0900 and 20261210T1800 found the API beta, Invest/ISA only,
  primary-currency only, with documented limit/stop endpoints and per-account rate limits;
  20261210T1200 found that fractional limit/stop orders must be sized in shares. Brokers
  usually reserve the right to change any service.
- What would refute or change it: a help-centre or terms statement that the account currency
  is fixed by country of residence (CZK for Czech clients) or cannot be EUR; documentation
  that live API orders are market-only or that fractional quantities are not accepted; a
  clause forbidding automated / algorithmic trading or "excessive" order activity; an
  announcement of the API's end or of a paid tier; evidence that EU clients cannot use the
  API.
- Search plan: Trading 212 official API documentation (docs.trading212.com, the OpenAPI
  spec), help-centre articles (account currency, API, Pies & AutoInvest, fractional shares,
  order types), Terms of Business / client agreement and order execution policy of the EU
  entity (PDFs), regulator registers (CySEC, FSC Bulgaria) only for the entity identity;
  GitHub release notes / changelog of the API if official. Opposite-answer searches:
  "Trading 212 API discontinued", "Trading 212 API terms prohibited automated trading",
  "Trading 212 account currency cannot be changed", "Trading 212 API live market orders only".
  Forums and social media are not evidence; they may only point to official pages.
