# Operating design of a fully autonomous bot at IBKR Ireland

- Run: 20261216T1500_IBKR-Autonomous-Bot-Operations
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Infrastructure
- Questions: Q-105, Q-092   Decisions: D4, D6
- Research question: What operating design does a fully autonomous bot at IBKR Ireland need for a Czech natural person (API choice, self-hosted server, session and reconnect handling, order idempotency, position reconciliation, kill switch incl. the 20 % drawdown stop, alerting, market-data subscriptions and their cost), and what are the documented failure modes?
- Devil's advocate: no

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
