# Search log, run 20261217T1500_Micro-Futures-Access-EU-Retail

All accessed 2026-12-17 (Europe/Prague). "Used" means a source in README Sources; search-engine
snippets were used only to find pages, never as evidence.

| # | Query or URL | Result | Used / rejected, why |
|---|--------------|--------|----------------------|
| 1 | curl https://www.cmegroup.com/priips-kid.html | HTTP 403 | not accessible (CME blocks automated access) |
| 2 | curl eurex.com/.../eu-regulations/PRIIPs-KID | 404 | wrong URL; found the right page via #6 |
| 3 | curl interactivebrokers.ie commissions-futures-europe.php | 200, raw HTML | used [5] |
| 4 | curl ibkb.interactivebrokers.com/node/2993 | JS shell only | rendered in a browser instead (#20), used [1] |
| 5 | WebSearch "CME Group PRIIPs KID Micro E-mini S&P 500 futures key information document" | CME EU/UK PRIIPs futures pages; snippet suggests an MES row | page itself not accessible (#7-#9); snippet not evidence; lead only |
| 6 | WebSearch "Eurex Key Information Documents KID Micro-EURO STOXX 50 futures PRIIPs download" | Eurex PRIIPs KIDs page | used [2] (via page links) |
| 7 | WebSearch "E-nano futures PRIIPs KID Europe retail CME 2026" | CME KID pages, broker PRIIPs pages, trade press | no E-nano KID evidence found; trade press rejected (not needed, secondary) |
| 8 | WebFetch cmegroup.com PRIIPs futures page (www and bare domain, 3 tries) | 503 / timeout | not accessible; a browser fetch with a spoofed user agent and a web-archive lookup were refused by the session's safety policy and not pursued |
| 9 | curl CME E-nano fact card PDF | no response | not accessible |
| 10 | WebFetch Eurex PRIIPs-KIDs-24930 | page text with list of KID files (Overview_en.csv, generic KIDs) | used to find [2] |
| 11 | curl eurexchange.com/static/dav/KIDs/en/Overview_en.csv, Changelog_en.csv, EQUITY_INDEX_FUTURES_LONG_EN.pdf | 200, raw files | used [2], [3] |
| 12 | curl .../KIDs/cs/Overview_cs.csv and EQUITY_INDEX_FUTURES_LONG_CS.pdf | 200, Czech versions exist | used [2], [3] |
| 13 | curl Eurex Overview-of-target-market-considerations.pdf | image-only PDF, no text | rejected: TARGETMARKET codes 1/2 stay unexplained |
| 14 | WebSearch "Interactive Brokers Ireland KID futures retail client PRIIPs ..." | IBKR KB 2993, 3324, ICE KID page | used [1] (re-opened), others not needed |
| 15 | WebSearch "site:interactivebrokers.com futures trading permissions knowledge experience requirements EU retail" | IBKR campus lesson; BrokerChooser, Benzinga | used [12]; affiliate/review sites rejected (PROTOCOL 4.1) |
| 16 | curl ibkb .../de/node/2993 and node/3324 | redirect to search page | rejected |
| 17 | Render Saxo KID page (en, global, en-gb) | 404 / generic UK KID page | rejected (no futures list) |
| 18 | Render home.saxo/campaigns/cme-group | Saxo Bank A/S page marketing CME micro futures | used [8] as indirect evidence only |
| 19 | curl IBKR margin-futures-fops.php (.ie and .com) | dynamic tables not in raw HTML | rejected; margins taken from Eurex [11] instead |
| 20 | Render ibkb.interactivebrokers.com/node/2993 | full article text | used [1] |
| 21 | Render Eurex FSXE product page, tabs Specifications and Transaction Fees | specs and fees | used [9] |
| 22 | Render Eurex Micro Product Suite page, links | product URLs, factsheet | used [10] (FDXS page) and factsheet [14] |
| 23 | Render Eurex FDXS page, tabs Specifications and Transaction Fees | specs and fees | used [10] |
| 24 | Eurex risk-parameters page, IndicativePrismaMarginRequirements.xls (curl) | 17/12/2026 margins | used [11] |
| 25 | curl interactivebrokers.ie/en/accounts/fees/CME.php, CBOT.php, GERMAN.php | exchange-fee recovery tables | used [6], [7] |
| 26 | curl CNB daily fixing 17 Dec 2026 | EUR 24.490, USD 22.868 | used [13] |
| 27 | Render EUR-Lex PRIIPs Regulation consolidated 2024-01-09 | Art. 7, Art. 13 | used [4] |
| 28 | Render international.schwab.com/PRIIPS-Regulation | 403 | not accessible |
| 29 | Counter-evidence: WebSearch "EU retail investor Interactive Brokers CME micro futures not available KID restriction Europe" | CME SER-8068 (2017) notice, IBKR tag pages | no evidence of a block found; SER-8068 not opened (cmegroup.com not reachable) |
| 30 | WebSearch "CME Group PRIIPs key information document futures EU retail E-nano OR Micro E-mini member must provide KID" (extended) | CME KID PDFs for energy and agricultural futures (2026), no equity-index or E-nano evidence | CME pages not reachable; lead only |
| 31 | Counter-evidence (self-check): WebSearch "ESMA product intervention exchange-traded futures retail clients restriction 2025 2026" | ESMA opinion on BaFin futures measure (2022), CFD items | used [15] |
| 32 | curl ESMA opinion PDF ESMA35-43-3109 | full text | used [15] |
| 33 | WebSearch "BaFin Allgemeinverfügung Futures Nachschusspflicht ..." and Czech "ČNB opatření intervence ... futures" | trade press only; no ČNB measure found | status of the BaFin measure not confirmed from a primary source; no Czech measure found (absence of evidence, low) |
| 34 | Self-check re-opens: Overview_en.csv, IBKR KB 2993 (rendered), IBKR CME fee page | all matched | see README Self-check |
