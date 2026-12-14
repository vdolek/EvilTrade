# Devil's advocate: the strongest case for intraday algorithmic trading, and what would have to change

- Run: 20261214T1630_DA-Intraday-Algo-Steelman
- Status: in progress
- Model: claude-opus-5-5
- Pillar: Strategies (also Platforms and fees, Markets and products, Infrastructure)
- Questions: Q-013, Q-009, Q-001   Decisions: D1, D3, D5
- Research question: Is the profitability of the few persistently successful day traders skill rather than noise, and can a well-designed intraday algorithm realistically beat the buy-and-hold ETF benchmark after retail costs and Czech tax? If not for this user today, what would have to change (account size, broker and fees, market access, infrastructure and latency, data, time, legal form), with thresholds?
- Devil's advocate: yes (target: INDEX conclusion "Horizon: intraday is not viable at any of the four sizes", run 20261210T1800, and the D1 default that a retail bot underperforms the ETF)
- Ad-hoc run: requested by the user in the project thread on 2026-12-14 (not a scheduled slot; the folder uses the actual Prague start time 16:30).

## Pre-registration
Written before the research, in the start commit, and not edited later.

- Hypothesis / expected answer: Skill among day traders is real but rare (top ~1 % persistence, not
  pure noise). The documented intraday effects (market intraday momentum, opening-range
  breakouts, overnight/intraday return split, crypto intraday patterns) are small per trade
  (about 1 to 10 bps) and partly decayed after publication. At retail cost levels for this
  user (10 to 40 bps per round trip on Trading 212-style ETF trading, 0.4 to 0.8 % per side in
  retail crypto) none survives. The only realistic access with costs below ~1 bp per round trip
  is exchange-traded futures (micro index futures) at a futures broker, which needs a much
  larger account (order of several hundred thousand CZK per contract unlevered), real-time data,
  and is taxed without exemptions. Expected verdict: the target conclusion survives for the
  user's sizes; intraday becomes "not impossible but unproven" only above roughly 0.5 to 1 M CZK
  with futures access, sub-bp costs, and a multi-year live record.
- Why this prior: runs 20261210T0300 and 20261210T1800 (base rates, cost per round trip,
  intraday momentum before costs ~1.7 bps per day); general knowledge of HFT economics.
- What would refute or change it: a peer-reviewed or regulator source showing a retail-accessible
  intraday strategy with positive net returns out of sample and after publication at retail
  costs; evidence that persistent day-trader profits come from strategies a small automated
  account could copy (not latency or liquidity provision); evidence that intraday momentum
  survives realistic futures costs post-2018 with Sharpe high enough to be verified within 1 to
  3 years; a cheap EU-retail route to sub-bp costs at 50 000 to 100 000 CZK.
- Search plan: peer-reviewed and working papers (Barber, Lee, Liu, Odean on cross-section of
  day-trader skill; Gao, Han, Li, Zhou market intraday momentum; Zarattini, Aziz, Barbon SPY
  intraday momentum and opening-range breakout with costs; Lou, Polk, Skouras overnight vs
  intraday returns; Baron, Brogaard, Hagströmer, Kirilenko on HFT returns and latency; crypto
  intraday momentum/reversal studies; post-publication decay of intraday momentum). Primary
  sources: CME micro E-mini and Eurex micro-DAX contract specs, IBKR futures commissions and
  margins, Czech Income Tax Act (s. 10, corporate rate s. 21, dividend withholding s. 36).
  Opposite-answer searches: "intraday momentum out-of-sample after costs profitable",
  "day trader skill persistence profitable", "retail algorithmic trading profitable evidence".
