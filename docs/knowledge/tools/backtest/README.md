# Backtest harness (`tools/backtest/`)

Minimal, tested harness for own historical tests (PROTOCOL 4.7). Design, evidence and limits:
[runs/20261216T1200_Backtest-Harness-Design](../../runs/20261216T1200_Backtest-Harness-Design/README.md).
Python 3 with pandas and numpy; no other dependency. Any result is evidence type `own` (low).

```
python3 -m unittest docs/knowledge/tools/backtest/test_harness.py      # 15 tests
python3 -m unittest docs/knowledge/tools/backtest/test_accounts.py     # 16 tests (cash model, restart, tax)
python3 -m unittest docs/knowledge/tools/backtest/test_futures_data.py # 15 tests (rolls, carry, bond from yield)
python3 -I docs/knowledge/tools/backtest/futures_data.py fetch ~/.cache/eviltrade   # free overlay data + sha256 manifest
python3 -I docs/knowledge/tools/backtest/examples/sma10_us_replication.py <F-F_Research_Data_Factors.csv>
```

## Rules a run must follow when using it

1. **Pre-register** rule, parameters, sample, hold-out start or walk-forward scheme and the
   success criterion in the start commit, before running anything (PROTOCOL 4.7).
2. **Signal interface:** `signal(history) -> target weight`, where `history` holds bars up to
   and including the decision bar. Default fill `next_open`; `next_close` for rules that need
   the whole next bar; `same_close` only with `allow_same_bar_close=True` and a sentence in the
   README on why the signal is known before that close.
3. **Venue:** start from `VENUES`, restate every value with its source and date, override what
   the run verified. Set `lot_value` (one contract in account currency) for futures. A run with
   `VENUES["zero"]` reports no result.
4. **Limits:** `leverage_cap=1.0` and `dd_stop=0.20` are the user's limits; any other value is
   a sensitivity case and says so. The user's restart rule (U-23) is
   `restart=sma_monthend_restart(10), max_restarts=1` on prices with `mark_month_ends()`: one
   automatic restart at a month-end close above the 10-month average (peak reset), a second
   stop stays flat ("waits for the user"). `max_restarts=0` (default) never restarts.
4a. **Futures accounts (Q-128, U-21):** `funded=False, price_is_total_return=True` on a
   total-return index charges the position the cash rate plus `financing_spread`; pass
   `cash_model=futures_account.FuturesCashModel("split" | "ibkr")` so the account earns what
   IBKR Ireland pays (nothing on the first EUR 10 000, NAV-proportional below USD 100 000, no
   interest on margin cash) instead of the full overnight rate. `benchmark.py --project
   --futures-exposure X --cash-model split` does the same per account size.
5. **Tax:** yearly 15 % on a positive mark-to-market result, no loss carry-forward. For a
   comparison with the benchmark also run `tools/benchmark.py` (grid, break-even in bps per
   round trip, `--project`). An account that holds an ETF leg next to futures uses
   `cz_tax.py` (Q-148): FIFO lots with the 3-year test, kinds taxed separately, a net loss of a
   kind ignored, and `split_account_projection()`; an ETF cannot be futures margin at IBKR, so
   size the cash for margin and buffer first (run 20261218T0300).
6. **Trials:** every rule, parameter set and sample goes into `docs/knowledge/trials.md`
   before the results are read; `walk_forward_select` returns the number of trials it used.
   Report PSR and DSR with `trial_count(trials.md)`. Rows marked "harness validation" (a
   replication of an already registered rule) are not counted again.
7. **Haircut:** report the net result and `live_haircut()` (base and pessimistic) next to each
   other; the haircut case is the one compared with the benchmark.
8. **Data:** do not commit licensed raw data; commit a download script and sha256. State
   gaps, survivorship (point-in-time universe for crypto and stocks), roll rule of continuous
   futures, time zone and bar timestamp convention (bar labelled by its close).
9. **Futures data (Q-138, run 20261218T0900):** `futures_data.py` lists free sources with their
   licence (`SOURCES`, `commit_raw`), downloads them to a cache outside the repository with a
   sha256 manifest, and builds unfunded futures excess returns: `held_contract_returns` +
   `crude_last_trade_dates` (real NYMEX crude from EIA, ends 2024-04-05), `synthetic_future_excess`
   (cost of carry: equity, FX, gold) and `bond_future_excess_from_yield` (constant-maturity par
   bond from yields). Feed the harness with `excess_to_tr_index()` and `funded=False,
   price_is_total_return=True`. Spot is not a usable proxy for crude; gold has only a monthly
   average (see that run's README).

## Honest deflated Sharpe ratio (`dsr_honest.py`, run 20261219T1200)

`python3 -m unittest docs/knowledge/tools/backtest/test_dsr_honest.py` (5 tests). Convention for
every DSR quoted from now on: (1) metric = the trial's **active** Sharpe ratio against buy and
hold on the common hold-out (2010-01 onward); (2) annual units, converted to the candidate's
period by dividing V by periods per year; (3) V = max(empirical cross-trial variance of the
comparable trials' annual active Sharpe ratios, mean null variance 1/years); (4) N = number of
strategy families (7 on 2026-12-19), with the raw candidate count from `classify_register()`
(47) as sensitivity. `harness.trial_count()` is kept unchanged for old runs but overcounts
(it includes descriptive, not-run and result rows). Details and the current values:
[runs/20261219T1200_Honest-DSR-Trial-Variance](../../runs/20261219T1200_Honest-DSR-Trial-Variance/README.md).
