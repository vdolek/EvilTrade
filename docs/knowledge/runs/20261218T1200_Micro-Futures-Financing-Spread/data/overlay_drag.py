"""Own estimate: yearly drag of the equity-futures financing spread on equity-plus-trend designs.

drag (points a year) = net long equity-futures notional (x account) * spread.
Only equity-index futures carry the equity financing spread; bond, FX and commodity futures
have their own carry and are not included. A short equity future receives the spread.
Assumptions (own, low confidence):
- overlay: 5 markets (US and European equity, US and German 10y bonds, EUR/USD) at 2x gross
  notional, 0.4x each -> 0.8x gross equity notional; trend long 70 % / short 30 % of the time
  (assumption, typical of equity trend signals in a rising market) -> net long 0.32x.
- split account at 500 000 CZK with a 10 % buffer (run 20261218T0300 #13, unreviewed): ETF 51 %,
  so 0.49x of the base equity exposure must come from index futures.
- run 20261217T0600 model: spread charged on all 2x of trend notional.
"""
spreads = {  # bps a year over the overnight rate
    'EU front 2017-2023 mean (Eurex TESX, own)': 9.5,
    'EU front 2024-2026 mean (Eurex TESX, own)': 65.4,
    'EU quarterly roll 2024-2026 mean (Eurex TESX, own)': 83.4,
    'US front Dec 2026 (ES/MES, own, base)': 38.0,
    'US 2021-2023 average (D.E. Shaw)': 30.0,
    'US Dec 2024 peak (D.E. Shaw)': 140.0,
}
designs = {
    'A split account 500k (0.49x base futures + 0.32x trend net long)': 0.49 + 0.32,
    'B full ETF base, trend overlay only (0.32x net long)': 0.32,
    'C run 0600 model (spread on 2x trend notional)': 2.0,
    'D held index future 1x instead of the ETF': 1.0,
}
print('drag in points a year')
print('%-58s' % 'spread scenario' + ''.join('%9s' % k[0] for k in designs))
for s, bps in spreads.items():
    print('%-52s %4.0f ' % (s, bps) + ''.join('%9.2f' % (x * bps / 100) for x in designs.values()))
print()
for k, x in designs.items():
    print(k, '-> exposure', x)
print('\nRun 20261217T0600 L4b hold-out edge vs spread (its rows): 0 -> +2.02, 0.30 -> +1.36, 0.60 -> +0.70;')
slope = (0.70 - 2.02) / 0.60
print('slope %.2f points per 1 %% spread; zero crossing at %.2f %% spread' % (slope, -2.02 / slope))
