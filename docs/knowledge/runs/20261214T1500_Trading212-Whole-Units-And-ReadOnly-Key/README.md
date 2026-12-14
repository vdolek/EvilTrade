# Trading 212: whole units, AutoInvest limits and a read-only API key

- Run: 20261214T1500_Trading212-Whole-Units-And-ReadOnly-Key
- Status: reviewed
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

## TL;DR

Trading 212's own documents treat the whole-number part of a position as whole shares: a
"Fractional Share" is defined as an amount "less than one whole share", and the help centre's
examples say 100.5 shares let you transfer 100 and 1.75 shares give 1 vote (#1, #2). No document
says how or when fractions bought on different dates become a whole share, or which acquisition
dates that whole share carries, and the Disclosure Notice calls fractions "unrecognised outside
our trading platform" (#3, #4). AutoInvest and Pies cannot be limited to whole units: they are set
by amount and buy a fraction whenever the money does not reach a whole share (#5); whole units
need a manual order by quantity, which costs the same 0.15 % FX fee and no commission (#7, #8),
and buying whole units by hand costs only about 0.02 to 0.15 percentage points a year in cash drag
(#14). For the reconciler, a key with only read scopes (account, portfolio, history:orders,
history:transactions, history:dividends, metadata, orders:read) reads everything needed for per-lot
records, but the permission that the CSV export endpoints require is not named in the
documentation, so that part of Q-068 still needs a test with a demo key (#9, #10, #11).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Trading 212 Markets Ltd defines "Fractional Shares" as investments bought under the Fractional Shares Programme "in an amount which is less than one whole share". | [1] | Invest Terms 11.12.2026, cl. 42 Definitions | primary | high |
| 2 | The help centre treats the integer part of a position as whole shares: "You have 100.5 Tesla shares. You can transfer 100 shares and will need to sell the 0.5 shares"; "only whole shares can be transferred"; under SRD II "1.75 shares allow 1 vote". | [5], [6], [7] | [5] "pros and cons", Cons; [6] "Can I transfer my fractional shares?"; [7] "Is fractional voting supported?" | primary | high for the wording; medium (with [1]) that an integer part built only from AutoInvest fractions is a whole share, because no example says how the position was bought |
| 3 | No Trading 212 document opened in this run (Invest Terms, Pies and AutoInvest Terms, Order Execution Policy, Disclosure Notice, 458 help articles) describes converting accumulated fractions into whole shares, its timing, or the acquisition dates of the resulting whole share. Orders "containing both full and fractional shares may be executed in a mixed capacity", principal for the fraction, agent for the whole part. | [1]–[4], help-centre full-text search | [3] cl. 14.1, 14.2; search log #6, #8, #20 | primary (wording); own (absence) | high for the wording; medium for the absence |
| 4 | Disclosure Notice: fractions "cannot be traded on public exchanges and are illiquid and unrecognised outside our trading platform"; the client may revoke consent to fractional transactions "at any time by written notice to us". | [4] | section 4, pp. 12–13 | primary (document undated) | medium (no date on the PDF) |
| 5 | AutoInvest is set by amount, payment method and schedule; "If the funds are insufficient for a whole share, a fractional share will be purchased"; Pies buy by target percentages the same way. No whole-units setting appears in the terms or in any help article. | [2], [8], [9] | [2] cl. 3.6, 4.7, 4.8; [8] "single instruments"; search log #8 | primary; own (absence) | high for the terms; medium for "no setting exists" |
| 6 | AutoInvest places orders at 07:00 GMT (08:00 CET); orders wait until the market opens; Pie orders run only in regular market hours. So a Xetra ETF bought by AutoInvest executes at or just after the Xetra open. | [10], [8] | [10] whole article; [8] "Execution", "When are orders in Pies executed?" | primary | high |
| 7 | The only Trading 212 fee on Invest accounts is the 0.15 % FX fee; commission and custody are free; the FX fee applies equally to Pie/AutoInvest orders and to fractional and whole-share orders. | [11], [5] | fees article; FX article "Do I have to pay the fee for orders in a pie?"; [5] "Are there any fees" | primary | high |
| 8 | Manual orders can be entered by quantity; market, limit, stop and stop-limit orders are supported, limit and stop orders only by number of shares; the API also accepts only quantity orders. | [5], [13] | [5] "Which instruments", "How to place"; [13] `Order.strategy` | primary | high |
| 9 | API permissions are per-key scopes: read scopes `account`, `portfolio`, `history:orders`, `history:transactions`, `history:dividends`, `metadata`, `orders:read`, `pies:read`; write scopes `orders:execute` (place and cancel orders) and `pies:write`. The two CSV export endpoints answer 403 "Missing Permissions" without naming a scope. | [13] | `responses.403` of each operation | primary | high for the listed scopes; export scope not determined |
| 10 | The order-history record has what per-lot tax records need: fill time, price, quantity, FX rate, net value, fees by type (incl. `CURRENCY_CONVERSION_FEE`), ISIN, and `initiatedFrom` (incl. `AUTOINVEST`); history is paged by 50 at 20 requests a minute; a CSV report (orders, transactions, dividends, interest) can be requested once per 30 s. | [13] | schemas `Order`, `Fill`, `FillWalletImpact`, `Tax`, `Instrument`, `PublicReportRequest`; endpoint descriptions | primary | high for the fields; medium that they suffice (own reading) |
| 11 | Keys can be created read-only ("you may allow only read-only access (viewing account data)"); the API Terms ask for "the minimum permissions necessary" and give account information "in read-only mode". | [12], [14] | [12] intro and "How to Generate"; [14] cl. 2.1, 3.3 | primary | high |
| 12 | Without any API, the app exports orders, transactions or dividends as CSV for a chosen time frame. | [15] | whole article | primary | high |
| 13 | Share lending is opt-in and can be switched off; while shares are lent "the Borrower will have legal ownership of them". | [1], [16] | cl. 26.1, 26.8; [16] | primary | high |
| 14 | Buying whole VWCE units by hand (about 4 042 CZK each) instead of investing each monthly contribution at once costs about 0.02 to 0.15 percentage points a year (1 800 to 2 800 CZK over 10 years) for 1 000 to 5 000 CZK a month and 5 000 to 100 000 CZK start, at 7 % equity and 0 to 2 % cash return. | own | data/whole_units_cash_drag.txt | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

**1. Are fractions held as whole units once they sum to one?** The pre-registered expectation was
"documents silent, position is one undivided record". That was half right. The documents are
silent on any conversion mechanism (#3), but three independent official texts treat the integer
part of a position as whole shares: the definition limits "Fractional Shares" to less than one
share (#1), only the integer part can be transferred out (#2, Invest Terms cl. 17.6(d)), and only
whole shares carry SRD II votes (#2). The execution documents add how this can be true: an order
above one share is split, the whole part bought as agent on a venue and the fraction sold by
Trading 212 as principal from its own inventory (#3). What the documents do not tell us is what
happens to, say, four monthly AutoInvest buys of 0.25 units each, all bought as principal. The
help-centre examples are consistent with the position being treated as one whole share plus
nothing, but they do not say so, and the Disclosure Notice's "unrecognised outside our trading
platform" (#4) is the strongest sentence a Czech tax office could quote against fractions. So:
medium confidence that the integer part counts as whole shares at Trading 212; no evidence on the
acquisition date of a whole share assembled from fractions.

For the tax question (D7, U-12) this narrows, but does not remove, the risk found in run
20261213T0900 (reviewed). That run's money estimate assumed that at most one unit is ever
fractional; Trading 212's documents support that assumption for the holding (#1, #2). The open
part is the lot level: under per-lot matching each monthly AutoInvest lot is itself a fraction
when bought. If a tax office argued that a lot bought as a fraction was "jiná věc" when acquired,
the integer-part rule would not help. Buying whole units by hand avoids the question entirely:
every lot is then at least one whole share bought, by the Order Execution Policy, in agent
capacity (#3, #8). The run 20261214T0300 conclusion that lot matching has no statutory rule
(unreviewed, run 20261214T0300_DA-CZ-Tax-Setup-Holds) makes whole-unit lots more attractive still,
because each lot then has one clear date.

**2. Can AutoInvest or Pies be limited to whole units?** No (#5), as pre-registered. AutoInvest
takes an amount, never a quantity, and both Pies and single-instrument plans buy a fraction for
whatever does not reach a whole share. Setting the amount to exactly one unit's price does not
help, because the price moves between setting and execution (rounding to 8 decimals, #3). Two
workarounds remain: (a) a manual order by quantity once enough cash has built up; (b) a written
revocation of consent to fractional transactions (#4). Option (b) is untested: it is unclear
whether Trading 212 would then reject AutoInvest orders or round them down, so it belongs in the
support question (U-8) rather than in the design.

**3. Cost of manual whole units versus AutoInvest.** The broker cost is identical: 0.15 % FX on a
CZK account, no commission (#7). Two differences remain. First, AutoInvest executes at the Xetra
open (#6), where run 20261211T1500 (reviewed) measured the widest VWCE half-hour spread of the day,
2.37 bps against about 2.0 bps on average; a manual limit order later in the day saves a fraction
of a basis point, which is negligible. Second, whole units mean cash waits until it reaches about
4 042 CZK: my calculation gives 0.02 to 0.15 pp a year (#14), largest for 1 000 CZK a month and
falling as contributions grow. Against the worst case of run 20261213T0900 (benchmark net CAGR
down from 6.82 % to 6.01 % if no exemption applied), even the highest drag is a cheap insurance.
The parameters (unit price, 7 % equity return from `BENCHMARK.md`, 0 to 2 % cash return as an
assumption because Trading 212's interest on free CZK cash was not checked) are in the script.
`tools/benchmark.py` was not run: no strategy was assessed and both routes have the same per-trade
cost, so the grid and break-even would be identical for both; the only difference is the cash drag
computed directly.

**4. Read-only key for the reconciler (Q-068).** The OpenAPI bundle names every scope through its
403 message (#9), and the read scopes cover positions, order history with fill-level FX and fees,
cash transactions and dividends (#10). That is enough for a per-lot tax ledger without
`orders:execute`. The pre-registered expectation that exports use `history:*` scopes could not be
confirmed: the two export endpoints answer "Missing Permissions" and the help centre names
permissions only by group ("account data, history, orders, portfolio", #11). Most likely the
export falls under "history", but this needs one test on the demo account. The design does not
depend on it: the order-history endpoint gives the same data as JSON, and the app's manual CSV
export (#12) is a fallback that needs no key at all. A read-only key also cannot place orders, so
it is consistent with the algorithmic-trading ban found in run 20261211T1200 (reviewed); the API
licence still says "testing purposes" (same run), so the manual export should stay the documented
fallback.

**5. Side finding: share lending.** Lending is opt-in, and lent shares are legally owned by the
borrower until returned (#13). Whether a Czech tax office would treat lending as a transfer that
restarts the 3-year clock was not researched; the zero-cost rule is to keep lending off for the
passive holding.

**Counter-arguments and limitations.** All primary sources are Trading 212's own documents; no
regulator or court has said anything on aggregation of fractions. Help-centre articles change
often (most were updated in the last month) and are not contractual. The Disclosure Notice is
undated. Community-forum reports that whole-quantity entry sometimes reverts to a decimal and that
fractions are sold on stock splits (search log #16) are not admissible evidence but suggest that a
manual whole-unit order should be checked after execution. The export scope and the effect of
revoking fractional consent can only be settled by a demo test or by Trading 212 support.

**Deviations from the pre-registration.** The prior "documents silent on holdings" was partly wrong:
the documents do treat the integer part as whole shares through examples. The mixed-capacity
execution rule and the revocable consent to fractional transactions were not anticipated. The
export-scope expectation could not be confirmed. Xetra opening hours were not reopened from
Deutsche Börse (page did not render); the reviewed run 20261211T1500 was used instead.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 definition of Fractional Shares | Invest Terms PDF, re-downloaded, cl. 42 | word for word as archived | none |
| #3 mixed capacity | Order Execution Policy PDF, cl. 14.2 | word for word | none |
| #9 scope list | OpenAPI bundle, re-downloaded; counted 403 messages | all ten scopes present; "Missing Permissions" twice (exports) | none |
| #2 transfer example | help article 9511997937437 (JSON and HTML) | "You have 100.5 Tesla shares. You can transfer 100 shares and will need to sell the 0.5 shares." confirmed | none |

Extra counter-evidence search: regex over all 458 help-centre bodies for sentences with "fraction"
and "convert / merge / combine / consolidate / round up / top up / accumulate" (search log #20):
no hit, so no official statement either that fractions are converted or that they never are. A web
search for the opposite answer (search log #16) found only forum posts. Confidence caps checked:
#4 lowered to medium (undated); #2 split into high wording / medium inference; #14 own, low.

## Implications for EvilTrade

- **D7 / U-12:** The holding-level risk from fractions is small and Trading 212's documents support
  "at most one unit is fractional". The lot-level doubt (each AutoInvest lot is bought as a
  fraction) remains. Buying whole units by hand once cash reaches one unit costs about 0.02 to
  0.15 pp a year and removes the doubt, gives one clear acquisition date per lot, and every lot is
  bought in agent capacity. Recommendation for the review: keep U-12 open but add these numbers;
  whole units are the cleaner default from 50 000 CZK, while at 1 000 to 5 000 CZK test size the
  fractional route is unavoidable and the money at stake is tiny.
- **D4:** AutoInvest has no whole-unit mode, so "AutoInvest for the passive part" and "whole units"
  are alternatives, not a combination. A monthly reminder from the bot ("cash ≥ one unit: buy N
  units") fits the "bot informs, user enters" design.
- **D6 / bot design:** the reconciler can run on a key with read scopes only; `orders:execute` and
  `pies:write` must never be granted. One open item: which permission the export endpoints need.
  Tax module: store the `initiatedFrom` field and flag any lot with a non-integer quantity.
- **Rule:** keep share lending off for the passive holding until its Czech tax treatment is known.
- Questions for the user: none new. Add to the Trading 212 support question (U-8): "Are fractions
  bought on different dates held as a whole share once they sum to one, and from what date? What
  happens to AutoInvest if I revoke consent to fractional transactions?"

## Open questions

- Q (P3, D6/D4): Which permission does `/equity/history/exports` require (403 "Missing
  Permissions")? Test on the demo account with a key holding only read scopes. (narrows Q-068)
- Q (P3, D7): Does lending securities through a broker's share-lending programme (legal ownership
  passes to the borrower) restart or break the Czech 3-year time test? Decides whether lending must
  stay off for the passive holding.
- Q (P3, D4/D7): If a client revokes consent to fractional transactions (Disclosure Notice s. 4),
  does Trading 212 round AutoInvest down to whole units or stop it? Part of U-8.

## Sources

1. Trading 212 Markets Ltd, "Invest Terms", last updated and published 11.12.2026, https://www.trading212.com/legal-documentation/cy/invest/Invest-Terms_EN.pdf, accessed 2026-12-14, full text.
2. Trading 212 Markets Limited, "Pies and AutoInvest Terms", last updated and published 02.12.2026, https://www.trading212.com/legal-documentation/cy/invest/Pies-and-AutoInvest-Terms_EN.pdf, accessed 2026-12-14, full text.
3. Trading 212 Markets Ltd, "Order Execution Policy", last updated and published 08.10.2026, https://www.trading212.com/legal-documentation/cy/common/Order-Execution-Policy_EN.pdf, accessed 2026-12-14, full text.
4. Trading 212 Markets Ltd, "Disclosure Notice" (undated), https://www.trading212.com/legal-documentation/cy/common/Disclosure-Notice_EN.pdf, accessed 2026-12-14, full text.
5. Trading 212 Help Centre, "Can I trade with fractional shares?", updated 2026-11-30, https://helpcentre.trading212.com/hc/en-us/articles/9511997937437, accessed 2026-12-14, official page.
6. Trading 212 Help Centre, "What is a portfolio transfer?", updated 2026-12-12, https://helpcentre.trading212.com/hc/en-us/articles/16105401083805, accessed 2026-12-14, official page.
7. Trading 212 Help Centre, "Can I participate in voting events?", updated 2026-12-01, https://helpcentre.trading212.com/hc/en-us/articles/360018929317, accessed 2026-12-14, official page.
8. Trading 212 Help Centre, "Pies & AutoInvest - Introduction", updated 2026-12-10, https://helpcentre.trading212.com/hc/en-us/articles/30661163244317, accessed 2026-12-14, official page.
9. Trading 212 Help Centre, "AutoInvest - Payments, Adjustments & Settings", updated 2026-11-30, https://helpcentre.trading212.com/hc/en-us/articles/30668804460061, accessed 2026-12-14, official page.
10. Trading 212 Help Centre, "Can I pick the time and date for AutoInvest?", updated 2026-10-12, https://helpcentre.trading212.com/hc/en-us/articles/360014192518, accessed 2026-12-14, official page.
11. Trading 212 Help Centre, "What are the fees in the Invest, ISAs, and SIPP?" (updated 2026-12-10, https://helpcentre.trading212.com/hc/en-us/articles/11471996799517) and "What is the FX fee? (Invest & Stocks ISA)" (updated 2026-10-06, https://helpcentre.trading212.com/hc/en-us/articles/360018909758), accessed 2026-12-14, official page.
12. Trading 212 Help Centre, "Trading 212 API key", updated 2026-12-11, https://helpcentre.trading212.com/hc/en-us/articles/14584770928157, accessed 2026-12-14, official page.
13. Trading 212, Public API v0, OpenAPI bundle, https://docs.trading212.com/_bundle/api.json?download, accessed 2026-12-14, official page (raw JSON).
14. Trading 212, "API Terms", last updated and published 12.11.2026, https://www.trading212.com/legal-documentation/API-Terms_EN.pdf, accessed 2026-12-14, full text.
15. Trading 212 Help Centre, "Can I export the trading data from my account?", updated 2026-12-09, https://helpcentre.trading212.com/hc/en-us/articles/360016898917, accessed 2026-12-14, official page.
16. Trading 212 Help Centre, "Can I disable share lending?", updated 2026-10-12, https://helpcentre.trading212.com/hc/en-us/articles/11452227562653, accessed 2026-12-14, official page.

Earlier runs used: 20261211T1200 (API terms, reviewed), 20261211T1500 (Xetra spreads by time of day,
reviewed), 20261212T1200 (key scopes, reviewed), 20261213T0900 (fraction tax risk, VWCE unit price,
reviewed), 20261214T0300 (lot matching, unreviewed).

Leads not accessed: Trading 212 legal-documentation index page (403); Deutsche Börse Xetra trading
hours page (content not in static HTML); community.trading212.com thread "One whole share by
successive fractional purchases - ownership" (forum, not admissible; a staff answer there might
point to an official statement).

## Review note (2026-12-14, review 20261214T2100)
Two open points of this run were answered the same afternoon by Trading 212 support in writing (archived in [correspondence/20261214_Trading212-Support-U8.md](../../correspondence/20261214_Trading212-Support-U8.md), medium confidence, a support statement and not the terms): fractional purchases of one ETF are aggregated into one position (0.4 + 0.6 = 1.0 whole share) and each fill keeps its own execution date in order history; the CSV export endpoints need the History (Read) permission. Rows #3 and #9 stand as statements about the documents this run read.
