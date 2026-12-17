# Quote archive, run 20261217T0600_DA-Leverage-Cannot-Beat-BH

All accessed 2026-12-17. Short excerpts for verification (fair quotation); own figures point to the output files.

## [1] Own calculation
- `leverage_equal_risk.py`, outputs `out_spread0.003_cashpen0.txt` (base), `out_spread0_cashpen0.txt`,
  `out_spread0.006_cashpen0.txt`, `out_spread0.003_cashpen0.02.txt`; `grid.txt`, `projection.txt` (tools/benchmark.py).
- Base rows used in Key findings #4, #6, #7, #8, #9 (from `out_spread0.003_cashpen0.txt`):
  - `L1    hold-out ... edge  +0.35 pp t=+0.31`; `L1    2022+ ... edge  -6.68 pp`; `L1    in-sample ... edge  +0.04 pp`
  - `L2    in-sample ... edge  -0.88 pp`; `L2    hold-out ... edge  -3.39 pp`; `L2    2022+ ... edge -18.33 pp`
  - `L3    in-sample ... edge  +9.96 pp`; `L3    hold-out ... edge  -4.78 pp`
  - `L4    in-sample ... edge  +3.91 pp`; `L4    hold-out ... edge  +0.91 pp t=+1.00`
  - `L4b   in-sample ... edge  +7.93 pp t=+5.12`; `L4b   hold-out ... CAGR  12.64 vol 14.93 SR  0.78 MDD  -24.7 | BH CAGR  11.12 vol 14.65 SR  0.70 MDD  -25.5 ... edge  +1.36 pp t=+0.73`; `L4b   2016+ ... edge  +0.02 pp`
  - `L4b   hold-out ... 5y stop hit  13.8% (BH  66.7%) | with stop+R2c CAGR  11.55 MDD  -25.9 stops 1`
  - `L4b  full      active SR +0.68/yr  PSR(>0) 1.00  DSR 0.34`; `L4b  hold-out  active SR +0.18/yr  PSR(>0) 0.77  DSR 0.01`
- Sensitivity rows (#7): `L4b   hold-out ... edge  +0.70 pp` (spread 0.60 %); `edge  -0.85 pp` (cash penalty 2 %); `edge  +2.02 pp` (spread 0).

## [2] Kenneth R. French Data Library, F-F Research Data Factors (monthly)
- URL: https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_Research_Data_Factors_CSV.zip
- File header: "This file was created using the 202610 CRSP database." Columns `Mkt-RF, SMB, HML, RF`, first row `192607,   2.89,  -2.42,  -2.75,   0.22`.

## [3] Kenneth R. French Data Library, Developed 3 Factors (monthly)
- URL: https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/Developed_3_Factors_CSV.zip; monthly from 1990-07.

## [4] FRED, GS10 (Market Yield on U.S. Treasury Securities at 10-Year Constant Maturity, monthly)
- URL: https://fred.stlouisfed.org/graph/fredgraph.csv?id=GS10
- First rows `1953-04-01,2.83`, `1953-05-01,3.05`; last `2026-11-01,4.97`.

## [5] AQR, Time Series Momentum: Factors, Monthly
- URL: https://www.aqr.com/-/media/AQR/Documents/Insights/Data-Sets/Time-Series-Momentum-Factors-Monthly.xlsx
- "This file contains the excess returns of the long/short Time Series Momentum (TSMOM) factors." "The TSMOM factor here is a 12-month time series momentum strategy with a 1-month holding period." First row 1985-01-31.

## [6] Asness, Frazzini, Pedersen (2012), "Leverage Aversion and Risk Parity", FAJ 68(1)
- URL: https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/Leverage-Aversion-and-Risk-Parity.pdf (authors' firm copy of the published article, journal header "Financial Analysts Journal Volume 68, Number 1")
- Table 2, Panel A (U.S. stocks and bonds, 1926–2010): `Value-weighted portfolio 3.84* 2.30 15.08 0.25`; `RP 7.99* 4.78 5.50* 4.30 15.08 0.53`; `RP minus value-weighted 4.15* 2.95 5.50* 4.30 12.69 0.33`.
- Table 2 notes: "these weights are multiplied by a constant to match the ex post realized volatility of the value-weighted benchmark."
- Table B1, Panel A: `LIBOR 62.3 1.81 1.29 2.95* 2.31 12.70 0.14` (spread over T-bills in bps, excess return, t-stat ...).
- Appendix B text: "Note that leverage can be achieved by using futures contracts at an implicit cost that is lower than LIBOR."
- p. 57: "an investor with an average volatility of 10 percent invested in the value-weighted market portfolio underperformed the RP portfolio by 2.7 percent a year."

## [7] Anderson, Bianchi, Goldberg (2012), "Will My Risk Parity Strategy Outperform?", FAJ 68(6) 75-93
- URL: https://econpapers.repec.org/RePEc:taf:ufajxx:v:68:y:2012:i:6:p:75-93 (abstract)
- "transaction costs can reverse ranking, especially if leverage is used"; "after accounting for market frictions, a risk parity strategy levered to match market volatility underperforms the market on the basis of both return and risk-adjusted return."

## [8] Hurst, Ooi, Pedersen (2017), "A Century of Evidence on Trend-Following Investing", JPM Fall 2017
- URL: https://www.aqr.com/-/media/AQR/Documents/Insights/Journal-Article/AQR-JPM-Fall-2017.pdf
- "Exhibit 7 shows the simulated effect of allocating 20% of the capital from a 60/40 portfolio to the time-series momentum strategy. We see that such an allocation reduced the maximum portfolio drawdown, lowered portfolio volatility, and increased portfolio returns."
- Exhibit 7 notes: "80% invested in the 60/40 portfolio (gross of fees and transaction costs) and 20% invested in the time-series momentum strategy (net of fees and transaction costs)."

## [9] Novy-Marx, Velikov (2022), "Betting against betting against beta", JFE 143(1) 80-106
- URL: https://econpapers.repec.org/RePEc:eee:jfinec:v:143:y:2022:i:1:p:80-106 (abstract)
- "For each dollar invested in BAB, the strategy commits on average $1.05 to stocks in the bottom 1% of total market capitalization."

## [10] Interactive Brokers Ireland, interest rates page
- URL: https://www.interactivebrokers.ie/en/accounts/fees/pricing-interest-rates.php (rendered text, 2026-12-17)
- "Clients with a NAV of more than USD 100,000 (or an equivalent value in other currencies) earn an annual rate of 3.64% on their USD cash balances above USD 10,000."
- EUR comparison: "NAV = €80,000 / Cash = €20,000 0.843%"; "NAV = €20,000 / Cash = €5,000 0.000%"; "Rates as of December 11, 2026."
- Table: "USD 0 ≤ 10,000 0%  > 10,000 3.640% (BM - 0.5%)".
