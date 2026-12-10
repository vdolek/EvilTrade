# Which trading horizon is viable for a 2 000 to 100 000 CZK account?

- Run: 20261210T1800_Horizon-Viability-Small-Account
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Markets and products
- Questions: Q-001 (touches Q-013, Q-015, Q-031)   Decisions: D3 (also D1, D4)
- Research question: Which trading horizon (intraday, swing, position, passive) is viable for a
  2 000 to 5 000 CZK account and for 50 000 to 100 000 CZK after fees, spreads, FX costs and tax?
- Devil's advocate: no

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer:
  1. Intraday (about 250 or more round trips a year) is not viable at any of the four account
     sizes: even with the cheapest verified broker (Trading 212, zero commission) the
     break-even gross edge per round trip that cost and tax require is above what credible
     net-of-cost evidence shows for retail-accessible intraday strategies, and the average
     intraday trader loses even before costs.
  2. Swing trading (about 50 round trips a year) is cost-feasible only at zero-commission
     brokers or at 50 000 CZK and more; it needs a gross excess return of several percentage
     points a year over the benchmark, which the post-publication evidence does not reliably
     support.
  3. Position trading (12 or fewer round trips a year) is cost-feasible at every size at a
     zero-commission broker; its hurdle is the edge, not the cost.
  4. Passive (buy and hold, or monthly buying) dominates at 2 000 to 5 000 CZK. Fixed yearly
     costs that do not scale with the account (market data, a server, broker minimums) are a
     decisive share of a test account and push it towards low frequency.
  5. At 50 000 to 100 000 CZK, fixed minimum fees stop mattering, but active securities trading
     loses the 100 000 CZK small-sales exemption, so tax adds to the hurdle.
- Why this prior: today's (unreviewed) runs found zero-commission brokers with 0.15 % FX and
  unknown execution spreads, minimum fees of EUR 1.25 or more elsewhere, and base rates that
  show most retail short-term traders lose. The anomaly literature I know of (for example
  Novy-Marx and Velikov 2016) reports that high-turnover anomalies do not survive trading costs.
- What would refute or change it: credible (peer-reviewed or regulator) net-of-cost,
  post-publication evidence of an intraday or swing strategy, accessible to an EU retail client
  with a small account, whose per-round-trip edge exceeds the break-even computed here; or
  verified execution costs at a zero-commission broker so low that the break-even edge at
  250 round trips falls to a few basis points while such edges are documented; or evidence that
  fixed costs (data, infrastructure) are negligible for an API bot.
- Search plan:
  - Primary cost inputs: re-open the broker price lists used by the 09:00 run (Trading 212,
    IBKR commissions, IBKR market data fees) and a cloud server price list; compute the cost
    drag and break-even per horizon with `tools/benchmark.py` (`--grid`, 12, 50, 250 and
    1 000 round trips) and the fixed yearly costs as a share of each account.
  - Gross edges per horizon (cite only): trading costs and anomalies (Novy-Marx and Velikov;
    Chen and Velikov; Frazzini, Israel and Moskowitz), intraday momentum (Gao, Han, Li and Zhou;
    Baltussen, Da, Lammers and Martens), day-trader returns before costs (Barber, Lee, Liu and
    Odean), time-series momentum (Moskowitz, Ooi and Pedersen; Hurst, Ooi and Pedersen).
  - Opposite answer: search for evidence that intraday or day trading is profitable after costs
    for retail ("opening range breakout profitable after costs", "intraday momentum net of
    transaction costs", "day trading profitable retail evidence"), and for evidence that
    institutional trading costs are much lower than academic estimates.
  - Key terms: trading costs anomalies turnover, break-even transaction costs, intraday momentum,
    holding period retail investor performance, market data fees, retail execution quality.
