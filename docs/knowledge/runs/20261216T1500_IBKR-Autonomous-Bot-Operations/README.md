# Operating design of a fully autonomous bot at IBKR Ireland

- Run: 20261216T1500_IBKR-Autonomous-Bot-Operations
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Infrastructure
- Questions: Q-105, Q-092   Decisions: D4, D6
- Research question: What operating design does a fully autonomous bot at IBKR Ireland need for a Czech natural person (API choice, self-hosted server, session and reconnect handling, order idempotency, position reconciliation, kill switch incl. the 20 % drawdown stop, alerting, market-data subscriptions and their cost), and what are the documented failure modes?
- Devil's advocate: no
- Length: about 3 300 words incl. the Key findings table; not split because API choice, order safety and the kill switch depend on each other and one design is the deliverable.

## Pre-registration

Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. API choice: the TWS API (socket protocol) running against **IB Gateway** on the user's own
     server is the right interface for an unattended bot; the Client Portal Web API needs a
     browser-based login and re-authentication more often and is less suited to unattended use.
     IBKR's newer OAuth / "IBKR Web API" route is available to individuals only in a limited form.
  2. Sessions: IB Gateway / TWS must restart once a day (configurable auto-restart time) and needs a
     full login with 2FA about once a week (Sunday); no fully unattended login is officially
     supported, so the design needs a weekly human step and a "not logged in" alert. A third-party
     login automation tool exists but is not an IBKR product.
  3. Limits: about 50 API messages per second; historical-data pacing limits (on the order of
     60 requests per 10 minutes); market data via the API requires the same subscriptions as the
     platform, with Eurex L1 free and CME L1 about USD 1.5 a month for non-professionals (already
     found in run 20261215T1200); delayed data is free but cannot be relied on for order decisions.
  4. Safety: idempotency via the client order id (`nextValidId`) plus an own order reference
     (`orderRef`) persisted before sending; reconciliation of positions, open orders and
     executions after every reconnect before any new order; kill switch = cancel all open orders
     (global cancel) + flatten + stop; the 20 % drawdown stop is computed from account net
     liquidation value in the bot, because IBKR has no built-in equity-drawdown stop for a
     private client; IBKR's own controls are order precautions and margin auto-liquidation, which
     protect IBKR, not the user's limits.
  5. Failure modes: documented ones are runaway order loops (Knight Capital), stale or wrong data,
     duplicate orders after reconnect, missed futures rolls / delivery, and the bot being silently
     logged out. The design matters less than whether a strategy exists: given today's runs, the
     bot is conditional on a strategy passing the historical gate.
- **Why this prior:** reviewed runs 20261212T0600 (weekly re-login, unreviewed claim there) and
  20261212T1200 (architecture for the inform-only design, IBKR read-only API and order
  precautions) and 20261215T1200 (IBKR costs and market data); general knowledge of the IBKR API.
- **What would refute or change it:** an IBKR page stating that IB Gateway can run unattended
  indefinitely without weekly 2FA, or that the Client Portal / Web API is now the recommended
  route for automated retail trading with long-lived sessions (OAuth for individuals); pacing or
  data rules materially different from the above (e.g. historical bars without subscriptions);
  a built-in IBKR feature that enforces an account-level loss limit for retail clients; regulator
  reports showing that the dominant retail-bot failure is something else (e.g. broker outages).
- **Search plan:** IBKR official documentation only for facts about IBKR (ibkrcampus.com TWS API
  docs, interactivebrokers.com / .ie pages: IB Gateway, auto-restart, 2FA, pacing, market data,
  Web API / OAuth, order types, global cancel, auto-liquidation, futures close-out before
  delivery, Eurex/CME contract specs); regulator material on algorithmic trading failures (SEC
  Knight order already archived in run 20261212T1200; ESMA/FCA/CFTC reviews of algo controls;
  FIA best-practice guidance as industry source); peer-reviewed literature on operational risk of
  automated trading if any. Key terms: "IB Gateway auto restart", "IBKR two factor API weekly",
  "TWS API pacing limitations", "reqGlobalCancel", "IBKR liquidation margin deficiency",
  "IBKR close-out physically delivered futures", "FCA algorithmic trading controls review",
  "kill switch algorithmic trading failures". **Opposite-answer searches:** "IBKR Web API
  OAuth individual automated trading unattended" (does the Web API beat the TWS API?),
  "IB Gateway run without 2FA headless", and evidence that self-built retail bots fail mainly from
  causes the design cannot address (so that an elaborate operating design is not worth it).

## TL;DR

For an individual account the only route IBKR documents for unattended trading is the **TWS API
against IB Gateway on the user's own server**: the Web API's programmatic OAuth logins are offered
only to advisers, brokers, prop firms and funds, and individuals must log in through a browser on
the gateway machine, with sessions lasting at most 24 hours (#4, #5). Even IB Gateway needs a
**manual 2FA login once a week** (daily auto-restart covers the rest), so "fully autonomous" in
practice means a weekly human step and an alert when it is missed (#1, #2). The API itself contains
no risk logic (#13), IBKR's own controls (real-time margin liquidation with market orders,
futures close-out, order precautions) protect IBKR rather than the user's limits (#14, #15), and the
account's `Leverage` field ignores futures (#12), so the **1x cap, the 20 % drawdown stop,
idempotency and reconciliation must live in the bot**; the documented catastrophic failure
(Knight Capital) was a system that kept sending orders without regard to fills it had already
received (#18). At the strategies still considered (12 or fewer round trips a year on Eurex micro
futures) the operating cost is small: Eurex data is free, a CME feed adds 0.04 to 0.17 points a year
to the break-even (#20). Operations are solvable; the open problem remains the missing edge.

## Key findings

All IBKR pages accessed 2026-12-16 as served Markdown (see `data/sources.md`). The IBKR docs carry
no page dates; they are the live official documentation.

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | IBKR recommends API users set "Never lock Trader Workstation" and "Auto restart"; the weekly authentication cycle starts every Monday and a "Soft token=0" login failure means "you need to manually login again to complete the weekly reauthentication task". | [1] | "Daily Reauthentication", "Weekly Reauthentication" | primary | high |
| 2 | "Two Factor Authentication (2FA) is required for all users"; API logins support IB Key, Handy Key, SMS and DSC+, not code cards. | [3] | whole page | primary | high |
| 3 | TWS API pacing: market data lines / 2 per second, "**50 requests per second**" by default; breaking the limit 3 times with rejection enabled terminates the API session. Historical small bars (30 s or less): no identical request within 15 s, at most 60 requests in ten minutes; historical pacing "does not increase with your market data lines" and excess requests "are rejected, not delayed". | [2], [4], [6] | [2] main text and "Managing Pacing Limitation Behavior"; [4] "Pacing Violations for Small Bars"; [6] Q7 | primary | high |
| 4 | Web API: the Client Portal Gateway is the method for "Individual Accounts"; OAuth 1.0a and 2.0 list only advisor, broker/FCM, prop trading, fund and third-party developer account types; with the gateway "Users must log in through the browser on the same machine". | [8], [9] | [8] "Supported Account Types" per method; [9] bullet 2 | primary | high |
| 5 | A Web API session "can remain authenticated for up to 24 hours", resets at midnight (New York, Zug or Hong Kong) and times out after about 6 minutes without a request or `/tickle`. | [10] | "How long does a session remain authenticated?" | primary | high |
| 6 | API market data needs a paid subscription except delayed watchlist data; L1 subscriptions also provide historical bars; demo accounts cannot subscribe; USD 500 equity plus the subscription cost is required; subscriptions are not pro-rated. Free delayed data is described for "US Network exchanges" and is 15 to 20 minutes delayed. | [4], [5], [20] | [4] "Live Data Limitations"; [5] points 1, "Market Data Requirements", "Costs and Fees"; [20] Introduction, table | primary | high |
| 7 | Market data obtained through the API may not be uploaded "into any other system accessible by any third party" and must be held in confidence. | [6] | Q on own use, API Supplement s. 2.1.4 and 5 | primary | high |
| 8 | A "limited-permission user" can be created for an automated system "without having withdrawal access"; market data subscriptions belong to the username, and a live user can share data with one paper account only when both gateways run on the same machine (not with the Web API). | [7] | "Multiple Users", "Market Data Sharing" | primary | high |
| 9 | The order ID sequence "persists between sessions"; `orderRef` is "Intended for institutional customers only"; orders are bound to the submitting client ID, and without the Master Client ID a connection sees only its own client's orders and executions. | [11], [12], [14] | [11] Info box; [12] field table; [14] Open Orders intro, Master Client ID | primary | high |
| 10 | IB Gateway returns executions "only ... from the current trading day since midnight"; completed orders are available "for the given day". A bot cannot rebuild older fills from the socket API; the Flex Web Service delivers the Client Portal Flex reports with a token valid 6 hours to 1 year that can be IP-restricted. | [13], [14], [21] | [13] "Important"; [14] Completed Orders intro; [21] intro, "Create Access Token" | primary | high |
| 11 | "Maintain and resubmit orders when connection is restored" is on by default: orders received while connectivity is lost are resubmitted when it returns (deleted if TWS is closed). `reqGlobalCancel` cancels all open orders regardless of origin; `connectionClosed` is the hook for reconnect logic. | [16], [15], [17] | whole pages | primary | high |
| 12 | Account summary: `GrossPositionValue` is "The sum of the absolute value of all stock and equity option positions" and `Leverage` = GrossPositionValue / NetLiquidation, so IBKR's leverage figure does not include futures notional. | [18] | tag table | primary (definition); own (inference about futures) | high for the definitions; medium for the inference |
| 13 | "There is no logic within the API other than to ensure the integrity of the exchanged messages"; paper trading "relies on more simulated technologies" and "order execution may vary". | [19] | "Limitations of the API", "Paper Trading" | primary | high |
| 14 | In a margin deficit "the account in deficit is immediately subject to liquidation. Automated liquidations are accomplished with market orders, and any/all positions in the account can be liquidated." | [22] | answer paragraph 1 | primary (undated KB page) | high |
| 15 | For physically delivered futures IBKR may liquidate in the close-out period "without additional prior notification"; the account holder "is responsible for being aware of the close-out deadline". | [23] | introduction | primary | high |
| 16 | No IBKR document found offers a retail account-level loss or drawdown stop; the 20 % stop must be implemented by the bot (absence after targeted searches; Pre-Trade Compliance availability to individuals is contradictory, reviewed run 20261212T1200 KF 8). | [1]-[23], search log #12, #25 | absence | own | low |
| 17 | Chicago Fed interviews: errant algorithms "were more common than anticipated" with "no clear patterns as to their cause"; two of four clearing firms, two-thirds of prop firms and every exchange interviewed had one; an exchange could not detect "an algorithm [that] slowly added up positions over time". Recommended: order-rate limits, kill switch, position limits, P&L limits, access controls. | [24] | p. 3, "Study findings" and list of controls | primary-old (Federal Reserve staff study, 2012) | medium |
| 18 | Knight Capital (2012): a server not updated in a manual deployment "continuously sent child orders ... without regard to the number of share executions Knight had already received", 4 million executions in about 45 minutes, USD 460 million loss; no second-person deployment review. | [25] | paras. 15 to 17 | primary-old (SEC order 2013) | medium |
| 19 | FCA 2025: firms that run pre-trade controls at an internal server level stop orders before they leave; some firms' simulation testing "lacked sophistication". | [26] | sections on pre-trade controls and simulation testing | primary (regulator review, 2025) | medium (empirical, one review of 10 firms) |
| 20 | At 12 round trips a year at 1x on Eurex micro futures (2.16 bps per round trip, futures taxed yearly), the 3-year break-even is 8.31 % gross in the 7 % scenario at 250 000, 500 000 and 1 000 000 CZK; a CME L1 feed (423.9 CZK a year) raises it to 8.47 / 8.39 / 8.35 %. | own from run 20261215T1200 (reviewed) KF 1, 3, 13 | `data/grid_eurex_data.txt`, `data/grid_cme_data.txt`, `data/failure_costs.txt` | own (recomputes primary inputs) | low |

Every row has its excerpt in `data/sources.md` (rows 16 and 20 are own work).

## Analysis

### 1. Interface and sessions

The prior is confirmed and sharpened. For an individual the Web API is not more autonomous than
the socket API: the programmatic OAuth routes are reserved for institutions (#4), the gateway needs
a browser login on the same machine and the session lives at most 24 hours (#5). IB Gateway with
auto-restart runs for a week, then a person must approve a 2FA login (#1, #2). Third-party login
automation tools exist (search log #14) but are not IBKR products and cannot remove the weekly
second factor, so they are not evidence and not part of the design.

Recommended set-up on the user's own server: IB Gateway (no GUI needed beyond the login), API
port bound to localhost, auto-restart at a fixed time outside the traded session (Eurex closes
22:00 CET), the bot as a separate process that reconnects after the restart. A **separate
limited-permission username** for the bot, without withdrawal rights (#8), keeps the bot's
credentials away from money movement, in line with the read-only and IP-restriction controls found
in reviewed run 20261212T1200. Because market data belongs to the username (#8), the subscription
must be on the bot's user.

### 2. Data

Eurex Core L1 is free and CME L1 costs USD 1.55 a month (reviewed run 20261215T1200, KF 3; the
pricing table did not render in this run, search log #19). L1 is also what unlocks historical bars
through the API (#6), and the documented free delayed feed covers US network exchanges (#6), so for
Eurex micro futures the bot needs the (free) Eurex subscription, not delayed data. Historical pacing
is tight and rejections are hard (#3): the bot should download daily bars once after the close,
cache them locally and never request history in a loop. IBKR data may not be put where third
parties can read it (#7): it must not be committed to the public repository; only derived results
and scripts may be (consistent with PROTOCOL 4.6). Expired futures older than two years are not
available from IBKR (#4 source), so backtests need the external sources of run
20261216T0600 (unreviewed).

### 3. Orders: idempotency and reconciliation

`orderRef` is institutional only (#9), which was a deviation from the prior: idempotency must
rest on the persisted API order ID (the sequence survives restarts, #9) and, more importantly, on
**target-position logic**. Knight's failure was sending orders without regard to fills already
received (#18); the opposite rule is: every cycle computes `order = target position - confirmed
position`, where the confirmed position comes from `reqPositions` after `positionEnd`, plus open
orders from `reqAllOpenOrders` (with the Master Client ID, #9). The order ID is written to disk
before `placeOrder`; after any reconnect the bot first reconciles (positions, open orders,
completed orders, executions of the day) and only then may send. Two IBKR behaviours can surprise a
naive design: the default "maintain and resubmit orders" setting can send an order the bot
believes failed (#11), and IB Gateway forgets executions after midnight (#10). The bot therefore
keeps its own append-only fill log, and a nightly job compares it with an independent Flex report
(read-only token, IP-restricted, #10), which also becomes the source of the Czech tax records.

### 4. Hard limits and the kill switch (Q-092 operational part)

IBKR's controls do not implement the user's limits: margin liquidation fires on a deficit, with
market orders, on any position (#14); futures close-out fires near expiry (#15); order precautions
can be bypassed for API orders (reviewed run 20261212T1200 KF 7); no account-level loss stop was
found (#16). The bot needs, as pre-trade checks inside its own process (as the FCA describes at
firms, #19, and as the Chicago Fed lists, #17):

1. **1x cap** from its own futures notional (contracts x multiplier x price x FX) divided by
   NetLiquidation, because IBKR's `Leverage` excludes futures (#12). At FSXE about 149 000 CZK of
   notional, 1x means at most 1, 3 or 6 contracts at 250 000, 500 000 or 1 000 000 CZK
   (`data/failure_costs.txt`).
2. **Order-size and order-count limits** per cycle and per day (an order larger than the target
   change or a second order in the same cycle is refused).
3. **20 % drawdown stop** on NetLiquidation against its stored peak: `reqGlobalCancel` (#11), flat
   all positions, disable the strategy, alert, wait for the user. Checked only at discrete times,
   the realised drawdown overshoots on a gap: from 81 % of peak a 5 % gap gives a 23.1 % drawdown
   (`data/failure_costs.txt`), so the backtest should apply the stop at the same frequency as live.
   The restart rule is a separate P1 question (Inbox, user 2026-12-16).
4. **Roll calendar** that closes or rolls before expiry; Eurex index futures are cash-settled,
   but any physically delivered contract falls under IBKR's close-out rule (#15).
5. **Dead-man alerts** that are actionable (reviewed run 20261212T1200 KF 13): gateway not logged
   in (weekly 2FA), no data after the close, reconciliation mismatch, stop triggered. Knight had 97
   warning e-mails that nobody read (#18 source, para. 19).

### 5. Failure modes and their cost

The documented failures are mostly mundane: an incomplete deployment (Knight), a runaway loop,
slowly accumulating positions that nobody detects (#17, #18). For this bot the order of risk is:
(a) duplicate or runaway orders, bounded by the 1x cap and order limits (a doubled 1x book loses
an extra 5 % of equity on a 5 % move); (b) silent outage after a missed weekly login, which for
a monthly or weekly rule costs little (entry delay of 1 to 3 days changed a monthly rule by about
-0.1 to +0.4 points a year, reviewed run 20261213T1800) but for intraday means missed trades;
(c) margin liquidation, which at 1x with futures is remote because initial margin is a fraction
of notional; (d) paper-to-live differences (#13): paper fills cannot validate costs.

### Counter-arguments and limitations

- An elaborate operating design may be wasted effort: the D1 lean (reviewed) and today's runs
  20261216T0300 and T0900 (unreviewed) find no strategy that beats buy and hold at 1x. This run
  does not change that; it only removes "operations" as an excuse or a blocker.
- Evidence on failure frequency is institutional (HFT firms, 2012 and 2025); a low-frequency
  retail bot has far fewer chances to run away. Its main risk is a logic error repeated quietly,
  which the reconciliation and position cap target.
- The weekly-login claim rests on one IBKR page; the exact time of the weekly reset was not
  found in IBKR text in this run.
- Market-data prices were not re-verified here (table did not render); they come from a reviewed
  run of 2026-12-15.

### Deviations from the pre-registration

Confirmed: TWS API + IB Gateway, weekly 2FA, 50 requests per second, free Eurex data, global
cancel, the bot must compute the drawdown stop. Changed: `orderRef` is not available to retail
(idempotency via persisted order ID and target-position logic); the 60-per-10-minutes historical
limit is documented for small bars (30 s or less), while the FAQ says historical pacing in general
is stricter and rejects; delayed data is documented only for US network exchanges. New, not in the
prior: IBKR's `Leverage` excludes futures; IB Gateway keeps executions only since midnight; the
default order-resubmission setting; limited-permission users; the data licence forbids third-party
access; Web API OAuth is closed to individuals.

### Strategy checklist (PROTOCOL 4.4)

Not applicable: no strategy is assessed. The benchmark comparison is limited to the cost of
operation (#20): at 12 round trips a year the 3-year break-even in the 7 % scenario is 8.31 %
gross (69.2 bps per round trip), unchanged across 250 000 to 1 000 000 CZK; the full grid
(0 / 4 / 7 / 10 %, 1 and 3 years, volatility 20 %) is in `data/grid_*_data.txt`. Parameters:
fee 0.00658 % per side (EUR 0.40 on about 149 000 CZK), half-spread 0.412 bps (run 20261215T1200),
`--active-small-sales-exemption 0` (futures), other values the tool defaults from `BENCHMARK.md`.
No `--project` run, since no return estimate is made.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 weekly manual re-login | [1] re-fetched as .md | wording identical ("weekly authentication cycle starts on every Monday", "manually login again") | none |
| #4 OAuth not for individuals, CPGW browser login | [8], [9] re-fetched | account-type lists and "same machine" sentence identical | none |
| #12 `GrossPositionValue` excludes futures | [18] re-read in the saved raw text | definition identical; inference about futures kept at medium because IBKR does not say "excludes futures" in words | confidence split (high definition / medium inference) |
| Extra counter-evidence search: does IBKR offer a retail daily loss or drawdown limit? | WebSearch, search log #25 | only forum posts (NinjaTrader, Elite Trader) saying no such feature; nothing from IBKR | #16 stays low (absence) |
| Confidence caps | all rows | IBKR docs = primary, live (high for facts of record); Chicago Fed 2012 and SEC 2013 = primary-old, medium; FCA 2025 empirical alone, medium; own rows low | none |

## Implications for EvilTrade

- **D4:** IBKR Ireland stays the only venue for a fully autonomous bot, with a concrete operating
  model: TWS API + IB Gateway on the user's server, a limited-permission bot user, weekly human
  2FA login (so "autonomous" means autonomous between weekly logins), Eurex data free. The Web API
  is not an alternative for an individual.
- **D6:** add to the validation ladder: the paper account tests mechanics only (#13); the live
  test logs reconciliation results, missed weekly logins and stop checks; the drawdown stop is
  backtested at the live check frequency. Kill switch = global cancel + flatten + disable + alert.
- **Bot design (if any strategy passes the gate):** target-position logic, persisted order IDs,
  reconcile-before-trade, own 1x notional check, order limits, own fill log reconciled nightly with
  a Flex report, no IBKR data in the public repository.
- Cost of operation is not a decision factor at 250 000 to 1 000 000 CZK (0 to 0.17 points a year).

Questions for the user: None. (Whether he accepts a weekly 2FA approval on his phone is implied by
"check and approve OK"; the review may confirm it with him.)

## Open questions

- Q-105 follow-up (P2, D4/D6): exact time of IBKR's weekly re-authentication for an IB-IE user in
  Europe and whether IB Key push approval can be done from the phone without access to the server,
  so the weekly step takes seconds. (run 20261216T1500)
- (P2, D6) Build and unit-test the operational core (target-position order logic, 1x notional cap,
  drawdown stop with global cancel, reconciliation) in `tools/` against the IBKR paper account
  before any strategy is chosen, or defer until a strategy passes the historical gate? (run 20261216T1500)

## Sources

1. IBKR, TWS API: Daily & Weekly Reauthentication, https://www.interactivebrokers.com/docs/tws-api/doc/tws-settings/daily-weekly-reauthentication, accessed 2026-12-16, official page.
2. IBKR, TWS API: Pacing Limitations, https://www.interactivebrokers.com/docs/tws-api/doc/pacing-limitations, accessed 2026-12-16, official page.
3. IBKR, TWS API: Supported Two Factor Authentication (2FA), https://www.interactivebrokers.com/docs/tws-api/doc/notes-limitations/supported-two-factor-authentication-2-fa, accessed 2026-12-16, official page.
4. IBKR, TWS API: Market Data Limitations, https://www.interactivebrokers.com/docs/tws-api/doc/md/market-data-limitations, accessed 2026-12-16, official page.
5. IBKR, Market Data: Requirements & Support, https://www.interactivebrokers.com/docs/market-data/requirements, accessed 2026-12-16, official page.
6. IBKR, Market Data: FAQ, https://www.interactivebrokers.com/docs/market-data/faq, accessed 2026-12-16, official page.
7. IBKR, Market Data & Users, https://www.interactivebrokers.com/docs/market-data/market-data-users, accessed 2026-12-16, official page.
8. IBKR, Web API Authentication: Introduction, https://www.interactivebrokers.com/docs/web-api/authentication/introduction, accessed 2026-12-16, official page.
9. IBKR, Limitations of the Client Portal Gateway, https://www.interactivebrokers.com/docs/web-api/authentication/cpgw/limitations-of-the-client-portal-gateway, accessed 2026-12-16, official page.
10. IBKR, Web API Authentication FAQ, https://www.interactivebrokers.com/docs/web-api/authentication/faq, accessed 2026-12-16, official page.
11. IBKR, TWS API: Next Valid ID, https://www.interactivebrokers.com/docs/tws-api/doc/next-valid-id, accessed 2026-12-16, official page.
12. IBKR, TWS API Reference: Order, https://www.interactivebrokers.com/docs/tws-api/ref/order, accessed 2026-12-16, official page.
13. IBKR, TWS API: Execution Details, https://www.interactivebrokers.com/docs/tws-api/doc/order-management/execution-details, accessed 2026-12-16, official page.
14. IBKR, TWS API: Open Orders, Completed Orders, ClientId 0 and the Master Client ID, https://www.interactivebrokers.com/docs/tws-api/doc/order-management/open-orders (and /completed-orders, /master-client-id), accessed 2026-12-16, official page.
15. IBKR, TWS API: Cancel Order, https://www.interactivebrokers.com/docs/tws-api/doc/orders/cancel-order, accessed 2026-12-16, official page.
16. IBKR, TWS API: Intelligent Order Resubmission, https://www.interactivebrokers.com/docs/tws-api/doc/tws-settings/intelligent-order-resubmission, accessed 2026-12-16, official page.
17. IBKR, TWS API: Broken API socket connection, https://www.interactivebrokers.com/docs/tws-api/doc/connectivity/broken-api-socket-connection, accessed 2026-12-16, official page.
18. IBKR, TWS API: Account Summary, https://www.interactivebrokers.com/docs/tws-api/doc/accounts/summary, accessed 2026-12-16, official page.
19. IBKR, TWS API Limitations, https://www.interactivebrokers.com/docs/tws-api/doc/notes-limitations/tws-api-limitations, accessed 2026-12-16, official page.
20. IBKR, TWS API: Delayed Market Data, https://www.interactivebrokers.com/docs/tws-api/doc/md/delayed-data, accessed 2026-12-16, official page.
21. IBKR, Flex Web Service: Introduction; Enable and Create Access Token, https://www.interactivebrokers.com/docs/web-api/flex-web-service/introduction, accessed 2026-12-16, official page.
22. IBKR Knowledge Base, "Will liquidation be delayed while I deposit funds in my account?", https://ibkb.interactivebrokers.com/article/289, undated, accessed 2026-12-16, official page.
23. IBKR Ireland, Futures Close Out, https://www.interactivebrokers.ie/en/trading/futures-close-out.php, accessed 2026-12-16, official page.
24. Clark, C., "How to keep markets safe in the era of high-speed trading", Chicago Fed Letter No. 303, Federal Reserve Bank of Chicago, October 2012, https://www.chicagofed.org/-/media/publications/chicago-fed-letter/2012/cfloctober2012-303-pdf.pdf, accessed 2026-12-16, full text.
25. SEC, In the Matter of Knight Capital Americas LLC, Release No. 34-70694, 16 October 2013, https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf, accessed 2026-12-16, full text.
26. FCA, Multi-firm review of algorithmic trading controls: high-level observations, 21 August 2025, https://www.fca.org.uk/publications/multi-firm-reviews/algorithmic-trading-controls-high-level-observations, accessed 2026-12-16, full text.

Prior runs used (not re-cited as sources of this run): 20261212T1200 (reviewed), 20261213T1800
(reviewed), 20261215T1200 (reviewed); 20261216T0300, T0600, T0900 (unreviewed, context only).

Leads not accessed: IBKR Ireland market-data pricing table (did not render, search log #19);
Min and Borch (2022), Social Studies of Science, on systemic failures in algorithmic trading;
Gao, Liu and Wu (2016), Journal of Futures Markets, on the Everbright erroneous trade.
