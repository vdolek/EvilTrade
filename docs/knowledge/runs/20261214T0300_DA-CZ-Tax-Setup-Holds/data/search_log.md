# Search log

Run 20261214T0300_DA-CZ-Tax-Setup-Holds, 2026-12-14 (Prague). One line per search or lookup.
"Counter" = aimed at the answer that the D7 set-up fails.

| # | Tool / query or URL | Result | Used / rejected, why |
|---|---------------------|--------|----------------------|
| 1 | Repo: runs 20261210T0600, 20261213T0900, 20261213T0300 (reviewed) | Earlier tax findings, fraction leads, overlay parameters | Context; claims re-checked against law where used |
| 2 | curl zakonyprolidi.cz/cs/1992-586 (version 157) | Full text | Used [1]; § 4(1)(t), (u), (zj), (zk), § 10, § 38 extracted |
| 3 | curl zakonyprolidi.cz/cs/1992-586/historie | Versions 141 to 158; 158 from 2027-01-01 by 360/2025 and 180/2026 | Used [3] |
| 4 | curl zakonyprolidi.cz/cs/1992-586/zneni-20270101 (version 158), python diff vs 157 | § 4 identical (21 234 chars), § 10 identical (13 356 chars), § 38g changed (filing thresholds) | Used [2] (KF 2) |
| 5 | curl zakonyprolidi.cz/cs/1992-586/monitor?ps=200; keyword filter (cenn, časov, kapitál, investi, osvoboz, akci, kryptoa) (counter) | 139 entries; none amends § 4(1)(t)/(u) | Used [3] (KF 3) |
| 6 | zakonyprolidi.cz/monitor/8250894.htm (pension bill) | Passed 3rd reading 9 Dec 2026, sent to Senate; content: supplementary pension savings | Used [4] |
| 7 | curl psp.cz historie.sqw T=285 | Connection dropped by proxy | Not accessible |
| 8 | DirectCase get_law § 4(1)(t) as of 2027-01-01 with history | Same wording, valid from 2024-01-01; as_of_covered false | Used as confirmation of [1]; 2027 check relies on [2] |
| 9 | WebSearch "100 000 Kč limit úhrn … započítávají osvobozené časovým testem" (counter) | finance.cz, dauc.cz, money.cz, pohoda | Summaries not used; led to #10, #13 |
| 10 | financnisprava.gov.cz 5405-P2_21.pdf and pokyny_dap_2025.pdf | Nothing on the 100 000 CZK sum | Used negatively [11] |
| 11 | WebSearch KV KDP "limit 100 000 Kč … písm. u) nezahrnují" | Pokyn GFŘ D-59 URL, blogs (taxero: time-tested proceeds not counted) | D-59 opened (#12). Blogs rejected (PROTOCOL 4.1) |
| 12 | financnisprava.gov.cz Pokyn_GFR-D-59.pdf, pdftotext | K § 4 point 19–20; K § 10; acquisition dates (point e); effective 2023 | Used [6] |
| 13 | WebSearch "Pokyn GFŘ D-59 nahrazuje nový pokyn 2025 2026" | Only 2023 introduction articles | No successor found; D-59 treated as current, primary-old |
| 14 | DirectCase search_vector (NSS) "zda se do limitu … započítávají příjmy osvobozené na základě časového testu" (counter) | Only time-test cases (share exchanges) | No decision on the sum (negative finding) |
| 15 | DirectCase search_keyword FIFO "cenných papírů" časový test | Rate limit | Not run |
| 16 | DirectCase search_vector "identifikace prodaných cenných papírů … FIFO … časového testu" (counter) | 25 Af 16/2025 (KS Ostrava, real estate, FIFO-like), others irrelevant | 25 Af 16/2025 used [8] (excerpts) |
| 17 | DirectCase get_document 169403 | Rate limit | Full text not accessible |
| 18 | WebSearch "25 Af 16/2025" | Unrelated civil decisions | Rejected |
| 19 | WebSearch FIFO GFŘ stanovisko KV KDP identifikace (counter) | Blogs claiming a statutory FIFO rule | Rejected (not trusted); checked #20 |
| 20 | DirectCase search_law "cenné papíry stejného druhu které byly nabyty jako první" in ZDP | No lot-matching rule in ITA | Used (KF 7) |
| 21 | curl penize.cz 460293 with browser user agent; archive.org availability | Blocked by the session's permission policy | Not accessible; not retried |
| 22 | WebSearch "Finanční správa frakční akcie … vyjádření GFŘ" (counter) | taxomat, alocano, neotax, akcie.cz, penize.cz summaries, contradictory | Not used as evidence (not trusted / summaries); recorded KF 11 |
| 23 | zdp.txt search "cizí měn", § 10(1)(q), (r); DirectCase § 10(3), § 10(4) as of 2027 | FX gain clause points to (q) = employee option | Used [1], [9] (KF 9) |
| 24 | dauc.cz article 3376 | Quotes D-22 on "nelze kombinovat", example | Context only [10] |
| 25 | WebSearch "100 000 limit … započítávají … časový test názor GFŘ" (counter to prior) | pohoda portal, Crowe, cc.cz | Pohoda opened (#26) |
| 26 | portal.pohoda.cz "Zdanění cenných papírů u fyzických osob" | Explicit: time-tested proceeds count | Used [7] |
| 27 | DirectCase search_law "dlouhodobý investiční produkt … osvobození" | No DIP-specific exemption of securities sales | Used in Analysis (own reading, low) |
| 28 | WebSearch "programové prohlášení vlády 2026 zdanění kapitálových zisků" | ČT24-hosted draft programme PDF; EY, arws | Draft opened [5]; others not needed |
| 29 | benchmark.py --grid / --project with active exemption 100000 and 0 | data/grid_exemption.txt, data/projection_exemption.txt | Used (KF 13) |
| 30 | liquidation_split.py (own) | data/liquidation_split.txt | Used (KF 12) |
| 31 | Self-check: re-fetch [1], [6], [7] | All three quotes present word for word | Recorded in Self-check |
| 32 | WebSearch "novela … 2027 časový test … zrušení zkrácení" (counter, self-check) | Only 2025/2026 40 M CZK cap articles | No 2027 proposal found |
