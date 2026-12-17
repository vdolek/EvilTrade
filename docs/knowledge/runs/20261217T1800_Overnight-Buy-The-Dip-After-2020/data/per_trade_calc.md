# Per-trade economics of the "buy the dip" (BtD) rule (own calculation, low)

Inputs (exact figures):
- BLW staff report 917, Table IX, 2004.1 to 2020.12: BtD mean without costs 6.07 % a year
  (mid quotes), with bid-ask costs 4.04 % a year; holds on "~50% of trading days" (p. 28).
- Trading days a year: 252 (assumption) -> about 126 round trips a year.
- MES: IBKR Ireland commission USD 0.25 per contract (<= 1 000 a month, page re-opened in this
  run), CME exchange fee USD 0.35 and regulatory fee USD 0.01 (run 20261217T1500, unreviewed),
  i.e. USD 0.61 a side; tick 0.25 point x USD 5 = USD 1.25. Notional about USD 38 000 (implied
  by the 0.65 bps per round trip of run 20261217T1500 at the August 2026 index level,
  unreviewed; index about 7 600).

Calculation:
- Gross edge per trade (mid): 6.07 % / 126 = 4.8 bps.
- Spread cost implied by BLW: (6.07 - 4.04) % / 126 = 1.6 bps per round trip (about one tick on
  ES; on MES one tick is the same 0.25 point, i.e. the same bps).
- Net of spread per trade: 4.04 % / 126 = 3.2 bps.
- IBKR + CME commissions for MES: 2 x 0.61 / 38 000 = 0.32 bps per round trip.
- In-sample net of spread and commissions: about 2.9 bps per trade, about 3.6 % a year at 1x
  (4.04 % - 126 x 0.32 bps = 4.04 - 0.40 = 3.64 %).
- benchmark.py parameters for MES: --fee-pct 0.0000161 (0.61/38 000 a side),
  --half-spread-pct 0.0000164 (0.625/38 000), --fee-fixed 0, --small-sales-exemption 0,
  --active-small-sales-exemption 0 (futures, yearly tax), other values default (BENCHMARK.md).
- Break-even (benchmark 7 %, 3 years, 126 round trips): 8.87 % gross a year = 7.0 bps per round
  trip (grid_mes_btd.txt). The in-sample gross 4.8 bps per trade is below that before any
  post-publication decay, even before adding cash yield.

Return-over-time scenarios (gross a year, before costs and tax; volatility 3 % = BLW Sdev 2.92
to 2.95 %; cash of the account assumed in an EUR overnight-rate ETF at about 2.4 % (run
20261217T1200, unreviewed), added to every scenario):
- pessimistic 2.4 %: BtD earns 0 after 2020 (Liberty Street 2026: 2:00-3:00 window "close to
  zero" in 2021-2025; order-imbalance link "broken down").
- base 3.9 %: BtD keeps a quarter of its in-sample gross (1.5 %), an assumption between the
  post-2020 flat result and the average 58 % post-publication decay of anomalies (McLean and
  Pontiff, not re-opened in this run).
- optimistic 8.47 %: full in-sample gross 6.07 % (no decay) + 2.4 %.
Output: project_mes_btd.txt.
