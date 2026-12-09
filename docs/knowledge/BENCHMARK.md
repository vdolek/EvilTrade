# Benchmark and cost model

Every strategy is compared with the same benchmark, at the same account sizes, with the same
cost and tax model. Otherwise results of different runs cannot be compared.

_Last updated: 2026-12-09 (initial version; every parameter value is still a placeholder)._

## The benchmark

**Buy and hold a broad, low-cost, accumulating global equity index UCITS ETF**, bought once
and left alone. A second variant, monthly investing of equal amounts, is used when a strategy
also adds money over time.

The specific fund (ISIN), the broker used to hold it and their costs are not chosen yet. That
is question Q-006.

## Standard account sizes

| Label | Size | Why |
|-------|------|-----|
| Test | 2 000 CZK | middle of the user's test range |
| Test max | 5 000 CZK | top of the user's test range |
| Scaled | 50 000 CZK | the user's target if the bot earns trust |
| Scaled max | 100 000 CZK | the user's upper limit |

Report results for all four. A strategy that only works at one size has to say so.

## Standard horizons

1 year (a gain is normally taxable) and 3 years or more (relevant for the Czech time test).

## What to report for a strategy

- net return per year after all costs and tax, next to the benchmark's;
- the gross return per year the strategy needs just to match the benchmark (break-even);
- cost drag per year as a share of the account, number of trades and turnover per year;
- volatility, maximum drawdown and Sharpe ratio where the source reports them;
- the assumptions used, and every parameter that differs from the table below.

## Cost and tax model

Implemented in [`tools/benchmark.py`](tools/benchmark.py) (Python standard library only):

```
python3 docs/knowledge/tools/benchmark.py --selftest
python3 docs/knowledge/tools/benchmark.py --years 1 --round-trips 12 50 250
python3 docs/knowledge/tools/benchmark.py --fee-fixed 25 --fee-pct 0 --json
```

The model, in words:

- **Benchmark**: convert CZK (FX cost), buy once (order cost), grow at the scenario return less
  the fund's yearly cost, sell at the end (order cost), pay tax unless exempt, convert back.
- **Active strategy**: convert CZK, then each year earn a gross return before costs, pay the
  order cost twice per round trip, pay tax on a positive net gain for the year unless exempt,
  convert back at the end.
- **Order cost** = fixed fee + order value × (percentage fee + half the bid-ask spread +
  per-trade FX cost).
- **Break-even** = the gross yearly return at which the active strategy ends with the same
  money as the benchmark.

Known simplifications: each round trip trades a fixed share of the start-of-year account;
losses are not carried forward; no financing costs, leverage, dividends or inactivity fees;
the tax exemptions are modelled in the simplest possible way. A run that needs more detail
extends the calculation in its own `data/` folder and says so.

## Parameters

**Status of every value below: placeholder.** They come from general knowledge, not from a
research run, and no conclusion may rely on them until a run has verified them from primary
sources. The review run then updates the value, the status, the source link and the date.

| Parameter | Script option | Value | Status | Source, date checked |
|-----------|---------------|-------|--------|----------------------|
| Benchmark gross return per year | `--benchmark-gross-return` | 7 % | scenario, not a forecast; report sensitivity | |
| Fund cost per year (TER) | `--ter` | 0.2 % | placeholder (Q-006) | |
| Fixed fee per order | `--fee-fixed` | 0 CZK | placeholder (Q-002) | |
| Percentage fee per order | `--fee-pct` | 0.1 % | placeholder (Q-002) | |
| Half bid-ask spread | `--half-spread-pct` | 0.05 % | placeholder (Q-015) | |
| FX cost per trade side | `--trade-fx-pct` | 0 % | placeholder (Q-002, Q-030) | |
| FX cost on deposit and withdrawal | `--fx-pct` | 0.25 % | placeholder (Q-002, Q-030) | |
| Income tax rate on gains | `--tax-rate` | 15 % | placeholder (Q-003) | |
| Time test: holding period for exemption | `--time-test-years` | 3 years | placeholder (Q-003) | |
| Exempt gross sale proceeds per year | `--small-sales-exemption` | 100 000 CZK | placeholder (Q-003); whether and how it applies per product is unverified | |

Tax treatment differs by product (shares and ETFs, derivatives, crypto). Until Q-003 is
answered, runs must state which treatment they assumed.
