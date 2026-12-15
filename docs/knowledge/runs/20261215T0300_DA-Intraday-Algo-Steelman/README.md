# Devil's advocate: can a well-designed intraday algorithm beat buy and hold for this user?

- Run: 20261215T0300_DA-Intraday-Algo-Steelman
- Status: complete
- Model: claude-opus-5-5
- Pillar: Strategies
- Questions: Q-087 (absorbs Q-013)   Decisions: D3, D1, D5
- Research question: Is the profit of the few persistently successful day traders skill rather
  than luck, and can a well-designed intraday algorithm (intraday momentum, opening-range
  breakout, overnight/intraday split, micro futures, crypto) beat the buy-and-hold ETF after
  realistic retail costs and Czech tax; if not now, what would have to change (account size,
  broker and fees, market access, latency, data, time, legal form) and at which thresholds?
- Devil's advocate: yes (target: D3 and INDEX "intraday is not viable at any of the four
  account sizes"; negative lean, i.e. this run builds the strongest case FOR intraday)
- Length: above the soft limit (about 3 300 words of text outside tables and sources); not split because skill persistence, rule evidence and the cost thresholds are one steelman that the plan asked for in a single run.

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: the target ("intraday is not viable at any of the four account
  sizes") **survives**, but with a narrower wording. Expected detail:
  1. Skill among day traders exists but is rare: the top few percent of Taiwanese day traders
     show persistence after fees (Barber, Lee, Liu, Odean), but it is a tiny minority that
     cannot be identified ex ante for a new algorithm, and in the Brazilian data almost all
     persistent traders lose.
  2. The strongest published intraday rules (market intraday momentum on index futures or SPY,
     opening-range breakout on QQQ/stocks in play, intraday trend-following with noise bands)
     report Sharpe ratios of 1 to 3 in backtests, but they are mostly working papers by
     practitioner-academics, lean on US instruments (SPY/QQQ, leveraged ETFs, single US stocks),
     have short post-publication samples, and their edge per trade (a few bps) is of the same
     order as realistic retail costs. Intraday momentum shows signs of decay after publication.
  3. The overnight/intraday return split is a real pattern but trading it costs two round trips
     a day and it is not tradable profitably at retail cost.
  4. With micro futures (CME Micro E-mini, Eurex micro) at IBKR, the cost per round trip falls to
     roughly 1 to 3 bps of notional, which brings some intraday rules into reach in principle,
     but a micro E-mini contract has a notional of tens of thousands of USD, far above a
     2 000 to 5 000 CZK test, so leverage (several times the account) would be needed and the
     test sizes stay infeasible; at 50 000 to 100 000 CZK one contract is still roughly 1:2 to
     1:6 notional to equity. Futures gains are fully taxable at 15 % with no exemption.
  5. Expected bottom line: intraday stays "not viable" at 2 000 and 5 000 CZK (high confidence);
     at 50 000 to 100 000 CZK it becomes "possible but unproven" only for index-futures intraday
     momentum or trend rules at IBKR, with a low-confidence net edge that is smaller than the
     gap to buy and hold once publication decay, tax and the trial-count haircut are applied.
     The thresholds that would have to change: round-trip cost at or below about 2 to 5 bps,
     an edge that survived several years after publication in independent data, account size
     that allows one micro contract without excess leverage, and real-time data (paid).
- Why this prior: earlier reviewed runs (10/0300 base rates, 10/1800 horizon viability) found
  about 1 % of day traders persistently profitable and the best documented intraday effect at
  about 1.7 bps a day gross against 10 to 40 bps per round trip at Trading 212. What they did not
  test: futures-level costs, the recent practitioner literature (Zarattini et al.), and the
  skill-persistence evidence in detail. My knowledge of the decay of published anomalies
  (McLean and Pontiff) suggests publication halves edges.
- What would refute or change it: (a) peer-reviewed or several consistent working papers showing
  an intraday rule with net-of-realistic-cost profits that **persisted after publication** in
  independent data, at a cost level (per round trip) that a Czech natural person can reach;
  (b) evidence that skill among retail day traders is identifiable early and persistent enough
  that an algorithm mimicking it is plausible; (c) micro-contract costs and margins showing that
  50 000 CZK can run an intraday futures rule at modest leverage with a break-even edge below
  the documented post-publication edge. If (a) and (c) hold, the target fails at the scaled
  sizes and D3 should reopen intraday at 50 000 to 100 000 CZK.
- Search plan:
  - Skill vs luck: Barber, Lee, Liu, Odean "The cross-section of speculator skill: evidence from
    day trading" (JFM 2014); Chague, De-Losso, Giovannetti "Day trading for a living?"; any
    replication on other markets (e.g. Korea, India SEBI 2023/2024).
  - Intraday rules: Gao, Han, Li, Zhou "Market intraday momentum" (JFE 2018); replications and
    out-of-sample (Baltussen et al. JFE 2021, Elaut, Frömmel, Lampaert on FX; Li et al. on
    other markets; "intraday momentum" post-2018 decay); Zarattini, Aziz, Barbon opening-range
    breakout and "Beat the market" intraday momentum SPY (SFI WP 24-97 / 24-98); Lou, Polk,
    Skouras "A tug of war: overnight versus intraday" (JFE 2019); Cliff, Cooper, Gulen "Return
    differences between trading and non-trading hours".
  - Costs and access: CME Micro E-mini S&P 500 contract specs (multiplier), IBKR futures
    commission page and margin, Eurex micro futures, IBKR market data for CME (non-professional).
  - Opposite-answer searches (here the opposite of my prior is "intraday works"): "intraday
    momentum out-of-sample profitable after transaction costs", "opening range breakout
    profitable net of costs", "day trader skill persistence", "retail algorithmic trader
    profitable". Plus searches for the prior's side: "intraday momentum decay", "intraday
    momentum replication fails", "intraday time series momentum transaction costs".
  - Benchmark: `tools/benchmark.py --grid` at 250 and 500 round trips with micro-futures costs
    and `--active-small-sales-exemption 0`, edge per round trip in bps, `--project` with a
    pessimistic/base/optimistic row derived from the evidence.

## TL;DR

The target **survives**, with a narrower and better-founded wording. Skill among day traders is
real but rare and not a rule an algorithm can copy: less than 1 % of Taiwanese day traders
(1 000 of 360 000) outperform persistently, and they do it by concentrated, aggressive stock
picking with short sales. The strongest mechanical intraday candidate a Czech natural person can
actually implement is last-half-hour index momentum on one Eurex Micro-EURO STOXX 50 contract at
IBKR: data is free and costs are about 2.1 to 3.0 bps per round trip, far below the 10 to 40 bps
assumed earlier, but its documented gross edge (about 1.7 to 2.7 bps a day, in-sample, before
costs) is of the same size, out-of-sample evidence says the predictability disappeared, and after
a standard post-publication haircut the edge is below cost. Intraday is infeasible at 2 000 and
5 000 CZK (one contract is about 149 000 CZK of exposure), and at 50 000 to 100 000 CZK it beats
buy and hold only in the optimistic, unhaircut case.

## Key findings

| # | Claim | Source | Location in source | Evidence type | Confidence |
|---|-------|--------|--------------------|---------------|------------|
| 1 | Taiwan 1992 to 2006: "less than 1% of day traders (1,000 out of 360,000) are able to outperform consistently", although "about 13% earn profits net of fees in the typical year". The prior-year top 500 earn "49.5 (28.1) bps per day" before (after) fees on their day trades, but their total portfolio alpha is "2.0 basis points per day". | [1] | Abstract; Section III.B, p. 13 | working-paper (published JFM 2014 version not opened) | low |
| 2 | What the skilled few do: "not liquidity providers"; they "place aggressive orders in anticipation of price moves", are "willing to short" and "concentrate in a few stocks"; they cover "a 30 bps tax on sales". Their edge is stock-specific information, not a published market-timing rule. | [1] | Conclusion; Introduction p. 3 | working-paper | low |
| 3 | Market intraday momentum, equity index futures, Dec 1974 to May 2020, **before costs**: first-half-hour signal "4.21" % a year (std dev "3.95", SR "1.07"); signal "until 30 minutes before close" "6.86" % (std dev "3.96"); buy and hold "8.76" % (std dev "17.29"). The rule is in the market 30 minutes a day, so it earns far less than buy and hold at 1x exposure. | [3] | Table 6, Panel A, p. 386 | peer-reviewed | medium |
| 4 | The authors "do not consider transaction costs" and say it "might not be exploitable to many investors", but that S&P 500 futures give "a positive net Sharpe ratio when we assume transaction cost equal to a tick". | [3] | p. 386 | peer-reviewed | medium |
| 5 | Out of sample, for the overnight-return signal of the last half hour: "The predictability disappears in the out‐of‐sample period." | [6] | Abstract | abstract (peer-reviewed, JFutM 2022) | medium |
| 6 | Published return predictors: "Portfolio returns are 26% lower out-of-sample and 58% lower post-publication." | [5] | Abstract | copy (of peer-reviewed JF 2016) | medium |
| 7 | The best-known practitioner intraday rule on SPY (2007 to April 2024, costs "$0.0035 per share" plus "$0.001" slippage): the base version returned "6.2%" a year against "7.2%" for SPY buy and hold ("slight underperformance"); the headline "19.6%" a year (SR "1.33", max drawdown "25%") adds VWAP stops and volatility-scaled exposure "capped at 4x". In-sample backtest, US ETF. | [2] | p. 6, p. 10 and Table 1, p. 15 and Table 3 | working-paper | low |
| 8 | Walk-forward test of 14 common intraday signal families (incl. opening-range breakout) on Micro Nasdaq futures, 2021 to 2025: "None passed all five" criteria; eleven fail because their gross return is "0.07 to 1.50 points per trade, below the 2.0-point MNQ friction floor". | [7] | Abstract | working-paper (single-author preprint) | low |
| 9 | Bitcoin intraday momentum: "breakeven costs ... are 3, 7 and 10 bps respectively, indicating that all of these three strategies are not profitable given that the trading fee of Bitstamp is 25bps". | [11] | Section 3.7 | peer-reviewed (accepted manuscript) | medium |
| 10 | Overnight versus intraday: long-short decile portfolios of single stocks show a "three-factor overnight alpha of 3.47% per month" and intraday "-3.02%"; "transaction costs will make the actual pro…tability ... much less attractive"; the authors think it "particularly likely" that trend strategies in "highly liquid equity index futures" could be profitable for "execution-savvy" traders (speculation, not tested). | [4] | Introduction; Conclusion | peer-reviewed (accepted manuscript) | medium |
| 11 | IBKR Ireland, "Micro DAX and Micro ESTX50 Futures": "≤ 1,000 EUR 0.25 /contract" (tiered, plus fees) or "EUR 0.40 /contract" (fixed); tiered example Micro DAX all-in "EUR 0.38" per contract. | [9] | Germany futures table; Eurex examples | primary | high |
| 12 | IBKR Ireland, US "E-micro Futures" (MES, MNQ ...): "USD 0.25 /contract" plus exchange and regulatory fees. | [8] | US futures table | primary | high |
| 13 | Eurex Micro-EURO STOXX 50 future: "EUR 1" per index point, minimum price change "0.5" = "EUR 0.50". | [10] | Contract specifications | primary | high |
| 14 | IBKR: real-time "Eurex Core (L1)" data is "Fee Waived" for non-professionals; market data is turned off below "USD 500" of equity. | [15] | Market data table (Europe); general note | primary | high |
| 15 | One FSXE contract = 6 075.15 × EUR 1 × 24.510 CZK/EUR = **148 902 CZK** of exposure: 74 times a 2 000 CZK account, 30 times 5 000, 2.98 times 50 000, 1.49 times 100 000. A 1x position needs about 149 000 CZK, above the user's maximum. | [12], [13], [10]; own calc | `data/intraday_fsxe.txt` | own (recomputes primary inputs) | high |
| 16 | Cost per round trip on FSXE at IBKR (fixed EUR 0.40 a side plus one tick spread): **2.14 bps** of exposure; with a two-tick spread 2.96 bps. Standalone against the ETF (7 % scenario, 3 years, 100 000 CZK, 250 round trips, tax 15 % with no exemption): break-even gross 15.7 % a year = **4.2 bps per round trip**; grid range 2.1 to 5.1 bps at 100 000 CZK and 2.1 to 3.7 bps at 50 000 CZK. | own calc with `tools/benchmark.py` | `data/grid_fsxe_base.txt`, `data/intraday_fsxe.txt` | own (fees primary; spread of one tick assumed) | low |
| 17 | As an overlay on a buy-and-hold ETF account (best case for the strategy: it only has to beat zero, not the ETF), one FSXE contract traded daily adds after tax **+1.8 %** a year at 100 000 CZK if the in-sample 6.86 % signal holds, but **−3.7 %** after a 58 % post-publication haircut and **−8.0 %** if the edge is gone; at 50 000 CZK the same cases are +3.7 %, −7.4 % and −15.9 %. | own calc | `data/intraday_fsxe.txt` | own | low |

Every row has its excerpt in `data/sources.md`.

## Analysis

### 1. Skill or luck

The persistence result is the best evidence that day-trading skill exists: traders ranked top in
year y keep earning in year y+1, which luck alone would not produce (#1). Three features make it
irrelevant for a bot. First, the skilled group is less than 1 % of day traders and is identified
only after a profitable year, so a new entrant, human or algorithm, starts in the 99 %. Second,
the skill is stock-specific and information-based: aggressive orders, short sales, a few stocks
(#2). That is not a published, mechanical market-timing rule an algorithm can implement; it is
closer to the private information that the anomaly literature cannot capture. Third, even the
best group's total-portfolio alpha is about 2 bps a day, and the reviewed Brazilian and Indian
evidence (run [10/0300](../20261210T0300_Retail-Trader-Base-Rates/README.md)) adds that persistent
traders show no learning and that algorithmic profits in India went to proprietary firms and
foreign institutions. So "the few successful day traders" is real, and it does not transfer.

### 2. The strongest implementable rule, and its cost

Run [10/1800](../20261210T1800_Horizon-Viability-Small-Account/README.md) costed intraday at
Trading 212 (10 to 40 bps per round trip). The steelman moves to the cheapest instrument: index
futures. Among them only the **Eurex micro** contracts fit the user's maximum; a CME Micro E-mini
S&P 500 is about five times larger (FRED level 7 066 times a multiplier that could not be checked
on CME's page this run, so it is context only). One Micro-EURO STOXX 50 contract is about
149 000 CZK of exposure (#15). The rule with the best evidence is last-half-hour momentum: go
long or short for the last 30 minutes depending on the sign of the day's return so far (#3).
Real-time Eurex L1 data costs nothing at IBKR (#14), it needs minute-level, not low-latency,
execution, and it can run unattended. Its cost is about 2.1 bps per round trip with a one-tick
spread and 3.0 bps with two ticks (#16). That is the fairest set-up intraday can get for this user.

### 3. Edge against cost

The gross edge per daily round trip in the peer-reviewed futures evidence is 4.21 % / 252 = 1.7 bps
(first-half-hour signal) and 6.86 % / 252 = 2.7 bps (signal until 30 minutes before close),
pooled over many index futures, 1974 to 2020, in-sample, before costs (#3). Euro Stoxx 50 alone
was not reported in what I read. Against 2.1 to 3.0 bps of cost:

- the first-half-hour signal loses even in-sample;
- the stronger signal clears the base cost by about 0.6 bps, and fails at a two-tick spread;
- with the McLean-Pontiff post-publication shrinkage of 58 % (#6) both signals fall to
  0.7 to 1.1 bps, below cost;
- the only out-of-sample test found in a journal says the predictability "disappears" (#5).

The authors' own claim of a positive net Sharpe ratio at one tick (#4) is consistent with this:
a positive Sharpe ratio at 1x exposure, 30 minutes a day, is a small return. At 1x the strategy
has about 4 % volatility and about 4 to 7 % gross a year, against 8.76 % for buy and hold in the
same table. To beat buy and hold in return, which is the user's criterion, it needs 1.5 to 3 times
the exposure, which multiplies the cost as well.

**Standalone** (cash in the futures account instead of the ETF): the break-even against the ETF
is 4.2 bps per round trip at 100 000 CZK and 3.1 bps at 50 000 CZK in the 7 % scenario
(#16; grid 2.1 to 5.1 bps). Only the in-sample stronger signal comes near, and only at 50 000 CZK
with three times the exposure. **Overlay** (keep the ETF, add the futures rule on top, which is
the strongest version because the rule only has to beat zero): break-even is the cost itself,
2.1 to 3.0 bps; the outcome ranges from +1.8 % a year (in-sample edge) to −8.0 % (no edge) at
100 000 CZK (#17). The expected value under the base case is negative. The overlay also needs
margin and, at 50 000 CZK, about 3 times the account in exposure on top of the ETF for half an
hour a day; whether IBKR accepts the ETF as collateral for the futures margin was not checked.

### 4. Other candidates

- **Opening-range breakout and other bar patterns** fail a walk-forward test on Micro Nasdaq
  futures 2021 to 2025, mostly because the gross move per trade is below a 2-point friction
  (#8; single-author preprint, low).
- **Practitioner intraday momentum on SPY** (#7): the base rule trailed buy and hold; the
  headline 19.6 % comes from stops, volatility scaling and up to 4x exposure chosen on the same
  2007 to 2024 data, on a US ETF that EU retail clients cannot buy (UCITS/KID rule, run
  [10/1200](../20261210T1200_EU-Retail-Products-Min-Size/README.md)); a futures version would
  carry #16's costs and the user's tax. Independent out-of-sample replications after April 2024
  reportedly found far weaker results, but they were not accessible or not trusted sources
  (search log 12), so they are only leads.
- **Overnight versus intraday** (#10) is a long-short single-stock effect with two trades a
  day per stock; the authors themselves expect costs to cut it heavily. Not implementable at
  these sizes.
- **Crypto intraday momentum** (#9): break-even 3 to 10 bps against a 25 bps exchange fee. The
  09:00 slot checks whether lower maker fees at MiCA venues change this.

### 5. What would have to change (thresholds)

| Lever | Today | Needed for a real chance |
|-------|-------|--------------------------|
| Gross edge per round trip, post-publication, out of sample | 0 to about 1.1 bps (haircut), 2.7 bps in-sample | at least about 3 bps on an EU-accessible index future, shown after 2020 in independent data |
| Cost per round trip | 2.1 to 3.0 bps (FSXE at IBKR) | about 1 bp or less; only larger contracts reach it, which need far more than 100 000 CZK |
| Account size | 2 000 to 100 000 CZK | about 150 000 CZK for 1x on one FSXE; test sizes are impossible at any cost (30 to 74x exposure) |
| Data, latency, time | free Eurex L1, minute bars, unattended | not binding |
| Tax and legal form | 15 % on each year's net gain, no carry-forward | a company can carry losses forward but pays corporate plus dividend tax; not checked here (lead) |

The binding constraint is the edge, not cost, data or infrastructure.

### 6. Strategy evidence checklist (PROTOCOL 4.4) for last-half-hour index-futures momentum

1. Sample: over 60 futures, Dec 1974 to May 2020, equity index futures pooled (#3); Euro Stoxx 50 not separately reported.
2. Out of sample: Rosa (2022) finds predictability disappears out of sample (#5, abstract only).
3. Costs: none in the source; own estimate 2.1 to 3.0 bps per round trip at IBKR (#16).
4. After publication (Gao et al. 2018, earlier working paper): no separate post-publication figure found; the general haircut is 58 % (#6).
5. Independent replication: Baltussen et al. replicate it in-sample on futures; Rosa fails out of sample.
6. Data snooping: two signal variants here, more in the literature (#7, #8); add one rule to the D6 trial register.
7. EU retail access: Eurex micro futures at IBKR Ireland; US ETFs (SPY, QQQ) not available. Futures KID not checked.
8. Sizes: none of the four standard sizes runs it at 1x; 100 000 CZK at 1.49x, 50 000 CZK at 2.98x.
9. Against the benchmark: break-even 4.2 bps per round trip standalone (7 %, 3 years, 100 000 CZK); grid 2.1 to 5.1 bps; overlay break-even 2.1 to 3.0 bps.
10. Return over time (`data/projection.txt`, low confidence): gross a year at 100 000 CZK pessimistic 0 % (edge gone), base 4.3 % (haircut stronger signal), optimistic 10.2 % (in-sample), volatility 5.9 %, max drawdown not reported, 250 round trips, position fraction 1.49. After 10 years 100 000 CZK becomes 30 422 / 61 063 / 125 096 CZK against 193 823 CZK for the benchmark; share of paths above the benchmark 0 % / 0 % / 1 %. At 50 000 CZK (fraction 2.98, gross 0 % / 8.6 % / 20.4 %, volatility 11.8 %) 0 / 8 860 / 83 670 CZK against 96 912 CZK (0 % / 0 % / 30 %). The range comes from #3 with the haircut of #6 and the null of #5; costs from #11 and #13.

### 7. Counter-arguments and limitations

- A peer-reviewed paper (Aleti, Bollerslev, Siggaard, Management Science 2025) reportedly finds
  out-of-sample, net-of-cost intraday predictability on liquid ETFs using factor-zoo signals.
  It could not be opened (search log 8). If it holds on EU-accessible futures after 2023, the
  "edge" row of the threshold table could move; this is the strongest open lead.
- Rosa's abstract also says "a strategy with thresholds delivers higher returns than a strategy
  that is always active": trading only on strong signals would cut costs per year and raise
  the edge per trade. Not tested out of sample here.
- The one-tick spread is an assumption; Eurex micro contracts may quote wider in the last half
  hour (pessimistic case 2 ticks is included).
- Baltussen's pooled figure may understate the edge for the most liquid index (or overstate it).
- The overlay at 50 000 CZK is about 3x exposure for 30 minutes a day; that is leveraged
  speculation inside the project's "no gambling" limit only if the edge were proven.

### 8. Deviations from the pre-registration

- Expected micro-futures costs of 1 to 3 bps: confirmed (2.1 to 3.0 bps) for Eurex; the CME
  contract could not be verified (page blocked) and is far too large anyway.
- Expected paid real-time data: wrong, Eurex L1 is free at IBKR for non-professionals.
- New: the best practitioner rule's unlevered base version trailed buy and hold (#7).
- The prior "possible but unproven at 50 000 to 100 000 CZK" was confirmed, and sharpened: the
  edge, not cost, is what blocks it.

## Self-check

| Claim | Re-opened source | Result | Change made |
|-------|------------------|--------|-------------|
| #3 Table 6 figures 4.21 / 3.95 / 1.07, 6.86, 8.76 | [3] re-downloaded, PDF text | matches the quote archive word for word | none |
| #1 "1,000 out of 360,000", "49.5 (28.1) bps per day" | [1] re-downloaded | matches | page locator corrected to p. 13 before commit |
| #11 Micro ESTX50 EUR 0.25 / EUR 0.40; #13 EUR 1 per point, EUR 0.50 tick | [9], [10] re-fetched | both strings present verbatim | none |

Extra counter-evidence search (search log 19): "intraday momentum Euro Stoxx 50 / DAX last half
hour net of costs". Nothing found that shows the effect on European index futures net of costs
after 2018; the conclusion stands. Confidence caps: #1, #2, #7, #8 are single working papers
(low); #5 abstract and #6 copy are capped at medium; #15 recomputes primary inputs only (high);
#16 and #17 rest on an assumed spread (low).

## Implications for EvilTrade

- **D3** (horizon): the lean "intraday not viable" survives this devil's-advocate run. Suggested
  new wording for the review: "Intraday is impossible at the test sizes (one micro index future
  is about 149 000 CZK of exposure) and not worth it at 50 000 to 100 000 CZK: futures costs of
  about 2 to 3 bps per round trip are low, but the documented edge after publication is lower".
  The reason is no longer the 10 to 40 bps cost at Trading 212.
- **D1** (active part): intraday index-futures momentum is the strongest intraday candidate and
  it does not reach the benchmark in the base case; crypto intraday goes to the 09:00 run.
- **D2/D4**: if any futures strategy survives later runs, Eurex micro contracts at IBKR are the
  only index futures that fit a 100 000 CZK account; free real-time Eurex data.
- **D6**: add "last-half-hour momentum, FSXE, two signal variants" to the trial register.
- **Return over time**: one new row candidate (section 6, point 10).

Questions for the user: None.

## Open questions

- 2026-12-15 | 20261215T0300_DA-Intraday-Algo-Steelman | Strategies | D3, D1 | P2 | Does the out-of-sample, net-of-cost intraday predictability of Aleti, Bollerslev and Siggaard (Management Science 2025, factor-zoo signals on liquid ETFs) hold on EU-accessible instruments (Eurex micro index futures) after 2023, at 2 to 3 bps per round trip? (paper not accessible from the container this run)
- 2026-12-15 | 20261215T0300_DA-Intraday-Algo-Steelman | Backtesting and data | D3, D6 | P2 | Is a thresholded last-half-hour momentum rule (trade only on strong signals, Rosa 2022) profitable out of sample after 2020 on EURO STOXX 50 or DAX futures with Eurex micro costs, and where can a natural person get free or cheap intraday history to test it?
- 2026-12-15 | 20261215T0300_DA-Intraday-Algo-Steelman | Platforms and fees | D4, D3 | P3 | What is the real bid-ask spread and depth of Eurex Micro-EURO STOXX 50 futures in the last half hour (one or two ticks), and does IBKR accept UCITS ETFs as collateral for futures margin (overlay design)?
- 2026-12-15 | 20261215T0300_DA-Intraday-Algo-Steelman | CZ regulation and taxes | D7 | P3 | Would an s.r.o. (loss carry-forward, corporate plus dividend tax) change the break-even of a volatile active strategy compared with s. 10 for a natural person?

## Sources

1. Barber, B. M., Lee, Y.-T., Liu, Y.-J., Odean, T., "The Cross-Section of Speculator Skill: Evidence from Day Trading", working paper, May 2011 (published J. Financial Markets 18, 2014, 1-24), https://faculty.haas.berkeley.edu/odean/papers/day%20traders/Day%20Trading%20Skill%20110523.pdf, accessed 2026-12-15, full text (author's site; working-paper version).
2. Zarattini, C., Aziz, A., Barbon, A., "Beat the Market: An Effective Intraday Momentum Strategy for S&P500 ETF (SPY)", SFI Research Paper 24-97, version 3 Feb 2025, https://alexandria.unisg.ch/server/api/core/bitstreams/a99aba00-f967-49b3-aceb-f544dc386e0b/content, accessed 2026-12-15, full text (University of St. Gallen repository).
3. Baltussen, G., Da, Z., Lammers, S., Martens, M., "Hedging demand and market intraday momentum", J. Financial Economics 142 (2021) 377-403, https://www3.nd.edu/~zda/intramom.pdf, accessed 2026-12-15, full text (co-author's page, publisher layout).
4. Lou, D., Polk, C., Skouras, S., "A tug of war: overnight versus intraday expected returns", J. Financial Economics 134(1), 2019, accepted manuscript, https://researchonline.lse.ac.uk/id/eprint/87481/7/Polk_Tug%20of%20War.pdf, accessed 2026-12-15, full text.
5. McLean, R. D., Pontiff, J., "Does Academic Research Destroy Stock Return Predictability?", J. Finance 71(1), 2016, https://www.gwern.net/doc/economics/2016-mclean.pdf, accessed 2026-12-15, third-party copy (original https://doi.org/10.1111/jofi.12365).
6. Rosa, C., "Understanding intraday momentum strategies", J. Futures Markets 42(12), 2022, 2218-2234, https://econpapers.repec.org/RePEc:wly:jfutmk:v:42:y:2022:i:12:p:2218-2234, accessed 2026-12-15, abstract only.
7. Mesfin, M., "Structural Limits of OHLCV-Based Intraday Momentum Signals in MNQ Futures: A Systematic Falsification Study", arXiv 2605.04004, May 2026, https://arxiv.org/pdf/2605.04004, accessed 2026-12-15, full text.
8. Interactive Brokers Ireland, "Commissions Futures", https://www.interactivebrokers.ie/en/pricing/commissions-futures.php, accessed 2026-12-15, official page.
9. Interactive Brokers Ireland, "Commissions Futures" (Europe), https://www.interactivebrokers.ie/en/pricing/commissions-futures-europe.php, accessed 2026-12-15, official page.
10. Eurex, "Micro-EURO STOXX 50 Index Futures, Contract Specifications", https://www.eurex.com/ex-en/markets/idx/stx/euro-stoxx-50-derivatives/products/Micro-EURO-STOXX-50-Index-Futures-2615510, accessed 2026-12-15, official page.
11. Shen, D., Urquhart, A., Wang, P., "Bitcoin intraday time-series momentum", Financial Review 57(2), 2022, 319-344, accepted version, https://centaur.reading.ac.uk/100181/3/21Sep2021Bitcoin%20Intraday%20Time-Series%20Momentum.R2.pdf, accessed 2026-12-15, full text.
12. STOXX, EURO STOXX 50 historical data, https://www.stoxx.com/document/Indices/Current/HistoricalData/h_3msx5e.txt, accessed 2026-12-15, official page (data file).
13. Česká národní banka, daily FX fixing 14.12.2026 #239, https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt, accessed 2026-12-15, official page.
14. Federal Reserve Bank of St. Louis, FRED series SP500, https://fred.stlouisfed.org/graph/fredgraph.csv?id=SP500, accessed 2026-12-15, official page (context only).
15. Interactive Brokers Ireland, "Market Data Pricing", https://www.interactivebrokers.ie/en/pricing/market-data-pricing.php, accessed 2026-12-15, official page.

Leads not accessed:
- Aleti, S., Bollerslev, T., Siggaard, M., "Intraday Market Return Predictability Culled from the Factor Zoo", Management Science 71(9), 2025, https://doi.org/10.1287/mnsc.2023.01657 (INFORMS JavaScript challenge).
- Rosa (2022) full text, https://onlinelibrary.wiley.com/doi/10.1002/fut.22375 (blocked).
- Paz, S., "Out-of-Sample Evaluation of an Intraday Momentum Strategy for the S&P 500 ETF (SPY)", SSRN 7290621 (SSRN blocked).
- Gao, L., Han, Y., Li, S. Z., Zhou, G., "Market intraday momentum", JFE 129(2), 2018 (no publisher or author copy found; only forum-hosted copies).
- Li, Sakkas, Urquhart, intraday time-series momentum in 16 developed markets (core.ac.uk, Nottingham repository blocked).
- Chague, De-Losso, Giovannetti, "Day trading for a living?", FGV TD 525 (download returned HTML).
- CME Micro E-mini S&P 500 contract specifications (cmegroup.com bot check).
