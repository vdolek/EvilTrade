# Account size, return estimates and the 20 % drawdown stop

- Run: 20261216T1800_Account-Size-Returns-And-DD-Stop
- Status: reviewed
- Model: claude-opus-5-5
- Pillar: Risk management
- Questions: Inbox P1 (return estimates per account size, direction change 2), Q-018, Q-092, Q-031   Decisions: D1, D6
- Research question: For each candidate still considered (today's 03:00 and 09:00 runs, the momentum tilt, buy and hold), what return range after costs and Czech tax does `tools/benchmark.py --project` give at 250 000, 500 000 and 1 000 000 CZK, how often would the 20 % drawdown stop trigger at 1x leverage, and which account size should be recommended?
- Devil's advocate: no
- Length: about 3 300 words of text including the findings table, above the soft limit because the account-size and drawdown-stop parts share one data set and one set of projections; splitting would have duplicated them.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- **Hypothesis / expected answer:**
  1. Account size between 250 000 and 1 000 000 CZK does **not** change the net return of any
     candidate relative to buy and hold in a material way: futures costs are per contract
     (about 2 bps per round trip at every size), and the only fixed costs (market data of at most
     a few USD a month, a one-off data purchase of about USD 100 to 125) cost under about
     0.3 points a year at 250 000 CZK and under 0.1 at 1 000 000 CZK. Size matters only through
     granularity (whole contracts at 1x). Expected recommendation: no account size is justified
     for live money **for return**, because no candidate beats buy and hold in the base case; if
     the user still wants a live bot, the smallest size that allows 1x granularity of the chosen
     contracts (about 250 000 CZK) and not more.
  2. The 20 % drawdown stop and the return goal pull in opposite directions: a candidate with
     equity-like return (buy and hold of the index, a 1x index future, a momentum tilt, the
     last-half-hour overlay on a 1x index future) has equity-like volatility (about 15 % to 20 %)
     and will hit a 20 % drawdown from peak often: expected roughly 10 % to 25 % of 1-year
     windows, 30 % to 50 % of 3-year windows and 40 % to 65 % of 5-year windows on long histories.
     A low-volatility candidate (1x diversified trend book, about 3 % to 4 % volatility; overnight
     "buy the dip", about 4 % volatility) will almost never hit it, but earns far less than the
     index.
  3. "Stop and stay flat" (the harness default until a restart rule exists) costs an
     equity-like candidate about 1 to 3 points a year of expected return over 5 to 10 years
     compared with no stop; the stop does not improve long-run return for a random-walk-like
     asset.
- **Why this prior:** today's 03:00 and 09:00 runs (unreviewed) found no short-horizon or trend
  rule that beats buy and hold at 1x; per-contract futures pricing (run 20261216T0300,
  unreviewed); the analytic result for the maximum drawdown of a Brownian motion with drift
  (drawdown probability grows with sigma and horizon and falls with drift); world equities had
  drawdowns of 20 % or more in 2000 to 2003, 2008 to 2009, 2011, 2020 and 2022.
- **What would refute or change it:** (a) historical 1-, 3- and 5-year hit rates for a broad
  equity index well below the ranges above (for example under 20 % for 5-year windows); (b)
  peer-reviewed evidence that a 20 % drawdown stop-loss on an equity index raises long-run
  return (stop-loss literature such as Kaminski and Lo); (c) a fixed cost that does not scale
  with the account (for example a commission minimum or a data fee) large enough to make
  250 000 CZK clearly worse than 1 000 000 CZK; (d) a candidate whose base case beats buy and
  hold after Czech tax at some size.
- **Own calculation (PROTOCOL 4.7), pre-registered:** this run tests no new trading signal; it
  measures how often a fixed risk rule (stop all trading when equity falls 20 % from its running
  peak, then stay in cash at the risk-free rate) would have triggered, and what it cost.
  - Series: (i) US total market, daily, Kenneth French data library (Mkt-RF + RF), July 1926 to
    the latest month; (ii) developed-markets total market, monthly, French library (Mkt-RF + RF),
    July 1990 to the latest month; (iii) AQR TSMOM factor scaled to 1x (÷3.84) plus RF, monthly,
    1985/1990 to the latest month, as computed in run 20261216T0900 (unreviewed); (iv) synthetic
    paths (normal daily returns) for each candidate's pessimistic, base and optimistic return and
    volatility, 10 000 paths, fixed seed.
  - Measures: share of rolling windows (start every month) of 1, 3 and 5 years in which the
    drawdown from the running peak (measured from the window start, the live account's
    inception) reaches 20 %; terminal-wealth ratio "stop and stay flat" vs "no stop" over 5 and
    10 years (median and mean); sensitivity at 2x and 3x gross exposure (daily rebalanced,
    financing at RF) because the user asked on 2026-12-16 for leverage up to 2x to 3x to be
    tested, marked as a sensitivity case only.
  - No parameter is tuned; the 20 % level is the user's rule. Logged in `trials.md` as a
    measurement of the user's risk rule, not as a candidate strategy.
  - Success criterion: none (descriptive); the result refutes hypothesis 2 if the 5-year hit rate
    of the broad equity series is below 20 %.
- **Return estimates:** take each candidate's pessimistic / base / optimistic gross return from
  the reviewed "Return over time" table of `BENCHMARK.md` and from today's unreviewed runs (marked
  as such); run `benchmark.py --project` at 250 000, 500 000 and 1 000 000 CZK for 1, 3, 5 and
  10 years with the venue's costs (IBKR futures: per-contract commission; ETFs at Trading 212 or
  IBKR) and the user's tax facts (no 100 000 CZK exemption, U-14; futures never exempt), plus the
  `--grid` and break-even in bps per round trip for the futures candidates.
- **Search plan:** (1) peer-reviewed drawdown theory: Magdon-Ismail et al. 2004 (maximum
  drawdown of a Brownian motion), Grossman and Zhou 1993 (investment under a drawdown
  constraint); (2) **opposite answer**: stop-loss rules that add value (Kaminski and Lo 2014
  "When do stop-loss rules stop losses?", Lo and Remorov 2017), and evidence that equity
  drawdowns of 20 % are rare; (3) primary data pages (French data library, AQR data sets, MSCI
  ACWI factsheet for maximum drawdown); (4) IBKR fee pages for commission minimums, market data
  fees and interest on idle cash, Eurex/CME contract specifications for granularity at each
  account size. Key terms: "maximum drawdown Brownian motion expected", "stop-loss rules
  momentum returns", "drawdown constraint portfolio", "probability of drawdown 20 percent
  equity", "IBKR market data fees non-professional".

## TL;DR

No account size between 250 000 and 1 000 000 CZK makes any candidate beat buy and hold: in the
base case every futures candidate ends 10 years with about 15 % to 45 % less money than the
benchmark at every size (#5, #6, #7). Size matters in a way the earlier projections missed:
an IBKR futures account earns almost no interest on its cash below a NAV of USD 100 000
(about 2.3 million CZK) (#1), while a future's price already deducts that interest (#2), so at
250 000 CZK a held index future earns roughly 4 to 5 points a year less than the index (0.59x exposure included) unless
the idle cash goes into a money-market ETF (#3, #4). The 20 % drawdown stop and the return goal
conflict: any equity-like candidate (index, index future, momentum tilt, the last-half-hour
overlay) would have hit the stop in about 15 % to 25 % of 1-year, 45 % to 60 % of 3-year and 65 % to
80 % of 5-year windows on long US and developed-market histories (#8, #10), and "stop and stay in
cash" cut the median 10-year result by about 30 % to 40 % (#9), in line with theory that simple
stops lower expected return unless returns trend (#12, #13). Recommendation: no size is justified
for return; if the user still wants a live bot (for a low-correlation complement or to learn),
500 000 CZK with idle cash in an EUR money-market ETF, not 1 000 000 CZK.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | IBKR pays EUR credit interest "2.074% (BM - 0.5% )" only above EUR 10 000 ("first USD 10,000 ... not payable"), and accounts with NAV below USD 100 000 "receive interest at rates proportional to the size of the account" (USD 50 000 NAV earns half). CZK: 0 % up to 250 000, "1.834% (BM - 2% )" above. 16 Dec 2026. | [1] | rates table; "Paying for the use of money"; FAQ | primary | high |
| 2 | A futures holder matches the index holder only if the cash behind the position earns interest: "the holder of the future receives interest on its equivalent cash position"; fair value = index × interest − dividends. | [5] | p. 2 "Fair value" | primary-old (2019) | medium |
| 3 | Own: with [1] and CNB rates (EUR 24.520, USD 22.904) the cash of a futures account at IBKR yields **0.00 % / 0.23 % / 0.68 %** a year at 250 000 / 500 000 / 1 000 000 CZK, against about 2.23 % if 90 % of it sits in an EUR overnight money-market ETF (BM − 0.10 % TER). One Micro-EURO STOXX 50 future = 147 324 CZK (SX5E 6008.30, 15 Dec 2026), so 1x allows **1 / 3 / 6** contracts = **0.59x / 0.88x / 0.88x** exposure. | [1], [2], [12], own | `data/size_projection.txt` | own (recomputes primary) | medium (the implied financing rate inside the future, set equal to IBKR's EUR benchmark 2.574 %, is an assumption) |
| 4 | Own, `benchmark.py --project` (futures never exempt, no 100 000 CZK exemption, 2.16 bps per round trip): an index future held at ≤1x, index 7 %, gives a gross account return of **2.61 % / 4.14 % / 4.60 %** (cash at IBKR) or **4.83 % / 6.14 % / 6.14 %** (cash in a money-market ETF) at 250k / 500k / 1M; after 10 years 1 000 000 CZK becomes 1 453 478 (A) or 1 647 850 CZK (B) vs **1 933 582 CZK** for buy and hold. Break-even of a held future in the 7 % scenario over 3 years: 8.14 % gross (203 bps per round trip at 4 round trips). | own, [1], [5] | `data/size_projection.txt`, `data/grid_futures.txt` | own | low |
| 5 | Own: last-half-hour long/flat overlay on the index future (overlay 0 / 1.35 / 3.21 % from run 20261216T0300, unreviewed) ends 10 years at 1 000 000 CZK with 1.36 / 1.50 / 1.72 million CZK (cash in a money-market ETF) vs 1.93 million; at 250 000 CZK 327 083 / 349 240 / 382 003 CZK vs 483 396. | own | `data/size_projection.txt` | own | low |
| 6 | Own: 1x diversified trend book (excess over cash 0 / 1.3 / 4.3 %, run 20261216T0900, unreviewed) ends 10 years at 500 000 CZK with 592 695 / 660 302 / 843 539 CZK (cash in a money-market ETF; 500 959 / 559 120 / 717 182 with cash at IBKR) vs 966 791; share of simulated paths above the benchmark 0 % / 0 % / 5 %. | own | `data/size_projection.txt`, `data/projection_volatile.txt` | own | low |
| 7 | Own: a one-off USD 125 of data spread over 3 years (954 CZK a year) lowers the trend book's 10-year net CAGR by 0.29 points at 250 000 CZK and 0.07 at 1 000 000 CZK; futures commissions are proportional, so size has no other cost effect. | own | `data/projection_volatile.txt` | own | low |
| 8 | Own, history: buy and hold at 1x hits a 20 % drawdown from the account's own peak within 1 / 3 / 5 years in **24.6 % / 59.8 % / 81.6 %** of windows (US market, daily, 1926 to 2026), 24.1 % / 57.2 % / 78.5 % (US daily from 1990), 15.3 % / 45.6 % / 66.3 % (developed markets, monthly, 1990 to 2026) and 12.7 % / 22.5 % / 34.1 % (MSCI ACWI net in CZK, monthly, 2001 to 2026; 48.4 % within 10 years). Monthly data understate: on the same US data monthly gives 13.4 % / 37.7 % / 57.8 % instead of 24.1 % / 57.2 % / 78.5 %. | [3], [4], [11], own | `data/dd_stop_history.txt`, `data/dd_stop_acwi_czk.txt` | own (public primary data) | low |
| 9 | Own: "stop and stay in cash" vs no stop, US 1x: median terminal-wealth ratio **0.851** after 5 years and **0.592** after 10 (stop better in 16.6 % of 5-year windows); developed monthly 0.992 / 0.629. ACWI in CZK 2001 to 2026: median 1.000 (most windows never hit), mean 1.028 after 5 years (the sample starts in a bear market) but 0.913 after 10. | [3], [4], own | same files | own | low |
| 10 | Own, simulation (normal returns, 10 000 paths) of each candidate's base case: probability of the stop within 1 / 3 / 5 years: global equity 7 %/15 % **13 % / 49 % / 71 %**; index future or overlay at 18 % volatility 25 % to 27 % / 68 % to 71 % / 86 % to 89 %; momentum tilt 18 % / 57 % / 78 %; 1x diversified trend book 0 % / 0 % / 0 %; 1x equity+commodity trend 1 % / 12 % / 23 %; BTC trend rule 97 % / 100 % / 100 %. The simulation reproduces the US history (19 % / 58 % / 79 % at 17 % volatility). | own | `data/dd_stop_mc.txt` | own | low |
| 11 | Own, leverage sensitivity (user's request of 2026-12-16): at 2x the 5-year hit rate is 96.9 % (US daily 1926 to 2026) and 100 % (ACWI in CZK); at 3x 100 % in both; median 10-year stop-and-flat ratio 0.39 (2x) and 0.31 (3x) in the US. The 1x trend book never hits the stop even at 3x its 1x notional (monthly data). | [3], [4], [10], own | `data/dd_stop_history.txt`, `data/dd_stop_acwi_czk.txt` | own | low |
| 12 | "under the Random Walk Hypothesis, simple 0/1 stop-loss rules always decrease a strategy's expected return, but in the presence of momen- tum, stop-loss rules can add value"; on US equities 1950 to 2004 with long-term bonds as the stop-loss asset, certain rules "add 50 to 100 basis points per month ... during stop-out periods"; on index futures "certain stop-loss policies can increase expected return while substantially reducing volatility". | [6], [7] | abstracts | abstract (peer-reviewed; working paper) | medium |
| 13 | "tight stop-loss strategies tend to underperform the buy-and- hold policy due to excessive trading costs"; risk reduction "not substantially" (individual US stocks). | [8] | abstract | abstract (thesis) | low |
| 14 | The expected maximum drawdown of a Brownian motion with positive drift keeps growing with the horizon ("logarithmic (for positive drift)"), so any fixed drawdown limit is eventually reached by an equity-like process. | [9] | abstract | abstract (peer-reviewed) | medium |

Every row has its excerpt in `data/sources.md`.

## Analysis

**Candidates and inputs.** The run takes the candidates named in the plan: buy and hold (the
benchmark itself), the self-run 1x trend book (run 20261216T0900, unreviewed), the last-half-hour
overlay on a 1x index future (run 20261216T0300, unreviewed), the momentum factor ETF tilt and,
for completeness, a plain held index future (the "beta" leg of every futures candidate) and the
BTC trend rule (stop frequency only). The overnight "buy the dip" rule of run 20261216T0300 is a
P2 lead without an assessed return range and gets no projection here.

**1. Account size: what changes between 250 000 and 1 000 000 CZK.** The prior said "almost
nothing". That holds for trading costs (#7; IBKR futures commissions are per contract, so a round
trip costs about 2.16 bps at every size, unreviewed run 20261216T0300) and for data costs (under
0.3 points a year even at 250 000 CZK). It does not hold for two effects that the earlier
projections ignored:

- *Cash yield.* A future is priced so that "future plus cash earning the funding rate" equals
  the index (#2). At IBKR the cash of an account below USD 100 000 NAV (about 2.29 million CZK)
  earns only a fraction of the rate, and nothing on the first EUR 10 000 (#1). At 250 000 CZK
  (EUR 10 196) the account earns essentially zero; at 1 000 000 CZK about 0.68 % instead of about
  2.5 % (#3). This drag of roughly 1.9 to 2.6 points a year falls on **every** futures strategy,
  including the trend book, whose published returns are "excess over cash" plus a cash rate the
  account would not earn. It is avoidable: most of the idle cash can sit in an EUR overnight
  money-market UCITS ETF (TER about 0.10 %, run 20261213T1500, reviewed), which leaves only the
  margin buffer earning little (#3, variant B). Whether IBKR accepts such an ETF as margin
  collateral without a large haircut, and how its yearly sale is taxed inside the bot account, was
  not checked (Inbox).
- *Granularity.* At 1x and today's prices a single Micro-EURO STOXX 50 contract is 59 % of a
  250 000 CZK account, so the equity leg is 0.59x there and 0.88x at both 500 000 and
  1 000 000 CZK (#3). Run 20261216T0300 (unreviewed) noted the exposures but projected the overlay
  at the full index return; with exposure and financing included, the base overlay case at
  250 000 CZK falls from about 8.35 % to 5.63 % gross even with cash in a money-market ETF (#5).

With both effects included, a plain held index future already trails the benchmark by about
1.7 points a year of net return at 500 000 to 1 000 000 CZK (variant B, base case), because it
also pays 15 % tax every year with no exemption, against a benchmark held over 3 years (#4). Every
futures candidate builds on that handicap, so the account size question reduces to "which size
minimises a loss against the benchmark": 500 000 CZK is as good as 1 000 000 CZK for a single
index contract (both 0.88x), and 250 000 CZK is clearly worse (0.59x).

**2. The 20 % drawdown stop.** Hypothesis 2 is confirmed and, for long US data, exceeded: 1x
equity hit the stop in 78 % to 82 % of 5-year windows (daily data), versus the pre-registered 40 %
to 65 % (#8). The CZK view of the actual benchmark is milder (34 % within 5 years, 48 % within 10),
but it rests on monthly data with monthly-average exchange rates over 2001 to 2026, and on the
same US data monthly sampling cuts the 5-year rate from 78.5 % to 57.8 %, so the true CZK daily
figure is probably around 45 % to 60 % within 5 years (own inference, low). The refutation
criterion (5-year rate below 20 % for a broad index) is not met by any series.

The simulation (#10) shows the structure: drawdown probability is driven by volatility, not by
the strategy's label. Every candidate with an equity-like return also has equity-like volatility
and a 70 % to 90 % chance of being stopped within 5 years in its base case; the only candidates
that almost never trigger the stop (the 1x trend book, an overnight rule) are the ones that earn
2 % to 4 % a year. Leverage of 2x to 3x makes the stop all but certain within 3 to 5 years (#11).
Theory agrees: the expected maximum drawdown of a positively drifting process grows without
bound with the horizon (#14), so for an equity-like bot the question is when, not whether, the
stop fires.

**3. What the stop costs.** Under a random walk a simple stop-loss always lowers expected return
(#12); the gains reported by Kaminski and Lo come from momentum in returns and from rules that
**re-enter** and that switch into long-term bonds, not from staying in cash. Without a restart
rule, the median US investor kept 59 % of the no-stop wealth after 10 years (#9). In the CZK
sample the stop helped on average over 1 to 5 years because the sample starts at the 2000 to
2003 bear market and contains 2008, but cost 9 % of wealth on average over 10 years. This is the
quantitative reason why tomorrow's restart-rule research (user, 2026-12-16 13:05) matters: with a
pre-registered re-entry the stop becomes a trend-like rule, which the earlier overlay runs found
to cost about 1 to 3 points a year in CZK (reviewed rows in `BENCHMARK.md`).

**4. Return estimates per size (4.4 point 10, summary).** Base case, cash in a money-market ETF,
net CAGR over 10 years vs 6.8 % for buy and hold: held index future 4.0 % (250k), 5.1 % (500k and
1M); overlay 3.4 % / 4.2 % / 4.2 %; trend book 2.8 % at all sizes. Optimistic cases come close to
or slightly beat the benchmark only for the held future and the overlay at 500k to 1M (8.79 % and
8.98 % gross, assuming a 10 % index year in the first and an un-decayed edge in the second), and
none of the numbers include the stop. With the stop and no restart, the equity-like candidates
lose a further large share in most 10-year windows (#9). The momentum tilt needs no bot and keeps
the benchmark's tax treatment; its row in `BENCHMARK.md` is unchanged by this run, but it would
hit the 20 % stop as often as the index if it were run inside the bot account (#10).

**Counter-arguments and limitations.**
- Kaminski and Lo show stops can add return when returns trend (#12). Equity indices show
  time-series momentum at monthly horizons, which is why trend overlays halve drawdowns; but the
  reviewed overlay runs found no return gain in CZK after 2009, and the user's stop stays flat.
- The history overweights the US and 1929 to 1932; on the 1990 to 2026 subsample the rates are
  nearly identical (#8), so the result is not driven by the Depression.
- The cash-yield effect assumes the future's implied financing equals IBKR's EUR benchmark rate.
  Real implied rates differ by tens of basis points and dividend treatment (futures price in
  gross dividends) can partly offset the drag; this does not change the size ranking.
- Normal returns understate tails; history is the stronger evidence for equity-like candidates,
  and the simulation is used only where no history exists.
- All return inputs from today's runs are unreviewed and their projections inherit low
  confidence.

**Deviations from the pre-registration.** (a) The cash-yield effect of IBKR's interest rule was
not foreseen; it is the main finding on account size and partly meets refutation criterion (c):
a non-scaling cost does make 250 000 CZK clearly worse than 500 000 CZK, though not 500 000 worse
than 1 000 000 CZK. (b) Added an MSCI ACWI in CZK series (not pre-registered) because it is the
benchmark as the user sees it. (c) Added a plain held index future as a reference candidate.
(d) The Kaminski and Lo full text and the Lo and Remorov journal version were not accessible
(bot checks, not bypassed); only abstracts are used. (e) Hypothesis 3 (cost of the stop 1 to 3
points a year) is confirmed for the US (median 10-year ratio 0.59 is about 5 points a year) and
exceeded; in the CZK sample the median cost is zero because most windows never hit the stop.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #1 IBKR interest rule and EUR rate | [1] raw HTML re-extracted after drafting | proportional-NAV sentence, "first USD 10,000", "EUR 0 ≤ 10,000 0% > 10,000 2.074% (BM - 0.5% )" match the archive word for word | none; noted in the search log that run 20261216T0900 quoted 1.917 % for EUR earlier on the same day |
| #8 US hit rates | re-ran `dd_stop_history.py` on the archived inputs (sha256 in `inputs.sha256`) | identical output | none |
| #12 Kaminski and Lo wording | [7] abstract re-read | "simple 0/1 stop-loss rules always decrease a strategy's expected return" confirmed; the 50 to 100 bps is "during stop-out periods" with bonds as the stop asset, as stated | wording of the Analysis kept to "during stop-out periods" |
| Confidence caps | all rows | own rows low; abstracts medium at most (#13 low as a thesis abstract); #3 medium only because it recomputes primary inputs with one stated assumption; #2 primary-old medium | none |

Extra counter-evidence search (search log #14): bear-market frequency statistics (S&P Dow Jones
Indices: a bear market on average every 56 months since 1932, from a search snippet, not opened,
not cited) point the same way as #8; nothing found that shows a fixed 20 % stop without re-entry
raising long-run return. Search #13 found one claim that stop-loss rules beat buy and hold
(Thomakos 2018), whose PDF could not be opened; it is listed as a lead.

## Implications for EvilTrade

- **D1 (active part):** strengthens "no active bot beats buy and hold for this user": the
  account-size step from 100 000 to 500 000 or 1 000 000 CZK does not create an edge, and futures
  accounts below about 2.3 million CZK carry a cash-yield handicap at IBKR unless the idle cash
  is invested.
- **D6 (validation and limits):** the 20 % drawdown stop as specified is nearly certain to fire
  within 5 years for any equity-like strategy and is harmless only for low-return strategies. If
  the bot's purpose is to beat buy and hold in return, the stop needs either a restart rule
  (scheduled for 2026-12-17) or a different definition, for example a drawdown **relative to the
  benchmark** (stop when the bot trails buy and hold by 20 %), which would not fire in an ordinary
  bear market. That is the user's choice (question below).
- **Bot design:** a futures bot must hold idle cash in an EUR money-market ETF (or T-bills) and
  must size whole contracts; the harness (`tools/backtest/`) should model the futures account as
  exposure × (index − financing) + actual cash yield, not as the index return.
- **Account size recommendation:** none for return. For a complement or learning bot at IBKR:
  500 000 CZK, not 1 000 000 CZK (no benefit for one index contract; doubles the money at risk);
  250 000 CZK only with the 0.59x exposure accepted.
- **Comparison with the benchmark:** base case 10-year shortfall at 1 000 000 CZK of about
  290 000 CZK (held future), 430 000 CZK (overlay) and 610 000 CZK (trend book) before any stop
  (#4, #5, #6).

**Questions for the user:**
1. The 20 % stop from the account's peak would have stopped an index-like bot in most 5-year
   periods (about 80 % in US history, about a third to a half for the world index in CZK).
   Should it stay as an absolute stop (with the restart rule to be researched tomorrow), or should
   it be defined relative to buy and hold (stop when the bot falls 20 % behind the benchmark),
   so that an ordinary bear market does not stop it? Recommendation: keep the absolute stop as
   the hard safety limit for leveraged or non-equity strategies, and add the relative stop as
   the kill rule for "does the bot beat buy and hold".

## Open questions

- 2026-12-16 | 20261216T1800_Account-Size-Returns-And-DD-Stop | Risk management | D6, D1 | P1 | Absolute vs relative drawdown stop: equity-like candidates hit the 20 % absolute stop in 66 % to 82 % of 5-year windows (US and developed, 1990 to 2026) and about a third to a half for ACWI in CZK; should the restart-rule run (2026-12-17) also test a stop relative to buy and hold? Needs the user's choice (README question 1).
- 2026-12-16 | 20261216T1800_Account-Size-Returns-And-DD-Stop | Benchmark | D1, D6 | P2 | Model futures accounts in `benchmark.py` and `tools/backtest/` as exposure × (index − financing) + actual cash yield, with IBKR's interest rule (nothing on the first EUR 10 000, proportional below USD 100 000 NAV); runs 20261216T0300 and T0900 projected without it. Review to verify and decide.
- 2026-12-16 | 20261216T1800_Account-Size-Returns-And-DD-Stop | Platforms and fees | D4, D7 | P2 | Can idle cash of an IBKR Ireland futures account sit in an EUR overnight money-market UCITS ETF used as margin collateral (haircut, margin treatment, liquidation risk), and how is its yearly gain taxed alongside futures (same § 10 kind or not)?
- 2026-12-16 | 20261216T1800_Account-Size-Returns-And-DD-Stop | Backtesting and data | D6 | P3 | Daily MSCI ACWI (or VWCE) in CZK for drawdown-stop statistics: the monthly series with monthly-average FX understates the hit rate (US: 57.8 % monthly vs 78.5 % daily within 5 years).

## Sources

1. Interactive Brokers Ireland, "Interest Rates", https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php, accessed 2026-12-16, official page.
2. Czech National Bank, daily exchange rates 16.12.2026, https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt, accessed 2026-12-16, official page.
3. Kenneth R. French Data Library (US research factors daily; developed 3 factors monthly), https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html, accessed 2026-12-16, full text (data).
4. MSCI ACWI Index net total return in EUR, MSCI index level service (URL in `data/fetch_inputs.sh`), accessed 2026-12-16, full text (data).
5. Montréal Exchange, "Guide to the SXF roll" (2019), https://www.m-x.ca/f_publications_en/guide_to_sxf_roll_en.pdf, accessed 2026-12-16, full text.
6. Kaminski, K. M. and Lo, A. W. (2014), "When do stop-loss rules stop losses?", Journal of Financial Markets 18, 234-254, https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:234-254, accessed 2026-12-16, abstract only.
7. Kaminski and Lo, working-paper version, SIFR WP 0063, https://ideas.repec.org/p/hhs/sifrwp/0063.html, accessed 2026-12-16, abstract only.
8. Remorov, A. (2016), "Dynamic trading and behavioral finance", PhD thesis, MIT, https://dspace.mit.edu/handle/1721.1/107017, accessed 2026-12-16, abstract only.
9. Magdon-Ismail, M., Atiya, A. F., Pratap, A. and Abu-Mostafa, Y. S. (2004), "On the maximum drawdown of a Brownian motion", Journal of Applied Probability 41, 147-161, https://www.cambridge.org/core/journals/journal-of-applied-probability/article/on-the-maximum-drawdown-of-a-brownian-motion/F9E3B8A454B020DDEBF0AC3390EF7807, accessed 2026-12-16, abstract only.
10. AQR Capital Management, "Time Series Momentum: Factors, Monthly", https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/Time-Series-Momentum-Factors-Monthly.xlsx, accessed 2026-12-16, full text (data).
11. European Central Bank, EXR M.CZK.EUR.SP00.E, https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata, accessed 2026-12-16, full text (data).
12. STOXX, EURO STOXX 50 historical data, https://www.stoxx.com/document/Indices/Current/HistoricalData/h_3msx5e.txt, accessed 2026-12-16, full text (data).

Repository inputs (unreviewed unless stated): runs 20261216T0300, T0600, T0900, T1200, T1500; run
20261213T1500 (reviewed, money-market ETF TER); `BENCHMARK.md`.

Leads not accessed: Kaminski and Lo full text (MIT DSpace bot check); Lo and Remorov (2017),
Journal of Financial Markets 34, 1-15 (econbiz bot check, ScienceDirect paywall); Thomakos (2018),
Investment Management and Financial Innovations, "Dynamic stop-loss rules as universal
performance enhancers" (PDF did not download); CME "Calculating Fair Value" page (403/503);
Grossman and Zhou (1993), drawdown-constrained investment (not tried).
