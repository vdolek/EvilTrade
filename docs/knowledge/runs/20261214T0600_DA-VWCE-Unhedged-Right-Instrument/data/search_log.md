# Search log, run 20261214T0600_DA-VWCE-Unhedged-Right-Instrument (2026-12-14)

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | fund-docs.vanguard.com VWCE factsheet (URL from run 20261210T1500) | PDF, 31 Oct 2026 | used [1] |
| 2 | WebSearch "Amundi Prime All Country World ... factsheet tracking difference" | test.de, finect, finanzen.net, marketscreener | rejected (aggregators); led to Amundi documents |
| 3 | WebSearch "SPDR MSCI ACWI IMI ... factsheet ssga" | ssga.com factsheet (Israel path), aggregators (one with a wrong 0.40 % TER) | ssga.com used [8]; aggregators rejected |
| 4 | WebSearch "Xtrackers MSCI AC World Screened 1C TER factsheet" | DWS links, finanzen.net | not opened in full; XMAW is a screened index (not like for like) and has the widest spread; dropped from the comparison except the XLM |
| 5 | amundietf.com KID URL pattern for IE0003XJA0J9 (and tried for other ISINs) | Amundi KID 200; other ISINs 404 (not Amundi funds) | used [3] |
| 6 | amundietf.com factsheet URL patterns, product page | 404 | rejected |
| 7 | WebSearch "Amundi ETF ICAV annual report 2025 Prime All Country World tracking difference" | amundietf.fr/.de monthly factsheets (Acc and Dist, Mar/May 2026), analizy.pl | Amundi factsheets used [4], [5]; analizy.pl rejected (third party) |
| 8 | WebSearch "Solactive GBS Global Markets Large & Mid Cap USD Index NTR factsheet" | Solactive TR factsheet; NTR USD factsheet not found; EUR NTR factsheet 404 | TR factsheet used only as context [12] |
| 9 | Deutsche Börse ETF & ETP statistics page, 10 monthly xlsx files (Jan to Oct 2026) | all downloaded | used [6] (`xlm.py`, `xlm_2026.txt`) |
| 10 | Screen of the Oct 2026 xlsx for all all-world / ACWI ETFs (`allworld` filter, not kept) | found SPYY (SPDR MSCI ACWI, AuM EUR 18.3 bn) in addition to the planned list | SPYY added; ESG, screened, hedged, active and swap products left out as not like for like |
| 11 | ssga.com SPYY factsheet (same path as SPYI) | PDF 31 Oct 2026 | used [7] |
| 12 | ishares.com IUSQ product page | HTML, data 11 Dec 2026 | used [9] |
| 13 | msci.com ACWI factsheet (URL from earlier runs) | PDF Nov 30 2026 | used [10] |
| 14 | WebSearch "MSCI ACWI IMI Index (USD) factsheet"; three msci.com documents opened | net and gross Nov 30 2026 versions | net version used [11]; gross rejected (not comparable) |
| 15 | trading212.com instrument pages VWCE.DE, WEBN.DE, SPYI.DE (curl and WebFetch) | HTTP 403 | not accessible; availability at Trading 212 unverified |
| 16 | WebSearch "trading212.com Amundi Prime All Country World WEBN"; "site:trading212.com Vanguard FTSE All-World VWCE" | no Trading 212 page | rejected (tradingview, investing.com, stockanalysis) |
| 17 | WebSearch (Czech) "Burza cenných papírů Praha ETF ... CZK seznam ETF 2026" | news articles (iprima, cc.cz, kurzy.cz) | rejected as evidence; led to pse.cz |
| 18 | pse.cz ETF page | two ETFs listed | used [14] |
| 19 | cnb.cz yearly fixing files 2021, 2022, 2025 | proxy failure (connection closed) x2 | not accessible; replaced by MSCI index levels in CZK, USD and local currency [13] |
| 20 | MSCI end-of-month service ACWI net CZK/USD/LOC 2019-2026 | JSON | used [13] (`fx_episodes.py`) |
| 21 | zakonyprolidi.cz ZDP version 157 | full text | used [15] (§ 8(1)(a), § 16a) |
| 22 | WebSearch Elton-Gruber-de Souza 2019; NYU author PDF | full text (April 2019 author version) | used [16] |
| 23 | WebSearch Alquist-Israel-Moskowitz "Fact, Fiction and the Size Effect"; AQR PDF link | returned HTML, not the PDF | not accessible; small-cap argument rests on index data [10], [11] only |
| 24 | WebSearch "Vanguard FTSE All-World UCITS ETF securities lending ..." | only Hargreaves Lansdown broker pages | rejected (third-party, dated); VWCE lending status left unverified |
| 25 | Counter-evidence: WebSearch "Vanguard FTSE All-World UCITS ETF fee cut ongoing charge reduced 2026" | trustnet, rankiapro, Vanguard CH and NL pages | Vanguard CH page opened and used [2]; it changes the reading of VWCE's past tracking difference (achieved at 0.19 to 0.22 % OCF) |
| 26 | Counter-evidence (planned "VWCE tracking difference worse than", "cheaper than VWCE"): covered by #2, #7, #10, #11 | the only cheaper broad fund is WEBN (0.07 %) and SPYY (0.12 %); no fund shows a realised advantage of 0.15 points or more | used in Analysis |
| 27 | Counter-evidence: own episode check whether CZK strengthened while equities fell (fx_episodes.py) | yes in the 2025 tariff shock (CZK -12.7 % vs local -5.6 %) | used (finding #13) |
| 28 | Self-check re-download of [1], [5]; recomputation of [6] | identical figures | see README Self-check |
