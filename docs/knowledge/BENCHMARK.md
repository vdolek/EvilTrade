# Benchmark and cost model

Every strategy is compared with the same benchmark, at the same account sizes, with the same
cost and tax model. Otherwise results of different runs cannot be compared.

_Last updated: 2026-12-10 (added "Return over time": estimate table and `--project`, requested
by the user). Earlier 2026-12-10 (model: separate exemption for strategy and benchmark, scenario grid,
bps per round trip, volatile check; requested by the user. Parameter values unchanged and
still placeholders)._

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

Report results for all four. A strategy that only works at one size has to say so. Other
starting sizes can be computed with `--accounts`.

## Standard horizons

1 year (a gain is normally taxable) and 3 years or more (relevant for the Czech time test).

## What to report for a strategy

- net return per year after all costs and tax, next to the benchmark's;
- the gross return per year the strategy needs just to match the benchmark (break-even), and
  the same expressed as gross edge per round trip in basis points, so that it can be compared
  with per-trade edges reported in the literature;
- the scenario grid (`--grid`): benchmark returns 0, 4, 7 and 10 % a year, 1 and 3 years, each
  also with 20 % yearly volatility of the strategy (see below). A conclusion that holds only
  in the 7 % scenario has to say so;
- cost drag per year as a share of the account, number of trades and turnover per year;
- volatility, maximum drawdown and Sharpe ratio where the source reports them;
- the assumptions used, and every parameter that differs from the table below.

## Cost and tax model

Implemented in [`tools/benchmark.py`](tools/benchmark.py) (Python standard library only):

```
python3 docs/knowledge/tools/benchmark.py --selftest
python3 docs/knowledge/tools/benchmark.py --years 1 --round-trips 12 50 250
python3 docs/knowledge/tools/benchmark.py --fee-fixed 25 --fee-pct 0 --json
python3 docs/knowledge/tools/benchmark.py --grid --round-trips 12 50 250      # standard grid
python3 docs/knowledge/tools/benchmark.py --active-small-sales-exemption 0     # derivatives / CFDs
python3 docs/knowledge/tools/benchmark.py --years 3 --volatility 0.25          # own volatility
python3 docs/knowledge/tools/benchmark.py --project --strategy-returns -0.02 0.03 0.08 \
    --round-trips 50 --horizons 1 3 5 10 --accounts 3000 20000 --volatility 0.20  # over time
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
  money as the benchmark. **bps per round trip** = break-even ÷ (round trips × position
  fraction).
- **Volatile check** (`--volatility`, always on in `--grid`): the strategy's yearly gross
  returns are drawn from a normal distribution (fixed seed, 1 000 paths by default), the
  benchmark stays at the scenario return. The column gives the mean gross return needed for
  the strategy's average final value to match the benchmark. Because Czech s. 10 losses
  cannot be carried forward, a taxed strategy needs more than in the deterministic case; the
  difference is the cost of volatility under tax. Differences below about 0.2 percentage
  points are simulation noise.
- **Tax exemption per side**: `--small-sales-exemption` applies to the benchmark (a security),
  `--active-small-sales-exemption` to the strategy (0 for derivatives and CFDs). Before
  2026-12-10 one parameter applied to both.

Known simplifications: each round trip trades a fixed share of the start-of-year account;
losses are not carried forward (this matches s. 10 of the Czech Income Tax Act); the
100 000 CZK exemption is tested on start-of-year position × round trips, not on actual
proceeds; the benchmark is not volatile; no financing costs, leverage, dividends or inactivity fees;
the tax exemptions are modelled in the simplest possible way. A run that needs more detail
extends the calculation in its own `data/` folder and says so.

## Return over time

A goal of the research (user, 2026-12-10): the knowledge base must allow an approximate
estimate of how much money a strategy makes **over time** (1, 3, 5 and 10 years), for
different strategies and different starting account sizes, after costs and tax, next to the
benchmark.

Two parts:

1. **Estimates** (table below): for each strategy, or strategy class, that a run has assessed,
   a realistic range of gross yearly return before costs (pessimistic, base, optimistic), its
   volatility, maximum drawdown, typical round trips per year and the share of the account
   traded. Values come from the evidence of the runs (net of publication decay and of the
   haircuts the run argues for), not from the best backtest. The review run fills the table
   from reviewed runs only.
2. **Projection** (`--project` in `tools/benchmark.py`): takes those estimates and computes,
   for each starting size (`--accounts`, any CZK amount) and horizon (`--horizons`), the final
   value and net yearly return of the strategy and of the benchmark, and with `--volatility`
   the 10th, 50th and 90th percentile of the final value and the share of paths that end above
   the benchmark.

A projection is a rough estimate, not a forecast. It inherits the confidence of the weakest
input (estimate or cost parameter), and has to be reported with that confidence and with the
pessimistic case first.

| Strategy (class) | Gross return / yr: pessimistic, base, optimistic | Volatility / yr | Max drawdown | Round trips / yr | Position fraction | Account sizes it works at | Confidence | Supporting runs | Date |
|------------------|---------------------------------------------------|-----------------|--------------|------------------|-------------------|---------------------------|------------|-----------------|------|
| Benchmark: global equity index ETF | scenarios 0, 4, 7, 10 % (no forecast yet) | | | 0 | 1 | all | | | |
| _No strategy estimated yet._ | | | | | | | | | |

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
| Exempt gross sale proceeds per year, strategy | `--active-small-sales-exemption` | 100 000 CZK (0 for derivatives and CFDs) | placeholder (Q-003) | |
| Exempt gross sale proceeds per year, benchmark | `--small-sales-exemption` | 100 000 CZK | placeholder (Q-003); whether and how it applies per product is unverified | |

Tax treatment differs by product (shares and ETFs, derivatives, crypto). Until Q-003 is
answered, runs must state which treatment they assumed.
