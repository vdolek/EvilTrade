# Trading 212: whole units, AutoInvest limits and a read-only API key

- Run: 20261214T1500_Trading212-Whole-Units-And-ReadOnly-Key
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Platforms and fees
- Questions: Q-079, Q-068   Decisions: D4, D7 (user question U-12)
- Research question: From Trading 212's official documentation: are a client's fractions of one ETF held as whole units once they sum to one or more, can AutoInvest or Pies be limited to whole units, and which API key permissions allow read-only access to positions, orders history and CSV exports for per-lot tax records?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. Holding form: Trading 212's terms define a "Fractional Share" as an interest of less than
     one share; a client position is a single decimal quantity (e.g. 1.2345). I expect the terms
     NOT to promise that the whole-number part of an accumulated position is converted into, or
     segregated as, a whole share held for the client; most likely the documents are silent and
     the position is one undivided record. Expected confidence on "whole units once they sum to
     one": low to medium (silence, not an explicit rule).
  2. AutoInvest / Pies: cannot be limited to whole units. Both invest a cash amount, split by
     target weights, so they buy fractions by design. A whole-unit purchase needs a manual
     (or API) order by quantity.
  3. Cost: a manual whole-unit market order and an AutoInvest buy cost the same at Trading 212
     (no commission, same 0.15 % FX fee on a CZK account buying an EUR ETF, same execution
     venue); differences are only spread and timing (AutoInvest executes at a fixed morning
     time). A limit order is possible for whole units.
  4. API: keys are created with selectable scopes; a key without `orders:execute` (and without
     `pies:write`) can still read the account summary, positions, order history, transactions,
     dividends and request and download CSV exports (`history:*` scopes). The exported CSV holds
     per-order lines with time, quantity, price, currency and FX rate, enough for per-lot records.
- Why this prior: runs 20261211T1200 and 20261212T1200 found scope-based keys (orders:read,
  orders:execute, pies:write, history scopes) and a read-only option in the help centre; run
  20261213T0900 found Invest Terms cl. 13 on fractions with no rule on aggregation. Brokers that
  offer value-based investing generally keep one decimal position per instrument.
- What would refute or change it: a clause or help-centre article saying that fractions are
  aggregated into whole shares in the client's name (or the opposite: that all holdings bought
  via AutoInvest stay fractional interests regardless of quantity); an AutoInvest or Pie setting
  for whole shares; a separate FX or execution fee for AutoInvest versus manual orders; API
  documentation showing that export or history endpoints need an order-capable scope, or that
  the export lacks the fields needed for per-lot records.
- Search plan: Trading 212 Invest Terms (CY entity, current version), Order Execution Policy,
  AutoInvest/Pies terms, help-centre articles on fractional shares, AutoInvest, Pies, CSV export
  and API keys; public API reference / OpenAPI bundle (security scopes per operation, export
  endpoints, rate limits); fee page (FX fee). Search for the opposite answer: "Trading 212 whole
  shares AutoInvest setting", "Trading 212 fractional shares converted to whole shares",
  "Trading 212 export requires permission", and the terms of other brokers (as contrast only).
  Regulator source on fractional holdings (ESMA) for context.
