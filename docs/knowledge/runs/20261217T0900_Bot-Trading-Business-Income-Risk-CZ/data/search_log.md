# Search log, run 20261217T0900_Bot-Trading-Business-Income-Risk-CZ (2026-12-17)

| # | Query or URL | Result | Used / rejected and why |
|---|--------------|--------|-------------------------|
| 1 | curl https://www.zakonyprolidi.cz/cs/1992-586 (ITA v157) | § 7, § 10, § 5, § 34 raw text | used [1] |
| 2 | curl https://www.zakonyprolidi.cz/cs/1991-455 (ŽZ v144) | § 2, § 3 | used [2]; no exclusion naming own-account trading |
| 3 | DirectCase vector: own-account securities/derivatives trading § 7 or § 10 (NSS, ÚS) | 59 Af 32/2011, 59 Af 28/2011, 5 Af 37/2016, 6 Afs 266/2017, 31 Af 15/2016 (negative citation) | used 6 Afs 266/2017 [12]; regional cases duplicate run 20261210T0600 |
| 4 | DirectCase keyword: "cenných papírů" soustavně "§ 10" "§ 7" podnikání obchodování | 9 Afs 58/2012, 9 Afs 1/2013, churning cases | used 9 Afs 58/2012 [17]; churning cases off-topic |
| 5 | DirectCase get_document 7 Afs 232/2017 (negative citation of 31 Af 15/2016) | full text | used [13]; resolves the negative treatment (NSS annulled the regional court) |
| 6 | curl ZPKT, 589/1992, 592/1992, 155/1995 | raw text | used [3], [7], [8], [9] |
| 7 | WebSearch: obchodování s cennými papíry soustavně ... živnost nebo § 10 | dauc.cz, pohoda, ČT24, Slovak FS | rejected: general § 10 descriptions, nothing on the boundary; Slovak law not applicable |
| 8 | WebSearch: důvodová zpráva 609/2020 § 7 podnikatelské oprávnění | university slides, old FS prints | rejected: not primary, memorandum not found (lead) |
| 9 | curl GFŘ D-59 PDF, GFŘ crypto information PDF | full text | used [5], [6] |
| 10 | DirectCase get_law OZ § 420 | text | used [4] |
| 11 | DirectCase vector (opposite answer): trading crypto/shares/forex without licence as § 420 business, § 7(1)(c), from 2014 | 30 Af 29/2020 (bitcoin, exemption only), 6 Af 20/2020, 9 Afs 112/2024, 2 Afs 45/2017 | used 9 Afs 112/2024 [14], 2 Afs 45/2017 [16]; others do not concern trading |
| 12 | DirectCase get_document 9 Afs 112/2024 | refused: tool rate limit | lead not accessed; passages used via #13 |
| 13 | DirectCase keyword: obrazy podnikání "§ 420" soustavnost prodej (2024+) | 9 Afs 112/2024 passages | used [14] (passages only) |
| 14 | DirectCase keyword (opposite answer): obchodování "na vlastní účet" "§ 420" daň | 54 Af 1/2024 (VAT) | rejected: off-topic |
| 15 | DirectCase vector (opposite answer): tax office reclassified repeated trading income from § 10 to § 7 | 4 Afs 277/2020, others | used 4 Afs 277/2020 [15] as counter-evidence; no reclassification of trading found |
| 16 | WebSearch (extended): daytrading fyzická osoba podnikání § 420 ... daňový poradce | dauc.cz Q&A, finex.cz, XTB info, akcie.cz, Grant Thornton, penize.cz (2007), danesestandou.cz | used danesestandou.cz [18] (certified tax adviser, checked "O mně"); rejected finex.cz (affiliate/finance portal), broker PDF (vendor), penize.cz (2007, forum-style), Grant Thornton (exemption only, no § 7 content) |
| 17 | curl danesestandou.cz/o-mne/ | adviser passed tax-adviser exams, runs advisory firm | used to qualify [18] as secondary |
| 18 | DirectCase get_law ITA § 7(1) with history | wording valid from 2015-01-01 | used [4] |
| 19 | WebSearch: ČSSZ rozhodná částka 2026 vedlejší SVČ (cssz.cz, mpsv.cz) | ČSSZ table, 2025 instructions | used [10], [11] after opening the raw page and PDF; 2026 threshold not found (lead) |
| 20 | WebSearch (counter-evidence, self-check): koordinační výbor KDP obchodování s deriváty forex ... § 7 nebo § 10 | Slovak FS pages, finance.cz 2002, broker PDF | rejected: Slovak law, outdated, vendor; no KV KDP minute found; conclusion unchanged |
| 21 | Local: tools/benchmark.py --grid (two tax rates); data/s7_vs_s10_sim.py | data/benchmark_grid.txt, data/s7_vs_s10_output.txt | used (#17) |
