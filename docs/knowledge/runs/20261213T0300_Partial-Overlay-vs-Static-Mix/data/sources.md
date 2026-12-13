# Quote archive, run 20261213T0300_Partial-Overlay-vs-Static-Mix

Short excerpts (fair quotation). Accessed 2026-12-13.

[1] MSCI ACWI Index (USD) factsheet, data as of Nov 30, 2026, https://www.msci.com/documents/10199/a71b65b5-d0ea-4b5c-a709-24b1213bc3c5, p. 1 "Index risk and return characteristics":
> MSCI ACWI ... MAXIMUM DRAWDOWN (%) 58.38 Period 2007-10-31—2009-03-09

[2] ECB Data Portal, EXR M.CZK.EUR.SP00.E, https://data-api.ecb.europa.eu/service/data/EXR/M.CZK.EUR.SP00.E?format=csvdata, last row:
> EXR.M.CZK.EUR.SP00.E,M,CZK,EUR,SP00,E,2026-11,24.409

[3] MSCI indexmaster end-of-month levels, ACWI (892400) NETR EUR, https://app2.msci.com/products/service/index/indexmaster/getLevelDataForGraph (query in run 20261212T1500 `fetch_data.sh`), first row:
> {"level_eod":100.0,"calc_date":20001229}

[4] Eurostat irt_st_m, CZ 1-month money market rate, https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_st_m/M.IRT_M1.CZ?format=SDMX-CSV, last rows:
> M,IRT_M1,CZ,2026-10,3.82000 / M,IRT_M1,CZ,2026-11,4.02000
Own averages from this series (`cz_rate_averages.txt`): 2.44 % (2000-02 to 2026-11), 2.02 % (2009-07 to 2026-11), 3.07 % (2016-12 to 2026-11), 3.69 % (2026-01 to 2026-11).

[5] Eurostat irt_lt_mcby_m, CZ 10-year Maastricht yield, https://ec.europa.eu/eurostat/api/dissemination/sdmx/2.1/data/irt_lt_mcby_m/M.MCBY.CZ?format=SDMX-CSV:
> M,MCBY,CZ,2000-04,6.34000 ... M,MCBY,CZ,2026-11,5.24000

[6] Act 586/1992 Sb., zakonyprolidi.cz, "Aktuální znění 01.08.2026 - 31.12.2026 (verze 157)", https://www.zakonyprolidi.cz/cs/1992-586:
- s. 4(1)(t): "příjmy z úplatného převodu cenných papírů, pokud jejich úhrn u poplatníka nepřesáhne ve zdaňovacím období částku 100000 Kč"
- s. 4(1)(u): "příjem z úplatného převodu cenného papíru, přesáhne-li doba mezi nabytím a úplatným převodem tohoto cenného papíru při jeho úplatném převodu dobu 3 let"
- s. 8(1)(c): "úroky ... z peněžních prostředků na účtu, který není podle podmínek toho, kdo účet vede, určen k podnikání"

[7] Asness, C., Ilmanen, A., Maloney, T., "Market Timing: Sin a Little", Journal of Investment Management 15(3) (2017) 23–40, PDF hosted by AQR with JOIM header, https://www.aqr.com/-/media/AQR/Documents/Insights/White-Papers/Market-Timing-Sin-a-Little.pdf:
- Table 6 (1900–2015 | 1958–2015; buy-and-hold, value, mom, VM timing): "Max drawdown −83% −87% −74% −80% −53% −51% −39% −43%"; note: "Hypothetical performance gross of transaction costs and fees".
- p. 31: "it may be difficult to achieve more than modest improvements to returns and Sharpe ratios by market timing (the margins of outperformance are again statistically insignificant), even gross of costs, downside risks may also be improved."
- p. 31: "If market timing is a sin, perhaps you could—or even should—sin a little."

[8] Zakamulin, V., "The real-life performance of market timing with moving average and time-series momentum rules", Journal of Asset Management 15(4) (2014) 261–278, abstract, https://ideas.repec.org/a/pal/assmgt/v15y2014i4d10.1057_jam.2014.25.html:
> "we perform out-of-sample tests of these two timing models in which we account for realistic transaction costs. Our findings reveal that the performance of market timing strategies is highly overstated, to say the least."

[9] Clare, A., Seaton, J., Smith, P. N., Thomas, S., "The trend is our friend: Risk parity, momentum and trend following in global asset allocation", Journal of Behavioral and Experimental Finance 9 (2016) 63–80, accepted version, https://openaccess.city.ac.uk/id/eprint/17841/ :
- Abstract: "This strategy offers substantial improvement in risk-adjusted performance compared to buy-and-hold portfolios and a superior method of asset allocation than risk parity."
- Section 3.1: "Panel A of Table 1 shows the performance of these during 1994-2015." ... "Consistent with Faber (2007), no short-selling is permitted and no transactions costs are deducted."
- Section 3.1: "This superior risk-adjusted performance is a consequence of the trend following rules keeping investors out of markets during the most severe declines when volatility is at its highest."

[10] Kaminski, K. M., Lo, A. W., "When do stop-loss rules stop losses?", Journal of Financial Markets 18 (2014) 234–254, abstract, https://econpapers.repec.org/RePEc:eee:finmar:v:18:y:2014:i:c:p:234-254:
> "At longer sampling frequencies, certain stop-loss policies can increase expected return while substantially reducing volatility, consistent with their objectives in practical applications."

Own calculations (rows #2 to #9 of Key findings): `mix_vs_overlay.py`, outputs `full_mmf.txt`, `full_cash.txt`, `full_bond.txt`, `rolling_mmf.txt`, `rolling_cash.txt`, `tax_mmf.txt`, `grid.txt`, `projection.txt`.
