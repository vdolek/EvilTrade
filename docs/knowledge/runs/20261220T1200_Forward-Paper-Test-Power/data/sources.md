# Quote archive (run 20261220T1200_Forward-Paper-Test-Power)

Short exact excerpts behind the Key findings rows. All accessed 2026-12-20. PDF text extracted
with `pdftotext -layout`; line breaks normalised.

## [1] Bailey and López de Prado, "The Sharpe Ratio Efficient Frontier" (Journal of Risk), author's version
URL: https://www.davidhbailey.com/dhbpapers/sharpe-frontier.pdf (sha256 7a756315dc645e343f9b619a727adbd10fde7347af14ae7000bdf3c99397b0e5)
- Section 4 "Track record length": "“How long should a track record be in order to have statistical confidence that its Sharpe ratio is above a given threshold?”"
- Section 4, after eq. (13): "a longer track record will be required the smaller ̂ is, or the more negatively skewed returns are, or the greater the fat tails, or the greater our required level of confidence."
- Appendix code (eq. 13 as implemented): "self.minTRL=1+(1-stats[2]*sr+(stats[3]-1)/4.*sr**2)* (norm.ppf(self.prob)/(sr-self.sr_ref))**2"
- Section 5: "a 2.73 years track record is required for an annualized Sharpe of 2 to be considered greater than 1 at a 95% confidence level."

## [2] Harvey and Liu, "Evaluating Trading Strategies", Journal of Portfolio Management 40(5), 2014, author's site
URL: https://people.duke.edu/~charvey/Research/Published_Papers/P116_Evaluating_trading_strategies.pdf
- p. 108 (eq.): "T-statistic = Sharpe Ratio × √Number of years" (square-root sign lost in the text extraction; the endnote gives the monthly form "(μ/σ ) × 12 × Number of years", again with the roots lost).
- p. 114, "In-sample and out-of-sample": "often the OOS period is not really out-of-sample because the researcher knows what has happened in that period."
- p. 114: "with few observations in the OOS period, some true strategies from the IS period may not pass the test in the OOS period and be mistakenly discarded."
- p. 114: "The problem is that with only 60 monthly observations in the OOS period, a true strategy will have a good chance to fail the OOS test."

## [3] Wiecki, Campbell, Lent, Stauth, "All that glitters is not gold: Comparing backtest and out-of-sample performance on a large cohort of trading algorithms", Quantopian Inc., 2016 (SSRN 2745220)
Third-party copy: https://c.mql5.com/forextsd/forum/208/All%20that%20Glitters%20Is%20Not%20Gold%20-%20Comparing%20Backtest%20and%20Out-of-Sample%20Performance%20on%20a%20Large%20Cohort%20o.pdf (original https://ssrn.com/abstract=2745220 returned 403). Copy shows title, authors and affiliation.
- Abstract: "Using a unique dataset of 888 algorithmic trading strategies developed and backtested on the Quantopian platform with at least 6 months of out-of-sample performance"
- Abstract: "commonly reported backtest evaluation metrics like the Sharpe ratio offer little value in predicting out of sample performance (R² < 0.025)."
- Results: "risk metrics that aim to quantify volatility alone like annual volatility (Pearson R² = 0.67; p < 0.0001), and maximum drawdown (Pearson R² = 0.34; p < 0.0001) had statistically significant correlations between their IS and OOS period."
- Discussion: "our OOS period from June 2015 to February 2016 showed a flat-to-bear market with medium-to-high volatility."

## [4] Asness, Moskowitz, Pedersen, "Value and Momentum Everywhere", Journal of Finance 68(3), 2013, published version on the author's page
URL: https://pages.stern.nyu.edu/~lpederse/papers/ValMomEverywhere.pdf
- p. 945: "Mo-mentum premia are also positive in every market, especially in Europe, but are statistically insignificant in Japan."
- p. 945: "previous research attempting to explain why momentum does not work very well in Japan (see Chui, Titman, and Wei (2010) ..."

## [5] Kenneth R. French Data Library, regional 25 portfolios formed on size and prior (12-2) return; Developed momentum description
URLs: https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/{North_America,Japan,Asia_Pacific_ex_Japan}_25_Portfolios_ME_Prior_12_2_CSV.zip; https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/Data_Library/f-f_developed_mom.html (checksums in inputs.sha256)
- CSV header (Japan file): "This file was created using the 202610 Bloomberg database. It contains value- and equal-weighted returns for the intersections of 5 ME portfolios and 5 prior return portfolios in Japan." ... "The portfolios are constructed monthly. ME is market cap at the end of the previous month. Prior return is from -12 to - 2."
- Description page: "Monthly Returns: December 1990 – October, 2026" ... "All returns are in U.S. dollars, include dividends and capital gains, and are not continuously compounded."
- First data row of the regional files: 199011.

## [6] Geczy and Samonov, "Two Centuries of Price-Return Momentum", Financial Analysts Journal 72(5), 2016, CFA Institute page (abstract only)
URL: https://rpc.cfainstitute.org/research/financial-analysts-journal/2016/two-centuries-of-price-return-momentum
- Abstract: "Having created a monthly dataset of US security prices between 1801 and 1926, we conduct out-of-sample tests of price-return momentum strategies that have been implemented in the post-1925 datasets."

## [7] Global Factor Data (Jensen, Kelly, Pedersen), official site
URL: https://jkpfactors.com/
- "This paper constructs 153 characteristics/factors clustered into 13 themes ... in 93 countries."
- News Apr 2026: "All data on jkpfactors.com has been updated through December 2025."
- Footer: "Data is licensed under CC BY-NC 4.0 ."

## [8] Interactive Brokers, official site (free trial / platform menu)
URL: https://www.interactivebrokers.com/en/trading/free-trial.php
- Menu entry: "Paper Trading Try IBKR risk-free with simulated funds."

## [9] Own: X1 cross-region test (data/x1_cross_region.py, x1_cross_region.txt)
- "POOLED (equal weight) vs Developed gross +1.27 pp/yr t=+0.69 TE=10.99 | net -0.43 t=-0.23" (Full 199011..202610)
- "POOLED (equal weight) vs Developed gross +0.01 pp/yr t=+0.01 TE= 8.92 | net -1.69 t=-0.78" (2010-01 onward)
- "Verdict inputs: pooled net full -0.43 t=-0.23; pooled net 2010+ -1.69; regions net positive 2010+: 1/3" / "VERDICT: failure"

## [10] Own: power calculations (data/power.py, power.txt)
- "2 2 0.618 0.089 6.65" (TE 9.4: δ 2 pp, 2 years: P(excess>0) 0.618, P(t>1.645) 0.089, SE 6.65 pp)
- "TE 9.4 delta 3: 60.7 years"; "TE 9.4 delta 1: 546.3 years"
- "active SR 0.3/yr -> MinTRL 363 months = 30.3 years"; "active SR 0.1/yr -> MinTRL 3249 months = 270.8 years"
- "true delta 3.73 pp, +24 m: P(DSR>=0.95) 0.000; median DSR 0.496; 90th pct 0.656" (M1)
- "M1 posterior after history: T=2 observed active SR +1.0 -> posterior +0.150 (weight on forward 0.045)"
- "TE 9.4: expected months to accept H1 if true ~ 1165; to accept H0 if true ~ 1165"
