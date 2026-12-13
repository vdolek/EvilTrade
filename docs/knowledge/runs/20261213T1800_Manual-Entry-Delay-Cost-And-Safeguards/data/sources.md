# Quote archive, run 20261213T1800

Accessed 2026-12-13. Short excerpts only (fair quotation). Source numbers match the README.

## [1] MSCI index levels (ACWI 892400, World 990100), daily, EUR
- URL: https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph (parameters in `fetch_data.sh`)
- Locator: JSON `indexes.INDEX_LEVELS`; first and last rows
- Excerpt: `{"level_eod":100.0,"calc_date":20001229}` ... `{"level_eod":505.48463760523583,"calc_date":20261211}` (ACWI NETR EUR, 6 771 rows); ACWI STRD EUR first row `{'level_eod': 100.0, 'calc_date': 19981231}`, 7 292 rows.
- Use: input of rows #1 to #6 (own calculation). Raw data not stored (MSCI terms).

## [2] ECB reference rate CZK per EUR, daily
- URL: https://data-api.ecb.europa.eu/service/data/EXR/D.CZK.EUR.SP00.A?format=csvdata
- Excerpt: `EXR.D.CZK.EUR.SP00.A,D,CZK,EUR,SP00,A,1999-01-04,35.107,...`

## [3] Cash rates: ECB Euribor 1M (FM M.U2.EUR.RT.MM.EURIBOR1MD_.HSTA); Eurostat irt_st_m CZ 1M
- URLs in `fetch_data.sh`. Monthly series, used as cash legs only.

## [4] McConnell and Xu (2008), Equity Returns at the Turn of the Month, Financial Analysts Journal 64(2), 49-64
- URL: https://ideas.repec.org/a/taf/ufajxx/v64y2008i2p49-64.html (abstract and summary as published)
- Locator: abstract; extended summary paragraph
- Excerpt: "The turn-of-the-month effect in U.S. equities is found to be so powerful in the 1926–2005 period that, on average, investors received no reward for bearing market risk except at turns of the month. ... it occurs in 31 of the 35 countries examined."
- Excerpt: "we found the average daily value-weighted (equal-weighted) U.S. equity market return over the four-day turn of the month to be 0.15 percent (0.22 percent). In comparison, the average daily value-weighted (equal-weighted) market return over the other 16 trading days of the month was found to be –0.001 percent (0.04 percent)."

## [5] Sicherman, Loewenstein, Seppi and Utkus (2016), Financial Attention, Review of Financial Studies 29(4), 863-897
- URL: https://econpapers.repec.org/RePEc:oup:rfinst:v:29:y:2016:i:4:p:863-897. (abstract); cross-check: https://www.cmu.edu/news/stories/archives/2015/december/ostrich-effect.html
- Locator: abstract
- Excerpt: "We find support for selective attention to portfolio information. Account logins fall by 9.5% after market declines. Investors also pay less attention when the VIX volatility index is high."
- CMU release (cross-check only): "over 852 million observations on day-to-day logins and trades for 1.1 million investors over two years"

## [6] Karlan, McConnell, Mullainathan and Zinman (2016), Getting to the Top of Mind: How Reminders Increase Saving, Management Science 62(12), 3393-3411
- URL: https://econpapers.repec.org/RePEc:nbr:nberwo:16205 (abstract; "Published as" Management Science 2016)
- Locator: abstract
- Excerpt: "Our model also generates the unique predictions that reminders may increase saving, and that reminders will be more effective when they increase the salience of a specific expenditure. We find support for these predictions in three field experiments that randomly assign reminders to new savings account holders."

## [7] Newfound Research, Rebalance Timing Luck (research page with paper abstracts)
- URL: https://www.thinknewfound.com/rebalance-timing-luck
- Locator: "Research Papers" table, abstracts of Hoffstein, Sibears and Faber; Hoffstein, Faber and Braun
- Excerpt: "The authors define the measure of rebalance timing luck as the standard deviation in returns between identically managed investment portfolios that are rebalanced on different dates (sub-indexes)." ... "Statistical tests imply that the ex ante expected returns for the sub-indexes are identical and that realized performance differences are not expected to mean-revert over time." ... "equal weighting across N sub-indexes reduces rebalance timing luck by 1/N."
- Excerpt: "Our constructed indices exhibit high levels of rebalance timing luck, often exceeding 100 basis points annualized"

## [8] Clare, Seaton, Smith and Thomas (2013), Breaking into the blackbox: Trend following, stop losses and the frequency of trading, Journal of Asset Management 14(3), 182-194
- URL: https://openaccess.city.ac.uk/17842/8/BLACKBOX%20%20%20SSRN-id2126476.pdf ("This is the accepted version of the paper.")
- Locator: abstract; section on Tables 1 and 2 (daily vs end-of-month rules)
- Excerpt: "popular stop loss rules do not add value and that monthly end of month investment decision rules are superior to those which trade more frequently"
- Excerpt: "the Sharpe ratio for the moving average rule using daily decision rules ranges from -0.79 to 0.54; the equivalent range for monthly decision making, is 0.06 to 0.59."
- Sample: "daily S&P 500 price and total return data from July 1988 to June 2011"

## [9] Trading 212 Help Centre, What are price alerts and how do I use them?
- URL: https://helpcentre.trading212.com/hc/en-us/articles/360008878817-How-to-set-and-use-Price-Alerts
- Locator: sections "How to create a custom price alert?", "Can I set a recurring alert?", "Are there any limitations?"
- Excerpt: "These alerts are a way to be notified whenever a certain price of an instrument (CFDs, stocks, ETFs) is reached." ... "Can I set a recurring alert? Yes, just tap on the Recurring option" ... "Per instrument 1 notification per 45 minutes Per account 5 notifications per 60 seconds 30 notifications per 60 minutes 100 notifications per 24 hours"

## [10] Trading 212 Markets Ltd, Order Execution Policy (last updated 08.10.2026)
- URL: https://www.trading212.com/legal-documentation/cy/common/Order-Execution-Policy_EN.pdf
- Locator: cl. 6.2, 6.5; final paragraph (date)
- Excerpt: "6.2. Slippage occurs when the price at which an order is executed differs from the expected or displayed price due to market conditions. This can happen in periods of high volatility or low liquidity, such as during news announcements, economic events, or market openings."
- Excerpt: "6.5. A market gap is a sudden price movement with no trading in between. It often occurs when a market opens after a closed period ..."
- Excerpt: "This Order Execution Policy was last updated and published on 08.10.2026."

## [11] Ancker et al. (2017), Effects of workload, work complexity, and repeated alerts on alert fatigue in a clinical decision support system, BMC Med Inform Decis Mak 17:36
- URL: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&id=28395667&rettype=abstract&retmode=text (PubMed abstract); article https://doi.org/10.1186/s12911-017-0430-8
- Locator: abstract, RESULTS and CONCLUSIONS
- Excerpt: "Likelihood of reminder acceptance dropped by 30% for each additional reminder received per encounter, and by 10% for each five percentage point increase in proportion of repeated reminders."
- Excerpt: "Clinicians became less likely to accept alerts as they received more of them, particularly more repeated alerts."

## [12] Madrian and Shea (2001), The Power of Suggestion: Inertia in 401(k) Participation and Savings Behavior, Quarterly Journal of Economics 116(4), 1149-1187
- URL: https://ideas.repec.org/a/oup/qjecon/v116y2001i4p1149-1187..html (abstract)
- Locator: abstract
- Excerpt: "a substantial fraction of 401(k) participants hired under automatic enrollment retain both the default contribution rate and fund allocation ... This "default" behavior appears to result from participant inertia"

## Own calculations (rows #1 to #6, #8)
- `delay_acwi_eur.txt`, `delay_acwi_czk.txt`, `delay_world_eur.txt`: tables quoted in the README are copied from these files.
- `turn_of_month.txt`: "+1  310  +0.1762  +2.95"; "mean daily return all days 0.0294 %".
- `grid_overlay_app_orders.txt`, `projection_overlay_manual_delay.txt`.
