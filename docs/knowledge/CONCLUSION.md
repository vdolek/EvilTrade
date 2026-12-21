# Can a Retail Trading Bot Beat Buy-and-Hold? Evidence for a Czech Private Investor After Costs and Taxes

**Final report of the EvilTrade research phase**

_Czech translation: [CONCLUSION.cs.md](CONCLUSION.cs.md) (added 2026-12-21 at the owner's request; this English version is authoritative)._

- Prepared for: the project owner (a natural person, tax resident in the Czech Republic)
- Prepared by: the EvilTrade research pipeline (scheduled AI research runs with daily
  verification), synthesised on 2026-12-21
- Research period: 2026-12-09 to 2026-12-20 (11 days, 67 research runs, 12 planning runs,
  11 review runs)
- Status: **final**. The research phase ended by the owner's decision on 2026-12-21
  (U-24 = A, see [DECISIONS.md](DECISIONS.md)). All scheduled runs are disabled.
- Repository: everything cited here lives in `docs/knowledge/`; run folders are linked as
  `[MM/HHMM]`, for example [19/1800](runs/20261219T1800_Final-Synthesis-Direction/README.md).

---

## Abstract

**Question.** Can an automated trading system run by a Czech private investor beat a
buy-and-hold global equity index ETF in *return*, after all trading costs and Czech personal
income tax, at account sizes from 2 000 CZK to 1 000 000 CZK, at any horizon from intraday to
multi-year, and within the owner's risk limits (leverage at most 1x by default, a 20 %
drawdown stop)?

**Method.** Eleven days of pre-registered research runs, each restricted to trusted sources
with locators and capped confidence levels, combined with own backtests on licence-clean data
(Kenneth French library, MSCI index levels, AQR factor data, Eurex and CME settlement data,
official bond yields), a shared cost-and-tax model (`tools/benchmark.py`), a look-ahead-safe
backtest harness (`tools/backtest/`), an append-only trial register and a deflated Sharpe
ratio (DSR) computed under one fixed, honest convention. Every leading conclusion was attacked
by at least one devil's-advocate run, alternating between positive and negative targets. A
daily review re-opened sources and confirmed 333 of 349 checked claims (95 %), with none found
false.

**Results.** No design beats the benchmark (Vanguard FTSE All-World UCITS ETF, VWCE) in the
base case at any account size or horizon. Four independent obstacles explain this. (1) *Edge*:
published return predictors lose about 58 % of their return after publication, the best
documented intraday and overnight effects are of the same size as their cost or have
disappeared since 2021, and trend following, carry and low-risk strategies earn their premia
as diversification, not as more return than equities. (2) *Tax*: the benchmark becomes tax-free
after three years (§ 4(1)(u) of the Income Tax Act), while any active account pays 15 % on
each year's net gain with no loss carry-forward; this alone costs about 1.1 to 1.5 percentage
points a year of gross return at ordinary volatility and up to 4.6 points for volatile
strategies. (3) *Statistics*: under an honest trial count the best candidate reaches a DSR of
0.66 (0.74 under the most lenient combination), far from the 0.95 needed, and a 12 to 24 month
forward test cannot detect a 1 to 3 point edge (80 % power would take 61 to 564 years).
(4) *Base rates*: live regulator data show that 62 % of retail clients trading through
algorithms and 67 % of copy traders lost money (Australia, FY24), and backtested strategy
Sharpe ratios fell from a median 1.20 to 0.31 live. The closest candidate, a long-only European
mid-cap momentum book, needs 9.77 % gross a year against a base estimate of 8.5 %, ends ten
years about 187 000 CZK behind on 1 000 000 CZK, and failed its first pre-registered test on
untouched regions (−1.69 points a year net).

**Conclusion.** For this investor, active trading does not pay; automation is not an edge.
The best evidenced strategy is the one he already follows: buy a broad, accumulating,
unhedged world equity ETF every month, invest each contribution at once, never sell in a fall,
and hold every lot for more than three years. The research phase is closed, with named
triggers under which it should be reopened (Section 8). The confidence of the central
conclusion is **medium**: the absence of a winner rests on several independent peer-reviewed
and primary sources, while most numerical projections are own calculations (low).

**Keywords:** retail algorithmic trading, buy-and-hold, transaction costs, Czech income tax,
time-series momentum, factor investing, deflated Sharpe ratio, backtest overfitting, drawdown
control

---

## 1. Introduction

### 1.1 Motivation and question

The project began on 2026-12-09 with a simple goal: build a knowledge base on automated
exchange trading that would later guide the construction of a trading bot. The owner set
three standing rules from the start: long-term viability, no gambling, and an honest benchmark.
Every strategy had to be compared with buying and holding a low-cost index ETF *after fees and
Czech taxes*, and the research was explicitly allowed to conclude that active trading does not
pay ([DECISIONS.md, User constraints](DECISIONS.md#user-constraints)).

The question was sharpened twice by the owner while the research ran:

1. **2026-12-14, direction change 1.** The owner already invests monthly by himself, so a
   passive or "watchdog" bot is of no use to him. The bot was meant for *active trading that
   beats buy-and-hold in return*. Lower risk alone does not count as success.
2. **2026-12-15, direction change 2.** The account limit was raised from 50 000 to 100 000 CZK
   to 500 000 CZK (1 000 000 CZK in the extreme case). Any horizon was allowed, intraday
   preferred "for the dynamics". The research had to find a long-term profitable approach,
   test it on history, and recommend an account size with return estimates per size.

The final research question is therefore:

> *Is there any automated strategy, at any horizon, in any market accessible to a Czech
> natural person, at 2 000 to 1 000 000 CZK, with leverage at most 1x (2x to 3x tested at the
> owner's request) and a 20 % drawdown stop, that can be expected to end ahead of VWCE
> buy-and-hold after all costs and Czech tax?*

### 1.2 Contribution

This report differs from generic "most traders lose" summaries in four ways:

- It prices every candidate with the **owner's actual cost and tax position**: Trading 212 and
  Interactive Brokers Ireland price lists, measured Xetra spreads, IBKR's interest rule on
  futures cash, the Czech 3-year time test, and the owner's answer that the 100 000 CZK yearly
  exemption cannot be counted on because he sells securities elsewhere (U-14).
- It treats **taxes as a first-class cost**. For a Czech investor the asymmetry between a
  3-year-exempt ETF and a yearly-taxed active account is about as large as the edge of most
  published strategies.
- It **pre-registers** every test, keeps a **trial register**, and reports a **deflated
  Sharpe ratio** under one convention, so the absence of a winner is not an artefact of
  testing too few ideas, and a lucky winner would not have been mistaken for a real one.
- It turns the result into **money over time** per account size (Section 5.7), the owner's
  added goal of 2026-12-10.

---

## 2. Related literature

The findings rest on five strands of published work. Only sources actually opened by a run
are cited; full references are in Section 11.

**Retail traders lose on average, and persistent winners are rare.** On complete Taiwanese
market data, the aggregate portfolio of individual investors suffers an annual performance
penalty of 3.8 percentage points (Barber, Lee, Liu and Odean 2009), and fewer than 1 % of day traders outperform persistently,
by concentrated stock picking with short sales rather than by a mechanical rule (Barber et al.
2014; [10/0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md),
[15/0300](runs/20261215T0300_DA-Intraday-Algo-Steelman/README.md)). Brazilian day traders
(Chague, De-Losso and Giovannetti 2020) and Indian derivatives traders (SEBI 2024, 2026: 93 %
of individual F&O traders lost money in FY22 to FY24) show the same pattern. EU regulators
report that 74 % to 89 % of retail CFD accounts lose money (ESMA 2018). For automated retail
trading specifically, ASIC's Report 828 (2026) gives the first direct live figure: 62.22 % of
8 873 retail clients trading through algorithms and 66.53 % of 26 243 copy traders were
loss-making in FY24, against 68.42 % of all retail clients
([20/1800](runs/20261220T1800_Live-Results-Retail-Algo-Traders/README.md)).

**Published edges decay.** Across 97 cross-sectional predictors, returns are 26 % lower out of
sample and 58 % lower after publication (McLean and Pontiff 2016). What remains concentrates
in small, illiquid stocks where trading costs absorb it (Novy-Marx and Velikov 2016; Chen and
Velikov 2020). Productised smart-beta indices earned slightly negative alpha after launch, and
machine-learning gains come largely from microcaps, short positions and high turnover
([11/0600](runs/20261211T0600_Strategy-Types-OOS-Evidence/README.md)).

**Trend following is a diversifier, not a return engine.** Time-series momentum is robust
across a century and many markets (Moskowitz, Ooi and Pedersen 2012; Hurst, Ooi and Pedersen
2017) and helped in 8 of the 10 largest 60/40 drawdowns since 1880. But its published returns
come from books levered to several times their equity (about 3.8x gross notional implied by the
original paper), live managed-futures funds earned roughly T-bill returns after fees (Bhardwaj,
Gorton and Rouwenhorst 2014), and simple single-index timing rules lose 0.4 to 0.7 points a year
over a century and more after publication (Zakamulin 2014; Huang et al. 2020;
[11/0300](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md),
[16/0900](runs/20261216T0900_DA-Self-Run-Futures-Trend-Bot/README.md)).

**Backtests overstate live results.** Without controlling for the number of trials, the
best backtest is biased upward; the deflated Sharpe ratio (Bailey and López de Prado 2014) and
the probability of backtest overfitting (Bailey et al. 2015) correct for this. On 888
Quantopian algorithms, backtest Sharpe ratios barely predicted live results (Wiecki et al.
2016), and bank "alternative beta" strategies fell from a median Sharpe ratio of 1.20 in
backtests to 0.31 live (Suhonen, Lennkh and Perez 2017;
[16/1200](runs/20261216T1200_Backtest-Harness-Design/README.md),
[20/1800](runs/20261220T1800_Live-Results-Retail-Algo-Traders/README.md)).

**Who does beat the market, and why.** Persistent winners win by speed (high-frequency
trading races decided in microseconds; Aquilina, Budish and O'Neill 2020), by market making
(Virtu: one losing day in 1 238), by scarce capacity-limited skill paid to the manager rather
than to investors (Berk and van Binsbergen 2015), or by cheap leverage and patience (Frazzini,
Kabiller and Pedersen 2018). Mutual-fund outperformance persists no better than chance (Fama
and French 2010; Barras, Scaillet and Wermers 2010). None of these sources of profit is
available to a private bot ([17/1100](runs/20261217T1100_Who-Beats-The-Market-Small-Trader-Edge/README.md)).

---

## 3. Setting

### 3.1 The investor

A natural person (fyzická osoba), Czech tax resident, employed, trading as a non-business
person under § 10 of the Income Tax Act. He already invests monthly in an ETF on his own, holds
crypto without selling it (U-17), and sells securities outside this project (U-14), so the
100 000 CZK yearly exemption for securities is not available in any calculation. He states he
would not sell in a market fall and would rather buy more (U-11). He has his own server
infrastructure (hosting cost 0), a Trading 212 account with CZK as primary currency, and a
long-term pension product (DIP) elsewhere; money in this project must stay liquid.

### 3.2 Risk rules set by the owner

- Drawdown of 20 % from the account's peak stops trading (2026-12-15); one automatic restart
  when the month-end close is back above the 10-month average, a second stop waits for him
  (U-23).
- Leverage at most 1x; 2x to 3x tested at his request but not approved for live use.
- CFDs excluded; futures, options and crypto allowed.
- Free data first, paid data up to a one-off of about USD 100 if justified.
- No live money until a strategy passes the historical gate; any live test at most 5 000 CZK,
  judged on mechanics and costs only, never on its profit (U-7, U-18).

### 3.3 The benchmark

**Vanguard FTSE All-World UCITS ETF (USD) Accumulating, ISIN IE00BK5BQT80, Xetra ticker VWCE,
traded in EUR**: Irish, physically replicating, developed plus emerging markets, ongoing charge
0.14 % (since 28 July 2026), tracking difference about 0 over 5 years
([10/1500](runs/20261210T1500_Benchmark-ETF-Definition/README.md),
[14/0600](runs/20261214T0600_DA-VWCE-Unhedged-Right-Instrument/README.md)). Held at Trading
212, it costs about 0.17 % a year over ten years including the one-off 0.15 % FX conversion
and a Xetra round-trip spread of 2 to 4 bps
([11/1500](runs/20261211T1500_Real-Spreads-Small-Orders/README.md)). Gains are tax-exempt
for lots held more than three years. No all-world UCITS ETF beats it by more than about
±0.15 points a year; Amundi Prime All Country World and SPDR MSCI ACWI are equivalents.

### 3.4 Account sizes and scenarios

Seven standard sizes were evaluated: 2 000 and 5 000 CZK (test), 50 000 and 100 000 CZK
(original scaled targets), 250 000, 500 000 and 1 000 000 CZK (after direction change 2).
Because nobody knows the future equity return, every comparison is reported on a grid of
benchmark returns of 0, 4, 7 and 10 % a year, over 1 and 3 years, with and without 20 %
strategy volatility ([BENCHMARK.md](BENCHMARK.md)). The 7 % scenario is the base case.

---

## 4. Methods

### 4.1 Research process

Each day a planning run chose six topics by value of information for the open decisions
(D1 to D7 in [DECISIONS.md](DECISIONS.md)); six research runs each answered one question; an
evening review verified them. The rules are in [PROTOCOL.md](PROTOCOL.md). The process
safeguards were:

- **Pre-registration.** Each run wrote its hypothesis, refutation criteria and search plan
  (including a search for the opposite answer) into its start commit before any research; the
  review checked the commit history.
- **Evidence-type confidence caps.** A claim's confidence is capped by its evidence type: a
  single working paper is low, a third-party copy at most medium, own calculations low.
  Numbers had to be read from the raw source, with a locator and an archived quote
  (`data/sources.md` in every run).
- **Devil's-advocate runs.** At least one per day, attacking a specific leading conclusion,
  alternating between "this works" and "this cannot work" so the research did not drift
  toward either answer. Every leading option survived at least one such attack.
- **Verification.** The review re-opened the sources of every decision-changing claim and of
  two randomly chosen rows per run, and re-ran own code on fresh inputs. Over 11 days: 333 of
  349 checked claims confirmed (95 %), 12 partly confirmed, 4 sources not accessible, **0 not
  confirmed** ([20/2100 review](runs/20261220T2100_Daily-Review/README.md)).

### 4.2 Cost and tax model

`tools/benchmark.py` computes, for any strategy, the net result after spreads, commissions,
FX, fixed yearly costs and Czech tax, next to the benchmark, and the **break-even**: the gross
yearly return (and the gross edge per round trip in basis points) a strategy needs to tie with
buy-and-hold. It models the 3-year time test separately for the strategy and the benchmark,
yearly taxation without loss carry-forward, and, after 2026-12-18, IBKR Ireland's interest rule
on futures cash (no interest on the first EUR 10 000, NAV-proportional below USD 100 000), a
margin-plus-money-market-ETF split, and a split-account tax helper
([18/0300](runs/20261218T0300_Futures-Cash-Restart-Split-Tax-Tools/README.md)). Parameter
values were taken only from primary sources verified by a review.

### 4.3 Backtests

`tools/backtest/` (pandas and numpy, 51 passing tests, re-run on 2026-12-21) enforces the
standard conventions by construction: the signal sees only data up to the decision bar, fills
happen at the next bar, every position change pays costs, the owner's leverage cap, drawdown
stop and restart rule and the Czech yearly tax are built in. It reproduces the published DSR
example exactly ([16/1200](runs/20261216T1200_Backtest-Harness-Design/README.md)). Data were
licence-clean and kept outside the public repository where licences required it: Kenneth
French factor and regional returns (1926 to 2026-10), MSCI ACWI and World net levels in USD,
EUR and CZK (daily and monthly, 2000 to 2026), AQR time-series momentum factors (1985 to
2026-05), official 10-year bond yields (US, Germany), Eurex and CME settlement prices,
Shiller's long S&P series, and Cboe option-strategy indices. Where real futures history was not
free, synthetic futures were built from index and yield data plus carry, a method validated
against real futures to a correlation of about 0.91 to 0.92
([18/0900](runs/20261218T0900_Free-Continuous-Futures-Data-Overlay/README.md)).

The default validation scheme was **in-sample before 2010, hold-out 2010-01 to 2026**, with
walk-forward where a parameter was chosen. Every rule, parameter set and sample was logged in
the append-only [trial register](trials.md): 26 candidate rules before 2026-12-15 and 35
registered rows afterwards.

### 4.4 Deflated Sharpe ratio under one convention

Early runs computed the DSR in four inconsistent ways. Run
[19/1200](runs/20261219T1200_Honest-DSR-Trial-Variance/README.md) fixed one convention
(`tools/backtest/dsr_honest.py`): the *active* Sharpe ratio (strategy minus benchmark) on the
2010 to 2026 hold-out, annual units, cross-trial variance equal to the larger of the empirical
and the null variance, and N = 7 independent strategy families. A candidate needs DSR ≥ 0.95.

### 4.5 Return over time

For every assessed strategy a review set a realistic gross return range (pessimistic, base,
optimistic) net of publication decay and live-implementation haircuts, never the best
backtest, and projected the final value per account size over 1, 3, 5 and 10 years with
`benchmark.py --project` ([BENCHMARK.md, Return over time](BENCHMARK.md#return-over-time)).

---

## 5. Results

### 5.1 Costs are no longer the binding constraint above about 50 000 CZK

At 2 000 to 5 000 CZK only brokers without a per-order minimum are usable (Trading 212, XTB),
and Trading 212's terms prohibit algorithmic trading, including a program that builds an order
the user merely approves (MiFID II definition, ESMA briefing of 26 February 2026); a program
that only *informs* and the user who *enters* the order remain permitted, as Trading 212
support confirmed in writing (U-8;
[11/1200](runs/20261211T1200_Trading212-API-In-Practice/README.md),
[12/0300](runs/20261212T0300_Human-Confirmed-Orders-Algo-Definition/README.md),
[correspondence](correspondence/20261214_Trading212-Support-U8.md)). Interactive Brokers
Ireland is the only venue found that permits a fully autonomous retail bot across all asset
families under one API, at costs that are small at the larger sizes:

| Instrument at IBKR Ireland | Cost per round trip | Source |
|----------------------------|---------------------|--------|
| Eurex Micro-EURO STOXX 50 future | about 2.1 to 3.0 bps | [15/1200](runs/20261215T1200_Autonomous-API-Venues-CZ-Person/README.md), [16/0300](runs/20261216T0300_Short-Horizon-Edges-At-500k-1M/README.md) |
| CME Micro E-mini S&P 500 future | about 0.7 bps | [17/1500](runs/20261217T1500_Micro-Futures-Access-EU-Retail/README.md) |
| STOXX 600 small caps, EUR 10 000 order | about 9 bps spread plus 7 bps impact, plus commission and transaction taxes | [19/0600](runs/20261219T0600_DA-Small-Cap-Momentum-Beats-BH/README.md) |
| Spot crypto (zerohash) | 0.18 % per side | [15/1200](runs/20261215T1200_Autonomous-API-Venues-CZ-Person/README.md) |

Two structural costs remain at every size. First, IBKR pays almost no interest on futures
cash below USD 100 000 NAV while the futures price already deducts the risk-free rate, so a held
index future trails the index by up to 4 to 5 points a year at 250 000 CZK unless idle cash is
moved into a money-market ETF, which cannot itself serve as futures margin
([16/1800](runs/20261216T1800_Account-Size-Returns-And-DD-Stop/README.md),
[17/1200](runs/20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral/README.md)). Second, the
financing spread priced into long equity-index futures rose to about 0.6 to 0.7 % a year in
2024 to 2026 on Eurex ([18/1200](runs/20261218T1200_Micro-Futures-Financing-Spread/README.md)).
Operations (IB Gateway with a weekly manual 2FA login, risk limits implemented in the bot) are
solvable ([16/1500](runs/20261216T1500_IBKR-Autonomous-Bot-Operations/README.md),
[19/0900](runs/20261219T0900_Bot-Operational-Core-Build-or-Defer/README.md)).

**Result 1.** Above about 50 000 CZK, trading cost does not prevent an active bot from
beating the benchmark. The missing edge and the tax do.

### 5.2 The Czech tax wedge

For a non-business natural person, gains from securities, derivatives and crypto are "other
income" taxed at 15 % (23 % above the high-income threshold). Securities held more than three
years are exempt; derivatives never are; losses offset gains of the same kind in the same year
only, with no carry-forward and no offset against salary
([10/0600](runs/20261210T0600_CZ-Tax-Trading-Gains/README.md),
[15/1800](runs/20261215T1800_CZ-Tax-Active-Instruments/README.md); survived a
devil's-advocate attack and the 2027 law check,
[14/0300](runs/20261214T0300_DA-CZ-Tax-Setup-Holds/README.md)).

Because the benchmark is exempt after three years and an active account is taxed each year,
an active strategy must earn a gross edge just to pay its tax. In the 7 % scenario this is
about **1.2 points a year**, rising to about **2.0, 3.2 and 4.6 points** at strategy
volatilities of 20 %, 40 % and 60 %, because losing years earn no tax credit. A zero-edge
strategy pays about 0.6 % to 3.6 % of the account a year in tax on pure noise
([15/1800](runs/20261215T1800_CZ-Tax-Active-Instruments/README.md)). A reclassification of a
continuous profit-seeking bot as § 7 business income is unlikely (low risk) but would raise the
levy to about 37.8 % and cost another 1.3 to 3.8 points a year
([17/0900](runs/20261217T0900_Bot-Trading-Business-Income-Risk-CZ/README.md)).

**Result 2.** For this investor the tax asymmetry alone is about as large as the post-cost edge
of most published strategies.

### 5.3 Strategy families

Table 1 lists every family tested, from the fastest to the slowest. "Result" is the base case
against VWCE buy-and-hold after costs and Czech tax.

**Table 1. Candidates tested and outcome.**

| # | Candidate | Key evidence | Result vs buy-and-hold | Confidence | Runs |
|---|-----------|--------------|------------------------|------------|------|
| 1 | Intraday day trading (generic) | Average day trader loses 7 bps a day before costs; under 1 % persistently profitable | Not viable at any size | medium | [10/0300](runs/20261210T0300_Retail-Trader-Base-Rates/README.md), [10/1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) |
| 2 | Last-half-hour index momentum, Eurex micro future | In-sample edge about 1.7 to 2.7 bps a day ≈ cost; out-of-sample predictability gone; as an overlay needs 3.0 bps per round trip, earned 2.6 in sample before decay | Behind except in the unhaircut optimistic case | low / medium | [15/0300](runs/20261215T0300_DA-Intraday-Algo-Steelman/README.md), [16/0300](runs/20261216T0300_Short-Horizon-Edges-At-500k-1M/README.md) |
| 3 | Overnight "buy the dip" (S&P 500 futures) | 4.04 % vs 8.95 % a year even in sample 2004 to 2020; its authors find the drift ≈ 0 since 2021 | Dropped | medium | [17/1800](runs/20261217T1800_Overnight-Buy-The-Dip-After-2020/README.md) |
| 4 | Swing trading (~50 round trips) | Needs 12 % to 28 % gross to match 7 % | Not viable without a 5+ point edge | low | [10/1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md) |
| 5 | Monthly trend timing on the index (10-month SMA, 12-month momentum) | Halves the drawdown in slow bear markets; −0.4 to −0.7 points a year over a century, −3 to −4 points after 2009 on ACWI in CZK | Behind; a crash insurance, not an edge | low / medium | [11/0300](runs/20261211T0300_Low-Turnover-Rule-vs-BuyHold/README.md), [12/1500](runs/20261212T1500_Trend-Overlay-Global-Index-EUR-CZK/README.md), [13/0300](runs/20261213T0300_Partial-Overlay-vs-Static-Mix/README.md), [14/0900](runs/20261214T0900_Partial-Overlay-Robustness-Long-Samples/README.md) |
| 6 | Long-only regional ETF rotation | None of 16 variants beat ACWI after 2009 (median −4 points) | Behind | low | [13/0600](runs/20261213T0600_DA-Long-Only-ETF-Rotation-Edge/README.md) |
| 7 | Factor, ML and LLM stock selection | Anomalies ≈ 0 net; smart beta negative after launch; ML gains in microcaps and shorts; LLM news signals die at 20 bps | Behind | low / medium | [11/0600](runs/20261211T0600_Strategy-Types-OOS-Evidence/README.md) |
| 8 | Momentum factor UCITS ETF (passive tilt) | +1.3 points a year 2016 to 2025, t = 0.57, behind in the last 5 years | Indistinguishable from zero | low | [15/0600](runs/20261215T0600_Active-Strategy-Families-Ranked/README.md) |
| 9 | Carry, low beta, volatility selling, volatility management | Diversifiers; put-write index trailed even the S&P 500 price index since 2007; volatility management fails out of sample | Behind in return | medium | [15/0600](runs/20261215T0600_Active-Strategy-Families-Ranked/README.md) |
| 10 | Crypto: intraday, coin momentum, funding carry, BTC trend | Needs 3 to 10 bps, costs 40 to 80 bps per side; carry Sharpe negative in 2025; BTC trend lost to holding BTC in 7 of 9 variants | No edge; crypto is an allocation | low / medium | [15/0900](runs/20261215T0900_Crypto-Edges-After-Fees-And-CZ-Tax/README.md) |
| 11 | Index future held at ≤1x | Cash earns ≈ 0 at IBKR below USD 100 000 NAV; financing spread | 15 % to 45 % behind after 10 years | low | [16/1800](runs/20261216T1800_Account-Size-Returns-And-DD-Stop/README.md), [17/1200](runs/20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral/README.md) |
| 12 | Self-run diversified futures trend book at 1x | Excess over cash ≈ 1.3 % a year after 2010 vs 9.6 % for developed equities; at 3.8x still 4.5 % vs 9.6 % | Behind; diversifier only | medium | [16/0900](runs/20261216T0900_DA-Self-Run-Futures-Trend-Bot/README.md) (devil's advocate) |
| 13 | Leverage 2x to 3x at equal risk (levered 60/40, risk parity, trend at 3x) | Levered 60/40 ties (+0.04 / +0.35 points), risk parity −0.9 / −3.4, trend at 3x −4.8 after 2010 | Behind or tie | low | [17/0600](runs/20261217T0600_DA-Leverage-Cannot-Beat-BH/README.md) (devil's advocate) |
| 14 | Equity 1x plus a 5-market trend overlay at 2x notional | +1.81 points net in the 2010 to 2026 hold-out vs +1.90 break-even (t = 0.78), +0.20 since 2016; ahead in 2 of 7 ten-year windows; with the 20 % stop flat from 2016 (5.3 % vs 12.1 % a year); bond legs not buildable below ~1 000 000 CZK | Formally a near-tie; not buildable | low | [18/1500](runs/20261218T1500_DA-Equity-Plus-Trend-Overlay/README.md) (devil's advocate) |
| 15 | European small/mid cap value and profitability tilt, held 3 years | 9.29 % vs 10.79 % a year 2010 to 2026; live ETF 7.9 % vs 12.0 % | Behind | low | [18/1800](runs/20261218T1800_EU-Small-Mid-Cap-Tilt-3Y-Hold/README.md) |
| 16 | **European mid-cap momentum (closest miss)** | Paper excess +2.96 points 2010 to 2026 (t = 1.29), +0.87 since 2017, +0.26 since 2020; needs 9.77 % gross vs base 8.5 %; on North America, Japan and Asia Pacific: −1.69 points a year net | Behind; failed on untouched data | low | [19/0600](runs/20261219T0600_DA-Small-Cap-Momentum-Beats-BH/README.md) (devil's advocate), [20/1200](runs/20261220T1200_Forward-Paper-Test-Power/README.md) |
| 17 | Crisis cash sleeve ("buy when others must sell") | −0.68 / −0.44 / −0.19 / −1.69 points a year (US, developed, ACWI in CZK, US hold-out); no better than a static 90/10 mix | Behind in every sample | low / medium | [20/0900](runs/20261220T0900_Crisis-Rebalancing-Sleeve/README.md) |

**Result 3.** No family has credible post-publication, net-of-cost evidence of beating an
equity index in return that this investor could capture. The families with the best evidence
(trend, carry, low risk) improve risk-adjusted return or protect in slow bear markets, but they
earn *less* than holding equities.

### 5.4 Statistical evidence: the hold-out is used up

Under the convention of Section 4.4, the best candidates have DSR **0.66** (European small
winners), **0.49** (mid-cap momentum M1), **0.27** (equity plus trend, 3x gross) and **0.19**
(5-market overlay); no combination of reasonable choices exceeds **0.74**. The fourteen
comparable hold-out active Sharpe ratios spread little more than pure noise would, and a
17-year hold-out would need an active Sharpe ratio of about 0.8 to 1.1 to pass
([19/1200](runs/20261219T1200_Honest-DSR-Trial-Variance/README.md)).

A forward paper test does not rescue this. At an active tracking error of about 9.5 points, a
true 2-point edge shows a positive excess after 24 months only 62 % of the time (50 % with no
edge), 80 % power at the 5 % level would take 61 to 564 years for edges of 3 to 1 points, and
appending 12 or 24 simulated forward months never lifted the DSR of the two closest
candidates to 0.95 in 4 000 paths each
([20/1200](runs/20261220T1200_Forward-Paper-Test-Power/README.md)). The same arithmetic means a
1 000 to 5 000 CZK live test can only check mechanics and real costs per fill, never edge
([11/0900](runs/20261211T0900_Validation-Protocol-Small-Live-Test/README.md)).

**Result 4.** The evidence that could separate a real edge from luck does not exist in
2010 to 2026 data and cannot be produced by a short live or paper test. Only pre-registered
tests on data the research has not yet used can add information.

### 5.5 Live base rates for retail automation

The most direct evidence arrived last. In Australia's FY24 CFD data, 62.22 % of retail clients
trading through algorithms and 66.53 % of copy traders were loss-making, barely better than
the 68.42 % of all retail clients. In India, individuals flagged as algo users carried about
30 % of individuals' gross derivatives losses while 99 % of institutional profits went to algo
entities, and only 0.5 % of continuing individual traders were profitable in all five years.
Copy trading does not beat the market on average, and past popularity does not persist. The
only "bots" with a positive live record for individuals are passive robo-advisers, whose
benefit comes from diversification and fewer behavioural errors, not from beating the market
([20/1800](runs/20261220T1800_Live-Results-Retail-Algo-Traders/README.md)).

**Result 5.** Automation is not an edge. The base rate for a retail bot is an absolute loss
and a shortfall against buy-and-hold.

### 5.6 Risk controls cost return

The owner's 20 % drawdown stop conflicts with the return goal for any equity-like design.
On long US and developed histories an equity-like bot would have hit the stop in about 15 % to
25 % of 1-year windows and 65 % to 80 % of 5-year windows
([16/1800](runs/20261216T1800_Account-Size-Returns-And-DD-Stop/README.md)). With one automatic
restart (the owner's rule R2-1) the median 10-year result was 0.83 of buy-and-hold in the US
before 2010, 0.50 after 2010 and 0.71 in developed markets, and the worst loss from starting
capital reached 44.7 %, so the 20 % limit no longer holds
([17/0300](runs/20261217T0300_Restart-Rule-After-DD-Stop/README.md),
[18/0300](runs/20261218T0300_Futures-Cash-Restart-Split-Tax-Tools/README.md)). With
**daily** checks on MSCI ACWI and World in CZK the stop fired in 100 % of 10-year windows since
2001 and kept a median of only 0.65 and 0.63 of buy-and-hold
([20/0600](runs/20261220T0600_DA-Stop-Cost-In-CZK/README.md)). Graduated drawdown control did
not reconcile the limit with the return goal either
([19/1500](runs/20261219T1500_Graduated-Drawdown-Control/README.md)). The right place for a
stop is active capital only; an ETF core should carry no automatic stop, only an alert
([19/0300](runs/20261219T0300_Stop-Form-Absolute-vs-Relative/README.md)).

For the passive part, a pre-committed re-entry rule removes most of the cost of a panic sale
(median cost from 3.3 to 6.9 points a year down to about −1.4 to +0.5), but the owner has
stated he would not sell in a fall, so it is not needed
([14/1800](runs/20261214T1800_Panic-Guard-Reentry-Rule/README.md),
[13/1200](runs/20261213T1200_Behaviour-Gap-And-Rule-Based-Derisking/README.md)).

**Result 6.** Every protective rule tested buys a smaller worst case with a lower expected
result. None adds return.

### 5.7 Return over time by account size

Table 2 shows the projected value after 10 years in the 7 % benchmark scenario for the
benchmark and the most relevant candidates (pessimistic / base / optimistic). All projections
are own calculations with low confidence; they include costs and Czech tax and use the
reviewed estimates in [BENCHMARK.md](BENCHMARK.md#return-over-time).

**Table 2. Value after 10 years (CZK), 7 % benchmark scenario.**

| Strategy | 250 000 CZK | 500 000 CZK | 1 000 000 CZK |
|----------|-------------|-------------|---------------|
| **Benchmark: VWCE buy-and-hold** | **483 396** | **966 791** | **1 933 582** |
| European mid-cap momentum book (closest miss) | 346 497 / 391 696 / 460 203 | 746 032 / 842 595 / 988 814 | 1 547 040 / 1 746 519 / 2 048 440 |
| 80 % VWCE + 20 % mid-cap momentum sleeve | n/a | n/a | 1 824 063 / 1 860 222 / 1 915 028 |
| Equity 1x + 5-market trend overlay (split account) | not buildable | about 960 862 at the hold-out mean; ahead in 2 of 7 actual windows | not buildable as tested below about 1 000 000 CZK |
| Equity 1x + trend overlay at 2x (58-market factor) | n/a | 827 325 / 911 135 / 986 732 | n/a |
| Index future ≤1x, idle cash in an EUR overnight-rate ETF | about 365 000 to 370 000 | about 800 000 to 814 000 | about 1 601 000 to 1 628 000 |
| Equity-like bot under the 20 % stop with one restart | n/a | 677 199 / 797 508 / 878 608 | n/a |
| Crisis cash sleeve 80/20 | n/a | about 824 000 / 915 000 / 950 000 | n/a |

Sources: [19/1800](runs/20261219T1800_Final-Synthesis-Direction/README.md) (momentum, blend),
[18/1500](runs/20261218T1500_DA-Equity-Plus-Trend-Overlay/README.md),
[17/0600](runs/20261217T0600_DA-Leverage-Cannot-Beat-BH/README.md),
[17/1200](runs/20261217T1200_MMF-ETF-As-IBKR-Futures-Collateral/README.md),
[17/0300](runs/20261217T0300_Restart-Rule-After-DD-Stop/README.md),
[20/0900](runs/20261220T0900_Crisis-Rebalancing-Sleeve/README.md).

At the small sizes the picture is the same: in the earlier illustrative projections 100 000 CZK
in a position-frequency strategy with no edge became 126 138 / 161 322 / 195 576 CZK against
193 204 CZK, and 2 000 CZK in an intraday strategy became 8 to 194 CZK against 3 864 CZK
([10/1800](runs/20261210T1800_Horizon-Viability-Small-Account/README.md)).

**Result 7.** Only optimistic cases, which assume the full hold-out edge survives live
trading, end ahead of the benchmark, and only at 500 000 CZK or more. In the base case every
candidate ends behind at every size. If a live bot were built anyway, the research would
size it at 500 000 CZK for futures designs (with idle cash in a money-market ETF) or
1 000 000 CZK for a single-stock book; neither size is justified for return.

---

## 6. Discussion

### 6.1 Why no bot wins: four walls

The result is not one weak link but four independent obstacles, each large enough on its own
to erase the edges seen in the literature:

1. **The edge wall.** What is published decays (−58 %), what survives is a risk premium for
   bearing crash or diversification risk rather than excess return over equities, and the
   fastest effects belong to firms that are faster.
2. **The tax wall.** The 3-year time test makes buy-and-hold a tax-free compounding machine;
   any strategy that sells within three years starts about 1.2 to 4.6 points a year behind.
3. **The evidence wall.** Seventeen years of hold-out data, about 60 registered trials and
   seven families leave no candidate distinguishable from luck, and no feasible test period
   can change that quickly.
4. **The base-rate wall.** Regulators now measure live retail algorithmic and copy traders
   directly, and they lose about as often as everyone else.

A larger account removes the cost problem but none of these four. More capital buys
granularity and more markets, which raise the Sharpe ratio, not the return
([16/0300](runs/20261216T0300_Short-Horizon-Edges-At-500k-1M/README.md)).

### 6.2 What a small investor's real advantages are

The research did find advantages a private investor has over professionals: no benchmark or
career risk, no forced selling, no capacity limit, low fees, and the Czech 3-year time test
([17/1100](runs/20261217T1100_Who-Beats-The-Market-Small-Trader-Edge/README.md)). Every one of
them favours **patient, low-turnover holding**, and none favours a fast bot. The owner's own
habit of buying more in a fall is best expressed by investing each contribution at once and
never selling; parking cash for a crash loses about two thirds of the time
([20/0900](runs/20261220T0900_Crisis-Rebalancing-Sleeve/README.md)).

### 6.3 Strongest counter-evidence

- **Mid-cap momentum survives costs in many markets** (Schmidt et al. 2015, working paper,
  before tax, sample to about 2014). The research built exactly that size band with measured
  spreads and found the excess decaying after 2017, and the unchanged rule failed on three
  untouched regions. Another study finds significant net momentum returns in only about 6 % of
  implementations across 24 markets (Gao 2012).
- **Retail order flow predicts returns.** It does, over about a week in the cross-section, but
  the average retail trade still loses money (Barber, Lin and Odean, JFQA).
- **The benchmark can lose for a decade** (MSCI World 1999 to 2009). This is a risk of holding
  equities, not an edge for a bot; the designs that would have helped in that decade (trend
  overlays) are the ones that cost return afterwards.

### 6.4 Limitations and threats to validity

- **Own calculations.** Most numerical projections are own backtests and models, capped at low
  confidence. The *conclusion* is an absence of a winner, which is robust to many single
  errors, but a specific number can be off.
- **Sample period.** The hold-out 2010 to 2026 was an unusually strong period for US-heavy
  world equities, which flatters buy-and-hold against diversifiers. Before 2010 the picture
  was different: equity plus a trend overlay was about 7.9 points a year ahead before tax
  ([17/0600](runs/20261217T0600_DA-Leverage-Cannot-Beat-BH/README.md)), and a monthly trend rule
  beat the world index in CZK over 2000 to 2026 thanks to the 2000 to 2009 bear markets. A
  repeat of such a decade would favour those designs. The base-case estimates in Table 2 are
  haircut blends of both periods, not the hold-out alone, but they still depend on which
  regime comes next.
- **Untested families.** Calendar effects (turn of the month, pre-FOMC drift), event-driven and
  merger arbitrage, and options-based strategies beyond put-writing were not tested with own
  data. The 2026-12-21 plan had scheduled a calendar-effects test that will not run; it is
  parked (Section 8).
- **Sources not reachable.** SSRN, SPIVA PDFs, Springer and some regulator files were blocked
  from the research environment; affected claims were capped or sourced elsewhere.
- **Legal uncertainty.** Three Czech tax questions remain unsettled in practice: whether a
  fractional ETF holding is a security for the time test (best reading yes, low confidence),
  which lot is sold among many identical purchases (the Financial Administration rejected FIFO
  for § 10 company shares in 2020), and whether a commodity-futures bot needs a licence (most
  likely not, low confidence) ([20/1500](runs/20261220T1500_Fractional-Shares-Time-Test-CZ/README.md),
  [18/0600](runs/20261218T0600_Commodity-Futures-Licence-CZ/README.md)).
- **AI-generated research.** All runs were written by language-model agents. The safeguards in
  Section 4.1 (pre-registration, quote archives, random re-verification with 0 claims found
  false, re-running code on fresh inputs) reduce but do not remove this risk.

---

## 7. Recommendations for the owner

The research phase ends with direction **A** (chosen 2026-12-21): no trading bot for return;
keep the existing buy-and-hold. The evidence supports this concrete setup:

1. **Instrument.** VWCE (IE00BK5BQT80), accumulating, **unhedged**. For a CZK investor
   currency hedging does not lower risk: the koruna usually weakens when world equities fall
   ([13/1500](runs/20261213T1500_CZK-Investor-Low-Risk-Sleeve-And-FX/README.md)). Amundi Prime
   All Country World or SPDR MSCI ACWI are acceptable equivalents; a distributing class costs
   about 0.25 points a year in tax.
2. **Broker.** Trading 212 is fine at these sizes. Orders entered in the app can be paid from
   an EUR balance of the multi-currency CZK account, with no per-trade FX
   ([12/0900](runs/20261212T0900_DA-Trading212-As-Passive-Home/README.md)). Opt out of share
   lending if offered; client assets are segregated and covered by the Cyprus scheme up to
   EUR 20 000 per client ([11/1800](runs/20261211T1800_Broker-Counterparty-Risk/README.md)).
3. **Buying.** AutoInvest until a monthly contribution covers one unit (about 4 000 CZK), then
   whole units bought by hand (U-12). Invest each contribution at once; do not hold cash for a
   crash.
4. **Selling.** Never in a fall. Sell only lots held more than three years; keep a per-lot
   record with dates and CZK prices. Do not count on the 100 000 CZK yearly exemption (U-14).
5. **Lot matching.** The owner does not plan to sell while still buying (U-26), so no second
   ETF is needed. If that changes, send new contributions to an equivalent ETF with a different
   ISIN from about three years before the planned sale, to avoid the unsettled lot-matching
   question.
6. **No automatic stop** on the ETF holding. If anything, an alert at −20 % as a reminder of
   the plan to keep buying.
7. **Crypto** stays a separate allocation decision, not a strategy; its own 100 000 CZK yearly
   exemption applies while he does not sell crypto elsewhere (U-17).
8. **Optional diversifier, not for return.** A managed-futures UCITS fund is the only
   low-correlation complement with long-run crisis evidence, but its expected return is below
   the benchmark ([15/0600](runs/20261215T0600_Active-Strategy-Families-Ranked/README.md)).
   It is not recommended for an investor whose goal is return.

If the owner ever wants to build a bot as an engineering or learning project, the knowledge
base already contains the design: a broker-independent thin slice (target positions, intent
journal, reconcile-before-trade, hard limits; about 2.5 to 4.5 person-days), IBKR Ireland for
autonomous execution, a 20 % stop on active capital only, and an honest expectation that it
will cost money rather than earn it
([19/0900](runs/20261219T0900_Bot-Operational-Core-Build-or-Defer/README.md),
[19/1800](runs/20261219T1800_Final-Synthesis-Direction/README.md)). The parked idea of a
paper-traded AI stock-picking agent is recorded in [ideas.md](ideas.md).

---

## 8. Reopen triggers (answer to Q-184)

The research should be reopened only when one of these happens. Nothing checks them
automatically; the owner, or any future Claude session he starts in this project, reviews them
once a year (suggested: each January, together with the tax return).

| # | Trigger | Why it matters | Where to look |
|---|---------|----------------|---------------|
| T1 | A change to § 4(1)(u) (3-year time test), § 4(1)(t) or § 10 of the Income Tax Act, or a new rule on lot matching | The tax wall (Section 5.2) is the largest single cost of active trading | zakonyprolidi.cz, Financial Administration (KV KDP minutes) |
| T2 | A peer-reviewed study (2027 or later) showing that a strategy accessible to an EU retail client beats a broad equity index net of costs and tax, out of sample | The edge wall | Journal of Finance, JFE, RFS; SSRN |
| T3 | A candidate reaching DSR ≥ 0.95 on data the register has not used (other regions, pre-1990 data, or post-2026 returns) under the convention of `dsr_honest.py` | The evidence wall | `tools/backtest/dsr_honest.py`, [trials.md](trials.md) |
| T4 | A broker change that removes the futures cash drag (interest on margin cash at these sizes) or allows securities as futures margin | Makes the overlay designs of Table 1, rows 11 and 14, cheaper | IBKR Ireland interest and margin pages |
| T5 | Regulator data showing retail algorithmic traders outperforming the market | The base-rate wall | ASIC, SEBI, ESMA, CNB |
| T6 | The owner's own situation changes: he stops selling securities elsewhere (the 100 000 CZK exemption becomes usable), his horizon shortens below three years, or he wants a bot for learning rather than return | Changes the inputs of every calculation | [DECISIONS.md](DECISIONS.md) |

---

## 9. Conclusion

For a Czech private investor with up to 1 000 000 CZK, no automated trading strategy found in
this research can be expected to beat buying and holding a global equity index ETF after costs
and taxes. Costs at a good broker are low enough; the missing pieces are a durable edge, a tax
position as favourable as the 3-year-exempt ETF, and evidence strong enough to tell skill from
luck. The investor's best "algorithm" is the simple, patient plan he already follows, and his
real advantages as a private investor all point toward holding, not trading. The final status
of every key decision is in Appendix A.

---

## Appendix A. Final status of the key decisions

| ID | Decision | Final answer | Confidence |
|----|----------|--------------|------------|
| D1 | Active bot, automated passive investing, or nothing | **No active bot.** Plain buy-and-hold of VWCE, run by the owner himself (U-10 a, U-24 A). Decided 2026-12-21. | medium |
| D2 | Market and product | Unleveraged, accumulating, unhedged UCITS world ETF (VWCE); crypto only as a separate allocation; no CFDs | medium |
| D3 | Horizon | Passive (no trading); intraday ruled out at every size; swing and position have no edge after tax | medium |
| D4 | Platform | Trading 212 for the passive plan with human-entered orders; IBKR Ireland would be the only venue for an autonomous bot | medium |
| D5 | Strategy type | Simple, transparent rules if a bot is ever built; ML and LLMs only as tooling, not as the source of return | medium |
| D6 | Validation protocol | Edge judged only on pre-registered history with an honest trial count (DSR ≥ 0.95); live tests check mechanics and costs only; stops on active capital, not on an ETF core | medium (exact ladder low) |
| D7 | Tax and legal setup | Non-business natural person (§ 10); per-lot records; 3-year time test only; derivatives never exempt; no loss carry-forward; fractions and lot matching unsettled | high for the statute, low for the unsettled points |

## Appendix B. Timeline of the owner's decisions

| Date | Decision |
|------|----------|
| 2026-12-09 | Goals, test capital 1 000 to 5 000 CZK, scale-up 50 000 to 100 000 CZK, honest benchmark, research may say "do not trade" |
| 2026-12-11 | Money stays liquid (no DIP variant); own server, hosting cost 0; explore all automation paths |
| 2026-12-12 | Small test validates mechanics only, never profit (U-7) |
| 2026-12-14 | Passive part: plain buy-and-hold (U-10 a); would buy more in a fall (U-11); direction change 1: bot must beat buy-and-hold in return; sells securities elsewhere (U-14) |
| 2026-12-15 | Direction change 2: account up to 500 000 to 1 000 000 CZK, any horizon; 20 % drawdown stop, leverage 1x, CFDs excluded |
| 2026-12-16 | Test leverage 2x to 3x; the stop should restart by a researched rule |
| 2026-12-17 | One automatic restart, then wait (U-23); weekly 2FA acceptable (U-20) |
| 2026-12-21 | **U-24 = A: end the active research, stay with buy-and-hold.** U-26: probably will not sell while still buying. U-27: stop all scheduled runs. |

## Appendix C. Where the detail is

- [INDEX.md](INDEX.md): reviewed conclusions per pillar with confidence and links.
- [DECISIONS.md](DECISIONS.md): user constraints, key decisions, all questions to the owner and
  his answers.
- [BENCHMARK.md](BENCHMARK.md): benchmark, cost model, and the full "Return over time" table.
- [open-questions.md](open-questions.md): the backlog, parked on 2026-12-21.
- [trials.md](trials.md): the trial register.
- `tools/`: `benchmark.py` and the backtest harness, with tests.
- `runs/`: 90 run folders, each with its pre-registration, findings, quote archive and
  search log.

---

## 10. Acknowledgement of method

All research runs and this report were produced by AI agents (Claude) under a protocol set and
supervised by the owner. The report is not investment advice from a licensed adviser. Tax
statements reflect the Czech Income Tax Act as consolidated in December 2026; a tax adviser
should confirm anything that matters for a real filing.

## 11. References

Peer-reviewed and working papers (as opened by the runs; access status in each run's
`data/sources.md`):

1. Aquilina, M., Budish, E., O'Neill, P. (2020). Quantifying the High-Frequency Trading "Arms
   Race". FCA Occasional Paper 50. https://www.fca.org.uk/publication/occasional-papers/occasional-paper-50.pdf
2. Bailey, D. H., López de Prado, M. (2014). The Deflated Sharpe Ratio. Journal of Portfolio
   Management. https://www.davidhbailey.com/dhbpapers/deflated-sharpe.pdf
3. Bailey, D. H., Borwein, J. M., López de Prado, M., Zhu, Q. J. (2015). The Probability of
   Backtest Overfitting. Journal of Computational Finance. https://www.davidhbailey.com/dhbpapers/backtest-prob.pdf
4. Barber, B. M., Lee, Y.-T., Liu, Y.-J., Odean, T. (2009). Just How Much Do Individual
   Investors Lose by Trading? Review of Financial Studies 22(2), 609–632.
   https://faculty.haas.berkeley.edu/odean/papers%20current%20versions/justhowmuchdoindividualinvestorslose_rfs_2009.pdf
5. Barber, B. M., Lee, Y.-T., Liu, Y.-J., Odean, T. (2014). The Cross-Section of Speculator
   Skill: Evidence from Day Trading. Journal of Financial Markets 18, 1–24.
   https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf
6. Barber, B. M., Lin, S., Odean, T. Resolving a Paradox: Retail Trades Positively Predict
   Returns but Are Not Profitable. Journal of Financial and Quantitative Analysis.
   https://faculty.haas.berkeley.edu/odean/Papers%20current%20versions/resolving_a_paradox_retail_trades_positively_predict_returns_but_are_not_profitable.pdf
7. Barras, L., Scaillet, O., Wermers, R. (2010). False Discoveries in Mutual Fund Performance.
   Journal of Finance 65(1). https://terpconnect.umd.edu/~wermers/FDR_published.pdf
8. Berk, J. B., van Binsbergen, J. H. (2015). Measuring Skill in the Mutual Fund Industry.
   Journal of Financial Economics 118(1).
9. Bhardwaj, G., Gorton, G., Rouwenhorst, K. G. (2014). Fooling Some of the People All of the
   Time: The Inefficient Performance and Persistence of Commodity Trading Advisors. Review of
   Financial Studies 27(11). https://repec.som.yale.edu/icfpub/publications/2429.pdf
10. Boyarchenko, N., Larsen, L. C., Whelan, P. (2023). The Overnight Drift. Review of Financial
    Studies 36(9); and "The Disappearing Overnight Drift", Liberty Street Economics, 1 July 2026.
    https://libertystreeteconomics.newyorkfed.org/2026/07/the-disappearing-overnight-drift/
11. Chague, F., De-Losso, R., Giovannetti, B. (2020). Day Trading for a Living? Working paper,
    SSRN 3423101.
12. Chen, A. Y., Velikov, M. (2020). Zeroing in on the Expected Returns of Anomalies. FEDS
    2020-039. https://www.federalreserve.gov/econres/feds/files/2020039pap.pdf
13. Fama, E. F., French, K. R. (2010). Luck versus Skill in the Cross-Section of Mutual Fund
    Returns. Journal of Finance 65(5).
14. Frazzini, A., Kabiller, D., Pedersen, L. H. (2018). Buffett's Alpha. Financial Analysts
    Journal. https://pages.stern.nyu.edu/~lpederse/papers/BuffettsAlpha.pdf
15. Gao, X. (2012). Time-series and cross-sectional momentum investment strategies:
    International evidence. PhD thesis, University of Waikato.
16. Huang, D., Li, J., Wang, L., Zhou, G. (2020). Time Series Momentum: Is It There? Journal of
    Financial Economics 135(3), 774–794.
17. Hurst, B., Ooi, Y. H., Pedersen, L. H. (2017). A Century of Evidence on Trend-Following
    Investing. Journal of Portfolio Management 44(1).
18. McLean, R. D., Pontiff, J. (2016). Does Academic Research Destroy Stock Return
    Predictability? Journal of Finance 71(1). https://doi.org/10.1111/jofi.12365
19. Moskowitz, T. J., Ooi, Y. H., Pedersen, L. H. (2012). Time Series Momentum. Journal of
    Financial Economics 104(2), 228–250. https://pages.stern.nyu.edu/~lpederse/papers/TimeSeriesMomentum.pdf
20. Novy-Marx, R., Velikov, M. (2016). A Taxonomy of Anomalies and Their Trading Costs. Review
    of Financial Studies 29(1). https://mysimon.rochester.edu/novy-marx/research/ToAatTC.pdf
21. Schmidt, P. S., von Arx, U., Schrimpf, A., Wagner, A. F., Ziegler, A. (2015). Size and
    Momentum Profitability in International Stock Markets. Swiss Finance Institute RP 15-29.
    https://ideas.repec.org/p/chf/rpseri/rp1529.html
22. Suhonen, A., Lennkh, M., Perez, F. (2017). Quantifying Backtest Overfitting in Alternative
    Beta Strategies. Journal of Portfolio Management.
23. Wiecki, T., Campbell, A., Lent, J., Stauth, J. (2016). All That Glitters Is Not Gold:
    Comparing Backtest and Out-of-Sample Performance on a Large Cohort of Trading Algorithms.
    SSRN 2745220.
24. Zakamulin, V. (2014). The Real-Life Performance of Market Timing with Moving Average and
    Time-Series Momentum Rules. Journal of Asset Management 15(4), 261–278.

Regulators, law and official data:

25. ASIC (2026). Report 828: Risky business: Driving change in CFD issuers' distribution
    practices. https://download.asic.gov.au/media/tq0he35c/rep828-published-20-january-2026.pdf
26. ESMA (2018). ESMA agrees to prohibit binary options and restrict CFDs to protect retail
    investors. https://www.esma.europa.eu/press-news/esma-news/esma-agrees-prohibit-binary-options-and-restrict-cfds-protect-retail-investors
27. SEBI (2024). Updated SEBI Study Reveals 93 % of Individual Traders Incurred Losses in Equity
    F&O between FY22 and FY24. https://www.sebi.gov.in/sebi_data/attachdocs/sep-2024/1727086965496.pdf
28. SEBI, DEPA II (2026). Profitability of Individual Traders in the Equity Derivatives Segment
    (FY25–FY26). https://www.sebi.gov.in/sebi_data/attachdocs/aug-2026/1787233506209.pdf
29. Zákon č. 586/1992 Sb., o daních z příjmů, § 4(1)(t), § 4(1)(u), § 10.
    https://www.zakonyprolidi.cz/cs/1992-586
30. Kenneth R. French Data Library. https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html
31. Interactive Brokers Ireland, commissions, interest rates and margin pages; Trading 212 Invest
    Terms and API Terms; Eurex and CME contract specifications (URLs and access dates in the
    individual runs).

Own work: the 67 research runs in `runs/`, the trial register, `tools/benchmark.py` and
`tools/backtest/`.
