# Operational core of a bot: build now, build a thin slice, or defer

- Run: 20261219T0900_Bot-Operational-Core-Build-or-Defer
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Infrastructure
- Questions: Q-141, Q-140   Decisions: D6, D4
- Research question: Should the operational core of a bot (target-position order logic, own notional cap, stops with global cancel, reconcile-before-trade, daily statement check, alerts) be built and tested on an IBKR paper or Trading 212 demo account now, before any strategy passes the historical gate, and what is the minimal design that serves every remaining outcome (learning bot, paper tests of candidates, monitoring of the user's buy and hold)?
- Devil's advocate: no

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
