# Search log (run 20261212T0300_Human-Confirmed-Orders-Algo-Definition)

Times Europe/Prague, 2026-12-12. "Used" = cited in Key findings; "rejected" = not cited, with reason.

| # | Query or URL | Returned | Decision |
|---|--------------|----------|----------|
| 1 | Read prior runs: 20261211T1200 (README, sources), DECISIONS.md D4/D6, INDEX.md, open-questions Q-048/Q-028, plan 20261212T0000 | Run 1200 read the Trading 212 definition; its human-in-the-loop view was own inference (low); EUR-Lex not accessible then | context |
| 2 | EUR-Lex HTML CELEX:32017R0565 (Delegated Regulation 2017/565) | 200, full text | used [2] (Art. 18, recitals 21 to 22) |
| 3 | EUR-Lex HTML CELEX:02014L0065-20240328, then ALL-versions page, then 02014L0065-20260606 | 200; latest consolidated version 2026-06-06 | used [1] (2026 version cited; 2024 text identical for Art. 4(1)(39)) |
| 4 | EUR-Lex ALL page CELEX:32017R0565 -> latest consolidated 02017R0565-20220802 | 200; Art. 18 identical to original | used [2] |
| 5 | WebSearch "ESMA Q&A MiFID II market structures algorithmic trading 'human intervention' definition" | ESMA Q&A print pages 203755, 203923, 203917; AFM link to an ESMA briefing; law-firm notes | follow primary links; law-firm notes rejected (secondary, not needed) |
| 6 | WebSearch "algorithmic trading definition orders manually confirmed ... not algorithmic MiFID regulator guidance" (search for the opposite answer) | Same ESMA items, Dechert, Hogan Lovells, Kroll, FIA notes (2015 to 2016) | rejected: secondary, older than the 2026 ESMA briefing; no regulator text saying human approval takes a system out of scope |
| 7 | https://www.afm.nl/~/profmedia/files/publicaties/2026/esmasupervisorybriefingonaitrading.pdf | 200 but HTML "Pagina niet gevonden" (not found) | not accessible; original found instead (#8) |
| 8 | ESMA press release page "esma-issues-supervisory-briefing-algorithmic-trading" -> PDF ESMA74-1505669079-10311 | 200, PDF 329 kB | used [3] |
| 9 | https://www.esma.europa.eu/print/pdf/node/203755, /203923, /203917 | ESMA_QA_1490 (2022), ESMA_QA_1603 (2017), ESMA_QA_1597 "deleted on 21 October 2026" | used [5], [4]; [6] as observation only |
| 10 | Trading 212 API Terms PDF (re-download) | 200, same sha256 as run 1200 (12.11.2026 version) | used [8] |
| 11 | Trading 212 Markets Ltd Invest Terms PDF | 200, version 11.12.2026 | used [9] |
| 12 | WebSearch "helpcentre.trading212.com API algorithmic trading automated strategies allowed" | No help-centre article on the topic; PyPI wrappers, Coinrule marketing, community threads, trading212-labs README | wrappers and Coinrule rejected (unofficial / marketing); community and README followed up |
| 13 | community.trading212.com/t/90278.json | Staff post 2026-02-04 promoting AI agents that place orders via the API | used [11] (official staff post; affiliation of trading212-labs) |
| 14 | community.trading212.com/search.json?q=algorithmic trading API, then /t/93694.json, /t/93804.json, /t/93690.json | Three user questions on what counts as algorithmic trading; replies only from users | used [12] only as observation "no staff answer"; user replies rejected (forum opinions) |
| 15 | raw.githubusercontent.com trading212-labs/agent-skills README.md | 200; disclaimer cites MiFID II | used [10] |
| 16 | api.github.com commits of that repository | refused (repository not in this session's GitHub scope) | README date not established |
| 17 | docs.trading212.com/api | Links to API Terms and the community forum; no statement on algorithmic trading or human confirmation | rejected (nothing on topic) |
| 18 | WebSearch "broker client terms 'algorithmic trading' 'human intervention' retail clients prohibited API Revolut OR eToro OR Freedom24 OR Saxo" | Only Indian SEBI/NSE retail-algo material and blogs | rejected (other jurisdiction, secondary); SEBI's approach noted in Analysis only as context, not as evidence |
| 19 | zakonyprolidi.cz/cs/2004-256 (ZPKT, version 60, 01.09.2026 to 31.12.2026) | § 2(1)(s) definition, § 17c to 17e duties of "obchodník s cennými papíry" | used [7] |
| 20 | WebSearch "'semi-automated' trading orders 'manually confirm' each order not 'algorithmic trading' MiFID interpretation" (counter-evidence) | ESMA Q&A, FCA glossary, law-firm summaries of the 2026 briefing | rejected (no new primary text; nothing supports "approval takes it out of scope") |
| 21 | WebSearch "Saxo Bank general business terms automated trading algorithmic API retail client permitted" | Press and third-party API summaries; Saxo has separate auto-trading terms | rejected (no terms text opened; broker comparison is the 06:00 run's topic) |
| 22 | WebSearch "'Trading 212' support reply API 'algorithmic trading' confirmed allowed rebalancing script manual approval" (self-check counter-evidence) | Affiliate blog, wrappers, old API beta thread | rejected; no official Trading 212 statement permitting program-generated orders found |
| 23 | Self-check: re-download of [3], [8], [2] and text comparison | see README Self-check | confirmed |
