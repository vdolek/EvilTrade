# Overnight "buy the dip" after 2020: evidence, costs and a free-data test

- Run: 20261217T1800_Overnight-Buy-The-Dip-After-2020
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-126   Decisions: D1, D6; user question U-22
- Research question: Does the overnight "buy the dip" rule (long equity index futures in the overnight window only after negative closing order flow; Boyarchenko, Larsen and Whelan) have evidence after 2020 and survive IBKR micro-futures costs, and can it be tested with free data (a proxy for closing order flow) before the user is asked to open a Databento account?
- Devil's advocate: no

## Pre-registration

Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. There is no independent peer-reviewed replication of the "buy the dip" variant after 2020;
     the published RFS 2023 version of Boyarchenko, Larsen and Whelan (BLW) ends its sample
     around 2020 to 2022. Related work on the overnight return (Lou, Polk and Skouras; Bondarenko
     and Muravyev; Hendershott, Livdan and Rösch) supports that the equity premium is earned
     mostly overnight, but does not test the conditional rule.
  2. On IBKR micro futures costs (about 2 to 4 bps per round trip, runs 20261216T0300 and
     20261217T1500, unreviewed) the rule's gross edge per trade (BLW: about 4 % a year from
     roughly half of the trading days, i.e. on the order of 3 bps per trade) is of the same order
     as the cost; I expect it to survive only marginally after commissions and to earn clearly
     less than buy and hold at 1x. It stays at best a low-correlation **complement**, not a way
     to beat buy and hold (D1 unchanged).
  3. A free daily-data proxy can test only a coarser version (whole close-to-open night,
     conditioned on the sign of the day's open-to-close or close-to-close return), not the
     1:30 to 3:30 ET window with signed order flow; so a free test can falsify the broad idea
     but cannot validate the BLW rule. The exact test needs 1-minute CME data (Databento credit,
     U-22 already answered yes by the user).
- **Why this prior:** run 20261216T0300 read BLW Table IX (net 4.04 % a year, Sharpe 1.10, beta
  0.02, 2004 to 2020) and found no replication; overnight-anomaly papers usually weaken after
  publication; the per-trade edge is a few bps, close to realistic costs.
- **What would refute or change it:** a peer-reviewed or central-bank paper showing the
  conditional overnight drift persisting in 2021 to 2026 data, net of commissions, with a return
  near or above buy and hold at 1x; or, conversely, evidence that the overnight drift reversed
  or vanished after 2020 (would turn the lead into "dropped"). For the free-data test, a
  conditional night return after down days that is no larger than after up days in 2021+ would
  count against the mechanism.
- **Own free-data test (pre-registered, PROTOCOL 4.7), run only if free daily OHLC data for SPY
  or an S&P 500 future can be downloaded licence-clean:**
  - Rule T1 (proxy): if the S&P 500 ETF/future's open-to-close return of day t is negative
    (proxy for negative closing order flow, since order imbalance and the day's return are
    positively related), hold long from the close of day t to the open of day t+1; otherwise
    flat. 1x notional, no tuning, no thresholds.
  - Comparators (descriptive, not candidates): unconditional close-to-open every night;
    close-to-open after up days; buy and hold close-to-close.
  - Samples: in-sample = data start to 2020-12-31 (covers BLW's 2004 to 2020); out-of-sample =
    2021-01-01 to latest. Nothing is fitted, so the split only separates pre- and
    post-publication periods.
  - Costs: 2.2 bps per round trip (IBKR micro futures commission plus one tick, run
    20261216T0300) as base, 4 bps as pessimistic; one round trip per active night.
  - Success criterion: out-of-sample mean net return per active night > 0 with t ≥ 2, **and**
    conditional-minus-unconditional difference > 0. Report annualised return, volatility,
    Sharpe, correlation with buy and hold, and deflated Sharpe with the honest trial count from
    `trials.md`. Logged in `trials.md` before results are read.
  - If no free licence-clean data are reachable, no test is run and the run says so.
- **Search plan:**
  - Sources: FRBNY staff report 917 and the RFS 2023 version; Google Scholar / SSRN / RePEc
    citations of BLW; peer-reviewed overnight-return papers (JFE, RFS, JFQA); exchange pages
    on closing auctions and imbalance data (NYSE, Nasdaq, Cboe) for free order-flow proxies;
    CME and IBKR fee pages already verified by runs 20261216T0300 and 20261217T1500 (re-open the
    key numbers).
  - Key terms: "overnight drift" Boyarchenko replication; "overnight drift" 2021 2022 2023 2024;
    "order imbalance" close overnight return reversal futures; "closing auction imbalance"
    free data; Bondarenko Muravyev "market return around the clock"; "overnight returns"
    after 2020.
  - Searches for the opposite answer: "overnight drift disappeared", "overnight returns
    negative 2022", "overnight return anomaly decline after publication", "night trading
    returns reversed".
  - Calculations: `tools/benchmark.py --grid` with derivatives tax
    (`--active-small-sales-exemption 0`) and break-even in bps per round trip; `--project` with
    pessimistic, base and optimistic gross returns for 250 000, 500 000 and 1 000 000 CZK.
