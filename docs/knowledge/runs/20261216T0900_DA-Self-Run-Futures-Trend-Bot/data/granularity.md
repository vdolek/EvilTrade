# Contract granularity at 1x (own, low)

Inputs: Micro-DAX EUR 1 per point [12]; DAX about 25 188 (reviewed run 20261215T1200, low);
Euro-Bund EUR 100 000 nominal [13], price assumed near par (notional at least about EUR 100 000);
EUR = 24.490 CZK (CNB 15.12.2026, unreviewed run 20261216T0300); Micro-EURO STOXX 50 147 143 CZK and
Micro E-mini S&P 500 about 0.79 million CZK (unreviewed run 20261216T0300).

| Contract | Approx. notional (CZK) | Fits 1x at 250k? | 500k? | 1M? |
|----------|------------------------|------------------|-------|-----|
| Micro-EURO STOXX 50 (FSXE) | 147 000 | 1 | 3 | 6 |
| Micro-DAX (FDXS) | 25 188 x 24.49 = 617 000 | 0 | 0 | 1 |
| Micro E-mini S&P 500 (MES) | 790 000 | 0 | 0 | 1 |
| Euro-Bund (FGBL) | >= 2 449 000 | 0 | 0 | 0 |

A diversified trend book of N markets at 1x needs each position near equity / N: at 500 000 CZK
and N = 10 that is 50 000 CZK per market, below the smallest contract listed. The bot can hold
about 3 contracts in total at 500 000 CZK, so "diversified across asset classes" is not
reachable; bonds are out of reach at every size the user allows.
