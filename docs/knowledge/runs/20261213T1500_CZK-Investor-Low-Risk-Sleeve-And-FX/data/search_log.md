# Search log (run 20261213T1500)

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | WebSearch "Trading 212 interest on cash CZK rate help centre" | Help-centre articles; CZK 3.00 % only on investingintheweb.com (affiliate site, Sept 2026) | Help centre used ([2]-[4]); affiliate rate rejected as evidence (PROTOCOL 4.1), kept as lead |
| 2 | Help-centre API article 15475153380637 | Raw body: interest mechanics, rates on Terms & Fees page | Used [4] |
| 3 | curl / WebFetch trading212.com/terms, /interest, /en/terms-and-fees | 403 (bot protection) | Not accessible; CZK rate unverified. A headless-browser attempt was blocked by the session's permission policy and not pursued |
| 4 | Help-centre API search "interest rate CZK", "money market fund" | Article list | Used: 40012724261661 [2], 40012428081949 [3], 15472255836957 [5]; 16060082000157 (QMMF risks) read, background only |
| 5 | Help-centre API articles 12933782261917, 38272842804765, 11669719976093, 11717160183197, 40476809590173 | Entity by country; custody migration; currencies; instrument types; mutual funds UK-only | Used [1], [6], [7]; 11717160183197 and 40476809590173 background (mutual funds "available to UK residents only") |
| 6 | Help-centre API search "list of instruments", "ETF available", "currency hedged" | No instrument list in help centre | Availability of individual ETFs at Trading 212 not verifiable this run |
| 7 | WebSearch "CZK hedged MSCI World UCITS ETF" | Fidelity CZK-hedged index fund (mutual fund), BlueSphere CZK hedged ETF (investing.com) | Leads; followed up in #8 |
| 8 | WebSearch "BlueSphere World Equity UCITS ETF CZK Hedged issuer TER ISIN" | KBC press release PDF, HANetf page, test-aankoop article | Used KBC [13] and HANetf [14]; third-party pages rejected |
| 9 | WebSearch "Czech government bond UCITS ETF CZK denominated Xetra" | Only Expat Czech PX (equity) and single Czech bonds | Counter-search for a CZK bond ETF: none found |
| 10 | WebSearch "\"CZK Hedged\" ETF iShares OR Xtrackers OR Amundi share class" | Only CZK-hedged mutual funds (Amundi Funds, TER 1.02 % to 1.91 % per third-party pages), no iShares/Xtrackers CZK ETF | Supports "BSWC is the only CZK-hedged ETF found"; third-party fee figures not used |
| 11 | WebSearch Xtrackers EUR Overnight Rate Swap factsheet; DWS product page and KID URL guesses | Third-party pages; DWS page JS-rendered, KID 404 | Rejected; replaced by Amundi KIDs (#13) |
| 12 | WebSearch Amundi Prime All Country World KID | Third-party pages (0.07 %) | Leads only; KID fetched in #13 |
| 13 | amundietf.com/pdfDocuments/kid-priips/{IE0003XJA0J9, FR0010510800, LU1190417599}/ENG/DEU | PDFs | Used [16], [8], [9] |
| 14 | WebSearch "fond peněžního trhu CZK sdělení klíčových informací průběžné náklady" | Conseq KIDs, MF ČR brochure | Used Conseq iKonto PRO úroky KID [10] |
| 15 | zakonyprolidi.cz/cs/1992-586 | ZDP version 157 | Used § 8(1)(c),(g), § 38g [11] |
| 16 | Eurostat irt_st_m, ECB Euribor 1m, ECB DFR, FRED TB3MS, MSCI index service (CZK, EUR, USD, LOC) | Data | Used [12] and calculations; ECB DFR series read but not used (daily change-date series) |
| 17 | nber.org w13088.pdf; scholar.harvard.edu JF copy | 403 | Not accessible |
| 18 | WebSearch "Campbell Serfaty-de Medeiros Viceira Global Currency Hedging Journal of Finance 2010 pdf"; Harvard DASH copy | Author's accepted manuscript (text) | Used [15] (peer-reviewed, institutional repository) |
| 19 | WebSearch "currency hedging foreign equity investors small open economy ... Czech OR Polish OR Swedish" (counter-evidence: does hedging help?) | VoxEU, Danmarks Nationalbank memo, World Bank chapter, Berggrun DNB WP | No small-open-economy study showing equity hedging lowers risk; Danish memo is about a pegged currency, not relevant |
| 20 | WebSearch DNB working paper passive hedging; repository.icesi.edu.co PDF | Search snippet: equity risk reduction "not significant"; PDF 410 Gone | Not accessible; lead only (snippet not citable) |
| 21 | imf.org wp10151.pdf (Schmittmann 2010) | 403 | Not accessible; lead |
| 22 | WebSearch "Czech koruna risk-off episodes depreciation global equity sell-off CNB analysis" (self-check counter-search: is the koruna a safe haven?) | Sell-side commentary (FXStreet, MNI): koruna weakened in EM sell-offs; 2024 weakness attributed to CNB comments | Commentary rejected as evidence (not trusted sources); consistent with own calculation, no contrary primary evidence |
| 23 | Self-check re-open: help-centre 15472255836957 and 12933782261917, HANetf page, Conseq KID | Wording unchanged | Confirmed |
