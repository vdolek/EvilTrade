# Operational core of a bot: build now, build a thin slice, or defer

- Run: 20261219T0900_Bot-Operational-Core-Build-or-Defer
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Infrastructure
- Questions: Q-141, Q-140   Decisions: D6, D4
- Research question: Should the operational core of a bot (target-position order logic, own notional cap, stops with global cancel, reconcile-before-trade, daily statement check, alerts) be built and tested on an IBKR paper or Trading 212 demo account now, before any strategy passes the historical gate, and what is the minimal design that serves every remaining outcome (learning bot, paper tests of candidates, monitoring of the user's buy and hold)?
- Devil's advocate: no
- Length: about 3 500 words including the Key findings table and Sources (about 2 500 of running text); not split because the build-or-defer answer depends on the paper-account facts and the effort estimate together.

## Pre-registration

Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. **Build a thin slice now, defer the broker-specific parts.** The strategy-independent core
     (target-position order logic, pre-trade limits: notional cap, order size and count, the
     stop with its restart state machine, reconcile-before-trade, append-only fill and decision
     log, dead-man alerts) can be written and unit-tested against a **simulated broker** in a few
     person-days (estimate 3 to 6), and is worth building now because every remaining outcome
     (learning bot, paper test of a candidate, a paper portfolio for idea I-1, monitoring of the
     user's buy and hold) needs the same parts. The IBKR adapter (IB Gateway, TWS API,
     weekly 2FA, Flex report check) and a paper soak test should be **deferred** until a strategy
     passes the historical gate or the user picks the learning-bot direction, because paper fills
     are simulated and say nothing about real costs, so a paper soak test now buys mechanics
     knowledge only.
  2. **Paper and demo accounts test mechanics, not costs or edge.** IBKR paper trading needs a
     live (funded) IBKR account and simulates fills; it does not receive market data
     subscriptions of its own (shares the live user's data). Trading 212 demo allows automated
     strategies (support answer, U-8) but its fills are simulated, the API is in beta with
     limited order types and rate limits. Neither can validate the edge or the measured
     cost per fill.
  3. **Value of information is low for D1 and moderate for D6/D4.** Building the core cannot
     change D1 (the missing edge), but it shortens the path for whichever direction the user
     picks at the 2026-12-20 checkpoint and turns the D6 ladder from text into tested code.
  4. Good-practice reference: MiFID II RTS 6 (Delegated Regulation 2017/589) and ESMA guidance
     require for investment firms: testing in a separate environment before deployment,
     pre-trade controls (price collars, maximum order value and volume, maximum messages),
     a kill functionality, real-time monitoring and post-trade reconciliation. These do not bind a
     natural person, but they give a checklist the thin slice can follow.
- **Why this prior:** reviewed run 20261216T1500 (IBKR operations: TWS API + IB Gateway, weekly
  2FA, no risk logic in the API, `Leverage` excludes futures, executions only since midnight,
  paper fills simulated); reviewed runs 20261212T1200 (minimal safe architecture, read-only keys)
  and 20261214T1500 (Trading 212 read-only scopes); the harness of run 20261216T1200 already
  contains a tested stop and restart state machine; D1 leans "no active bot beats buy and hold"
  (medium), so broker integration now risks building for a strategy that never comes.
- **What would refute or change it:**
  - IBKR paper trading available without a funded live account, or with realistic fills and
    real costs (would raise the value of an early paper soak test → "build fully now");
  - Trading 212 demo API withdrawn, or its terms forbidding automation on demo too (removes the
    free demo path);
  - evidence that operational failures of small automated traders are dominated by causes that
    only a live or paper broker connection reveals (session, data, broker-side rejections), so a
    simulated broker tests little (→ build the adapter now);
  - evidence (engineering or trading literature) that infrastructure built before a validated
    strategy is mostly wasted or shapes the strategy search badly (→ "defer all");
  - an effort estimate far above 6 person-days for the slice once its parts are listed against
    the existing harness (→ defer).
- **Search plan:**
  - Primary, IBKR: paper trading account rules (who can open, funding, market data sharing,
    simulated fills, limitations of paper orders), TWS API paper port and differences.
  - Primary, Trading 212: public API documentation (demo and live environments, endpoints,
    order types available via API, rate limits, beta status), help-centre on demo/practice
    accounts.
  - Primary, regulators: Commission Delegated Regulation (EU) 2017/589 (RTS 6) articles on
    testing, pre-trade controls, kill functionality, post-trade controls; ESMA guidelines or
    Q&A on algorithmic trading; FCA algorithmic trading reviews (2018 report and 2025
    multi-firm review already archived in run 20261216T1500).
  - Engineering and trading literature: software failures in automated trading (SEC Knight
    order, archived), studies or professional sources on paper-versus-live differences,
    López de Prado on the "production chain" versus building strategy first; ESMA or FCA
    statements on testing environments.
  - Key terms: "IBKR paper trading account requirements", "paper trading account limitations
    interactive brokers", "Trading 212 API demo environment", "RTS 6 kill functionality
    pre-trade controls article", "conformance testing algorithmic trading", "paper trading vs
    live trading slippage study".
  - **Opposite-answer searches:** "build trading infrastructure before strategy waste" /
    "most algorithmic trading projects fail infrastructure" (does building first pay?);
    "IBKR paper trading realistic fills" (is paper good enough to measure costs, which would
    favour building the adapter now?); "simulated broker testing insufficient trading system
    failures broker connectivity" (does a simulated broker miss the failures that matter?).
  - Optional own work (one-off, in `data/`): list the parts of the core against existing
    `tools/backtest/` code to ground the effort estimate in person-days; no backtest, no trial
    in `trials.md` (no strategy is tested).

## TL;DR

Build only the broker-independent **thin slice** now, and defer both broker adapters and any paper
soak test until the user picks a direction at the 2026-12-20 checkpoint. A paper or demo account
tests mechanics, not edge or costs. IBKR paper fills are simulated from the top of the book, the
rest of a partly filled market order is rejected, and the paper account opens only after a live
IBKR account is funded (#1–#4). In the one prospective comparison found, live price slippage was
about 6 times the paper slippage (#11). The parts that matter most are cheap and need no broker:
target-position logic, an intent journal, reconcile-before-trade, the 1x cap, order limits and
the drawdown kill. Trading 212 order endpoints are not idempotent and invite duplicate orders (#6).
Knight-type failures are failures of these controls and of deployment discipline (#8, #9). Most
catastrophic software failures come from error handling that simple tests catch (#10). A
prototype written in this run (316 lines, 11 passing fault-injection tests) shows the slice costs
about 2.5 to 4.5 person-days to finish; each broker path adds 2 to 6 person-days plus 4 to 8 weeks
of soak (#13, #14, own, low).

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | An IBKR paper trading account "will not be opened until your account has been funded"; "Only existing clients can request a Paper Trading Account". | [1] | "How Paper Trading Accounts Work", "Limitations" (page updated 22 Oct 2026) | primary | high |
| 2 | IBKR paper trades do not execute on any exchange; "Fills are simulated from the top of the book; no deep book access"; stops and complex orders "are always simulated"; the simulator "will reject the remainder of any exchange-directed market order that partially executes". | [1] | "How Paper Trading Accounts Work", "Limitations" | primary | high |
| 3 | IBKR paper accounts carry the same trading permissions, market data subscriptions and base currency as the live account, start with "USD 1,000,000" of paper equity (resettable to up to five times the production account's value), and "may be closed due to inactivity". | [1] | "How Paper Trading Accounts Work" | primary | high |
| 4 | The TWS API paper environment "relies on more simulated technologies … order execution may vary"; for the Web API, live and paper access both require a live account that is "fully open and funded" and of the "IBKR Pro" type. | [2], [3] | [2] "Paper Trading"; [3] whole page | primary | high |
| 5 | The Trading 212 Public API is "in beta", has a demo and a live environment with the same endpoints, works only for Invest and Stocks ISA, executes orders "only in the primary account currency", and "Multi-currency accounts are not currently supported through the API". | [4] | "General Information", "API Environments", "API Limitations" | primary | high |
| 6 | Trading 212's market and limit order endpoints are "not idempotent. Sending the same request multiple times may result in duplicate orders". Rate limits: market orders 50 requests a minute, limit orders 1 request per 2 s, listing pending orders 1 request per 5 s. Orders by quantity only. At most 50 pending orders per ticker. | [5], [6], [4] | [5], [6] request descriptions; [4] "Function-Specific Limits" | primary | high |
| 7 | RTS 6 (binding on investment firms, used here only as a checklist) requires a test environment separate from production (art. 7), limits set in advance on instruments, order value and number, and positions (art. 8), a kill functionality that cancels all unexecuted orders (art. 12), and pre-trade controls (art. 15: price collars, maximum order value and volume, message limits, and throttles that disable the system "until re-enabled by a designated staff member"). Art. 17(3) adds reconciliation of the firm's own trading logs with the broker's records. | [7] | arts. 7(1), 8, 12(1), 15(1) and (3), 17(3) | copy (law text, as adopted) | medium |
| 8 | FCA (2018): well-defined deployment procedures are "critical" to avoid errors "such as those faced by Knight Capital Group". Testing that covers only "operational efficiency" and the strategy's P&L is poor practice. | [8] | para. 3.8; "Poor practice" box after para. 6.12 | primary-old | medium |
| 9 | Knight Capital: a moved function was never retested; no second technician reviewed the deployment; the faulty server sent orders "without regard to the number of share executions Knight had already received"; there was no incident-response procedure. | [9] | paras. 14, 15, 16, 26, 27 | primary-old | medium |
| 10 | In 198 sampled production failures of five distributed systems, 92 % of catastrophic failures came from incorrect handling of non-fatal errors that the software had explicitly signalled. In 58 %, the fault could easily have been found by simple testing of the error-handling code, and 77 % of the failures can be reproduced by a unit test. | [10] | section 1, Table 4 | peer-reviewed | medium (for those systems); applying it to a trading bot is own inference, low |
| 11 | In a prospective crypto test of four AI trading methods (about 4 weeks of live trading), live returns were lower than paper returns for 3 of 4 methods, by up to 6.38 points. Average price slippage rose from 0.31‰ on paper to 1.86‰ live. Paper was still closer to live than the backtest, and no method beat the market live. | [11] | section 4.3, Table 5, section 4.4 | working-paper | low |
| 12 | López de Prado: a strategy developer working alone has "the odds … stacked against" them, because "it takes almost as much effort to produce one true investment strategy as to produce a hundred", including infrastructure and execution simulators. | [12] | "Solution #1: the meta-strategy paradigm", p. 4 | copy (working paper) | low |
| 13 | A broker-independent core of 213 lines with 11 passing tests on a simulated broker with injected faults covers the following: target-position orders that survive a lost acknowledgement without a duplicate; pending orders counted against the target; a 1x cap that counts futures notional; reconciliation that halts on an unknown position; a drawdown kill (cancel, flatten, disable) with one automatic restart, after which a second stop waits for the user; order-value and order-count throttles; and an intent journal written before each send. | [13] | `data/core_prototype/`, `test_output.txt` | own | low |
| 14 | Effort: thin slice (core, alerts, deployment drills, tax glue) about 2.5–4.5 person-days, all testable offline. The Trading 212 demo path adds about 2–4 person-days plus 4–8 weeks of soak. The IBKR path adds 3–6 person-days and needs a funded IBKR account first. | [14] with #1, #3 | `data/effort.md` | own | low |

Every row has its excerpt in `data/sources.md` (rows 13 and 14 are own work).

## Analysis

### 1. What a paper or demo account can and cannot tell us

The prior is confirmed for IBKR and sharpened. A paper account cannot be the first step for this
user. It opens only after a live IBKR account is funded, and only existing clients can ask for
one (#1, #4). The user has no IBKR account today (DECISIONS.md, D4). So an "IBKR paper test now"
means opening and funding an IBKR account first, which is a real step with KYC and money and
belongs to the direction decision, not to an infrastructure run. Once open, the paper account is
useful for the adapter: the same API, the same permissions and market data, and the same gateway
life cycle (daily restart, weekly 2FA, reviewed run 20261216T1500). That is where the anecdotal
failure reports point too (search log #21). It is not useful for costs. Fills come from the top
of the book, stops are simulated, and the rest of a partly filled market order is rejected (#2).
The only prospective three-stage comparison found shows the same thing on crypto venues: paper
returns were closer to live than backtests, but live slippage was about 6 times the paper slippage
(#11, low). The paper equity also needs a reset to a realistic size (up to five times the live
account's value is allowed, #3), or the cap and stop arithmetic is tested at USD 1 million.

Trading 212's demo is free and needs no funding. It uses the same endpoints as live (#5), and
Trading 212 support has said that full automation is permitted there (reviewed, D4). It tests
mechanics only, for the same reason. Reading the docs in this run found two design facts:

- **The order endpoints are not idempotent** (#6). A retry after a timeout can double a position.
  The bot must never resend blindly. It recomputes `target − confirmed − pending` after reading
  the open orders, which the prototype tests (#13). Listing pending orders is limited to one
  request per 5 s, so a reconcile cycle takes seconds, which is fine for daily or monthly rules.
- **The API works only in the primary account currency and does not support multi-currency
  accounts** (#5). The user's Trading 212 account has CZK as its primary currency. D4's
  human-entered design pays from an EUR balance to avoid FX, and that is something the app can
  do but the API cannot. Any API-placed order on that account would presumably be converted from
  CZK at the 0.15 % FX fee per side (inference, low; the help-centre page could not be opened). This
  matters for a semi-automated "draft order" design and goes to the Inbox.

### 2. What the core must contain, and why it does not need a broker

The control list is the same from three independent directions. RTS 6 lists the following for
firms: a separate test environment, limits set before deployment, a kill function, pre-trade
value, volume and message limits, throttles that disable the system until a person re-enables it,
and reconciliation of own logs with the broker's records (#7). The FCA says deployment discipline
is critical (#8). Knight's loss came from a component that ignored fills already received, from
an unreviewed deployment and from missing incident procedures (#9). The reviewed IBKR operations
run reached the same list from the broker's documentation. None of these controls needs a broker
connection to be written or tested. Yuan et al. found that the catastrophic failures of
production systems mostly sit in error handling that simple tests would catch (#10). Their systems
are not trading bots, so this transfer is an analogy (low). It is the reason a simulated broker
with fault injection (lost acknowledgement, rejection, pending fills, external trades) is the
right test bed for the slice. The prototype shows the slice is small: 213 lines, written and
tested in this run (#13).

What a simulated broker cannot test is adapter behaviour: IB Gateway's daily restart and weekly
login, order resubmission after a reconnect, executions that IBKR keeps only since midnight, Trading
212's real rate-limit responses, and how instruments are named. Those need the demo or paper
account, which is why the soak test goes with the adapter, not with the slice.

### 3. Build now, thin slice, or defer: value of information

The options open at the checkpoint (DECISIONS.md D1 and U-16, the 18:00 synthesis) are as
follows. (a) End active research and keep buy and hold. (b) A small learning bot with a
pre-registered rule and an honest benchmark. (c) Paper tests of a candidate, for example
small-cap momentum, which today's 06:00 devil's-advocate run found weakened but not dead
(unreviewed, run 20261219T0600). The parked idea I-1 (AI stock picking on a paper portfolio)
would add another.

- Under (a) nothing is needed. The user rejected a passive watchdog on 2026-12-14. A built slice
  would be 2.5 to 4.5 person-days wasted, a small loss.
- Under (b) and (c), and under I-1, the slice is needed in the same form: journal, target
  positions, limits, stop and restart, reconciliation, records. Only the adapter differs: Trading
  212 demo for ETFs and shares, IBKR for futures. An adapter or soak test built before the choice
  risks building the wrong one, and the IBKR one cannot start before an account is funded.
- The slice cannot change D1. It changes D6, because the validation ladder becomes tested code
  rather than text, and it shortens the time from a decision to a running test by about a week.

The practitioner view is "do not build technology you don't need yet" (Robot Wealth, opinion,
search log #18). López de Prado's warning that one person carries the whole production chain (#12)
points the same way. The thin slice is cheap and needed by most outcomes. The adapters and the
soak test should wait for the direction. **Recommendation: thin slice yes, adapters and soak test
deferred.** In practice the slice already exists as a prototype in this run's `data/`. It should
move to `tools/` (with persisted state, a config file and the alert channel) only if the user
picks (b), (c) or I-1. Until then nothing more should be built.

### Counter-arguments and limitations

- **"Build the adapter now: the real failures are at the broker."** The anecdotal reports (search
  log #21) and the reviewed IBKR run say that daily restarts, weekly logins, pacing limits and lost
  responses dominate in practice. That is right, and it is why the adapter must get a soak test
  before any live money. It does not argue for building it before the venue is known. The
  duplicate and lost-response failures are already handled in the slice.
- **"Defer everything."** If the checkpoint ends active research, the prototype hour was the
  whole cost. Nothing else was spent.
- **Effort figures are own estimates** (#14, low). They assume a developer who knows Python and
  that the existing `tools/backtest/` modules are reused. The IBKR range is the least certain.
- **The study in #11 is a single preprint** on crypto venues over four weeks (low). The paper
  limitations in #2 are IBKR's own statement and stand without it.
- **RTS 6 was read from the legislation.gov.uk "as adopted" copy**, because EUR-Lex refused the
  automated request (medium). It does not bind a natural person trading their own account. It is
  used only as a checklist.

### Deviations from the pre-registration

Confirmed: thin slice now, adapters deferred; paper and demo accounts test mechanics only; an IBKR
paper account needs a funded live account; RTS 6 content as expected (the kill function is art.
12, pre-trade controls art. 15). Changed or new: the effort for the slice is lower than the
pre-registered 3–6 person-days (2.5–4.5), because the prototype was written in the run. New were
the non-idempotent Trading 212 order endpoints and the primary-currency limit of the API (not in
the prior), the IBKR market-data sharing being "the same as specified for your regular account"
rather than a separate share, and the paper equity reset rule. The prototype was optional in the
search plan and was done. No backtest was run and nothing was added to `trials.md`.

### Strategy checklist (PROTOCOL 4.4) and benchmark

Not applicable: no strategy is assessed, so no `benchmark.py` grid or `--project` run. The running
cost of the core is zero at the user's sizes (own server, Eurex and end-of-day data free; reviewed
runs 20261216T1500 and 20261212T1800). The cost is the person-days in #14, which do not enter the
break-even.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1, #2 IBKR paper needs funding; top-of-book fills; remainder of partial market order rejected | [1] re-fetched raw | three sentences found verbatim | none |
| #6 Trading 212 market order not idempotent, 50 req / 1 min | [5] re-fetched raw | "this endpoint is not idempotent. Sending the same request multiple times may result in duplicate orders. Rate limit: 50 req / 1m0s" verbatim | none |
| #5 API does not support multi-currency | [4] re-fetched raw | "Multi-currency accounts are not currently supported through the API" verbatim | none |
| Extra counter-evidence search: do real bot failures come from causes a simulated broker cannot test? | WebSearch, search log #21 | no formal study; anecdotes stress daily restarts, weekly login, pacing and lost responses | Added to the counter-arguments: the soak test is tied to the adapter; the conclusion is unchanged |
| Confidence caps | all rows | broker docs live and dated: primary, high (facts of record); RTS 6 copy: medium; FCA 2018 and SEC 2013: primary-old, medium; Yuan peer-reviewed, empirical alone: medium; arXiv preprint: low; López de Prado copy of a working paper: low; own: low | none |

## Implications for EvilTrade

- **D6:** the validation ladder gets an engineering stage that comes before any demo or paper
  stage. The core must pass offline fault-injection tests (lost acknowledgement, rejection,
  pending fill, external trade, drawdown kill and restart, throttles). A paper or demo soak test
  checks only the adapter and the operator. Paper fills are never used as cost evidence; costs
  come from the live micro test (U-18) or from measured spreads. Add a written deployment checklist
  with a second look before each deployment, and a monthly kill-switch drill.
- **D4:** the Trading 212 API cannot use the EUR balance of a CZK-primary account (#5). A
  semi-automated "draft order" design at Trading 212 would probably pay the 0.15 % FX fee per side,
  unlike the human-entered design. Re-check this before that design is chosen (Inbox). An IBKR
  paper test needs a funded IBKR account first, so it belongs to the direction decision.
- **Bot design (any direction that builds one):** never resend an order. Always recompute
  `target − confirmed − pending` after reading open orders. Write the intent journal before
  sending. Count futures notional yourself. Halt on any reconciliation mismatch. A throttle trip
  disables the bot until the user re-enables it.
- **For the 2026-12-20 checkpoint:** if the user picks a learning bot or paper tests, the next
  step is to move the prototype into `tools/` and add the Trading 212 demo adapter, about one week
  of work and then 4–8 weeks of demo soak. The IBKR adapter follows only if a futures design is
  chosen and an IBKR account is opened. If the user ends active research, nothing more is built.

Questions for the user: none from this run. The direction question at the checkpoint covers it.

## Open questions

- 2026-12-19 | 20261219T0900_Bot-Operational-Core-Build-or-Defer | Platforms and fees | D4 | P2 | The Trading 212 API executes orders "only in the primary account currency" and does not support multi-currency accounts: does an API order for an EUR ETF on the user's CZK-primary account always pay the 0.15 % FX fee per side, even when an EUR balance exists, and does that change the cost of the semi-automated "draft order" design against the human-entered one? (Test on the demo with a read of the resulting transaction, or ask support.)
- 2026-12-19 | 20261219T0900_Bot-Operational-Core-Build-or-Defer | Infrastructure | D6 | P3 | If the checkpoint picks a learning bot, paper tests or I-1: move `runs/20261219T0900_Bot-Operational-Core-Build-or-Defer/data/core_prototype` into `tools/bot/`, persist its state, add an alert channel and the Trading 212 demo adapter, and run a 4–8 week demo soak with a monthly kill drill. Defer the IBKR adapter until a futures design is chosen and an IBKR account is funded.

## Sources

1. Interactive Brokers, Client Portal User Guide, "About Paper Trading Accounts", last updated 22 October 2026, https://www.ibkrguides.com/clientportal/aboutpapertradingaccounts.htm, accessed 2026-12-19, official page.
2. Interactive Brokers, TWS API documentation, "TWS API Limitations", https://interactivebrokers.com/docs/tws-api/doc/notes-limitations/tws-api-limitations.md, accessed 2026-12-19, official page.
3. Interactive Brokers, Web API documentation, "Trading Access for Individuals", https://www.interactivebrokers.com/docs/web-api/trading/getting-started/trading-access-for-individuals.md, accessed 2026-12-19, official page.
4. Trading 212, Public API (v0) reference, "General Information / Key Concepts" and "Rate Limiting", https://docs.trading212.com/api/section/general-information/key-concepts, accessed 2026-12-19, official page.
5. Trading 212, Public API reference, "Place a Market order", https://docs.trading212.com/api/orders/placemarketorder, accessed 2026-12-19, official page.
6. Trading 212, Public API reference, "Orders" and "Place a Limit order", https://docs.trading212.com/api/orders and https://docs.trading212.com/api/orders/placelimitorder, accessed 2026-12-19, official page.
7. Commission Delegated Regulation (EU) 2017/589 (RTS 6), as adopted, arts. 5, 7, 8, 12, 15, 17, https://www.legislation.gov.uk/eur/2017/589/article/12/adopted (and the other article numbers), accessed 2026-12-19, third-party copy (original: https://eur-lex.europa.eu/eli/reg_del/2017/589/oj, not accessible from this session).
8. Financial Conduct Authority, "Algorithmic Trading Compliance in Wholesale Markets", February 2018, https://www.fca.org.uk/publication/multi-firm-reviews/algorithmic-trading-compliance-wholesale-markets.pdf, accessed 2026-12-19, full text.
9. U.S. Securities and Exchange Commission, In the Matter of Knight Capital Americas LLC, Release No. 34-70694, 16 October 2013, https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf, accessed 2026-12-19, full text.
10. Yuan, D., Luo, Y., Zhuang, X., Rodrigues, G. R., Zhao, X., Zhang, Y., Jain, P. U., Stumm, M., "Simple Testing Can Prevent Most Critical Failures", 11th USENIX Symposium on Operating Systems Design and Implementation (OSDI), 2014, https://www.usenix.org/system/files/conference/osdi14/osdi14-paper-yuan.pdf, accessed 2026-12-19, full text.
11. Yu, X. et al., "Can AI Make Money in Crypto? Measuring the Gap from Backtests to Real Markets", arXiv:2609.34510v1, 28 September 2026, https://arxiv.org/pdf/2609.34510, accessed 2026-12-19, full text.
12. López de Prado, M., "The 10 Reasons Most Machine Learning Funds Fail", version of 27 January 2018, https://www.garp.org/hubfs/Whitepapers/a1Z1W0000054x6lUAA.pdf, accessed 2026-12-19, third-party copy (original: https://papers.ssrn.com/sol3/papers.cfm?abstract_id=3104816).
13. Own prototype and tests, `data/core_prototype/` (this run).
14. Own effort estimate, `data/effort.md` (this run).

Perspective only, not evidence: Longmore, K., "Don't Over-Engineer your Trading Business… Make Money Instead", Robot Wealth, 14 June 2025, https://robotwealth.com/dont-over-engineer-your-trading-business-make-money-instead/, accessed 2026-12-19.

Leads not accessed: EUR-Lex original of Regulation 2017/589 (bot protection); Trading 212 help-centre article 360007380937 on the practice account (empty shell); IBKR Campus republication of the Robot Wealth article (wp-json not served).
