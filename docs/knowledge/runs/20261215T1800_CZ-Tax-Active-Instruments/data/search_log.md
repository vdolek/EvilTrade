# Search log, run 20261215T1800_CZ-Tax-Active-Instruments

All accesses on 2026-12-15 (Europe/Prague). "Used" = cited in Key findings; "context" = read but
not cited as evidence; "rejected" = not admissible or not relevant.

| # | Query or URL | Result | Decision |
|---|--------------|--------|----------|
| 1 | https://www.zakonyprolidi.cz/cs/1992-586 (raw HTML, version 157) | § 3(2), § 4(1)(zj), (zk), § 4(3), § 10(1), (3), (4), (5) read in full | used [1] |
| 2 | grep of [1] for "derivát" | no rule on derivatives for non-business natural persons; only corporate § 23/§ 24 items and pension-fund definitions | used (absence, Analysis) |
| 3 | grep of [1] for "kursov" | only § 10(4)/(5) FX sentences (still pointing to letter q)); no FX exemption letter for individuals' accounts found | context (Q-095) |
| 4 | WebSearch "pokyny k vyplnění přílohy č. 2 ... kód druhu příjmu D ..." | thesis, 2009 form copy, law-firm article | rejected (old or secondary); led to #5 |
| 5 | WebSearch "financnisprava.gov.cz pokyny ... 2025 25 5405/1 příloha 2" | official forms page and PDFs | led to #6, #7 |
| 6 | https://adisspr.mfcr.cz/dpr/adis/idpr_pub/dpf/dp7/doc/pokyny_dap_2025.pdf | main return instructions 2025; no derivative or crypto wording; Annex 2 instructions are on the annex itself | context |
| 7 | https://financnisprava.gov.cz/cs/dane/danove-tiskopisy?rok=2025 → /assets/tiskopisy/5405-P2_21.pdf | Annex 2 to the 2025 return with instructions (kinds of § 10 income, codes A to H, loss of one kind not offset against another) | used [2] |
| 8 | WebSearch "zdanění futures opce fyzická osoba § 10 odst. 1 písm. b) bod 3 ..." | dauc.cz Q&A 2017; Slovak tax authority pages | dauc used [5]; Slovak pages rejected (other jurisdiction) |
| 9 | https://www.dauc.cz/clanky/328/... (raw HTML) | answer text visible: derivatives not exempt, § 10(1)(b) point 3 | used [5] |
| 10 | WebSearch "KV KDP kryptoaktiva směna ... stablecoin GFŘ stanovisko 2025" | MF letter, pravniprostor, divly, Crowe, dauc | divly, Crowe rejected (vendor/marketing, firm news); MF letter opened #11; pravniprostor opened #16 |
| 11 | https://mfcr.cz/assets/attachments/2025-01-22_Info-106-99-MF-903-2024-74.pdf | FOI answer: no transitional rule; nothing on swaps | context (not cited) |
| 12 | WebSearch "financnisprava.gov.cz příspěvky KV KDP 625/30.04.25 kryptoaktiv" | official PDF of KV 04/26 version | led to #13 |
| 13 | https://financnisprava.gov.cz/assets/cs/prilohy/d-placeni-dani/Krypto-29_4_2026.pdf | KV KDP 625, version 29.04.2026 (KV 04/26), GFŘ "Souhlas se závěry předkladatele"; exemption limited to crypto-assets within the MiCA framework; nothing on swaps | used [4] |
| 14 | WebSearch "Finanční správa informace zdanění kryptoaktiv ... směna stablecoin elektronický peněžní token" | secondary only | rejected (secondary, vendor) |
| 15 | WebSearch (extended) "Generální finanční ředitelství informace k daňovému režimu kryptoaktiv 2026 ..." | GFŘ information PDF 18809/22 plus vendor blogs | GFŘ PDF used [3]; blogs rejected |
| 16 | https://financnisprava.gov.cz/assets/cs/prilohy/d-seznam-dani/Info_kryptomeny_GFR.pdf | GFŘ information on crypto (2022): non-business FO income § 10(1)(b) point 3; crypto-to-crypto exchange taxed like a sale | used [3] |
| 17 | https://www.pravniprostor.cz/clanky/financni-pravo/danovy-rezim-stablecoinu-v-cr-... (raw HTML) | professional article 16 May 2025 (two attorneys, ČZU): stablecoin swaps taxable like BTC; it wrongly cites § 4(1)(ze) as an FX-gain exemption (the letter is now an EU staff allowance, see [1]) | used [6] with that caveat |
| 18 | https://financnisprava.gov.cz/assets/cs/prilohy/d-sprava-dani-a-poplatku/Pokyn_GFR-D-59.pdf | D-59, K § 10 odst. 1 písm. b) ("jiná věc" incl. "měnový pár") and K § 10 odst. 4 (kinds of income) | used [7] |
| 19 | WebSearch "\"jiné věci\" § 10 ... kryptoměny deriváty stejný druh příjmu ztráta kompenzace" (counter-evidence: cross-kind netting) | blogs and vendors; summary claims D-59 names derivatives (not found in D-59 raw text, #18) | rejected (non-admissible; summary claim not confirmed) |
| 20 | DirectCase keyword search "finanční deriváty ostatní příjmy § 10 fyzická osoba ztráta" | rate-limited, no result | not accessible (lead) |
| 21 | WebSearch "zdanění futures fyzická osoba ztráta z futures započíst zisk z kryptoměn ..." (counter-evidence) | crypto blogs only | rejected |
| 22 | WebSearch "opce futures fyzická osoba \"§ 10 odst. 1 písm. r)\" derivát osvobození 50 000 Kč" (counter-evidence: residual letter r) with 50 000 CZK exemption) | no source supports letter r) for derivatives | used as negative result (Analysis) |
| 23 | https://financnisprava.gov.cz/cs/dane/prispevky-kv-kdp/dane-z-prijmu-a-ucetnictvi/23-02-05-a | KV 2005 on corporate § 24(2)(zg) derivative costs | rejected (corporate, repealed rule) |
| 24 | WebSearch "futures variační marže fyzická osoba okamžik zdanění ..." | no Czech source on timing | negative result (open question) |
| 25 | WebSearch "forex CFD zdanění fyzická osoba \"jiná věc\" \"měnový pár\" pokyn D-59" | broker note (bossa.pl), finance.cz, Slovak pages | rejected (broker opinion on tax, old popular article, other jurisdiction) |
| 26 | Self-check re-download of [1], [2], [3], [4] and exact-string comparison | all quoted strings found once | see README Self-check |
| 27 | WebSearch "ztráta z kryptoměn započtení zisk z opcí futures CFD stejný druh příjmu ..." (post-draft counter-evidence) | dauc expert Q&A 40709 (2024): a reader asks exactly this; answer behind paywall | not accessible (answer); question text shows the issue is not officially settled |
| 28 | `tools/benchmark.py` runs (tax_drag.sh) and own simulation (netting_sim.py) | see tax_drag_output.txt, netting_sim_output.txt | used (#11, #12) |
