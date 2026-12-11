# Edge over the market needed per round trip (own calculation from benchmark.py output)

Inputs: `grid_t212_eur.txt` and `grid_t212_czk.txt` (BENCHMARK.md defaults: Trading 212, half
spread 0.05 % placeholder, FX 0.15 % on deposit/withdrawal, tax 15 %, exemptions 100 000 CZK;
`--trade-fx-pct 0.0015` in the CZK file). Scenario: benchmark gross return 7 %, 1 year,
position fraction 1.

The tool's "bps/round trip" column divides the whole break-even gross return (market return
included) by the number of round trips. To compare with an *excess* return per trade reported
in the literature, the market part is removed here:

edge per round trip (bps) = (break-even gross − 7.00 %) / round trips × 10 000

| Account | Round trips | Break-even (EUR acct) | Edge/RT EUR acct | Break-even (CZK acct, API FX) | Edge/RT CZK acct |
|---------|-------------|-----------------------|------------------|-------------------------------|------------------|
| 2 000 | 6 | 7.34 % | 5.7 bps | 8.82 % | 30.3 bps |
| 2 000 | 12 | 7.94 % | 7.8 bps | 11.22 % | 35.2 bps |
| 2 000 | 250 | 32.93 % | 10.4 bps | 107.56 % | 40.2 bps |
| 50 000 | 6 | 8.53 % | 25.5 bps | 9.96 % | 49.3 bps |
| 50 000 | 12 | 9.13 % | 17.8 bps | 12.36 % | 44.7 bps |
| 50 000 | 250 | 32.93 % | 10.4 bps | 107.56 % | 40.2 bps |

At 50 000 CZK and 6 or 12 round trips the yearly gross proceeds exceed 100 000 CZK, so the
strategy's gains are taxed every year (s. 4(1)(t) cliff), which is why the edge needed rises.

Comparison with the literature (sources numbered as in the README):
- LLM news drift, long leg only (the user cannot short in a Trading 212 Invest account):
  8 bps a day before costs [10]; needed: about 10.4 bps (EUR account) or 40 bps (CZK account)
  per round trip at 250 round trips, and the half spread of 0.05 % is a placeholder for liquid
  ETFs, not for the small stocks where the drift is strongest. Not viable.
- Average anomaly, post-publication, before costs: 30 bps a month, long-short [4]. A long-only
  monthly-rebalanced tilt keeps roughly the long side; the projection uses +1.8 points a year
  as the optimistic case (half of 3.6 % a year), see `projection_factor_ml_tilt.txt`.
