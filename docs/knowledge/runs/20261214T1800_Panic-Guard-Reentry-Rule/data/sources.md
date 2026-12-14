# Quote archive, run 20261214T1800_Panic-Guard-Reentry-Rule

Short exact excerpts behind the Key findings rows. All accessed 2026-12-14.

## [1] Own simulation (Key findings #1 to #4)
`data/panic_guard.py`, output `data/panic_guard.txt` (Kenneth French Data Library inputs, see [3]).
Rows quoted from `panic_guard.txt` (cost = strategy minus buy and hold, points a year over 120 months after the sale):
- T 35 %, 77 episodes in 22 samples: `fix6 +0.12 ... sma -0.86 ... peak -4.77 ... never -7.56` (median column)
- T 25 %: `fix3 -0.28`, `fix6 -0.18`, `sma -0.61`, `peak -3.28`, `never -6.89`; T 45 %: `fix3 +0.47`, `fix6 -0.22`, `sma -1.35`, `peak -6.87`, `never -8.54`
- clustered by sale year, T 35 %: `fix3 -0.11; fix6 -0.82; fix12 -1.74; fix24 -3.58; fix36 -3.11; sma -1.03; sma|12 -1.03; peak -4.47; never -7.67`
- share of episodes costing more than 1 point a year (`share<-1pt`), T 35 %: fix6 36 %, sma 47 %, peak 94 %, never 91 %
- `sma rule: months out median 7, p90 11, max 26` (T 35 %)

## [2] Czech Income Tax Act No. 586/1992 Sb., s. 4(1)(t) and (u)
URL: https://www.zakonyprolidi.cz/cs/1992-586 , consolidated version "Aktuální znění 01.08.2026 - 31.12.2026 (verze 157)".
- (t): "příjmy z úplatného převodu cenných papírů, pokud jejich úhrn u poplatníka nepřesáhne ve zdaňovacím období částku 100000 Kč"
- (u): "příjem z úplatného převodu cenného papíru, přesáhne-li doba mezi nabytím a úplatným převodem tohoto cenného papíru při jeho úplatném převodu dobu 3 let"

## [3] Kenneth French Data Library (data source)
URL: https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html (files F-F_Research_Data_Factors_CSV.zip, Developed_3_Factors_CSV.zip, F-F_International_Countries.zip, downloaded via the fetch script of run 20261214T0900). Sample ranges as printed by `panic_guard.txt`: `US 192607-202610, DEV 199007-202610, ... Japan 197501-202512 ...`.

## [4] Kaminski and Lo, "When do stop-loss rules stop losses?", J. Financial Markets 18 (2014) 234-254
URL: https://dspace.mit.edu/handle/1721.1/114876 (MIT Open Access Articles, "Version: Original manuscript").
- Introduction, p. 3: "If the portfolio follows a random walk (i.e., independently and identically distributed returns) the stopping premium is always negative."
- p. 3-4: "if portfolio returns are characterized by “momentum” or positive serial correlation, we show that the stopping premium can be positive and is directly proportional to the magnitude of return persistence."
- p. 4-5: "using stop loss over monthly intervals in daily data can increase the return by 1.5% and decrease the volatility by 5% causing an increase in the Sharpe Ratio by as much as 20%."
- Definition 1 (section 2): the policy has an exit rule on cumulative return and a separate "(re-enter)" rule on the last period's return.

## [5] Elkind, Kaminski, Lo, Siah, Wong, "When Do Investors Freak Out? Machine Learning Predictions of Panic Selling", J. Financial Data Science 4(1) (2022) 11-39
URL: https://dspace.mit.edu/handle/1721.1/141712 ("Authors’ final manuscript as accepted for publication").
- Abstract: "Using a novel dataset of 653,455 individual brokerage accounts belonging to 298,556 households, we document the frequency, timing, and duration of panic sales"; introduction: "a novel large dataset of brokerage account information from 2003 to 2015"
- Introduction: "30.9% of the investors who panic sell never return to reinvest in risky assets; however, of those who do, more than 58.5% reenter the market within half a year."
- Section 2.3: "In some situations (for example, if market prices exhibit momentum), stop-loss strategies may outperform buy-and-hold strategies over certain time horizons. This, however, depends on the condition that investors return to the market at some point"
- Highlights: "Panic selling is suboptimal if executed in an improving market, but it is beneficial as a stop-loss mechanism in rapidly deteriorating markets."

## [6] Remorov, "Dynamic Trading and Behavioral Finance", MIT PhD thesis, June 2016 (supervisor A. W. Lo; chapter = Lo and Remorov, JFM 34 (2017))
URL: https://dspace.mit.edu/handle/1721.1/107017
- Abstract: "When applied to a large sample of individual U.S. stocks, we show that tight stop-loss strategies tend to underperform the buy-and-hold policy due to excessive trading costs. Outperformance is possible for stocks with sufficiently high serial correlation in returns. Certain strategies succeed at reducing downside risk, but not substantially."
- Chapter introduction: "a stop-loss rule alone does not fully define an entire investment strategy since, after exiting a risky investment, the investor must decide when to re-enter."

## [7] Thaler and Benartzi, "Save More Tomorrow", J. Political Economy 112(S1) (2004) S164-S187
URL: https://econpapers.repec.org/RePEc:ucp:jpolec:v:112:y:2004:i:s1:p:s164-s187 (abstract).
- "people commit in advance to allocating a portion of their future salary increases toward retirement savings" ... "(1) a high proportion (78 percent) of those offered the plan joined, (2) the vast majority of those enrolled in the SMarT plan (80 percent) remained in it through the fourth pay raise"

## [8] Ashraf, Karlan and Yin, "Tying Odysseus to the Mast", Quarterly J. Economics 121(2) (2006) 635-672
URL: https://econpapers.repec.org/RePEc:oup:qjecon:v:121:y:2006:i:2:p:635-672 (abstract).
- "we offered the commitment product to a randomly chosen subset of 710 clients; 202 (28.4 percent) accepted the offer" ... "After twelve months, average savings balances increased by 81 percentage points for those clients assigned to the treatment group relative to those assigned to the control group." (EconPapers prints "Mter" for "After", an OCR artefact.)

## [9] Hoffmann, Post and Pennings, "Individual investor perceptions and behavior during the financial crisis", J. Banking & Finance 37(1) (2013) 60-74
URL: https://econpapers.repec.org/RePEc:eee:jbfina:v:37:y:2013:i:1:p:60-74 (abstract).
- "During the worst months of the crisis, investors’ return expectations and risk tolerance decrease, while their risk perceptions increase. Towards the end of the crisis, investor perceptions recover." ... "individual investors continue to trade actively and do not de-risk their investment portfolios during the crisis."

## [10] Karlan, McConnell, Mullainathan and Zinman, "Getting to the Top of Mind: How Reminders Increase Saving", Management Science 62(12) (2016) 3393-3411 (NBER w16205)
URL: https://econpapers.repec.org/RePEc:nbr:nberwo:16205 (abstract).
- "Our model also generates the unique predictions that reminders may increase saving ... We find support for these predictions in three field experiments that randomly assign reminders to new savings account holders."

## [11] Malkiel, Saha and Grecu, "The Clustering of Extreme Movements: Stock Prices and the Weather", Princeton CEPS Working Paper 186 (2009)
URL: https://econpapers.repec.org/RePEc:pri:cepsud:186 (abstract).
- "we have been able to simulate market timing strategies that are successful in avoiding nearly eighty percent of the negative extreme move days, yielding a significantly lower volatility of returns. We find, however, that a variety of alternative strategies do not improve an investor?s long-run average return over the return that would be earned by the buy-and-hold investor"
