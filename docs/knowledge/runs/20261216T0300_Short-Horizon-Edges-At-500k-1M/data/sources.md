# Quote archive, run 20261216T0300_Short-Horizon-Edges-At-500k-1M

All accessed 2026-12-16 (Prague). Excerpts copied from the raw PDF text (`pdftotext -layout`) or
raw HTML text, not from a tool summary. Source numbers match the README.

## [1] Boyarchenko, Larsen, Whelan, "The Overnight Drift", FRBNY Staff Report 917 (rev. Aug 2022)
URL: https://www.newyorkfed.org/medialibrary/media/research/staff_reports/sr917.pdf
- (KF 1) p. 3: "the largest positive returns are between 2:00 and 3:00 - the opening of European markets in U.S. Eastern Time terms (ET) - averaging 3.7% on an annualized basis (1.48 basis points per day)."
- (KF 1) p. 4: "Pre-transaction costs, a trading strategy that goes long the S&P 500 futures between 2:00 and 3:00 earns a Sharpe ratio of 1.1 and accounting for bid-ask spreads this reduces to −0.5. Extending the trading interval to the sub-period between 1:30 – 3:30 increases the pre-transaction cost Sharpe ratio to 1.3 but with an associated post-transaction Sharpe ratio equal to 0.3."
- (KF 2) Table IX (b) "With Transaction Costs", sample 2004.1–2020.12, Mean (annualized %): "CT C 8.95  CT O 0.38  OT C −0.05  OD −0.59  OD+ 1.91  RSVt−1close<0 4.04"; Sharpe "0.42 −0.04 −0.06 −0.54 0.26 1.10".
- (KF 2) p. 29: "the BtD strategy earns large positive returns, generating a portfolio value of $1.9 and while it does not beat a passive position in the market, it has a significantly higher Sharpe ratio".

## [2] Baltussen, Da, Lammers, Martens, "Hedging demand and market intraday momentum", JFE 142 (2021) 377-403
URL: https://www3.nd.edu/~zda/intramom.pdf
- (KF 3) Table 6, Panel A equity index futures, "Samples range from December 1974 to May 2020": "η (rROD) 6.86 3.96 1.73 0.55"; "Always Long 0.44 4.20 0.11 0.53"; "Buy & Hold 8.76 17.29 0.51 0.54". Panel B government bond futures η (rROD) "2.16"; Panel C commodity futures η (rROD) "4.34"; Panel D currency futures η (rROD) "0.85".
- (KF 3) p. 386: "Note that we do not consider transaction costs."

## [3] Li, Sakkas, Urquhart, "Intraday time series momentum: global evidence and links to market characteristics", J. Financial Markets 57 (2022) 100619, accepted version
URL: https://centaur.reading.ac.uk/95566/1/Accepted-Version.pdf
- (KF 4) Table 5: "Germany ITSM 4.105 5.591 ... 0.734"; "BH 7.253 24.763 ... 0.293"; "France ITSM 5.149 5.920 ... 0.870"; "BH 4.836 25.805 ... 0.187". Sample "04 October 2005 to 29 December 2017".
- (KF 4) Table 4 (out-of-sample, initial estimation 2005-2010), R2OOS: "Germany ... -0.64", "US ... -3.10", "France ... -0.35".
- (KF 4) Data p. 6: "we convert index prices based on the contemporaneous 1-minute exchange rate" (cash index prices; no transaction costs are modelled in the text).

## [4] Aleti, Bollerslev, Siggaard, "Intraday Market Return Predictability Culled from the Factor Zoo", Management Science 71(9) 2025 — abstract only
URL: https://econpapers.repec.org/RePEc:inm:ormnsc:v:71:y:2025:i:9:p:7731-7751
- (KF 5) "Using the predictions from the model estimated for the aggregate market portfolio in the formulation of simple intraday trading strategies for a set of highly liquid ETFs results in sizeable out-of-sample Sharpe ratios and alphas after accounting for transaction costs. ... most of the superior performance may be traced to periods of high economic uncertainty and a few key factors related to tail risk and liquidity".

## [5] Rosa, "Understanding intraday momentum strategies", J. Futures Markets 42(12) 2022 — abstract only
URL: https://econpapers.repec.org/RePEc:wly:jfutmk:v:42:y:2022:i:12:p:2218-2234
- (KF 6) "The predictability disappears in the out‐of‐sample period. ... A strategy with thresholds delivers higher returns than a strategy that is always active."

## [6] Kurov, Wolfe, Gilbert, "The disappearing pre-FOMC announcement drift", Finance Research Letters 40 (2021) — abstract only
URL: https://ideas.repec.org/a/eee/finlet/v40y2021ics1544612320315956.html
- (KF 7) "We extend the sample to December 2019. We find that after first appearing before FOMC announcements accompanied by the Fed Chair press conferences, the pre-FOMC drift essentially disappeared after 2015".

## [7] Waldow, Schnaubelt, Krauss, Fischer, "Machine Learning in Futures Markets", JRFM 14(3) 2021 — abstract only
URL: https://ideas.repec.org/a/gam/jjrfmx/v14y2021i3p119-d516207.html
- (KF 8) "compile a data set comprised of 60 futures covering nearly 10 trading years ... we enter long/short positions for the top/flop- k futures for a duration of h days ... we find the machine learning models to yield statistically significant out-of-sample break-even transaction costs of 6.3 bp".

## [8] Lim, Zohren, Roberts, "Enhancing Time Series Momentum Strategies Using Deep Neural Networks", arXiv 1904.04912v3 (27 Sep 2020)
URL: https://arxiv.org/pdf/1904.04912
- (KF 9) Abstract: "Backtesting on a portfolio of 88 continuous futures contracts, we demonstrate that the Sharpe-optimised LSTM improved traditional methods by more than two times in the absence of transactions costs, and continue outperforming when considering transaction costs up to 2-3 basis points."
- (KF 9) Section V.C: "Aggregating the out-of-sample predictions from 1995 to 2015"; "overall strategy returns to match the 15% volatility target".

## [9] Chague, De-Losso, Giovannetti, "Day trading for a living?", FGV EESP TD 525 (Feb 2020) — abstract only
URL: https://econpapers.repec.org/RePEc:fgv:eesptd:525
- (KF 10) "We observe all individuals who began to day trade between 2013 and 2015 in the Brazilian equity futures market ... and who persisted for at least 300 days: 97% of them lost money, only 0.4% earned more than a bank teller (US$54 per day)".

## [14] Kuo, Lin, "Overconfident individual day traders: Evidence from the Taiwan futures market", J. Banking & Finance 37(9) 2013 — abstract only
URL: https://econpapers.repec.org/RePEc:eee:jbfina:v:37:y:2013:i:9:p:3548-3561
- (KF 10) "the 3470 individual day traders in the sample incur on average a significant loss of 61,500 (26,700) New Taiwan dollars after (before) transaction costs over October 2007–September 2008."

## [10] Interactive Brokers Ireland, "Commissions Futures" (Europe tab)
URL: https://www.interactivebrokers.ie/en/pricing/commissions-futures-europe.php
- (KF 11) "Micro DAX and Micro ESTX50 Futures Monthly Volume (Contracts) Tiered Fixed ≤ 1,000 EUR 0.25 /contract EUR 0.40 /contract 1,001 - 10,000 EUR 0.17 /contract 10,001 - 20,000 EUR 0.11 /contract > 20,000 EUR 0.07 /contract"
- (KF 11) US: "E-micro Futures ... (MES, MNQ, ...) ≤ 1,000 USD 0.25 /contract USD 0.25 /contract 1,001 - 10,000 USD 0.20 /contract"

## [11] Eurex, Micro-EURO STOXX 50 Index Futures, contract specifications
URL: https://www.eurex.com/ex-en/markets/idx/stx/euro-stoxx-50-derivatives/products/Micro-EURO-STOXX-50-Index-Futures-2615510
- (KF 12) "Micro-EURO STOXX 50® Index Futures EUR 1 0.5 EUR 0.50"

## [12] Česká národní banka, denní kurz 15.12.2026 #240
URL: https://www.cnb.cz/cs/financni-trhy/devizovy-trh/kurzy-devizoveho-trhu/kurzy-devizoveho-trhu/denni_kurz.txt
- (KF 12) "EMU|euro|1|EUR|24,490"; "USA|dolar|1|USD|22,815"

## [13] STOXX, EURO STOXX 50 historical data (h_3msx5e.txt)
URL: https://www.stoxx.com/document/Indices/Current/HistoricalData/h_3msx5e.txt
- (KF 12) "15.12.2026;SX5E;6008.30;"
