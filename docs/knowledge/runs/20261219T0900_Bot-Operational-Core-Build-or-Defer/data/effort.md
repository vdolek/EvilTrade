# Effort estimate for the operational core (own, low)

Own estimate in person-days of focused work by one developer who knows Python, based on the
component list from reviewed run 20261216T1500 (IBKR operations), reviewed run 20261212T1200
(minimal safe architecture), the Trading 212 API documentation read in this run, the existing
code in `tools/backtest/`, and the prototype in `core_prototype/` (213 + 103 lines, 11 passing
tests, written in this run). Ranges, not measurements; no source supports them beyond that.

| # | Component | Depends on strategy? | Reuse | Estimate (person-days) | Test without a broker? |
|---|-----------|----------------------|-------|------------------------|------------------------|
| A | Core: target-position logic, intent journal, reconcile-before-trade, pre-trade limits (notional cap incl. futures, order value, order count), drawdown stop with kill and one restart, persisted state (peak, restarts, state) across process restarts | no | prototype in this run; stop and restart rule mirror `harness.sma_monthend_restart` | 1–2 (harden the prototype, persist state, config file) | yes (simulated broker with fault injection) |
| B | End-of-day data: fetch, staleness / gap / jump checks, second-source cross-check of the closing price | partly (instruments) | `futures_data.py` fetch and manifest patterns | 1–2 | yes (recorded files) |
| C | Alerts: message channel plus an external dead-man heartbeat (run happened, data fresh, gateway logged in) | no | none | 0.5–1 | yes |
| D | Tax and records: per-lot FIFO records, CZK conversion, yearly report from the fill log | no | `cz_tax.py` LotBook | 0.5–1 | yes |
| E | Trading 212 adapter: read-only reconciler (positions, orders, history) and, on demo only, order placement with the documented rate limits and no idempotency | no | run 20261214T1500 scopes | 1–2 | demo account (free, no funding) |
| F | IBKR adapter: IB Gateway + TWS API, reconnect, Master Client ID, `reqGlobalCancel`, nightly Flex-report check, weekly 2FA alert | no (but only needed for futures or a fully autonomous design) | none | 3–6 | paper account only after a funded live IBKR account exists |
| G | Deployment procedure and drills: checklist with second look before each deployment, monthly kill-switch drill, restore-from-journal drill | no | Knight / FCA lessons | 0.5 | yes |
| H | Soak test on demo or paper | — | — | elapsed 4–8 weeks, about 10 minutes a day of operator time | — |

Totals:
- **Thin slice (A + C + G, with D glue):** about 2.5–4.5 person-days; testable entirely offline.
- **Plus Trading 212 demo path (B + E + H):** about 4.5–8.5 person-days plus 4–8 weeks elapsed.
- **Plus IBKR path (F + its soak):** a further 3–6 person-days, and an IBKR account must first be
  opened and funded ([1], [3]).

What a prototype hour bought in this run: the 11 tests cover a lost acknowledgement after a fill,
a pending order counted against the target, a non-idempotent resend, the 1x cap counting futures
notional, a manual trade detected by reconciliation, the drawdown kill with one restart and a
second stop that waits for the user, the order-count throttle, the maximum order value, and the
intent journal written before sending.
