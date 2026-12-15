# Devil's advocate: can a well-designed intraday algorithm beat buy and hold for this user?

- Run: 20261215T0300_DA-Intraday-Algo-Steelman
- Status: in progress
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
